"""
Agent X Coder Memory Manager
Unifies working, episodic, and semantic memory systems
"""

import os
import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional, Any

# Workaround: ChromaDB + pydantic can conflict on Windows when
# CHROMA_ environment variables leak into settings validation.
# Clearing them before import avoids "ValidationError" crashes.
# Pinned chromadb==0.5.23 in requirements.txt to minimize this issue.
for key in list(os.environ.keys()):
    if key.startswith("CHROMA_"):
        os.environ.pop(key)

try:
    import chromadb
except Exception as e:
    print(f"WARNING: Could not import chromadb: {e}")
    chromadb = None

class AXCMemoryManager:
    """
    Unified memory interface for Agent X Coder
    
    Working Memory: Current session state (LangGraph handles this)
    Episodic Memory: Conversation history with vector search (ChromaDB)
    Semantic Memory: Structured data (SQLite)
    """
    
    def __init__(self, config: dict):
        self.config = config
        
        # Initialize ChromaDB for episodic memory
        self.chroma_client = None
        self.conversations_collection = None
        
        if chromadb:
            try:
                self.chroma_client = chromadb.PersistentClient(path=config['memory']['episodic_db_path'])
                # Get or create collection
                self.conversations_collection = self.chroma_client.get_or_create_collection(
                    name="agent_x_conversations",
                    metadata={"hnsw:space": "cosine"}
                )
            except Exception as e:
                print(f"WARNING: ChromaDB initialization failed: {e}")
        else:
            print("WARNING: ChromaDB not available (import failed)")
        
        # Initialize SQLite for semantic memory
        self.semantic_db_path = config['memory']['semantic_db_path']
        self._initialize_semantic_db()
        
        print("[OK] Memory Manager initialized")
    
    def _initialize_semantic_db(self):
        """Create SQLite database with all necessary tables"""
        
        conn = sqlite3.connect(self.semantic_db_path)
        cursor = conn.cursor()
        
        # Projects table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_name TEXT UNIQUE NOT NULL,
                project_path TEXT NOT NULL,
                naming_prefix TEXT NOT NULL,
                description TEXT,
                created_date TEXT NOT NULL,
                last_modified TEXT NOT NULL,
                primary_language TEXT DEFAULT 'python',
                git_repo_url TEXT,
                status TEXT DEFAULT 'active'
            )
        """)
        
        # Project components table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS project_components (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER NOT NULL,
                component_name TEXT NOT NULL,
                module_path TEXT NOT NULL,
                class_name TEXT,
                purpose TEXT,
                dependencies TEXT,
                created_by_cle TEXT,
                created_date TEXT NOT NULL,
                last_modified TEXT NOT NULL,
                FOREIGN KEY (project_id) REFERENCES projects(id)
            )
        """)
        
        # Naming conventions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS project_naming_conventions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                project_id INTEGER NOT NULL,
                element_type TEXT NOT NULL,
                pattern TEXT NOT NULL,
                example TEXT NOT NULL,
                FOREIGN KEY (project_id) REFERENCES projects(id)
            )
        """)
        
        # CLE performance tracking
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cle_performance (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cle_name TEXT NOT NULL,
                task_type TEXT,
                project_id INTEGER,
                success BOOLEAN NOT NULL,
                qc_score INTEGER,
                tokens_used INTEGER,
                execution_time_seconds REAL,
                timestamp TEXT NOT NULL,
                FOREIGN KEY (project_id) REFERENCES projects(id)
            )
        """)
        
        # User preferences
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS user_preferences (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                category TEXT NOT NULL,
                preference_key TEXT NOT NULL,
                preference_value TEXT NOT NULL,
                confidence_score REAL DEFAULT 1.0,
                last_updated TEXT NOT NULL,
                UNIQUE(category, preference_key)
            )
        """)
        
        # Action log
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS action_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                project_id INTEGER,
                action_type TEXT NOT NULL,
                target TEXT,
                cle_responsible TEXT,
                success BOOLEAN NOT NULL,
                error_message TEXT,
                metadata TEXT,
                FOREIGN KEY (project_id) REFERENCES projects(id)
            )
        """)
        
        # Create indexes for performance
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_projects_status ON projects(status)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_components_project ON project_components(project_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_cle_perf_project ON cle_performance(project_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_action_log_project ON action_log(project_id)")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_action_log_timestamp ON action_log(timestamp)")
        
        conn.commit()
        conn.close()
    
    # ==================== EPISODIC MEMORY (ChromaDB) ====================
    
    def store_conversation(self, user_msg: str, assistant_msg: str, metadata: dict = None):
        """
        Store conversation turn in episodic memory with vector embeddings
        
        Args:
            user_msg: User's message
            assistant_msg: Agent's response
            metadata: Additional context (project_name, cle_used, task_type, etc.)
        """
        
        if metadata is None:
            metadata = {}
        
        # Add timestamp
        metadata['timestamp'] = datetime.now().isoformat()
        
        # Create unique ID
        conversation_id = f"conv_{datetime.now().timestamp()}"
        
        # Store in ChromaDB (automatically creates embeddings)
        if self.conversations_collection:
            self.conversations_collection.add(
                documents=[f"User: {user_msg}\nAssistant: {assistant_msg}"],
                metadatas=[metadata],
                ids=[conversation_id]
            )
    
    def query_relevant_context(self, query: str, k: int = 5) -> List[Dict]:
        """
        Search episodic memory for relevant past conversations
        
        Args:
            query: Search query
            k: Number of results to return
            
        Returns:
            List of relevant conversations with metadata
        """
        
        try:
            if not self.conversations_collection:
                return []
                
            results = self.conversations_collection.query(
                query_texts=[query],
                n_results=k
            )
            
            # Format results
            contexts = []
            if results['documents'] and len(results['documents']) > 0:
                for i, doc in enumerate(results['documents'][0]):
                    contexts.append({
                        'content': doc,
                        'metadata': results['metadatas'][0][i] if results['metadatas'] else {},
                        'distance': results['distances'][0][i] if results['distances'] else None
                    })
            
            return contexts
            
        except Exception as e:
            print(f"Error querying episodic memory: {e}")
            return []
    
    def get_conversation_history(self, project_name: str = None, limit: int = 10) -> List[Dict]:
        """
        Get recent conversation history
        
        Args:
            project_name: Filter by project (optional)
            limit: Maximum number of conversations
            
        Returns:
            List of recent conversations
        """
        
        try:
            if not self.conversations_collection:
                return []

            # Query all conversations
            all_convs = self.conversations_collection.get()
            
            conversations = []
            for i, doc in enumerate(all_convs['documents']):
                metadata = all_convs['metadatas'][i] if all_convs['metadatas'] else {}
                
                # Filter by project if specified
                if project_name and metadata.get('project_name') != project_name:
                    continue
                
                conversations.append({
                    'content': doc,
                    'metadata': metadata,
                    'id': all_convs['ids'][i]
                })
            
            # Sort by timestamp (newest first)
            conversations.sort(
                key=lambda x: x['metadata'].get('timestamp', ''),
                reverse=True
            )
            
            return conversations[:limit]
            
        except Exception as e:
            print(f"Error getting conversation history: {e}")
            return []
    
    # ==================== SEMANTIC MEMORY (SQLite) ====================
    
    def _execute_semantic(self, query: str, params: tuple = (), fetch: bool = False):
        """Execute query on semantic database"""
        conn = sqlite3.connect(self.semantic_db_path)
        conn.row_factory = sqlite3.Row  # Return rows as dictionaries
        cursor = conn.cursor()
        
        try:
            cursor.execute(query, params)
            
            if fetch:
                results = [dict(row) for row in cursor.fetchall()]
                conn.close()
                return results
            else:
                conn.commit()
                last_id = cursor.lastrowid
                conn.close()
                return last_id
                
        except Exception as e:
            conn.close()
            raise e
    
    def create_project(self, project_name: str, naming_prefix: str, description: str = "") -> int:
        """
        Create new project in semantic memory
        
        Returns:
            project_id
        """
        
        now = datetime.now().isoformat()
        project_path = f"data/axc_projects/{naming_prefix}/"
        
        project_id = self._execute_semantic("""
            INSERT INTO projects (
                project_name, project_path, naming_prefix, 
                description, created_date, last_modified
            ) VALUES (?, ?, ?, ?, ?, ?)
        """, (project_name, project_path, naming_prefix, description, now, now))
        
        return project_id
    
    def delete_project(self, project_name: str) -> bool:
        """
        Delete project and its components from semantic memory
        """
        project = self.get_project(project_name)
        if not project:
            return False
            
        project_id = project['id']
        
        # Delete related data
        self._execute_semantic("DELETE FROM project_components WHERE project_id = ?", (project_id,))
        self._execute_semantic("DELETE FROM project_naming_conventions WHERE project_id = ?", (project_id,))
        self._execute_semantic("DELETE FROM cle_performance WHERE project_id = ?", (project_id,))
        self._execute_semantic("DELETE FROM action_log WHERE project_id = ?", (project_id,))
        
        # Delete project
        self._execute_semantic("DELETE FROM projects WHERE id = ?", (project_id,))
        
        return True
    
    def get_project(self, project_name: str) -> Optional[Dict]:
        """Get project by name"""
        
        results = self._execute_semantic(
            "SELECT * FROM projects WHERE project_name = ?",
            (project_name,),
            fetch=True
        )
        
        return results[0] if results else None
    
    def get_all_projects(self) -> List[Dict]:
        """Get all projects"""
        return self._execute_semantic("SELECT * FROM projects", fetch=True)
    
    def add_component(self, project_id: int, component_name: str, module_path: str,
                     class_name: str = None, purpose: str = "", created_by_cle: str = None):
        """Add component to project"""
        
        now = datetime.now().isoformat()
        
        self._execute_semantic("""
            INSERT INTO project_components (
                project_id, component_name, module_path, class_name,
                purpose, created_by_cle, created_date, last_modified
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (project_id, component_name, module_path, class_name, 
              purpose, created_by_cle, now, now))
    
    def get_project_components(self, project_id: int) -> List[Dict]:
        """Get all components for a project"""
        
        return self._execute_semantic(
            "SELECT * FROM project_components WHERE project_id = ?",
            (project_id,),
            fetch=True
        )
    
    def add_naming_convention(self, project_id: int, element_type: str, 
                             pattern: str, example: str):
        """Add naming convention for project"""
        
        self._execute_semantic("""
            INSERT INTO project_naming_conventions 
            (project_id, element_type, pattern, example)
            VALUES (?, ?, ?, ?)
        """, (project_id, element_type, pattern, example))
    
    def get_naming_conventions(self, project_id: int) -> List[Dict]:
        """Get naming conventions for project"""
        
        return self._execute_semantic(
            "SELECT * FROM project_naming_conventions WHERE project_id = ?",
            (project_id,),
            fetch=True
        )
    
    def log_cle_performance(self, cle_name: str, task_type: str, success: bool,
                           qc_score: int = None, project_id: int = None):
        """Log CLE performance for tracking which CLEs are best at what"""
        
        now = datetime.now().isoformat()
        
        self._execute_semantic("""
            INSERT INTO cle_performance (
                cle_name, task_type, project_id, success, qc_score, timestamp
            ) VALUES (?, ?, ?, ?, ?, ?)
        """, (cle_name, task_type, project_id, success, qc_score, now))
    
    def get_best_cle_for_task(self, task_type: str) -> Optional[str]:
        """
        Get best performing CLE for a task type
        Based on success rate and QC scores
        """
        
        results = self._execute_semantic("""
            SELECT 
                cle_name,
                AVG(CASE WHEN success THEN 1 ELSE 0 END) as success_rate,
                AVG(qc_score) as avg_qc_score,
                COUNT(*) as attempts
            FROM cle_performance
            WHERE task_type = ?
            GROUP BY cle_name
            HAVING attempts >= 3
            ORDER BY success_rate DESC, avg_qc_score DESC
            LIMIT 1
        """, (task_type,), fetch=True)
        
        return results[0]['cle_name'] if results else None
    
    def log_action(self, action_type: str, target: str, success: bool,
                  cle_responsible: str = None, project_id: int = None,
                  error_message: str = None, metadata: dict = None):
        """Log action for audit trail and crash recovery"""
        
        now = datetime.now().isoformat()
        metadata_json = json.dumps(metadata) if metadata else None
        
        self._execute_semantic("""
            INSERT INTO action_log (
                timestamp, project_id, action_type, target,
                cle_responsible, success, error_message, metadata
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (now, project_id, action_type, target, cle_responsible, 
              success, error_message, metadata_json))
    
    def get_recent_actions(self, limit: int = 20, project_id: int = None) -> List[Dict]:
        """Get recent actions (for crash recovery)"""
        
        if project_id:
            return self._execute_semantic("""
                SELECT * FROM action_log 
                WHERE project_id = ?
                ORDER BY timestamp DESC 
                LIMIT ?
            """, (project_id, limit), fetch=True)
        else:
            return self._execute_semantic("""
                SELECT * FROM action_log 
                ORDER BY timestamp DESC 
                LIMIT ?
            """, (limit,), fetch=True)
    
    # ==================== UNIFIED INTERFACE ====================
    
    def get_context_for_task(self, task_description: str, project_name: str = None) -> Dict:
        """
        Get unified context for a task
        Combines episodic memory search with semantic project data
        
        Returns:
            Dictionary with relevant_conversations, project_info, components, etc.
        """
        
        context = {
            'relevant_conversations': [],
            'project_info': None,
            'components': [],
            'naming_conventions': [],
            'recent_actions': []
        }
        
        # Get relevant conversations from episodic memory
        context['relevant_conversations'] = self.query_relevant_context(
            task_description,
            k=self.config['memory']['max_context_items']
        )
        
        # Get project info if specified
        if project_name:
            project = self.get_project(project_name)
            if project:
                context['project_info'] = project
                context['components'] = self.get_project_components(project['id'])
                context['naming_conventions'] = self.get_naming_conventions(project['id'])
                context['recent_actions'] = self.get_recent_actions(limit=10, project_id=project['id'])
        
        return context
    
    def verify_consistency(self) -> bool:
        """
        Verify all memory systems are in valid state
        Used for crash recovery
        """
        
        try:
            # Check ChromaDB
            if self.conversations_collection:
                self.conversations_collection.count()
            
            # Check SQLite
            conn = sqlite3.connect(self.semantic_db_path)
            conn.execute("SELECT 1")
            conn.close()
            
            return True
            
        except Exception as e:
            print(f"Memory consistency check failed: {e}")
            return False
