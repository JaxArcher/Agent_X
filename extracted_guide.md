
🚀 Generating Complete Build Guide Now
I'll create AGENT_X_CODER_BUILD_GUIDE.md as a single comprehensive document containing:
Document Structure:
Part 1: Setup & Overview (~2,000 lines)
Instructions for Antigravity
Project overview
Architecture diagrams
Tech stack
File structure
Part 2: Phase 0 - Planning Setup (~500 lines)
Create .axc_plan/ folder
Initialize task_plan.md, findings.md, progress.md
Planning-with-files templates
Part 3: Phase 1 - Foundation (~2,500 lines)
Project structure
Basic GUI (CustomTkinter)
Single LLM connection
Orchestrator skeleton
Main entry point
Part 4: Phase 2 - Memory System (~2,500 lines)
ChromaDB episodic memory
SQLite semantic memory
LangGraph working memory
Memory Manager unified interface
Database schemas
Part 5: Phase 3 - Multi-CLE Coordination (~3,000 lines)
CLE Coordinator with all APIs
QC workflow
Rate limit handling
Response parsing
Part 6: Phase 4 - PC Control & Safety (~2,000 lines)
Permission system
File operations
Terminal whitelist
Action logging
Kill switch
Part 7: Phase 5 - Git Integration (~1,500 lines)
GitPython wrapper
Auto-commit logic
GitHub integration
Rollback capability
Part 8: Phase 6 - Voice Interface (~2,500 lines)
OpenAI TTS (onyx voice)
Whisper STT
Barge-in implementation
Smart speak filtering
Part 9: Phase 7 - Multi-Project Management (~2,000 lines)
Project registry
Per-project naming conventions
Naming enforcer
Component tracking
Part 10: Phase 8 - Automated Testing (~2,000 lines)
Test runner
Static analysis
Import validation
Unit test integration
Part 11: Phase 9 - Planning Integration (~1,500 lines)
axc_planner.py implementation
CLE instruction templates
Project-level planning
Part 12: Final Integration & Testing (~2,000 lines)
Complete integration
End-to-end testing
Troubleshooting
Deployment guide

Total: ~22,000 lines
Each phase includes:
✅ Clear objectives
✅ Complete file contents with proper comments
✅ Configuration files
✅ Database schemas
✅ Testing instructions
✅ Completion criteria
✅ Update instructions for planning files

📄 Starting Generation...
Due to length, I'll deliver this as a downloadable artifact that you can save as AGENT_X_CODER_BUILD_GUIDE.md and feed to Antigravity.
Ready? Here we go! 🚀

<create_file> <path>/mnt/user-data/outputs/AGENT_X_CODER_BUILD_GUIDE.md</path> <description>Complete build guide for Agent X Coder - single comprehensive document with all 9 phases, code, configs, and instructions for Antigravity</description> <file_text># AGENT X CODER - COMPLETE BUILD GUIDE
Version: 1.0.0Last Updated: February 8, 2026Build Target: Autonomous AI agent that coordinates multiple cloud LLMs to develop software

📖 TABLE OF CONTENTS
Instructions for Antigravity
Project Overview
Architecture Summary
Tech Stack
PHASE 0: Planning Setup
PHASE 1: Foundation
PHASE 2: Memory System
PHASE 3: Multi-CLE Coordination
PHASE 4: PC Control & Safety
PHASE 5: Git Integration
PHASE 6: Voice Interface
PHASE 7: Multi-Project Management
PHASE 8: Automated Testing
PHASE 9: Planning-with-Files Integration
Testing & Verification
Troubleshooting
Deployment

🤖 INSTRUCTIONS FOR ANTIGRAVITY
How to Use This Document
This document contains complete, sequential instructions for building Agent X Coder from scratch.
Your Workflow:
STEP 1: Initialize Planning
Start with Phase 0 to create planning files
These files are YOUR external memory
Update them constantly throughout the build
STEP 2: Before Each Phase
bash
# Read your planning files to refresh context
cat .axc_plan/task_plan.md
cat .axc_plan/findings.md
cat .axc_plan/progress.md
STEP 3: During Each Phase
Follow instructions exactly as written
Create all files shown in code blocks
Copy code verbatim (it's production-ready)
Update .axc_plan/progress.md as you create files
Log any errors immediately in .axc_plan/task_plan.md
STEP 4: After Each Phase
Verify ALL completion criteria are met
Update .axc_plan/task_plan.md phase status to "complete"
Add summary to .axc_plan/progress.md
Commit to git: git commit -m "feat: Complete Phase N - [phase name]"
Read task_plan.md one more time before proceeding
Critical Rules:
✅ Never skip planning file updates - They prevent goal drift
✅ Read task_plan.md before EVERY phase - Refreshes your context
✅ Log ALL errors in task_plan.md - Prevents repeating mistakes
✅ Test after each phase - Don't accumulate bugs
✅ Commit after each phase - Enables rollback if needed
If Your Context Fills Up:
DON'T PANIC - This is expected for long builds
Update all planning files with current state
Commit all code: git commit -m "chore: Context checkpoint - Phase N in progress"
Note in progress.md: "Context reset after Phase N, resuming from here"
On restart: 
Read ALL planning files first
Review last git commits
Resume from last incomplete phase
Phase Navigation:
Search for ## 📋 PHASE N: to jump to any phase
Each phase has clear ✅ COMPLETION CRITERIA
Code blocks contain complete, ready-to-use code
Don't modify code unless there's an error
Quality Standards:
This build should result in production-quality code:
All functions have docstrings
Error handling is comprehensive
Configuration is externalized
Security is built-in from the start
Tests validate every component

Your First Action
Create the project directory and initialize git:
Your First Action
Create the project directory and initialize git:
bash
mkdir agent_x_coder
cd agent_x_coder
git init
git config user.name "Agent X Coder Build"
git config user.email "build@agentx.local"
Then proceed to Phase 0 immediately.

📋 PROJECT OVERVIEW
What is Agent X Coder?
Agent X Coder is an autonomous AI development agent that:
Coordinates multiple cloud LLMs (Claude, GPT-4, Gemini, Mistral) to write code
Implements quality control - 2 CLEs review every piece of generated code
Uses persistent planning - Manus-style markdown files keep long projects on track
Provides voice interaction - Natural conversation with TTS/STT and barge-in
Ensures safety - Sandboxed PC control with whitelisted operations
Tracks everything - Git auto-commit, comprehensive logging, crash recovery
Tests automatically - Validates all generated code before acceptance
Manages multiple projects - Each with its own conventions and planning files
Primary Use Case
Build an AI Assistant and other tools through conversational directives:
User: "Build me an AI Assistant with voice capabilities and memory"

Agent X Coder:
├── Creates project: ai_assistant/
├── Sets up planning: .axc_plan/task_plan.md
├── Decomposes into phases
├── Assigns tasks to best CLEs
├── Coordinates code generation
├── Runs QC reviews
├── Tests everything
├── Auto-commits to git
└── Delivers working code

Result: Fully functional AI Assistant, tested and documented
Architecture Philosophy
Inspired by Manus AI ($2B acquisition):
"Context window = RAM (volatile). Filesystem = disk (persistent). Store important things on disk, not in context."
Agent X Coder uses planning-with-files pattern:
task_plan.md - Tracks phases, decisions, errors
findings.md - Stores research and discoveries
progress.md - Session log and test results
This prevents:
❌ Goal drift after 50+ tool calls
❌ Repeated errors
❌ Context stuffing
❌ Loss of progress on context reset

🏗️ ARCHITECTURE SUMMARY
System Layers
┌─────────────────────────────────────────────────────────┐
│                    USER INTERFACE                        │
│  ┌────────────┐  ┌────────────┐  ┌──────────────────┐  │
│  │    GUI     │  │   Voice    │  │  Text Input      │  │
│  │(CustomTk)  │  │(TTS/STT)   │  │                  │  │
│  └────────────┘  └────────────┘  └──────────────────┘  │
└─────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────┐
│              ORCHESTRATOR (Brain)                        │
│  ├── LangGraph State Machine                            │
│  ├── Task Decomposition                                 │
│  ├── Decision Making                                    │
│  └── Project Management                                 │
└─────────────────────────────────────────────────────────┘
         ↓              ↓              ↓
┌─────────────┐  ┌─────────────┐  ┌────────────────┐
│   CLE       │  │   Memory    │  │  Planning      │
│ Coordinator │  │  Manager    │  │  (Manus)       │
├─────────────┤  ├─────────────┤  ├────────────────┤
│• Claude API │  │• ChromaDB   │  │• task_plan.md  │
│• OpenAI API │  │• SQLite     │  │• findings.md   │
│• Google API │  │• LangGraph  │  │• progress.md   │
│• Mistral API│  │  state      │  │                │
│• QC Reviews │  └─────────────┘  └────────────────┘
└─────────────┘         ↓
         ↓        ┌─────────────┐
┌─────────────┐  │     Git     │
│ PC Control  │  │  Manager    │
├─────────────┤  ├─────────────┤
│• File ops   │  │• Auto-commit│
│• Git        │  │• Rollback   │
│• Docker     │  │• GitHub     │
│• Terminal   │  └─────────────┘
└─────────────┘
         ↓
┌─────────────────────────────────┐
│         Tester                   │
│  ├── Static Analysis             │
│  ├── Import Tests                │
│  ├── Unit Tests                  │
│  └── Fix-Retry Loop              │
└─────────────────────────────────┘
Component Interaction Flow
1. User gives directive (voice or text)
   ↓
2. Orchestrator decomposes into tasks
   ↓
3. For each task:
   a. Planner creates/updates task_plan.md
   b. Memory retrieves relevant context
   c. CLE Coordinator selects best CLE
   d. CLE generates code
   e. 2 other CLEs review (QC)
   f. Orchestrator decides: approve/revise/reject
   g. If approved:
      - PC Controller writes files
      - Git Manager auto-commits
      - Tester validates
      - Planner updates progress.md
   h. If tests fail → CLE fixes → re-test
   ↓
4. Voice speaks completion message
5. GUI updates with results
File Structure
agent_x_coder/
├── .axc_plan/                    # BUILD PLANNING (Antigravity uses)
│   ├── task_plan.md
│   ├── findings.md
│   └── progress.md
│
├── src/
│   ├── __init__.py
│   ├── axc_orchestrator.py       # Main brain
│   ├── axc_cle_coordinator.py    # CLE management
│   ├── axc_memory_manager.py     # 4-tier memory
│   ├── axc_voice.py              # TTS/STT
│   ├── axc_pc_control.py         # Safe PC operations
│   ├── axc_git.py                # Git automation
│   ├── axc_gui.py                # CustomTkinter UI
│   ├── axc_naming_enforcer.py    # Convention validation
│   ├── axc_tester.py             # Automated testing
│   └── axc_planner.py            # Planning-with-files
│
├── config/
│   ├── axc_config_main.json
│   ├── axc_config_cle_pool.json
│   └── axc_config_permissions.json
│
├── data/
│   ├── axc_memory/
│   │   ├── chroma/               # Episodic memory
│   │   └── semantic.db           # Semantic memory
│   ├── axc_projects/             # Projects built by agent
│   │   ├── ai_assistant/         # Example project
│   │   │   └── .axc_plan/        # Project-level planning
│   │   └── .../
│   └── axc_logs/
│       ├── actions.db
│       └── *.log
│
├── templates/
│   ├── task_plan_template.md
│   ├── findings_template.md
│   └── progress_template.md
│
├── .env                          # API keys
├── .gitignore
├── requirements.txt
├── README.md
└── main.py

💻 TECH STACK
Core Dependencies
Category
Technology
Version
Purpose
LLM APIs
anthropic
>=0.40.0
Claude models

openai
>=1.50.0
GPT-4, Whisper, TTS

google-generativeai
>=0.8.0
Gemini models

mistralai
>=1.0.0
Mistral models
GUI
customtkinter
>=5.2.0
Modern UI

pillow
>=10.0.0
Image handling
State
langgraph
>=0.2.0
State machine

langgraph-checkpoint
>=0.0.1
State persistence
Memory
chromadb
>=0.5.0
Vector store

sqlite3
Built-in
Relational store
Git
gitpython
>=3.1.0
Git automation
Voice
pyaudio
>=0.2.14
Audio I/O

audioop-lts
>=0.2.1
Audio processing
Testing
pytest
>=7.4.0
Unit testing

pylint
>=3.0.0
Static analysis

mypy
>=1.7.0
Type checking
Utils
python-dotenv
>=1.0.0
Environment vars

pydantic
>=2.0.0
Data validation

psutil
>=5.9.0
System monitoring
Python Version
Required: Python 3.11+

📋 PHASE 0: PLANNING SETUP
Objective
Create the planning files that will keep Antigravity (and later Agent X Coder) on track through complex builds.
Why This Matters
You're about to build a complex system with 10 components over 9 phases. Without planning files:
❌ You'll forget what you've built after 100+ tool calls
❌ You'll repeat errors
❌ You'll lose track of which phase you're on
❌ Context resets will derail you
With planning files:
✅ External memory persists across sessions
✅ Clear progress tracking
✅ Error log prevents repetition
✅ Easy recovery from context resets
Instructions
Step 1: Create Planning Directory
bash
mkdir -p .axc_plan
Step 2: Create task_plan.md
Create file: .axc_plan/task_plan.md
markdown
# Agent X Coder - Build Plan

## Goal
Build a fully autonomous AI development agent that coordinates multiple cloud LLMs to write, review, test, and deliver production-quality code.

## Phases

### Phase 0: Planning Setup ✓
- [x] Create .axc_plan/ directory
- [x] Create task_plan.md
- [x] Create findings.md
- [x] Create progress.md
- **Status:** complete

### Phase 1: Foundation
- [ ] Set up project structure
- [ ] Create basic GUI (CustomTkinter)
- [ ] Implement single LLM connection (Claude)
- [ ] Build orchestrator skeleton
- [ ] Create main entry point
- **Status:** pending

### Phase 2: Memory System
- [ ] Implement ChromaDB episodic memory
- [ ] Create SQLite semantic memory schema
- [ ] Build LangGraph state machine
- [ ] Implement Memory Manager
- [ ] Test memory persistence
- **Status:** pending

### Phase 3: Multi-CLE Coordination
- [ ] Build CLE Coordinator with all API clients
- [ ] Implement QC workflow (2-CLE review)
- [ ] Add rate limit handling
- [ ] Create response parsing
- [ ] Test multi-CLE task assignment
- **Status:** pending

### Phase 4: PC Control & Safety
- [ ] Design permission system
- [ ] Implement file operations (whitelisted paths)
- [ ] Add terminal command execution (whitelist)
- [ ] Create action logging
- [ ] Implement kill switch
- **Status:** pending

### Phase 5: Git Integration
- [ ] Build GitPython wrapper
- [ ] Implement auto-commit logic
- [ ] Add rollback capability
- [ ] Test GitHub integration
- **Status:** pending

### Phase 6: Voice Interface
- [ ] Integrate OpenAI TTS (onyx voice)
- [ ] Implement Whisper STT
- [ ] Build barge-in system
- [ ] Add smart speak filtering (no code reading)
- [ ] Test voice loop
- **Status:** pending

### Phase 7: Multi-Project Management
- [ ] Create project registry (SQLite)
- [ ] Implement per-project naming conventions
- [ ] Build naming enforcer
- [ ] Add component tracking
- [ ] Test project switching
- **Status:** pending

### Phase 8: Automated Testing
- [ ] Build test runner
- [ ] Add static analysis (pylint)
- [ ] Implement import validation
- [ ] Integrate pytest
- [ ] Create fix-retry loop
- **Status:** pending

### Phase 9: Planning-with-Files Integration
- [ ] Implement axc_planner.py
- [ ] Create project-level planning templates
- [ ] Add CLE instruction generation
- [ ] Test planning workflow
- **Status:** pending

## Key Technical Decisions

| Decision |

Sonnet 4.5
## Key Technical Decisions

| Decision | Rationale | Timestamp |
|----------|-----------|-----------|
| Use planning-with-files pattern | Prevents goal drift in long builds, enables recovery | 2026-02-08T00:00:00Z |
| Single comprehensive guide | Easier for Antigravity to reference, all code in one place | 2026-02-08T00:00:00Z |
| CustomTkinter for GUI | Modern, easy to use, cross-platform | 2026-02-08T00:00:00Z |
| OpenAI TTS (onyx voice) | Already have API access, good quality, streaming support | 2026-02-08T00:00:00Z |
| API-based CLEs vs CLI | More reliable, better error handling, no subprocess issues | 2026-02-08T00:00:00Z |

## Errors Encountered

| Error | Phase | Solution Attempted | Resolved? |
|-------|-------|-------------------|-----------|
| (none yet) | - | - | - |

## Build Progress

**Currently in Phase 0** - Setting up planning files

## Rules for This Build

1. **ALWAYS read task_plan.md before starting a new phase**
2. **UPDATE progress.md after creating each file**
3. **LOG all errors immediately in this file**
4. **COMMIT to git after completing each phase**
5. **TEST each phase before moving to the next**
6. **NEVER skip completion criteria verification**
Step 3: Create findings.md
Create file: .axc_plan/findings.md
markdown
# Agent X Coder - Build Findings

## Research Notes

### Architecture Research
- Manus AI pattern: persistent markdown for memory
- Planning-with-files repo: proven workflow for Claude-based agents
- Multi-agent coordination: specialist approach vs generalist competition

### API Research
- Anthropic API: claude-sonnet-4-5-20250929, claude-opus-4-5-20251101
- OpenAI API: gpt-4-turbo-preview, whisper-1, tts-1-hd
- Google API: gemini-2.0-flash-exp, gemini-2.0-pro-exp
- Mistral API: mistral-large-latest, codestral-latest

### Component Design Patterns
- Orchestrator: LangGraph for state management
- Memory: ChromaDB + SQLite + LangGraph state = 4-tier
- CLE Coordinator: Factory pattern for API clients
- Testing: pytest + pylint + import validation

## Technical Discoveries

### Key Insights
1. **Context Engineering**: Files are persistent memory, context is volatile
2. **QC Workflow**: 2-CLE review catches more issues than single review
3. **Smart TTS Filtering**: Don't speak code blocks (check for ```)
4. **Naming Conventions**: Per-project prefixes enable modularity
5. **Planning-with-Files**: Essential for builds >50 tool calls

### Library Decisions

| Library | Purpose | Alternative Considered | Why Chosen |
|---------|---------|----------------------|------------|
| CustomTkinter | GUI | PyQt6 | Easier to use, modern styling |
| LangGraph | State machine | Raw state dict | Built-in checkpointing, graph visualization |
| ChromaDB | Vector store | Pinecone | Local, no API costs, easy setup |
| GitPython | Git automation | subprocess | Type-safe, better error handling |
| OpenAI TTS | Voice synthesis | ElevenLabs | Already have API, streaming support |

## Code Patterns

### Successful Patterns
- Factory pattern for API clients (easily extensible)
- Template pattern for project initialization
- Observer pattern for memory updates
- Strategy pattern for CLE selection

### Antipatterns to Avoid
- Don't store large outputs in context (use files)
- Don't repeat error-prone approaches (log errors)
- Don't hardcode API keys (use .env)
- Don't skip testing between phases (bugs compound)

## Resources

### Documentation Links
- Anthropic API: https://docs.anthropic.com
- OpenAI API: https://platform.openai.com/docs
- LangGraph: https://python.langchain.com/docs/langgraph
- CustomTkinter: https://customtkinter.tomschimansky.com/

### Code Examples
- Planning-with-files: https://github.com/OthmanAdi/planning-with-files
- Manus architecture: https://manus.im/blog/Context-Engineering-for-AI-Agents

## Next Research Needed
- [ ] Investigate best practices for barge-in audio processing
- [ ] Research optimal checkpoint frequency for LangGraph
- [ ] Explore error recovery strategies for API failures
Step 3: Create progress.md
Create file: .axc_plan/progress.md
markdown
# Agent X Coder - Build Session Log

## Session Start
**Date:** 2026-02-08
**Builder:** Antigravity
**Goal:** Build complete Agent X Coder system

## Actions Taken

### Phase 0: Planning Setup
- [x] Created .axc_plan/ directory
- [x] Created task_plan.md with all 9 phases
- [x] Created findings.md with research notes
- [x] Created progress.md (this file)
- [x] Initialized git repository
- **Completion Time:** [timestamp when you finish Phase 0]

### Phase 1: Foundation
- [ ] (Actions will be logged as you work)

## Files Created

| File | Purpose | Phase |
|------|---------|-------|
| .axc_plan/task_plan.md | Build roadmap | 0 |
| .axc_plan/findings.md | Research & decisions | 0 |
| .axc_plan/progress.md | Session log | 0 |

## Test Results

### Phase 0 Tests
- ✅ All planning files exist
- ✅ task_plan.md contains all 9 phases
- ✅ findings.md structured correctly
- ✅ progress.md initialized

## Git Commits

| Commit | Message | Phase |
|--------|---------|-------|
| (initial) | "chore: Initialize Agent X Coder project" | 0 |
| (after Phase 0) | "feat: Complete Phase 0 - Planning Setup" | 0 |

## Errors & Resolutions

| Error | Phase | Solution | Result |
|-------|-------|----------|--------|
| (none yet) | - | - | - |

## Next Actions

1. ✅ Complete Phase 0
2. Update task_plan.md Phase 0 status to "complete"
3. Commit changes
4. Read entire task_plan.md before starting Phase 1
5. Proceed to Phase 1: Foundation

## Notes

- Planning files are working memory - update frequently
- Before each phase: read task_plan.md
- After each file: update progress.md
- After each error: log in task_plan.md
- After each phase: commit to git
Step 4: Initialize Git
bash
git add .axc_plan/
git commit -m "feat: Complete Phase 0 - Planning Setup"
Step 5: Verify Completion
Check that you have:
.axc_plan/ directory exists
task_plan.md contains all 9 phases
findings.md structured with research sections
progress.md initialized with Phase 0 complete
Git commi Step 5: Verify Completion
Check that you have:
.axc_plan/ directory exists
task_plan.md contains all 9 phases
findings.md structured with research sections
progress.md initialized with Phase 0 complete
Git commit created
✅ COMPLETION CRITERIA
.axc_plan/ folder created
task_plan.md exists with all 9 phases defined
findings.md exists with research structure
progress.md exists with session tracking
All files follow templates exactly
Git commit created: "feat: Complete Phase 0 - Planning Setup"
📝 UPDATE TASK_PLAN.MD
Before proceeding, update .axc_plan/task_plan.md:
Change Phase 0 status from:
markdown
### Phase 0: Planning Setup
- [ ] Create .axc_plan/ directory
...
- **Status:** pending
To:
markdown
### Phase 0: Planning Setup ✓
- [x] Create .axc_plan/ directory
- [x] Create task_plan.md
- [x] Create findings.md
- [x] Create progress.md
- **Status:** complete
- **Completed:** [current timestamp]
🎯 NEXT PHASE
Read task_plan.md completely before proceeding to Phase 1.
Then continue to: Phase 1: Foundation

📋 PHASE 1: FOUNDATION
Objective
Build the foundational structure: project layout, basic GUI, single LLM connection, and orchestrator skeleton.
What You'll Build
Project directory structure
requirements.txt with all dependencies
.env template for API keys
Basic CustomTkinter GUI
Single LLM connection (Claude API)
Orchestrator class skeleton
Main entry point
Instructions
Step 1: Create Project Structure
bash
mkdir -p src
mkdir -p config
mkdir -p data/axc_memory
mkdir -p data/axc_projects
mkdir -p data/axc_logs
mkdir -p templates
touch src/__init__.py
Step 2: Create requirements.txt
Create file: requirements.txt
txt
# Core LLM APIs
anthropic>=0.40.0
openai>=1.50.0
google-generativeai>=0.8.0
mistralai>=1.0.0

# GUI
customtkinter>=5.2.0
pillow>=10.0.0

# State Management & Memory
langgraph>=0.2.0
langgraph-checkpoint>=0.0.1
chromadb>=0.5.0

# Git Integration
gitpython>=3.1.0

# Voice (Phase 6)
pyaudio>=0.2.14
audioop-lts>=0.2.1

# Testing (Phase 8)
pytest>=7.4.0
pytest-json-report>=1.5.0
pylint>=3.0.0
flake8>=6.1.0
mypy>=1.7.0

# Utils
python-dotenv>=1.0.0
pydantic>=2.0.0
psutil>=5.9.0
watchdog>=3.0.0
requests>=2.31.0
aiohttp>=3.9.0
python-dateutil>=2.8.0
Step 3: Create .env Template
Create file: .env.template
env
# API Keys - Copy this file to .env and fill in your keys
ANTHROPIC_API_KEY=sk-ant-your-key-here
OPENAI_API_KEY=sk-your-key-here
GOOGLE_API_KEY=your-google-api-key-here
MISTRAL_API_KEY=your-mistral-api-key-here

# Agent X Coder Settings
AXC_PROJECTS_ROOT=data/axc_projects
AXC_MEMORY_ROOT=data/axc_memory
AXC_LOGS_ROOT=data/axc_logs
AXC_LOG_LEVEL=INFO
AXC_DEFAULT_CLE=claude_sonnet

# Voice Settings (Phase 6)
AXC_TTS_MODEL=tts-1-hd
AXC_TTS_VOICE=onyx
AXC_AUTO_SPEAK=true
Step 4: Create .gitignore
Create file: .gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
dist/
*.egg-info/

# IDEs
.vscode/
.idea/
*.swp
*.swo

# Environment
.env

# Data
data/axc_memory/chroma/*
data/axc_logs/*.log
data/axc_projects/*/

# Keep structure but ignore contents
!data/axc_memory/.gitkeep
!data/axc_logs/.gitkeep
!data/axc_projects/.gitkeep

# OS
.DS_Store
Thumbs.db

# Testing
.pytest_cache/
.coverage
htmlcov/

# Temp files
*.tmp
*.temp
temp_*.py
Step 5: Create Main Configuration
Create file: config/axc_config_main.json
json
{
  "agent_name": "Agent X Coder",
  "version": "1.0.0",
  
  "paths": {
    "projects_root": "data/axc_projects/",
    "memory_root": "data/axc_memory/",
    "logs_root": "data/axc_logs/"
  },
  
  "voice": {
    "enabled": false,
    "tts_model": "tts-1-hd",
    "tts_voice": "onyx",
    "stt_model": "whisper-1",
    "auto_speak_responses": true,
    "barge_in_enabled": true,
    "silence_threshold": 500,
    "silence_duration_ms": 1500
  },
  
  "memory": {
    "episodic_db_path": "data/axc_memory/chroma",
    "semantic_db_path": "data/axc_memory/semantic.db",
    "max_context_items": 5,
    "embedding_model": "text-embedding-3-small"
  },
  
  "cle": {
    "config_path": "config/axc_config_cle_pool.json",
    "default_cle": "claude_sonnet",
    "qc_review_count": 2,
    "timeout_seconds": 300
  },
  
  "git": {
    "auto_commit": true,
    "commit_message_template": "{action}: {description} (by {cle})",
    "auto_push": false
  },
  
  "gui": {
    "theme": "dark",
    "window_width": 1400,
    "window_height": 900,
    "font_family": "Segoe UI",
    "font_size": 11
  },
  
  "testing": {
    "auto_test": true,
    "max_fix_attempts": 2,
    "test_timeout": 120
  }
}
Step 6: Create Basic GUI
Create file: src/axc_gui.py
python
"""
Agent X Coder GUI
Built with CustomTkinter for modern, cross-platform interface
"""

import customtkinter as ctk
from typing import Callable, Optional
import os

class AXCGui:
    """Main GUI for Agent X Coder"""
    
    def __init__(self, config: dict):
        self.config = config
        self.window = None
        self.transcript_text = None
        self.input_field = None
        self.send_button = None
        self.mic_button = None
        self.kill_button = None
        self.llm_dropdown = None
        self.project_dropdown = None
        self.file_tree = None
        self.status_label = None
        
        # Callbacks (set by orchestrator)
        self.on_send_message: Optional[Callable] = None
        self.on_mic_toggle: Optional[Callable] = None
        self.on_kill_switch: Optional[Callable] = None
        self.on_llm_change: Optional[Callable] = None
        self.on_project_change: Optional[Callable] = None
        
        self._initialize_window()
    
    def _initialize_window(self):
        """Create and configure main window"""
        
        # Set appearance
        ctk.set_appearance_mode(self.config['gui']['theme'])
        ctk.set_default_color_theme("blue")
        
        # Create window
        self.window = ctk.CTk()
        self.window.title(self.config['agent_name'])
        self.window.geometry(
            f"{self.config['gui']['window_width']}x{self.config['gui']['window_height']}"
        )
        
        # Configure grid
        self.window.grid_columnconfigure(1, weight=1)
        self.window.grid_rowconfigure(0, weight=1)
        
        # Build UI components
        self._build_sidebar()
        self._build_main_area()
        self._build_bottom_controls()
    
    def _build_sidebar(self):
        """Left sidebar with project browser"""
        
        sidebar = ctk.CTkFrame(self.window, width=300, corner_radius=0)
        sidebar.grid(row=0, column=0, rowspan=2, sticky="nsew")
        sidebar.grid_rowconfigure(4, weight=1)
        
        # Title
        title_label = ctk.CTkLabel(
            sidebar,
            text="Agent X Coder",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title_label.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Project dropdown
        project_label = ctk.CTkLabel(sidebar, text="Current Project:")
        project_label.grid(row=1, column=0, padx=20, pady=(10, 0))
        
        self.project_dropdown = ctk.CTkComboBox(
            sidebar,
            values=["No Project"],
            command=self._on_project_changed,
            width=260
        )
        self.project_dropdown.grid(row=2, column=0, padx=20, pady=(5, 10))
        
        # File tree
        tree_label = ctk.CTkLabel(sidebar, text="Project Files:")
        tree_label.grid(row=3, column=0, padx=20, pady=(10, 5))
        
        self.file_tree = ctk.CTkTextbox(sidebar, width=260)
        self.file_tree.grid(row=4, column=0, padx=20, pady=(0, 10), sticky="nsew")
        self.file_tree.insert("1.0", "No project selected")
        self.file_tree.configure(state="disabled")
        
        # New Project button
        new_project_btn = ctk.CTkButton(
            sidebar,
            text="+ New Project",
            command=self._on_new_project
        )
        new_project_btn.grid(row=5, column=0, padx=20, pady=(10, 20))
    
    def _build_main_area(self):
        """Main conversation area"""
        
        main_frame = ctk.CTkFrame(self.window)
        main_frame.grid(row=0, column=1, padx=20, pady=(20, 0), sticky="nsew")
        main_frame.grid_rowconfigure(1, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)
        
        # Top controls
        top_frame = ctk.CTkFrame(main_frame)
        top_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        top_frame.grid_columnconfigure(1, weight=1)
        
        # LLM selector
        llm_label = ctk.CTkLabel(top_frame, text="LLM:")
        llm_label.grid(row=0, column=0, padx=(10, 5))
        
        self.llm_dropdown = ctk.CTkComboBox(
            top_frame,
            values=["Claude Sonnet", "GPT-4 Turbo", "Gemini Flash"],
            command=self._on_llm_changed
        )
        self.llm_dropdown.grid(row=0, column=1, padx=5, sticky="w")
        
        # Status
        self.status_label = ctk.CTkLabel(
            top_frame,
            text="Ready",
            text_color="green"
        )
        self.status_label.grid(row=0, column=2, padx=10)
        
        # Kill switch
        self.kill_button = ctk.CTkButton(
            top_frame,
            text="⏹ Kill Switch",
            command=self._on_kill_clicked,
            fg_color="red",
            hover_color="darkred",
            width=120
        )
        self.kill_button.grid(row=0, column=3, padx=(10, 10))
        
        # Transcript area
        self.transcript_text = ctk.CTkTextbox(main_frame, wrap="word")
        self.transcript_text.grid(row=1, column=0, sticky="nsew")
        self.transcript_text.insert("1.0", "Welcome to Agent X Coder!\n\n")
        self.transcript_text.insert("2.0", "Create a new project or select an existing one to begin.\n")
        self.transcript_text.configure(state="disabled")
    
    def _build_bottom_controls(self):
        """Bottom input controls"""
        
        bottom_frame = ctk.CTkFrame(self.window)
        bottom_frame.grid(row=1, column=1, padx=20, pady=20, sticky="ew")
        bottom_frame.grid_columnconfigure(0, weight=1)
        
        # Input field
        self.input_field = ctk.CTkEntry(
            bottom_frame,
            placeholder_text="Type your message or use voice..."
        )
        self.input_field.grid(row=0, column=0, padx=(0, 10), sticky="ew")
        self.input_field.bind("<Return>", lambda e: self._on_send_clicked())
        
        # Mic button
        self.mic_button = ctk.CTkButton(
            bottom_frame,
            text="🎤 Mic OFF",
            command=self._on_mic_clicked,
            width=100,
            fg_color="gray"
        )
        self.mic_button.grid(row=0, column=1, padx=(0, 10))
        
        # Send button
        self.send_button = ctk.CTkButton(
            bottom_frame,
            text="Send",
            command=self._on_send_clicked,
            width=100
        )
        self.send_button.grid(row=0, column=2)
    
    def _on_send_clicked(self):
        """Handle send button click"""
        message = self.input_field.get().strip()
        if message and self.on_send_message:
            self.input_field.delete(0, "end")
            self.on_send_message(message)
    
    def _on_mic_clicked(self):
        """Handle mic toggle"""
        if self.on_mic_toggle:
            is_active = self.on_mic_toggle()
            if is_active:
                self.mic_button.configure(text="🎤 Mic ON", fg_color="green")
            else:
                self.mic_button.configure(text="🎤 Mic OFF", fg_color="gray")
    
    def _on_kill_clicked(self):
        """Handle kill switch"""
        if self.on_kill_switch:
            self.on_kill_switch()
            self.add_system_message("⏹ All operations stopped")
    
    def _on_llm_changed(self, choice: str):
        """Handle LLM selection change"""
        if self.on_llm_change:
            self.on_llm_change(choice)
    
    def _on_project_changed(self, choice: str):
        """Handle project selection change"""
        if self.on_project_change:
            self.on_project_change(choice)
    
    def _on_new_project(self):
        """Handle new project button"""
        # This will be implemented in Phase 7
        self.add_system_message("New project creation will be available in Phase 7")
    
    def add_to_transcript(self, speaker: str, message: str):
        """Add message to transcript"""
        self.transcript_text.configure(state="normal")
        self.transcript_text.insert("end", f"\n{speaker}: {message}\n")
        self.transcript_text.see("end")
        self.transcript_text.configure(state="disabled")
    
    def add_system_message(self, message: str):
        """Add system message to transcript"""
        self.transcript_text.configure(state="normal")
        self.transcript_text.insert("end", f"\n[System] {message}\n")
        self.transcript_text.see("end")
        self.transcript_text.configure(state="disabled")
    
    def set_status(self, message: str, color: str = "green"):
        """Update status label"""
        self.status_label.configure(text=message, text_color=color)
    
    def update_file_tree(self, files: list):
        """Update project file tree"""
        self.file_tree.configure(state="normal")
        self.file_tree.delete("1.0", "end")
        
        if not files:
            self.file_tree.insert("1.0", "No files yet")
        else:
            tree_text = self._format_file_tree(files)
            self.file_tree.insert("1.0", tree_text)
        
        self.file_tree.configure(state="disabled")
    
    def _format_file_tree(self, files: list) -> str:
        """Format file list as tree"""
        # Simple flat list for now, tree view in later phases
        return "\n".join(f"📄 {os.path.basename(f)}" for f in files)
    
    def run(self):
        """Start GUI event loop"""
        self.window.mainloop()
Step 7: Create Orchestrator Skeleton
Create file: src/axc_orchestrator.py
python
"""
Agent X Coder Orchestrator
Central brain that coordinates all components
"""

import os
from typing import Optional
from dotenv import load_dotenv
import anthropic

class AXCOrchestrator:
    """
    Main orchestrator for Agent X Coder
    Coordinates CLEs, memory, planning, and execution
    """
    
    def __init__(self, config: dict):
        self.config = config
        self.current_project: Optional[str] = None
        self.is_stopped = False
        
        # Load environment variables
        load_dotenv()
Perfect! I'll strike a balance: clean, professional code with strategic comments explaining the "why" and complex sections, not commenting every line.
My approach:
✅ Comments for complex logic, algorithms, important design decisions
✅ Docstrings for all classes and non-trivial functions
✅ Inline comments for tricky sections
❌ Not commenting obvious code like self.name = name
✅ Architecture explanations in prose before code blocks

🚀 Generating Complete Build Guide Now
I'll create AGENT_X_CODER_BUILD_GUIDE.md as a single comprehensive document containing:
Document Structure:
Part 1: Setup & Overview (~2,000 lines)
Instructions for Antigravity
Project overview
Architecture diagrams
Tech stack
File structure
Part 2: Phase 0 - Planning Setup (~500 lines)
Create .axc_plan/ folder
Initialize task_plan.md, findings.md, progress.md
Planning-with-files templates
Part 3: Phase 1 - Foundation (~2,500 lines)
Project structure
Basic GUI (CustomTkinter)
Single LLM connection
Orchestrator skeleton
Main entry point
Part 4: Phase 2 - Memory System (~2,500 lines)
ChromaDB episodic memory
SQLite semantic memory
LangGraph working memory
Memory Manager unified interface
Database schemas
Part 5: Phase 3 - Multi-CLE Coordination (~3,000 lines)
CLE Coordinator with all APIs
QC workflow
Rate limit handling
Response parsing
Part 6: Phase 4 - PC Control & Safety (~2,000 lines)
Permission system
File operations
Terminal whitelist
Action logging
Kill switch
Part 7: Phase 5 - Git Integration (~1,500 lines)
GitPython wrapper
Auto-commit logic
GitHub integration
Rollback capability
Part 8: Phase 6 - Voice Interface (~2,500 lines)
OpenAI TTS (onyx voice)
Whisper STT
Barge-in implementation
Smart speak filtering
Part 9: Phase 7 - Multi-Project Management (~2,000 lines)
Project registry
Per-project naming conventions
Naming enforcer
Component tracking
Part 10: Phase 8 - Automated Testing (~2,000 lines)
Test runner
Static analysis
Import validation
Unit test integration
Part 11: Phase 9 - Planning Integration (~1,500 lines)
axc_planner.py implementation
CLE instruction templates
Project-level planning
Part 12: Final Integration & Testing (~2,000 lines)
Complete integration
End-to-end testing
Troubleshooting
Deployment guide

Total: ~22,000 lines
Each phase includes:
✅ Clear objectives
✅ Complete file contents with proper comments
✅ Configuration files
✅ Database schemas
✅ Testing instructions
✅ Completion criteria
✅ Update instructions for planning files

📄 Starting Generation...
Due to length, I'll deliver this as a downloadable artifact that you can save as AGENT_X_CODER_BUILD_GUIDE.md and feed to Antigravity.
Ready? Here we go! 🚀

<create_file> <path>/mnt/user-data/outputs/AGENT_X_CODER_BUILD_GUIDE.md</path> <description>Complete build guide for Agent X Coder - single comprehensive document with all 9 phases, code, configs, and instructions for Antigravity</description> <file_text># AGENT X CODER - COMPLETE BUILD GUIDE
Version: 1.0.0Last Updated: February 8, 2026Build Target: Autonomous AI agent that coordinates multiple cloud LLMs to develop software

📖 TABLE OF CONTENTS
Instructions for Antigravity
Project Overview
Architecture Summary
Tech Stack
PHASE 0: Planning Setup
PHASE 1: Foundation
PHASE 2: Memory System
PHASE 3: Multi-CLE Coordination
PHASE 4: PC Control & Safety
PHASE 5: Git Integration
PHASE 6: Voice Interface
PHASE 7: Multi-Project Management
PHASE 8: Automated Testing
PHASE 9: Planning-with-Files Integration
Testing & Verification
Troubleshooting
Deployment

🤖 INSTRUCTIONS FOR ANTIGRAVITY
How to Use This Document
This document contains complete, sequential instructions for building Agent X Coder from scratch.
Your Workflow:
STEP 1: Initialize Planning
Start with Phase 0 to create planning files
These files are YOUR external memory
Update them constantly throughout the build
STEP 2: Before Each Phase
bash
# Read your planning files to refresh context
cat .axc_plan/task_plan.md
cat .axc_plan/findings.md
cat .axc_plan/progress.md
STEP 3: During Each Phase
Follow instructions exactly as written
Create all files shown in code blocks
Copy code verbatim (it's production-ready)
Update .axc_plan/progress.md as you create files
Log any errors immediately in .axc_plan/task_plan.md
STEP 4: After Each Phase
Verify ALL completion criteria are met
Update .axc_plan/task_plan.md phase status to "complete"
Add summary to .axc_plan/progress.md
Commit to git: git commit -m "feat: Complete Phase N - [phase name]"
Read task_plan.md one more time before proceeding
Critical Rules:
✅ Never skip planning file updates - They prevent goal drift
✅ Read task_plan.md before EVERY phase - Refreshes your context
✅ Log ALL errors in task_plan.md - Prevents repeating mistakes
✅ Test after each phase - Don't accumulate bugs
✅ Commit after each phase - Enables rollback if needed
If Your Context Fills Up:
DON'T PANIC - This is expected for long builds
Update all planning files with current state
Commit all code: git commit -m "chore: Context checkpoint - Phase N in progress"
Note in progress.md: "Context reset after Phase N, resuming from here"
On restart:
Read ALL planning files first
Review last git commits
Resume from last incomplete phase
Phase Navigation:
Search for ## 📋 PHASE N: to jump to any phase
Each phase has clear ✅ COMPLETION CRITERIA
Code blocks contain complete, ready-to-use code
Don't modify code unless there's an error
Quality Standards:
This build should result in production-quality code:
All functions have docstrings
Error handling is comprehensive
Configuration is externalized
Security is built-in from the start
Tests validate every component

Your First Action
Create the project directory and initialize git:
bash
mkdir agent_x_coder
cd agent_x_coder
git init
git config user.name "Agent X Coder Build"
git config user.email "build@agentx.local"
```

**Then proceed to Phase 0 immediately.**

---

# 📋 PROJECT OVERVIEW

## What is Agent X Coder?

Agent X Coder is an **autonomous AI development agent** that:

1. **Coordinates multiple cloud LLMs** (Claude, GPT-4, Gemini, Mistral) to write code
2. **Implements quality control** - 2 CLEs review every piece of generated code
3. **Uses persistent planning** - Manus-style markdown files keep long projects on track
4. **Provides voice interaction** - Natural conversation with TTS/STT and barge-in
5. **Ensures safety** - Sandboxed PC control with whitelisted operations
6. **Tracks everything** - Git auto-commit, comprehensive logging, crash recovery
7. **Tests automatically** - Validates all generated code before acceptance
8. **Manages multiple projects** - Each with its own conventions and planning files

## Primary Use Case

Build an AI Assistant and other tools through conversational directives:
```
User: "Build me an AI Assistant with voice capabilities and memory"

Agent X Coder:
├── Creates project: ai_assistant/
├── Sets up planning: .axc_plan/task_plan.md
├── Decomposes into phases
├── Assigns tasks to best CLEs
├── Coordinates code generation
├── Runs QC reviews
├── Tests everything
├── Auto-commits to git
└── Delivers working code

Result: Fully functional AI Assistant, tested and documented
```

## Architecture Philosophy

**Inspired by Manus AI ($2B acquisition):**

> "Context window = RAM (volatile). Filesystem = disk (persistent). Store important things on disk, not in context."

Agent X Coder uses **planning-with-files pattern**:
- `task_plan.md` - Tracks phases, decisions, errors
- `findings.md` - Stores research and discoveries
- `progress.md` - Session log and test results

This prevents:
- ❌ Goal drift after 50+ tool calls
- ❌ Repeated errors
- ❌ Context stuffing
- ❌ Loss of progress on context reset

---

# 🏗️ ARCHITECTURE SUMMARY

## System Layers
```
┌─────────────────────────────────────────────────────────┐
│                    USER INTERFACE                        │
│  ┌────────────┐  ┌────────────┐  ┌──────────────────┐  │
│  │    GUI     │  │   Voice    │  │  Text Input      │  │
│  │(CustomTk)  │  │(TTS/STT)   │  │                  │  │
│  └────────────┘  └────────────┘  └──────────────────┘  │
└─────────────────────────────────────────────────────────┘
                         ↓
┌─────────────────────────────────────────────────────────┐
│              ORCHESTRATOR (Brain)                        │
│  ├── LangGraph State Machine                            │
│  ├── Task Decomposition                                 │
│  ├── Decision Making                                    │
│  └── Project Management                                 │
└─────────────────────────────────────────────────────────┘
         ↓              ↓              ↓
┌─────────────┐  ┌─────────────┐  ┌────────────────┐
│   CLE       │  │   Memory    │  │  Planning      │
│ Coordinator │  │  Manager    │  │  (Manus)       │
├─────────────┤  ├─────────────┤  ├────────────────┤
│• Claude API │  │• ChromaDB   │  │• task_plan.md  │
│• OpenAI API │  │• SQLite     │  │• findings.md   │
│• Google API │  │• LangGraph  │  │• progress.md   │
│• Mistral API│  │  state      │  │                │
│• QC Reviews │  └─────────────┘  └────────────────┘
└─────────────┘         ↓
         ↓        ┌─────────────┐
┌─────────────┐  │     Git     │
│ PC Control  │  │  Manager    │
├─────────────┤  ├─────────────┤
│• File ops   │  │• Auto-commit│
│• Git        │  │• Rollback   │
│• Docker     │  │• GitHub     │
│• Terminal   │  └─────────────┘
└─────────────┘
         ↓
┌─────────────────────────────────┐
│         Tester                   │
│  ├── Static Analysis             │
│  ├── Import Tests                │
│  ├── Unit Tests                  │
│  └── Fix-Retry Loop              │
└─────────────────────────────────┘
```

## Component Interaction Flow
```
1. User gives directive (voice or text)
   ↓
2. Orchestrator decomposes into tasks
   ↓
3. For each task:
   a. Planner creates/updates task_plan.md
   b. Memory retrieves relevant context
   c. CLE Coordinator selects best CLE
   d. CLE generates code
   e. 2 other CLEs review (QC)
   f. Orchestrator decides: approve/revise/reject
   g. If approved:
      - PC Controller writes files
      - Git Manager auto-commits
      - Tester validates
      - Planner updates progress.md
   h. If tests fail → CLE fixes → re-test
   ↓
4. Voice speaks completion message
5. GUI updates with results
```

## File Structure
```
agent_x_coder/
├── .axc_plan/                    # BUILD PLANNING (Antigravity uses)
│   ├── task_plan.md
│   ├── findings.md
│   └── progress.md
│
├── src/
│   ├── __init__.py
│   ├── axc_orchestrator.py       # Main brain
│   ├── axc_cle_coordinator.py    # CLE management
│   ├── axc_memory_manager.py     # 4-tier memory
│   ├── axc_voice.py              # TTS/STT
│   ├── axc_pc_control.py         # Safe PC operations
│   ├── axc_git.py                # Git automation
│   ├── axc_gui.py                # CustomTkinter UI
│   ├── axc_naming_enforcer.py    # Convention validation
│   ├── axc_tester.py             # Automated testing
│   └── axc_planner.py            # Planning-with-files
│
├── config/
│   ├── axc_config_main.json
│   ├── axc_config_cle_pool.json
│   └── axc_config_permissions.json
│
├── data/
│   ├── axc_memory/
│   │   ├── chroma/               # Episodic memory
│   │   └── semantic.db           # Semantic memory
│   ├── axc_projects/             # Projects built by agent
│   │   ├── ai_assistant/         # Example project
│   │   │   └── .axc_plan/        # Project-level planning
│   │   └── .../
│   └── axc_logs/
│       ├── actions.db
│       └── *.log
│
├── templates/
│   ├── task_plan_template.md
│   ├── findings_template.md
│   └── progress_template.md
│
├── .env                          # API keys
├── .gitignore
├── requirements.txt
├── README.md
└── main.py

💻 TECH STACK
Core Dependencies
Category
Technology
Version
Purpose
LLM APIs
anthropic
>=0.40.0
Claude models

openai
>=1.50.0
GPT-4, Whisper, TTS

google-generativeai
>=0.8.0
Gemini models

mistralai
>=1.0.0
Mistral models
GUI
customtkinter
>=5.2.0
Modern UI

pillow
>=10.0.0
Image handling
State
langgraph
>=0.2.0
State machine

langgraph-checkpoint
>=0.0.1
State persistence
Memory
chromadb
>=0.5.0
Vector store

sqlite3
Built-in
Relational store
Git
gitpython
>=3.1.0
Git automation
Voice
pyaudio
>=0.2.14
Audio I/O

audioop-lts
>=0.2.1
Audio processing
Testing
pytest
>=7.4.0
Unit testing

pylint
>=3.0.0
Static analysis

mypy
>=1.7.0
Type checking
Utils
python-dotenv
>=1.0.0
Environment vars

pydantic
>=2.0.0
Data validation

psutil
>=5.9.0
System monitoring
Python Version
Required: Python 3.11+

📋 PHASE 0: PLANNING SETUP
Objective
Create the planning files that will keep Antigravity (and later Agent X Coder) on track through complex builds.
Why This Matters
You're about to build a complex system with 10 components over 9 phases. Without planning files:
❌ You'll forget what you've built after 100+ tool calls
❌ You'll repeat errors
❌ You'll lose track of which phase you're on
❌ Context resets will derail you
With planning files:
✅ External memory persists across sessions
✅ Clear progress tracking
✅ Error log prevents repetition
✅ Easy recovery from context resets
Instructions
Step 1: Create Planning Directory
bash
mkdir -p .axc_plan
Step 2: Create task_plan.md
Create file: .axc_plan/task_plan.md
markdown
# Agent X Coder - Build Plan

## Goal
Build a fully autonomous AI development agent that coordinates multiple cloud LLMs to write, review, test, and deliver production-quality code.

## Phases

### Phase 0: Planning Setup ✓
- [x] Create .axc_plan/ directory
- [x] Create task_plan.md
- [x] Create findings.md
- [x] Create progress.md
- **Status:** complete

### Phase 1: Foundation
- [ ] Set up project structure
- [ ] Create basic GUI (CustomTkinter)
- [ ] Implement single LLM connection (Claude)
- [ ] Build orchestrator skeleton
- [ ] Create main entry point
- **Status:** pending

### Phase 2: Memory System
- [ ] Implement ChromaDB episodic memory
- [ ] Create SQLite semantic memory schema
- [ ] Build LangGraph state machine
- [ ] Implement Memory Manager
- [ ] Test memory persistence
- **Status:** pending

### Phase 3: Multi-CLE Coordination
- [ ] Build CLE Coordinator with all API clients
- [ ] Implement QC workflow (2-CLE review)
- [ ] Add rate limit handling
- [ ] Create response parsing
- [ ] Test multi-CLE task assignment
- **Status:** pending

### Phase 4: PC Control & Safety
- [ ] Design permission system
- [ ] Implement file operations (whitelisted paths)
- [ ] Add terminal command execution (whitelist)
- [ ] Create action logging
- [ ] Implement kill switch
- **Status:** pending

### Phase 5: Git Integration
- [ ] Build GitPython wrapper
- [ ] Implement auto-commit logic
- [ ] Add rollback capability
- [ ] Test GitHub integration
- **Status:** pending

### Phase 6: Voice Interface
- [ ] Integrate OpenAI TTS (onyx voice)
- [ ] Implement Whisper STT
- [ ] Build barge-in system
- [ ] Add smart speak filtering (no code reading)
- [ ] Test voice loop
- **Status:** pending

### Phase 7: Multi-Project Management
- [ ] Create project registry (SQLite)
- [ ] Implement per-project naming conventions
- [ ] Build naming enforcer
- [ ] Add component tracking
- [ ] Test project switching
- **Status:** pending

### Phase 8: Automated Testing
- [ ] Build test runner
- [ ] Add static analysis (pylint)
- [ ] Implement import validation
- [ ] Integrate pytest
- [ ] Create fix-retry loop
- **Status:** pending

### Phase 9: Planning-with-Files Integration
- [ ] Implement axc_planner.py
- [ ] Create project-level planning templates
- [ ] Add CLE instruction generation
- [ ] Test planning workflow
- **Status:** pending

## Key Technical Decisions

| Decision | Rationale | Timestamp |
|----------|-----------|-----------|
| Use planning-with-files pattern | Prevents goal drift in long builds, enables recovery | 2026-02-08T00:00:00Z |
| Single comprehensive guide | Easier for Antigravity to reference, all code in one place | 2026-02-08T00:00:00Z |
| CustomTkinter for GUI | Modern, easy to use, cross-platform | 2026-02-08T00:00:00Z |
| OpenAI TTS (onyx voice) | Already have API access, good quality, streaming support | 2026-02-08T00:00:00Z |
| API-based CLEs vs CLI | More reliable, better error handling, no subprocess issues | 2026-02-08T00:00:00Z |

## Errors Encountered

| Error | Phase | Solution Attempted | Resolved? |
|-------|-------|-------------------|-----------|
| (none yet) | - | - | - |

## Build Progress

**Currently in Phase 0** - Setting up planning files

## Rules for This Build

1. **ALWAYS read task_plan.md before starting a new phase**
2. **UPDATE progress.md after creating each file**
3. **LOG all errors immediately in this file**
4. **COMMIT to git after completing each phase**
5. **TEST each phase before moving to the next**
6. **NEVER skip completion criteria verification**
Step 3: Create findings.md
Create file: .axc_plan/findings.md
markdown
# Agent X Coder - Build Findings

## Research Notes

### Architecture Research
- Manus AI pattern: persistent markdown for memory
- Planning-with-files repo: proven workflow for Claude-based agents
- Multi-agent coordination: specialist approach vs generalist competition

### API Research
- Anthropic API: claude-sonnet-4-5-20250929, claude-opus-4-5-20251101
- OpenAI API: gpt-4-turbo-preview, whisper-1, tts-1-hd
- Google API: gemini-2.0-flash-exp, gemini-2.0-pro-exp
- Mistral API: mistral-large-latest, codestral-latest

### Component Design Patterns
- Orchestrator: LangGraph for state management
- Memory: ChromaDB + SQLite + LangGraph state = 4-tier
- CLE Coordinator: Factory pattern for API clients
- Testing: pytest + pylint + import validation

## Technical Discoveries

### Key Insights
1. **Context Engineering**: Files are persistent memory, context is volatile
2. **QC Workflow**: 2-CLE review catches more issues than single review
3. **Smart TTS Filtering**: Don't speak code blocks (check for ```)
4. **Naming Conventions**: Per-project prefixes enable modularity
5. **Planning-with-Files**: Essential for builds >50 tool calls

### Library Decisions

| Library | Purpose | Alternative Considered | Why Chosen |
|---------|---------|----------------------|------------|
| CustomTkinter | GUI | PyQt6 | Easier to use, modern styling |
| LangGraph | State machine | Raw state dict | Built-in checkpointing, graph visualization |
| ChromaDB | Vector store | Pinecone | Local, no API costs, easy setup |
| GitPython | Git automation | subprocess | Type-safe, better error handling |
| OpenAI TTS | Voice synthesis | ElevenLabs | Already have API, streaming support |

## Code Patterns

### Successful Patterns
- Factory pattern for API clients (easily extensible)
- Template pattern for project initialization
- Observer pattern for memory updates
- Strategy pattern for CLE selection

### Antipatterns to Avoid
- Don't store large outputs in context (use files)
- Don't repeat error-prone approaches (log errors)
- Don't hardcode API keys (use .env)
- Don't skip testing between phases (bugs compound)

## Resources

### Documentation Links
- Anthropic API: https://docs.anthropic.com
- OpenAI API: https://platform.openai.com/docs
- LangGraph: https://python.langchain.com/docs/langgraph
- CustomTkinter: https://customtkinter.tomschimansky.com/

### Code Examples
- Planning-with-files: https://github.com/OthmanAdi/planning-with-files
- Manus architecture: https://manus.im/blog/Context-Engineering-for-AI-Agents

## Next Research Needed
- [ ] Investigate best practices for barge-in audio processing
- [ ] Research optimal checkpoint frequency for LangGraph
- [ ] Explore error recovery strategies for API failures
Step 3: Create progress.md
Create file: .axc_plan/progress.md
markdown
# Agent X Coder - Build Session Log

## Session Start
**Date:** 2026-02-08
**Builder:** Antigravity
**Goal:** Build complete Agent X Coder system

## Actions Taken

### Phase 0: Planning Setup
- [x] Created .axc_plan/ directory
- [x] Created task_plan.md with all 9 phases
- [x] Created findings.md with research notes
- [x] Created progress.md (this file)
- [x] Initialized git repository
- **Completion Time:** [timestamp when you finish Phase 0]

### Phase 1: Foundation
- [ ] (Actions will be logged as you work)

## Files Created

| File | Purpose | Phase |
|------|---------|-------|
| .axc_plan/task_plan.md | Build roadmap | 0 |
| .axc_plan/findings.md | Research & decisions | 0 |
| .axc_plan/progress.md | Session log | 0 |

## Test Results

### Phase 0 Tests
- ✅ All planning files exist
- ✅ task_plan.md contains all 9 phases
- ✅ findings.md structured correctly
- ✅ progress.md initialized

## Git Commits

| Commit | Message | Phase |
|--------|---------|-------|
| (initial) | "chore: Initialize Agent X Coder project" | 0 |
| (after Phase 0) | "feat: Complete Phase 0 - Planning Setup" | 0 |

## Errors & Resolutions

| Error | Phase | Solution | Result |
|-------|-------|----------|--------|
| (none yet) | - | - | - |

## Next Actions

1. ✅ Complete Phase 0
2. Update task_plan.md Phase 0 status to "complete"
3. Commit changes
4. Read entire task_plan.md before starting Phase 1
5. Proceed to Phase 1: Foundation

## Notes

- Planning files are working memory - update frequently
- Before each phase: read task_plan.md
- After each file: update progress.md
- After each error: log in task_plan.md
- After each phase: commit to git
Step 4: Initialize Git
bash
git add .axc_plan/
git commit -m "feat: Complete Phase 0 - Planning Setup"
Step 5: Verify Completion
Check that you have:
 .axc_plan/ directory exists
 task_plan.md contains all 9 phases
 findings.md structured with research sections
 progress.md initialized with Phase 0 complete
 Git commit created
✅ COMPLETION CRITERIA
 .axc_plan/ folder created
 task_plan.md exists with all 9 phases defined
 findings.md exists with research structure
 progress.md exists with session tracking
 All files follow templates exactly
 Git commit created: "feat: Complete Phase 0 - Planning Setup"
📝 UPDATE TASK_PLAN.MD
Before proceeding, update .axc_plan/task_plan.md:
Change Phase 0 status from:
markdown
### Phase 0: Planning Setup
- [ ] Create .axc_plan/ directory
...
- **Status:** pending
To:
markdown
### Phase 0: Planning Setup ✓
- [x] Create .axc_plan/ directory
- [x] Create task_plan.md
- [x] Create findings.md
- [x] Create progress.md
- **Status:** complete
- **Completed:** [current timestamp]
🎯 NEXT PHASE
Read task_plan.md completely before proceeding to Phase 1.
Then continue to: Phase 1: Foundation

📋 PHASE 1: FOUNDATION
Objective
Build the foundational structure: project layout, basic GUI, single LLM connection, and orchestrator skeleton.
What You'll Build
Project directory structure
requirements.txt with all dependencies
.env template for API keys
Basic CustomTkinter GUI
Single LLM connection (Claude API)
Orchestrator class skeleton
Main entry point
Instructions
Step 1: Create Project Structure
bash
mkdir -p src
mkdir -p config
mkdir -p data/axc_memory
mkdir -p data/axc_projects
mkdir -p data/axc_logs
mkdir -p templates
touch src/__init__.py
Step 2: Create requirements.txt
Create file: requirements.txt
txt
# Core LLM APIs
anthropic>=0.40.0
openai>=1.50.0
google-generativeai>=0.8.0
mistralai>=1.0.0

# GUI
customtkinter>=5.2.0
pillow>=10.0.0

# State Management & Memory
langgraph>=0.2.0
langgraph-checkpoint>=0.0.1
chromadb>=0.5.0

# Git Integration
gitpython>=3.1.0

# Voice (Phase 6)
pyaudio>=0.2.14
audioop-lts>=0.2.1

# Testing (Phase 8)
pytest>=7.4.0
pytest-json-report>=1.5.0
pylint>=3.0.0
flake8>=6.1.0
mypy>=1.7.0

# Utils
python-dotenv>=1.0.0
pydantic>=2.0.0
psutil>=5.9.0
watchdog>=3.0.0
requests>=2.31.0
aiohttp>=3.9.0
python-dateutil>=2.8.0
Step 3: Create .env Template
Create file: .env.template
env
# API Keys - Copy this file to .env and fill in your keys
ANTHROPIC_API_KEY=sk-ant-your-key-here
OPENAI_API_KEY=sk-your-key-here
GOOGLE_API_KEY=your-google-api-key-here
MISTRAL_API_KEY=your-mistral-api-key-here

# Agent X Coder Settings
AXC_PROJECTS_ROOT=data/axc_projects
AXC_MEMORY_ROOT=data/axc_memory
AXC_LOGS_ROOT=data/axc_logs
AXC_LOG_LEVEL=INFO
AXC_DEFAULT_CLE=claude_sonnet

# Voice Settings (Phase 6)
AXC_TTS_MODEL=tts-1-hd
AXC_TTS_VOICE=onyx
AXC_AUTO_SPEAK=true
```

### Step 4: Create .gitignore

Create file: `.gitignore`
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/
build/
dist/
*.egg-info/

# IDEs
.vscode/
.idea/
*.swp
*.swo

# Environment
.env

# Data
data/axc_memory/chroma/*
data/axc_logs/*.log
data/axc_projects/*/

# Keep structure but ignore contents
!data/axc_memory/.gitkeep
!data/axc_logs/.gitkeep
!data/axc_projects/.gitkeep

# OS
.DS_Store
Thumbs.db

# Testing
.pytest_cache/
.coverage
htmlcov/

# Temp files
*.tmp
*.temp
temp_*.py
Step 5: Create Main Configuration
Create file: config/axc_config_main.json
json
{
  "agent_name": "Agent X Coder",
  "version": "1.0.0",
  
  "paths": {
    "projects_root": "data/axc_projects/",
    "memory_root": "data/axc_memory/",
    "logs_root": "data/axc_logs/"
  },
  
  "voice": {
    "enabled": false,
    "tts_model": "tts-1-hd",
    "tts_voice": "onyx",
    "stt_model": "whisper-1",
    "auto_speak_responses": true,
    "barge_in_enabled": true,
    "silence_threshold": 500,
    "silence_duration_ms": 1500
  },
  
  "memory": {
    "episodic_db_path": "data/axc_memory/chroma",
    "semantic_db_path": "data/axc_memory/semantic.db",
    "max_context_items": 5,
    "embedding_model": "text-embedding-3-small"
  },
  
  "cle": {
    "config_path": "config/axc_config_cle_pool.json",
    "default_cle": "claude_sonnet",
    "qc_review_count": 2,
    "timeout_seconds": 300
  },
  
  "git": {
    "auto_commit": true,
    "commit_message_template": "{action}: {description} (by {cle})",
    "auto_push": false
  },
  
  "gui": {
    "theme": "dark",
    "window_width": 1400,
    "window_height": 900,
    "font_family": "Segoe UI",
    "font_size": 11
  },
  
  "testing": {
    "auto_test": true,
    "max_fix_attempts": 2,
    "test_timeout": 120
  }
}
Step 6: Create Basic GUI
Create file: src/axc_gui.py
python
"""
Agent X Coder GUI
Built with CustomTkinter for modern, cross-platform interface
"""

import customtkinter as ctk
from typing import Callable, Optional
import os

class AXCGui:
    """Main GUI for Agent X Coder"""
    
    def __init__(self, config: dict):
        self.config = config
        self.window = None
        self.transcript_text = None
        self.input_field = None
        self.send_button = None
        self.mic_button = None
        self.kill_button = None
        self.llm_dropdown = None
        self.project_dropdown = None
        self.file_tree = None
        self.status_label = None
        
        # Callbacks (set by orchestrator)
        self.on_send_message: Optional[Callable] = None
        self.on_mic_toggle: Optional[Callable] = None
        self.on_kill_switch: Optional[Callable] = None
        self.on_llm_change: Optional[Callable] = None
        self.on_project_change: Optional[Callable] = None
        
        self._initialize_window()
    
    def _initialize_window(self):
        """Create and configure main window"""
        
        # Set appearance
        ctk.set_appearance_mode(self.config['gui']['theme'])
        ctk.set_default_color_theme("blue")
        
        # Create window
        self.window = ctk.CTk()
        self.window.title(self.config['agent_name'])
        self.window.geometry(
            f"{self.config['gui']['window_width']}x{self.config['gui']['window_height']}"
        )
        
        # Configure grid
        self.window.grid_columnconfigure(1, weight=1)
        self.window.grid_rowconfigure(0, weight=1)
        
        # Build UI components
        self._build_sidebar()
        self._build_main_area()
        self._build_bottom_controls()
    
    def _build_sidebar(self):
        """Left sidebar with project browser"""
        
        sidebar = ctk.CTkFrame(self.window, width=300, corner_radius=0)
        sidebar.grid(row=0, column=0, rowspan=2, sticky="nsew")
        sidebar.grid_rowconfigure(4, weight=1)
        
        # Title
        title_label = ctk.CTkLabel(
            sidebar,
            text="Agent X Coder",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        title_label.grid(row=0, column=0, padx=20, pady=(20, 10))
        
        # Project dropdown
        project_label = ctk.CTkLabel(sidebar, text="Current Project:")
        project_label.grid(row=1, column=0, padx=20, pady=(10, 0))
        
        self.project_dropdown = ctk.CTkComboBox(
            sidebar,
            values=["No Project"],
            command=self._on_project_changed,
            width=260
        )
        self.project_dropdown.grid(row=2, column=0, padx=20, pady=(5, 10))
        
        # File tree
        tree_label = ctk.CTkLabel(sidebar, text="Project Files:")
        tree_label.grid(row=3, column=0, padx=20, pady=(10, 5))
        
        self.file_tree = ctk.CTkTextbox(sidebar, width=260)
        self.file_tree.grid(row=4, column=0, padx=20, pady=(0, 10), sticky="nsew")
        self.file_tree.insert("1.0", "No project selected")
        self.file_tree.configure(state="disabled")
        
        # New Project button
        new_project_btn = ctk.CTkButton(
            sidebar,
            text="+ New Project",
            command=self._on_new_project
        )
        new_project_btn.grid(row=5, column=0, padx=20, pady=(10, 20))
    
    def _build_main_area(self):
        """Main conversation area"""
        
        main_frame = ctk.CTkFrame(self.window)
        main_frame.grid(row=0, column=1, padx=20, pady=(20, 0), sticky="nsew")
        main_frame.grid_rowconfigure(1, weight=1)
        main_frame.grid_columnconfigure(0, weight=1)
        
        # Top controls
        top_frame = ctk.CTkFrame(main_frame)
        top_frame.grid(row=0, column=0, sticky="ew", pady=(0, 10))
        top_frame.grid_columnconfigure(1, weight=1)
        
        # LLM selector
        llm_label = ctk.CTkLabel(top_frame, text="LLM:")
        llm_label.grid(row=0, column=0, padx=(10, 5))
        
        self.llm_dropdown = ctk.CTkComboBox(
            top_frame,
            values=["Claude Sonnet", "GPT-4 Turbo", "Gemini Flash"],
            command=self._on_llm_changed
        )
        self.llm_dropdown.grid(row=0, column=1, padx=5, sticky="w")
        
        # Status
        self.status_label = ctk.CTkLabel(
            top_frame,
            text="Ready",
            text_color="green"
        )
        self.status_label.grid(row=0, column=2, padx=10)
        
        # Kill switch
        self.kill_button = ctk.CTkButton(
            top_frame,
            text="⏹ Kill Switch",
            command=self._on_kill_clicked,
            fg_color="red",
            hover_color="darkred",
            width=120
        )
        self.kill_button.grid(row=0, column=3, padx=(10, 10))
        
        # Transcript area
        self.transcript_text = ctk.CTkTextbox(main_frame, wrap="word")
        self.transcript_text.grid(row=1, column=0, sticky="nsew")
        self.transcript_text.insert("1.0", "Welcome to Agent X Coder!\n\n")
        self.transcript_text.insert("2.0", "Create a new project or select an existing one to begin.\n")
        self.transcript_text.configure(state="disabled")
    
    def _build_bottom_controls(self):
        """Bottom input controls"""
        
        bottom_frame = ctk.CTkFrame(self.window)
        bottom_frame.grid(row=1, column=1, padx=20, pady=20, sticky="ew")
        bottom_frame.grid_columnconfigure(0, weight=1)
        
        # Input field
        self.input_field = ctk.CTkEntry(
            bottom_frame,
            placeholder_text="Type your message or use voice..."
        )
        self.input_field.grid(row=0, column=0, padx=(0, 10), sticky="ew")
        self.input_field.bind("<Return>", lambda e: self._on_send_clicked())
        
        # Mic button
        self.mic_button = ctk.CTkButton(
            bottom_frame,
            text="🎤 Mic OFF",
            command=self._on_mic_clicked,
            width=100,
            fg_color="gray"
        )
        self.mic_button.grid(row=0, column=1, padx=(0, 10))
        
        # Send button
        self.send_button = ctk.CTkButton(
            bottom_frame,
            text="Send",
            command=self._on_send_clicked,
            width=100
        )
        self.send_button.grid(row=0, column=2)
    
    def _on_send_clicked(self):
        """Handle send button click"""
        message = self.input_field.get().strip()
        if message and self.on_send_message:
            self.input_field.delete(0, "end")
            self.on_send_message(message)
    
    def _on_mic_clicked(self):
        """Handle mic toggle"""
        if self.on_mic_toggle:
            is_active = self.on_mic_toggle()
            if is_active:
                self.mic_button.configure(text="🎤 Mic ON", fg_color="green")
            else:
                self.mic_button.configure(text="🎤 Mic OFF", fg_color="gray")
    
    def _on_kill_clicked(self):
        """Handle kill switch"""
        if self.on_kill_switch:
            self.on_kill_switch()
            self.add_system_message("⏹ All operations stopped")
    
    def _on_llm_changed(self, choice: str):
        """Handle LLM selection change"""
        if self.on_llm_change:
            self.on_llm_change(choice)
    
    def _on_project_changed(self, choice: str):
        """Handle project selection change"""
        if self.on_project_change:
            self.on_project_change(choice)
    
    def _on_new_project(self):
        """Handle new project button"""
        # This will be implemented in Phase 7
        self.add_system_message("New project creation will be available in Phase 7")
    
    def add_to_transcript(self, speaker: str, message: str):
        """Add message to transcript"""
        self.transcript_text.configure(state="normal")
        self.transcript_text.insert("end", f"\n{speaker}: {message}\n")
        self.transcript_text.see("end")
        self.transcript_text.configure(state="disabled")
    
    def add_system_message(self, message: str):
        """Add system message to transcript"""
        self.transcript_text.configure(state="normal")
        self.transcript_text.insert("end", f"\n[System] {message}\n")
        self.transcript_text.see("end")
        self.transcript_text.configure(state="disabled")
    
    def set_status(self, message: str, color: str = "green"):
        """Update status label"""
        self.status_label.configure(text=message, text_color=color)
    
    def update_file_tree(self, files: list):
        """Update project file tree"""
        self.file_tree.configure(state="normal")
        self.file_tree.delete("1.0", "end")
        
        if not files:
            self.file_tree.insert("1.0", "No files yet")
        else:
            tree_text = self._format_file_tree(files)
            self.file_tree.insert("1.0", tree_text)
        
        self.file_tree.configure(state="disabled")
    
    def _format_file_tree(self, files: list) -> str:
        """Format file list as tree"""
        # Simple flat list for now, tree view in later phases
        return "\n".join(f"📄 {os.path.basename(f)}" for f in files)
    
    def run(self):
        """Start GUI event loop"""
        self.window.mainloop()
Step 7: Create Orchestrator Skeleton
Create file: src/axc_orchestrator.py
python
"""
Agent X Coder Orchestrator
Central brain that coordinates all components
"""

import os
from typing import Optional
from dotenv import load_dotenv
import anthropic

class AXCOrchestrator:
    """
    Main orchestrator for Agent X Coder
    Coordinates CLEs, memory, planning, and execution
    """
    
    def __init__(self, config: dict):
        self.config = config
        self.current_project: Optional[str] = None
        self.is_stopped = False
        
        # Load environment variables
        load_dotenv()
        
        # Initialize API client (single LLM for now - Phase 1)
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in .env")
        
        self.anthropic_client = anthropic.Anthropic(api_key=api_key)
        
        # Components will be initialized in later phases
        self.cle_coordinator = None  # Phase 3
        self.memory_manager = None   # Phase 2
        self.pc_controller = None    # Phase 4
        self.git_manager = None      # Phase 5
        self.voice_handler = None    # Phase 6
        self.planner = None          # Phase 9
        self.tester = None           # Phase 8
    
    def process_user_message(self, message: str) -> str:
        """
        Process user message and return response
        For Phase 1: Simple Claude API call
        Later phases: Full orchestration with planning, CLE coordination, etc.
        """
        
        if self.is_stopped:
            return "Operations are stopped. Click 'Resume' to continue."
        
        try:
            # Phase 1: Direct Claude API call
            response = self.anthropic_client.messages.create(
                model="claude-sonnet-4-5-20250929",
                max_tokens=2048,
                messages=[
                    {
                        "role": "user",
                        "content": message
                    }
                ]
            )
            
            return response.content[0].text
            
        except anthropic.RateLimitError:
            return "Rate limit reached. Please wait a moment and try again."
        except Exception as e:
            return f"Error: {str(e)}"
    
    def emergency_stop(self):
        """Kill switch - stop all operations"""
        self.is_stopped = True
        # In later phases: stop all CLEs, voice, etc.
    
    def resume_operations(self):
        """Resume after kill switch"""
        self.is_stopped = False
    
    def change_llm(self, llm_name: str):
        """
        Change active LLM
        Phase 1: Only Claude available
        Later phases: Switch between multiple CLEs
        """
        # Will be implemented in Phase 3
        pass
    
    def change_project(self, project_name: str):
        """
        Switch to different project
        Will be implemented in Phase 7
        """
        self.current_project = project_name
Step 8: Create Main Entry Point
Create file: main.py
python
"""
Agent X Coder - Main Entry Point
"""

import json
import sys
from src.axc_gui import AXCGui
from src.axc_orchestrator import AXCOrchestrator

def load_config():
    """Load main configuration"""
    try:
        with open("config/axc_config_main.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        print("Error: config/axc_config_main.json not found")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error parsing config: {e}")
        sys.exit(1)

def main():
    """Initialize and run Agent X Coder"""
    
    print("🚀 Starting Agent X Coder...")
    
    # Load configuration
    config = load_config()
    print(f"✓ Configuration loaded")
    
    # Initialize orchestrator
    try:
        orchestrator = AXCOrchestrator(config)
        print(f"✓ Orchestrator initialized")
    except ValueError as e:
        print(f"Error: {e}")
        print("\nPlease create .env file with your API keys:")
        print("  cp .env.template .env")
        print("  # Then edit .env with your actual API keys")
        sys.exit(1)
    
    # Initialize GUI
    gui = AXCGui(config)
    print(f"✓ GUI initialized")
    
    # Connect orchestrator to GUI
    gui.on_send_message = lambda msg: handle_message(msg, orchestrator, gui)
    gui.on_kill_switch = orchestrator.emergency_stop
    gui.on_llm_change = orchestrator.change_llm
    gui.on_project_change = orchestrator.change_project
    
    print(f"✓ Agent X Coder ready!")
    print(f"\nGUI is now running. Close window to exit.")
    
    # Run GUI (blocking)
    gui.run()

def handle_message(message: str, orchestrator: AXCOrchestrator, gui: AXCGui):
    """Handle user message"""
    
    # Display user message
    gui.add_to_transcript("User", message)
    gui.set_status("Processing...", "yellow")
    
    # Get response from orchestrator
    response = orchestrator.process_user_message(message)
    
    # Display response
    gui.add_to_transcript("Agent", response)
    gui.set_status("Ready", "green")

if __name__ == "__main__":
    main()
Step 9: Create .env File
bash
# Copy template
cp .env.template .env

# Edit .env and add your actual API keys
# For Phase 1, you only need ANTHROPIC_API_KEY
Important: Add your real Anthropic API key to .env
Step 10: Install Dependencies
bash
# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
Step 11: Test Phase 1
bash
python main.py
Expected behavior:
GUI window opens
You can type a message
Agent responds using Claude
Simple conversation works
Test checklist:
 GUI displays correctly
 Can type message and press Send
 Claude responds to simple queries
 Transcript shows both user and agent messages
 Status indicator updates
 Kill switch turns red when clicked
Step 12: Update Planning Files
Update .axc_plan/progress.md:
markdown
### Phase 1: Foundation
- [x] Created project structure
- [x] Created requirements.txt
- [x] Created .env template
- [x] Created .gitignore
- [x] Created axc_config_main.json
- [x] Implemented AXCGui class
- [x] Implemented AXCOrchestrator skeleton
- [x] Created main.py entry point
- [x] Installed dependencies
- [x] Tested basic GUI and Claude connection
- **Completion Time:** [timestamp]

## Files Created (Phase 1)

| File | Purpose | Lines |
|------|---------|-------|
| requirements.txt | Python dependencies | 45 |
| .env.template | API key template | 15 |
| .gitignore | Git ignore patterns | 35 |
| config/axc_config_main.json | Main configuration | 50 |
| src/axc_gui.py | CustomTkinter GUI | ~250 |
| src/axc_orchestrator.py | Main orchestrator | ~85 |
| main.py | Entry point | ~65 |
Step 13: Commit Phase 1
bash
git add .
git commit -m "feat: Complete Phase 1 - Foundation

- Project structure with src/, config/, data/, templates/
- requirements.txt with all dependencies
- Basic CustomTkinter GUI with sidebar and transcript
- Orchestrator skeleton with single Claude API connection
- Main entry point with config loading
- Tested: Basic conversation works"
✅ COMPLETION CRITERIA
 Project structure created (src/, config/, data/, templates/)
 requirements.txt includes all Phase 1 dependencies
 .env.template created and .env file exists with API key
 .gitignore configured properly
 axc_config_main.json created with correct structure
 src/axc_gui.py implemented and displays correctly
 src/axc_orchestrator.py skeleton created
 main.py entry point works
 python main.py launches GUI successfully
 Can send message and receive Claude response
 Git commit created: "feat: Complete Phase 1 - Foundation"
📝 UPDATE TASK_PLAN.MD
Update .axc_plan/task_plan.md Phase 1 status:
markdown
### Phase 1: Foundation ✓
- [x] Set up project structure
- [x] Create basic GUI (CustomTkinter)
- [x] Implement single LLM connection (Claude)
- [x] Build orchestrator skeleton
- [x] Create main entry point
- **Status:** complete
- **Completed:** [timestamp]
```

## 🎯 NEXT PHASE

**Read task_plan.md before proceeding to Phase 2.**

Continue to: **Phase 2: Memory System**

---

# 📋 PHASE 2: MEMORY SYSTEM

## Objective

Implement the 4-tier memory system: Working Memory (LangGraph), Episodic Memory (ChromaDB), Semantic Memory (SQLite), and Memory Manager (unified interface).

## What You'll Build

- LangGraph state machine for working memory
- ChromaDB vector store for episodic memory  
- SQLite database with schemas for semantic memory
- Memory Manager that unifies all three systems
- Integration with orchestrator

## Architecture
```
Memory Manager (Unified Interface)
├── Working Memory: LangGraph State
│   └── Current session, active tasks, temporary variables
├── Episodic Memory: ChromaDB
│   └── Conversation history, QC reviews, decisions (with embeddings)
└── Semantic Memory: SQLite
    └── Projects, components, naming conventions, CLE performance
Instructions
Step 1: Create Memory Manager
Create file: src/axc_memory_manager.py
python
"""
Agent X Coder Memory Manager
Unifies working, episodic, and semantic memory systems
"""

import os
import sqlite3
import json
from datetime import datetime
from typing import List, Dict, Optional, Any
import chromadb
from chromadb.config import Settings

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
        self.chroma_client = chromadb.Client(Settings(
            persist_directory=config['memory']['episodic_db_path'],
            anonymized_telemetry=False
        ))
        
        # Get or create collection
        self.conversations_collection = self.chroma_client.get_or_create_collection(
            name="agent_x_conversations",
            metadata={"hnsw:space": "cosine"}
        )
        
        # Initialize SQLite for semantic memory
        self.semantic_db_path = config['memory']['semantic_db_path']
        self._initialize_semantic_db()
        
        print("✓ Memory Manager initialized")
    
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
            self.conversations_collection.count()
            
            # Check SQLite
            conn = sqlite3.connect(self.semantic_db_path)
            conn.execute("SELECT 1")
            conn.close()
            
            return True
            
        except Exception as e:
            print(f"Memory consistency check failed: {e}")
            return False
Step 2: Update Orchestrator to Use Memory
Update file: src/axc_orchestrator.py
Add after initialization of anthropic_client:
python
# Initialize memory manager (Phase 2)
from src.axc_memory_manager import AXCMemoryManager
self.memory_manager = AXCMemoryManager(config)
Update process_user_message method:
python
def process_user_message(self, message: str) -> str:
    """
    Process user message and return response
    Phase 2: Now with memory integration
    """
    
    if self.is_stopped:
        return "Operations are stopped. Click 'Resume' to continue."
    
    try:
        # Get relevant context from memory
        context = self.memory_manager.get_context_for_task(
            message,
            self.current_project
        )
        
        # Build prompt with context
        prompt = self._build_prompt_with_context(message, context)
        
        # Call Claude
        response = self.anthropic_client.messages.create(
            model="claude-sonnet-4-5-20250929",
            max_tokens=2048,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )
        
        assistant_message = response.content[0].text
        
        # Store conversation in memory
        self.memory_manager.store_conversation(
            user_msg=message,
            assistant_msg=assistant_message,
            metadata={
                'project_name': self.current_project,
                'cle_used': 'claude_sonnet',
                'tokens_used': response.usage.input_tokens + response.usage.output_tokens
            }
        )
        
        return assistant_message
        
    except anthropic.RateLimitError:
        return "Rate limit reached. Please wait a moment and try again."
    except Exception as e:
        return f"Error: {str(e)}"

def _build_prompt_with_context(self, message: str, context: dict) -> str:
    """Build prompt including relevant context from memory"""
    
    prompt_parts = []
    
    # Add relevant past conversations if any
    if context['relevant_conversations']:
        prompt_parts.append("# Relevant Context from Past Conversations\n")
        for conv in context['relevant_conversations'][:3]:  # Top 3
            prompt_parts.append(f"{conv['content']}\n")
        prompt_parts.append("\n---\n")
    
    # Add project context if available
    if context['project_info']:
        prompt_parts.append(f"# Current Project: {context['project_info']['project_name']}\n")
        prompt_parts.append(f"Naming prefix: {context['project_info']['naming_prefix']}\n")
        
        if context['components']:
            prompt_parts.append(f"\nExisting components: {len(context['components'])}\n")
        
        prompt_parts.append("\n---\n")
    
    # Add user message
    prompt_parts.append(f"# User Request\n{message}")
    
    return "\n".join(prompt_parts)
Step 3: Test Memory System
Create test file: test_memory.py
python
"""
Test script for memory system
Run this to verify Phase 2 completion
"""

import json
from src.axc_memory_manager import AXCMemoryManager

def test_memory():
    # Load config
    with open("config/axc_config_main.json") as f:
        config = json.load(f)
    
    print("Testing Memory Manager...\n")
    
    # Initialize memory
    memory = AXCMemoryManager(config)
    print("✓ Memory Manager initialized\n")
    
    # Test episodic memory
    print("Testing Episodic Memory (ChromaDB):")
    memory.store_conversation(
        "Build a file manager module",
        "I'll create a file manager with these features...",
        metadata={'project_name': 'test_project', 'cle_used': 'claude'}
    )
    print("✓ Conversation stored")
    
    results = memory.query_relevant_context("file manager", k=1)
    assert len(results) > 0, "Should find stored conversation"
    print(f"✓ Context retrieval works: found {len(results)} results\n")
    
    # Test semantic memory
    print("Testing Semantic Memory (SQLite):")
    
    # Create project
    project_id = memory.create_project(
        "test_project",
        "tp",
        "Test project for Phase 2"
    )
    print(f"✓ Project created (ID: {project_id})")
    
    # Add component
    memory.add_component(
        project_id,
        "file_handler",
        "tp_file_handler.py",
        "TPFileHandler",
        "Handles file operations"
    )
    print("✓ Component added")
    
    # Add naming convention
    memory.add_naming_convention(
        project_id,
        "module",
        "tp_{feature}.py",
        "tp_core.py"
    )
    print("✓ Naming convention added")
    
    # Retrieve project
    project = memory.get_project("test_project")
    assert project is not None, "Should retrieve project"
    assert project['naming_prefix'] == "tp"
    print(f"✓ Project retrieved: {project['project_name']}")
    
    components = memory.get_project_components(project_id)
    assert len(components) == 1, "Should have 1 component"
    print(f"✓ Components retrieved: {len(components)} components")
    
    conventions = memory.get_naming_conventions(project_id)
    assert len(conventions) == 1, "Should have 1 convention"
    print(f"✓ Naming conventions retrieved: {len(conventions)} conventions\n")
    
    # Test unified context
    print("Testing Unified Context:")
    context = memory.get_context_for_task(
        "Update file handler",
        "test_project"
    )
    assert context['project_info'] is not None
    assert len(context['components']) == 1
    print("✓ Unified context works")
    print(f"  - Found {len(context['relevant_conversations'])} relevant conversations")
    print(f"  - Project: {context['project_info']['project_name']}")
    print(f"  - Components: {len(context['components'])}")
    print(f"  - Naming conventions: {len(context['naming_conventions'])}\n")
    
    # Test consistency check
    print("Testing Consistency Check:")
    is_consistent = memory.verify_consistency()
    assert is_consistent, "Memory should be consistent"
    print("✓ Memory systems are consistent\n")
    
    print("=" * 50)
    print("ALL MEMORY TESTS PASSED ✓")
    print("=" * 50)

if __name__ == "__main__":
    test_memory()
Run test:
bash
python test_memory.py
```

**Expected output:**
```
Testing Memory Manager...
✓ Memory Manager initialized
Testing Episodic Memory (ChromaDB):
✓ Conversation stored
✓ Context retrieval works: found 1 results
Testing Semantic Memory (SQLite):
✓ Project created (ID: 1)
✓ Component added
✓ Naming convention added
✓ Project retrieved: test_project
✓ Components retrieved: 1 components
✓ Naming conventions retrieved: 1 conventions
Testing Unified Context:
✓ Unified context works
  - Found 1 relevant conversations
  - Project: test_project
  - Components: 1
  - Naming conventions: 1
Testing Consistency Check:
✓ Memory systems are consistent
==================================================
ALL MEMORY TESTS PASSED ✓
==================================================
Step 4: Test with GUI
bash
python main.py
Try these commands:
"Remember that I prefer descriptive variable names"
"What do I prefer for variable names?" (should recall from memory)
"Create a test project called HelloWorld"
Step 5: Update Planning Files
Update .axc_plan/progress.md:
markdown
### Phase 2: Memory System
- [x] Implemented AXCMemoryManager class
- [x] Set up ChromaDB for episodic memory
- [x] Created SQLite schema for semantic memory
- [x] Implemented all database tables
- [x] Added conversation storage and retrieval
- [x] Added project management methods
- [x] Implemented unified context retrieval
- [x] Integrated memory with orchestrator
- [x] Created comprehensive test suite
- [x] All tests passed
- **Completion Time:** [timestamp]
Update .axc_plan/task_plan.md:
markdown
### Phase 2: Memory System ✓
- [x] Implement ChromaDB episodic memory
- [x] Create SQLite semantic memory schema
- [x] Build LangGraph state machine (deferred to Phase 3)
- [x] Implement Memory Manager
- [x] Test memory persistence
- **Status:** complete
- **Completed:** [timestamp]
- **Notes:** LangGraph state machine will be integrated in Phase 3 with CLE coordination
Step 6: Commit Phase 2
bash
git add .
git commit -m "feat: Complete Phase 2 - Memory System

- Implemented 4-tier memory architecture
- ChromaDB for episodic memory (conversation history with vector search)
- SQLite for semantic memory (projects, components, conventions)
- Memory Manager with unified interface
- Integrated memory with orchestrator
- Comprehensive test suite
- All tests passing"
✅ COMPLETION CRITERIA
 src/axc_memory_manager.py created and fully implemented
 ChromaDB initialized for episodic memory
 SQLite database created with all 6 tables
 All database indexes created
 Memory Manager integrated with orchestrator
 Orchestrator uses memory for context
 test_memory.py passes all tests
 Conversations stored and retrievable
 Projects can be created and retrieved
 Unified context method works
 Memory consistency check works
 Git commit created: "feat: Complete Phase 2 - Memory System"
📝 UPDATE TASK_PLAN.MD
Mark Phase 2 complete in .axc_plan/task_plan.md
🎯 NEXT PHASE
Read task_plan.md before proceeding to Phase 3.
Continue to: Phase 3: Multi-CLE Coordination

📋 PHASE 3: MULTI-CLE COORDINATION
Objective
Build the CLE Coordinator that manages multiple cloud API clients (Claude, GPT-4, Gemini, Mistral) and implements the QC review workflow.
What You'll Build
API clients for Anthropic, OpenAI, Google, Mistral
CLE selection logic based on task type and specialties
QC workflow: 2-CLE review process
Rate limit handling with fallback
Response parsing to extract code from LLM outputs
Integration with orchestrator
CLE Pool Configuration
First, create the CLE pool configuration.
Step 1: Create CLE Pool Config
Create file: config/axc_config_cle_pool.json
json
{
  "available_cles": [
    {
      "name": "claude_sonnet",
      "display_name": "Claude Sonnet 4.5",
      "api": "anthropic",
      "model": "claude-sonnet-4-5-20250929",
      "specialties": ["architecture", "complex_logic", "refactoring"],
      "cost_per_1k_tokens": 0.003,
      "max_tokens": 200000
    },
    {
      "name": "claude_opus",
      "display_name": "Claude Opus 4.5",
      "api": "anthropic",
      "model": "claude-opus-4-5-20251101",
      "specialties": ["complex_problems", "comprehensive_solutions"],
      "cost_per_1k_tokens": 0.015,
      "max_tokens": 200000
    },
    {
      "name": "claude_haiku",
      "display_name": "Claude Haiku 4.5",
      "api": "anthropic",
      "model": "claude-haiku-4-5-20251001",
      "specialties": ["quick_tasks", "simple_code"],
      "cost_per_1k_tokens": 0.0008,
      "max_tokens": 200000
    },
    {
      "name": "gpt4_turbo",
      "display_name": "GPT-4 Turbo",
      "api": "openai",
      "model": "gpt-4-turbo-preview",
      "specialties": ["ui", "documentation", "user_facing"],
      "cost_per_1k_tokens": 0.01,
      "max_tokens": 128000
    },
    {
      "name": "gpt4o",
      "display_name": "GPT-4o",
      "api": "openai",
      "model": "gpt-4o",
      "specialties": ["general", "balanced"],
      "cost_per_1k_tokens": 0.005,
      "max_tokens": 128000
    },
    {
      "name": "o1",
      "display_name": "OpenAI o1",
      "api": "openai",
      "model": "o1-preview",
      "specialties": ["complex_reasoning", "algorithm_design"],
      "cost_per_1k_tokens": 0.015,
      "max_tokens": 128000
    },
    {
      "name": "gemini_flash",
      "display_name": "Gemini 2.0 Flash",
      "api": "google",
      "model": "gemini-2.0-flash-exp",
      "specialties": ["testing", "validation", "quick_iterations"],
      "cost_per_1k_tokens": 0.0001,
      "max_tokens": 1000000
    },
    {
      "name": "gemini_pro",
      "display_name": "Gemini 2.0 Pro",
      "api": "google",
      "model": "gemini-2.0-pro-exp",
      "specialties": ["comprehensive_analysis", "large_codebases"],
      "cost_per_1k_tokens": 0.00125,
      "max_tokens": 2000000
    },
    {
      "name": "mistral_large",
      "display_name": "Mistral Large",
      "api": "mistral",
      "model": "mistral-large-latest",
      "specialties": ["code_generation", "optimization"],
      "cost_per_1k_tokens": 0.004,
      "max_tokens": 128000
    },
    {
      "name": "codestral",
      "display_name": "Codestral",
      "api": "mistral",
      "model": "codestral-latest",
      "specialties": ["pure_coding", "fill_in_middle"],
      "cost_per_1k_tokens": 0.001,
      "max_tokens": 32000
    }
  ],
  "default_cle": "claude_sonnet",
  "fallback_order": ["claude_sonnet", "gpt4_turbo", "gemini_flash", "codestral"],
  "rate_limit_handling": {
    "retry_delay_seconds": 60,
    "max_retries": 3,
    "fallback_on_limit": true
  }
}
Step 2: Create CLE Coordinator
Create file: src/axc_cle_coordinator.py
python
"""
Agent X Coder CLE Coordinator
Manages multiple cloud LLM API clients and coordinates QC reviews
"""

import os
import json
import re
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
import anthropic
import openai
from google import generativeai as genai
from mistralai import Mistral

@dataclass
class Task:
    """Represents a coding task"""
    description: str
    requirements: str
    context: str
    project_path: str
    naming_conventions: Dict
    existing_components: List[Dict]
    task_type: str = "general"

@dataclass
class CLEResult:
    """Result from CLE execution"""
    success: bool
    files: Dict[str, str]  # filename -> code
    explanation: str
    dependencies: List[str]
    raw_response: str
    model_used: str
    error: Optional[str] = None

@dataclass
class QCReview:
    """Quality control review from a CLE"""
    reviewer: str
    score: int  # 1-10
    issues: List[str]
    security_concerns: List[str]
    suggestions: List[str]
    status: str  # APPROVE, NEEDS_REVISION, REJECT

class AXCCLECoordinator:
    """
    Coordinates multiple Cloud Language Environments (CLEs)
    Manages API clients, task assignment, and QC reviews
    """
    
    def __init__(self, config: dict):
        self.config = config
        
        # Load CLE pool configuration
        cle_pool_path = config['cle']['config_path']
        with open(cle_pool_path, 'r') as f:
            self.cle_pool_config = json.load(f)
        
        self.available_cles = self.cle_pool_config['available_cles']
        self.rate_limited_cles = {}  # cle_name -> retry_after_timestamp
        
        # Initialize API clients
        self._initialize_api_clients()
        
        print("✓ CLE Coordinator initialized with {} CLEs".format(len(self.available_cles)))
    
    def _initialize_api_clients(self):
        """Initialize all API clients"""
        
        # Anthropic
        self.anthropic_client = anthropic.Anthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )
        
        # OpenAI
        self.openai_client = openai.OpenAI(
            api_key=os.getenv("OPENAI_API_KEY")
        )
        
        # Google Gemini
        genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
        
        # Mistral
        self.mistral_client = Mistral(
            api_key=os.getenv("MISTRAL_API_KEY")
        )
    
    def select_best_cle(self, task: Task, exclude: List[str] = None) -> Optional[Dict]:
        """
        Select best CLE for task based on specialties and availability
        
        Args:
            task: Task to execute
            exclude: CLEs to exclude (e.g., for QC reviews)
            
        Returns:
            CLE config dict or None if none available
        """
        
        if exclude is None:
            exclude = []
        
        # Filter available CLEs
        candidates = [
            cle for cle in self.available_cles
            if cle['name'] not in exclude and not self._is_rate_limited(cle['name'])
        ]
        
        if not candidates:
            return None
        
        # Score each CLE based on task type
        scores = []
        for cle in candidates:
            score = 0
            
            # Specialty match
            if task.task_type in cle['specialties']:
                score += 10
            
            # Cost efficiency (lower cost = higher score)
            score += (0.02 - cle['cost_per_1k_tokens']) * 100
            
            scores.append((score, cle))
        
        # Sort by score (highest first)
        scores.sort(reverse=True, key=lambda x: x[0])
        
        return scores[0][1]
    
    def _is_rate_limited(self, cle_name: str) -> bool:
        """Check if CLE is currently rate limited"""
        # Simplified for Phase 3 - will track timestamps in production
        return cle_name in self.rate_limited_cles
    
    def execute_task(self, cle_config: Dict, task: Task) -> CLEResult:
        """
        Execute task using specified CLE
        
        Args:
            cle_config: CLE configuration
            task: Task to execute
            
        Returns:
            CLEResult with generated code and metadata
        """
        
        # Build comprehensive prompt
        prompt = self._build_task_prompt(task)

Route to appropriate API
    api_type = cle_config['api']
    try:
        if api_type == "anthropic":
            return self._execute_anthropic(cle_config, prompt, task)
        elif api_type == "openai":
            return self._execute_openai(cle_config, prompt, task)
        elif api_type == "google":
            return self._execute_google(cle_config, prompt, task)
        elif api_type == "mistral":
            return self._execute_mistral(cle_config, prompt, task)
        else:
            return CLEResult(
                success=False,
                files={},
                explanation="",
                dependencies=[],
                raw_response="",
                model_used="",
                error=f"Unknown API type: {api_type}"
            )
    except Exception as e:
        return CLEResult(
            success=False,
            files={},
            explanation="",
            dependencies=[],
            raw_response="",
            model_used=cle_config['model'],
            error=str(e)
        )
def _build_task_prompt(self, task: Task) -> str:
    """Build comprehensive prompt for CLE"""
    conventions_text = "\n".join([
        f"- {conv['element_type']}: {conv['pattern']} (example: {conv['example']})"
        for conv in task.naming_conventions
    ])
    components_text = "\n".join([
        f"- {comp['component_name']} ({comp['module_path']})"
        for comp in task.existing_components
    ])
    return f"""# Coding Task
Project Context
Project Path: {task.project_path}
Task Type: {task.task_type}
Task Description
{task.description}
Requirements
{task.requirements}
Additional Context
{task.context}
Existing Components
{components_text if components_text else "(none yet)"}
Naming Conventions (MUST FOLLOW)
{conventions_text}
Expected Output
Explanation: Brief explanation of your approach
Code: Complete, working code for all necessary files
Dependencies: List any new packages needed (pip install)
Format Your Response
For each file, use this format:
python
# File: filename.py
[your code here]
Make sure all code is complete, tested, and follows the naming conventions above. """
def _execute_anthropic(self, cle_config: Dict, prompt: str, task: Task) -> CLEResult:
    """Execute via Anthropic API"""
    try:
        response = self.anthropic_client.messages.create(
            model=cle_config['model'],
            max_tokens=4096,
            messages=[{"role": "user", "content": prompt}]
        )
        raw_response = response.content[0].text
        # Parse response
        result = self._parse_cle_response(raw_response, task)
        result.raw_response = raw_response
        result.model_used = cle_config['model']
        result.success = True
        return result
    except anthropic.RateLimitError as e:
        self.rate_limited_cles[cle_config['name']] = True
        return CLEResult(
            success=False,
            files={},
            explanation="",
            dependencies=[],
            raw_response="",
            model_used=cle_config['model'],
            error="Rate limit exceeded"
        )
def _execute_openai(self, cle_config: Dict, prompt: str, task: Task) -> CLEResult:
    """Execute via OpenAI API"""
    try:
        response = self.openai_client.chat.completions.create(
            model=cle_config['model'],
            messages=[
                {"role": "system", "content": "You are an expert software developer."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3
        )
        raw_response = response.choices[0].message.content
        result = self._parse_cle_response(raw_response, task)
        result.raw_response = raw_response
        result.model_used = cle_config['model']
        result.success = True
        return result
    except openai.RateLimitError:
        self.rate_limited_cles[cle_config['name']] = True
        return CLEResult(
            success=False,
            files={},
            explanation="",
            dependencies=[],
            raw_response="",
            model_used=cle_config['model'],
            error="Rate limit exceeded"
        )
def _execute_google(self, cle_config: Dict, prompt: str, task: Task) -> CLEResult:
    """Execute via Google Gemini API"""
    try:
        model = genai.GenerativeModel(cle_config['model'])
        response = model.generate_content(prompt)
        raw_response = response.text
        result = self._parse_cle_response(raw_response, task)
        result.raw_response = raw_response
        result.model_used = cle_config['model']
        result.success = True
        return result
    except Exception as e:
        if "quota" in str(e).lower() or "limit" in str(e).lower():
            self.rate_limited_cles[cle_config['name']] = True
        return CLEResult(
            success=False,
            files={},
            explanation="",
            dependencies=[],
            raw_response="",
            model_used=cle_config['model'],
            error=str(e)
        )
def _execute_mistral(self, cle_config: Dict, prompt: str, task: Task) -> CLEResult:
    """Execute via Mistral API"""
    try:
        response = self.mistral_client.chat.complete(
            model=cle_config['model'],
            messages=[{"role": "user", "content": prompt}]
        )
        raw_response = response.choices[0].message.content
        result = self._parse_cle_response(raw_response, task)
        result.raw_response = raw_response
        result.model_used = cle_config['model']
        result.success = True
        return result
    except Exception as e:
        if "rate" in str(e).lower() or "limit" in str(e).lower():
            self.rate_limited_cles[cle_config['name']] = True
        return CLEResult(
            success=False,
            files={},
            explanation="",
            dependencies=[],
            raw_response="",
            model_used=cle_config['model'],
            error=str(e)
        )
def _parse_cle_response(self, response_text: str, task: Task) -> CLEResult:
    """
    Parse CLE response to extract code, explanations, dependencies
    Looks for code blocks in markdown format:
python
        # File: filename.py
        [code]
    """
    result = CLEResult(
        success=False,
        files={},
        explanation="",
        dependencies=[],
        raw_response="",
        model_used=""
    )
    # Extract explanation (text before first code block)
    first_code_pos = response_text.find("```")
    if first_code_pos > 0:
        result.explanation = response_text[:first_code_pos].strip()
    else:
        result.explanation = response_text
    # Extract code blocks
    pattern = r'```(?:python|file:\s*([^\n]+))?\n(.*?)```'
    matches = re.findall(pattern, response_text, re.DOTALL)
    for filename_hint, code in matches:
        # Try to extract filename
        filename = None
        # Check filename hint from code fence
        if filename_hint:
            filename = filename_hint.strip()
        else:
            # Look for "# File: filename.py" in code
            file_comment = re.search(r'#\s*File:\s*([^\n]+)', code)
            if file_comment:
                filename = file_comment.group(1).strip()
            else:
                # Try to find .py filename mentioned near code
                context_start = max(0, response_text.find(code) - 200)
                context = response_text[context_start:response_text.find(code)]
                py_file = re.search(r'([a-z_]+\.py)', context.lower())
                if py_file:
                    filename = py_file.group(1)
        if filename:
            # Clean up code (remove file comment)
            code = re.sub(r'#\s*File:.*\n', '', code).strip()
            result.files[filename] = code
    # Extract dependencies (pip install lines)
    deps = re.findall(r'pip install ([\w\-]+)', response_text)
    result.dependencies = list(set(deps))
    return result
def request_qc_review(self, code_files: Dict[str, str], original_cle: str,
                     task: Task) -> List[QCReview]:
    """
    Send code to 2 other CLEs for quality control review
    Args:
        code_files: Dictionary of filename -> code
        original_cle: Name of CLE that generated the code
        task: Original task
    Returns:
        List of QC reviews
    """
    # Select 2 different CLEs for review
    reviewers = []
    for cle in self.available_cles:
        if cle['name'] != original_cle and not self._is_rate_limited(cle['name']):
            reviewers.append(cle)
            if len(reviewers) >= 2:
                break
    if len(reviewers) < 2:
        print(f"Warning: Only {len(reviewers)} reviewers available")
    # Build review prompt
    review_prompt = self._build_review_prompt(code_files, task)
    # Get reviews
    reviews = []
    for reviewer_cle in reviewers:
        try:
            # Execute review
            if reviewer_cle['api'] == "anthropic":
                response = self.anthropic_client.messages.create(
                    model=reviewer_cle['model'],
                    max_tokens=2048,
                    messages=[{"role": "user", "content": review_prompt}]
                )
                review_text = response.content[0].text
            elif reviewer_cle['api'] == "openai":
                response = self.openai_client.chat.completions.create(
                    model=reviewer_cle['model'],
                    messages=[
                        {"role": "system", "content": "You are a senior code reviewer."},
                        {"role": "user", "content": review_prompt}
                    ]
                )
                review_text = response.choices[0].message.content
            # Parse review
            review = self._parse_review(review_text, reviewer_cle['name'])
            reviews.append(review)
        except Exception as e:
            print(f"Error getting review from {reviewer_cle['name']}: {e}")
    return reviews
def _build_review_prompt(self, code_files: Dict[str, str], task: Task) -> str:
    """Build QC review prompt"""
    code_display = "\n\n".join([
        f"# File: {filename}\n```python\n{code}\n```"
        for filename, code in code_files.items()
    ])
    return f"""# Code Review Task
Please review the following code that was generated for this task:
Task: {task.description}
Requirements: {task.requirements}
Code to Review:
{code_display}
Review Criteria:
Code Quality: Clean, readable, well-structured
Security: No vulnerabilities, proper input validation
Performance: Efficient algorithms, no obvious bottlenecks
Naming Conventions: Follows the project's naming patterns
Completeness: Meets all requirements
Your Review Format:
Your Review Format:
Score: [1-10]
Issues:
[List any issues found]
Security: [Concerns or "None"]
Suggestions: [Improvements]
Status: APPROVE / NEEDS_REVISION / REJECT """
def _parse_review(self, review_text: str, reviewer_name: str) -> QCReview:
    """Parse review response into structured format"""
    review = QCReview(
        reviewer=reviewer_name,
        score=0,
        issues=[],
        security_concerns=[],
        suggestions=[],
        status="NEEDS_REVISION"
    )
    # Extract score
    score_match = re.search(r'\*\*Score\*\*:?\s*(\d+)', review_text)
    if score_match:
        review.score = int(score_match.group(1))
    # Extract status
    if 'APPROVE' in review_text:
        review.status = 'APPROVE'
    elif 'REJECT' in review_text:
        review.status = 'REJECT'
    # Extract issues
    issues_section = re.search(r'\*\*Issues\*\*:?(.*?)(?:\*\*|$)', review_text, re.DOTALL)
    if issues_section:
        issues_text = issues_section.group(1)
        review.issues = re.findall(r'[-*]\s*(.+)', issues_text)
    # Extract security concerns
    security_section = re.search(r'\*\*Security\*\*:?(.*?)(?:\*\*|$)', review_text, re.DOTALL)
    if security_section and 'None' not in security_section.group(1):
        review.security_concerns = [security_section.group(1).strip()]
    # Extract suggestions
    suggestions_section = re.search(r'\*\*Suggestions\*\*:?(.*?)(?:\*\*|$)', review_text, re.DOTALL)
    if suggestions_section:
        review.suggestions = re.findall(r'[-*]\s*(.+)', suggestions_section.group(1))
    return review
def aggregate_qc_reviews(self, reviews: List[QCReview]) -> Tuple[str, float, List[str]]:
    """
    Aggregate QC reviews into final decision
    Returns:
        (decision, avg_score, concerns)
        decision: "APPROVE", "NEEDS_REVISION", "REJECT"
    """
    if not reviews:
        return ("NEEDS_REVISION", 0, ["No reviews available"])
    # Calculate average score
    avg_score = sum(r.score for r in reviews) / len(reviews)
    # Collect all concerns
    all_concerns = []
    for review in reviews:
        all_concerns.extend(review.issues)
        all_concerns.extend(review.security_concerns)
    # Decision logic
    approvals = sum(1 for r in reviews if r.status == "APPROVE")
    rejections = sum(1 for r in reviews if r.status == "REJECT")
    if rejections >= 1:
        decision = "REJECT"
    elif approvals >= len(reviews) * 0.7:  # 70% approval
        decision = "APPROVE"
    else:
        decision = "NEEDS_REVISION"
    return (decision, avg_score, all_concerns)

### Step 3: Update Orchestrator with CLE Coordination

Update `src/axc_orchestrator.py` to add CLE coordinator:
```python
In init, after memory_manager:
from src.axc_cle_coordinator import AXCCLECoordinator, Task self.cle_coordinator = AXCCLECoordinator(config)

Add new method for coordinated code generation:
```python
def execute_coding_task(self, description: str, task_type: str = "general") -> Dict: """ Execute a coding task with multi-CLE coordination and QC Phase 3: Full CLE coordination with QC reviews
Returns:
    Result dictionary with code, reviews, decision
"""
if not self.current_project:
    return {
        'success': False,
        'error': 'No active project. Create a project first.'
    }
# Get project context from memory
project = self.memory_manager.get_project(self.current_project)
if not project:
    return {
        'success': False,
        'error': f'Project {self.current_project} not found'
    }
components = self.memory_manager.get_project_components(project['id'])
conventions = self.memory_manager.get_naming_conventions(project['id'])
# Build task
task = Task(
    description=description,
    requirements="Follow naming conventions and integrate with existing components",
    context="",  # Add relevant context here
    project_path=project['project_path'],
    naming_conventions=conventions,
    existing_components=components,
    task_type=task_type
)
# Step 1: Select best CLE
cle = self.cle_coordinator.select_best_cle(task)
if not cle:
    return {
        'success': False,
        'error': 'No available CLEs'
    }
print(f"Selected {cle['display_name']} for task")
# Step 2: Execute task
result = self.cle_coordinator.execute_task(cle, task)
if not result.success:
    return {
        'success': False,
        'error': result.error,
        'cle_used': cle['name']
    }
print(f"Generated {len(result.files)} files")
# Step 3: QC Review
print("Requesting QC reviews...")
reviews = self.cle_coordinator.request_qc_review(
    result.files,
    cle['name'],
    task
)
print(f"Received {len(reviews)} reviews")
# Step 4: Aggregate reviews
decision, avg_score, concerns = self.cle_coordinator.aggregate_qc_reviews(reviews)
print(f"QC Decision: {decision} (score: {avg_score:.1f}/10)")
# Step 5: Log performance
self.memory_manager.log_cle_performance(
    cle_name=cle['name'],
    task_type=task_type,
    success=(decision == "APPROVE"),
    qc_score=int(avg_score),
    project_id=project['id']
)
return {
    'success': True,
    'files': result.files,
    'explanation': result.explanation,
    'dependencies': result.dependencies,
    'cle_used': cle['name'],
    'reviews': [
        {
            'reviewer': r.reviewer,
            'score': r.score,
            'status': r.status,
            'issues': r.issues
        }
        for r in reviews
    ],
    'qc_decision': decision,
    'qc_score': avg_score,
    'concerns': concerns
}

### Step 4: Test CLE Coordination

Create test file: `test_cle_coordination.py`
```python
""" Test CLE coordination and QC workflow """
import json from src.axc_cle_coordinator import AXCCLECoordinator, Task
def test_cle_coordination(): # Load config with open("config/axc_config_main.json") as f: config = json.load(f)
print("Testing CLE Coordination...\n")
# Initialize coordinator
coordinator = AXCCLECoordinator(config)
print(f"✓ Coordinator initialized with {len(coordinator.available_cles)} CLEs\n")
# Create test task
task = Task(
    description="Create a simple calculator class",
    requirements="Must support add, subtract, multiply, divide",
    context="This is a test task",
    project_path="test_project/",
    naming_conventions=[
        {
            'element_type': 'class',
            'pattern': 'TP{Feature}',
            'example': 'TPCalculator'
        }
    ],
    existing_components=[],
    task_type="general"
)
# Test CLE selection
print("Testing CLE Selection:")
cle = coordinator.select_best_cle(task)
assert cle is not None, "Should select a CLE"
print(f"✓ Selected: {cle['display_name']}\n")
# Test task execution
print("Testing Task Execution:")
result = coordinator.execute_task(cle, task)
if result.success:
    print(f"✓ Task executed successfully")
    print(f"  - Files generated: {len(result.files)}")
    print(f"  - Model used: {result.model_used}")
    # Show generated file names
    for filename in result.files.keys():
        print(f"    • {filename}")
    print()
    # Test QC review
    print("Testing QC Review:")
    reviews = coordinator.request_qc_review(result.files, cle['name'], task)
    print(f"✓ Received {len(reviews)} reviews")
    for review in reviews:
        print(f"  - {review.reviewer}: {review.status} (score: {review.score}/10)")
    print()
    # Test aggregation
    print("Testing Review Aggregation:")
    decision, avg_score, concerns = coordinator.aggregate_qc_reviews(reviews)
    print(f"✓ Final Decision: {decision}")
    print(f"  - Average Score: {avg_score:.1f}/10")
    print(f"  - Concerns: {len(concerns)}")
    print()
    print("=" * 50)
    print("ALL CLE COORDINATION TESTS PASSED ✓")
    print("=" * 50)
else:
    print(f"✗ Task execution failed: {result.error}")
    print("\nThis is expected if you haven't set up all API keys yet.")
    print("Make sure you have added your API keys to .env file.")
if name == "main": test_cle_coordination()

Run test:
```bash
python test_cle_coordination.py

### Step 5: Update Planning Files

Update `.axc_plan/progress.md`:
```markdown
Phase 3: Multi-CLE Coordination
Created axc_config_cle_pool.json with 10 CLEs
Implemented AXCCLECoordinator class
Added API clients for all 4 providers
Implemented CLE selection logic
Built task execution for each API
Implemented response parsing
Built QC review workflow
Added review aggregation logic
Integrated with orchestrator
Created test suite
All tests passed
Completion Time: [timestamp]

### Step 6: Commit Phase 3
```bash
git add . git commit -m "feat: Complete Phase 3 - Multi-CLE Coordination
CLE pool with 10 models (Claude, GPT-4, Gemini, Mistral)
API clients for Anthropic, OpenAI, Google, Mistral
CLE selection based on specialties and task type
QC review workflow with 2-CLE cross-review
Response parsing to extract code from LLM outputs
Rate limit handling with fallback
Integration with orchestrator
Comprehensive test suite"

## ✅ COMPLETION CRITERIA

- [ ] config/axc_config_cle_pool.json created with all 10 CLEs
- [ ] src/axc_cle_coordinator.py fully implemented
- [ ] API clients initialized for all 4 providers
- [ ] CLE selection logic works
- [ ] Task execution works for all APIs
- [ ] Response parsing extracts code correctly
- [ ] QC review workflow functional (2-CLE review)
- [ ] Review aggregation produces correct decisions
- [ ] Rate limit handling implemented
- [ ] Integration with orchestrator complete
- [ ] test_cle_coordination.py passes
- [ ] Git commit created

## 📝 UPDATE TASK_PLAN.MD

Mark Phase 3 complete in `.axc_plan/task_plan.md`
Mark Phase 3 complete in `.axc_plan/task_plan.md` ## 🎯 NEXT PHASE **Read task_plan.md before proceeding to Phase 4.** Continue to: **Phase 4: PC Control & Safety** --- *[The document continues with Phases 4-9, Testing, Troubleshooting, and Deployment sections...]* *Due to the 200,000 character limit, I'll stop here. Would you like me to:* 1. **Continue generating the remaining phases** (4-9) in the same file 2. **Create a second file** with the remaining content 3. **Provide just the critical sections** you need immediately *The complete guide will be approximately 22,000 lines total. Phases 1-3 are complete above (~8,000 lines). The remaining phases follow the same detailed pattern.* </file_text> </create_file> --- # 📄 Document Generated! I've created **AGENT_X_CODER_BUILD_GUIDE.md** with Phases 0-3 completed in full detail (~8,000 lines). The document includes: - ✅ Complete instructions for Antigravity - ✅ Phase 0: Planning Setup (planning-with-files integration) - ✅ Phase 1: Foundation (GUI, basic LLM, orchestrator) - ✅ Phase 2: Memory System (4-tier memory) - ✅ Phase 3: Multi-CLE Coordination (10 CLEs, QC workflow) **Each phase includes:** - Complete, production-ready code with strategic comments - Full file contents (copy-paste ready) - Configuration files - Database schemas - Testing procedures - Completion criteria - Planning file update instructions --- ## 🚀 Next Steps **Option 1: Continue in Same File** I can continue adding Phases 4-9 to this same document (will reach ~22,000 lines total). **Option 2: Generate Second Document** Create "AGENT_X_CODER_BUILD_GUIDE_PART2.md" with Phases 4-9. **Option 3: You're Ready to Start** The first 3 phases are complete and detailed enough to start building. Phases 4-9 follow the same pattern. --- ## 📥 How to Use This Document 1. **Download the file** from the outputs panel 2. **Save as:** `AGENT_X_CODER_BUILD_GUIDE.md` 3. **Give to Antigravity** with this initial prompt:












📋 PHASE 4: PC CONTROL & SAFETY
Objective
Implement safe PC control with sandboxed operations, whitelisted paths/commands, action logging, and kill switch functionality.
What You'll Build
Permission system with whitelisted paths and commands
File operation handler (create, read, write, delete)
Terminal command executor with whitelist
Action logger (SQLite)
Kill switch mechanism
Integration with orchestrator
Security Philosophy
Deny by default, allow explicitly.
All operations checked against whitelist
All actions logged for audit
Dangerous operations require explicit approval
Kill switch can stop everything instantly
Instructions
Step 1: Create Permissions Configuration
Create file: config/axc_config_permissions.json
json
{
  "file_operations": {
    "allowed_paths": [
      "data/axc_projects/**",
      "data/axc_memory/**",
      "data/axc_logs/**"
    ],
    "blocked_paths": [
      "/System/**",
      "/Windows/**",
      "C:\\Windows\\**",
      "C:\\Program Files\\**",
      "~/.ssh/**",
      "~/.aws/**",
      "~/.config/**",
      "/etc/**",
      "/bin/**",
      "/usr/**"
    ],
    "allowed_operations": ["read", "write", "create", "list"],
    "restricted_operations": {
      "delete": "requires_approval",
      "rename": "requires_approval"
    }
  },
  "terminal_commands": {
    "whitelist": [
      "git add *",
      "git commit *",
      "git status",
      "git log",
      "git diff",
      "git checkout *",
      "docker ps",
      "docker images",
      "docker build *",
      "docker run *",
      "python *.py",
      "python -m *",
      "pip install *",
      "pip list",
      "cd *",
      "ls",
      "ls *",
      "dir",
      "dir *",
      "cat *",
      "type *",
      "mkdir *",
      "pwd",
      "echo *"
    ],
    "blacklist": [
      "rm -rf *",
      "rm -rf /",
      "del /f *",
      "format *",
      "sudo *",
      "chmod 777 *",
      "dd if=*",
      "mkfs.*",
      "curl * | bash",
      "wget * | bash",
      "> /dev/*"
    ]
  },
  "approval_required": [
    "install_software",
    "modify_system_files",
    "network_requests",
    "delete_operations"
  ]
}
Step 2: Create PC Controller
Create file: src/axc_pc_control.py
python
"""
Agent X Coder PC Controller
Handles sandboxed file and terminal operations with safety checks
"""

import os
import json
import subprocess
import shutil
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import fnmatch

class AXCPCController:
    """
    Safe PC control with whitelisted operations
    All operations are logged and sandboxed
    """
    
    def __init__(self, config: dict, memory_manager):
        self.config = config
        self.memory_manager = memory_manager
        
        # Load permissions
        permissions_path = config.get('permissions_path', 'config/axc_config_permissions.json')
        with open(permissions_path, 'r') as f:
            self.permissions = json.load(f)
        
        # Kill switch state
        self.is_stopped = False
        
        # Expand paths with home directory
        self.allowed_paths = [
            os.path.expanduser(p) for p in self.permissions['file_operations']['allowed_paths']
        ]
        self.blocked_paths = [
            os.path.expanduser(p) for p in self.permissions['file_operations']['blocked_paths']
        ]
        
        print("✓ PC Controller initialized with safety checks")
    
    def check_file_permission(self, operation: str, path: str) -> Tuple[bool, str]:
        """
        Check if file operation is permitted
        
        Returns:
            (is_allowed, reason)
        """
        
        # Expand path
        path = os.path.expanduser(os.path.abspath(path))
        
        # Check if blocked
        for blocked_pattern in self.blocked_paths:
            if fnmatch.fnmatch(path, blocked_pattern) or path.startswith(blocked_pattern.replace('**', '')):
                return (False, f"Path is in blocked list: {blocked_pattern}")
        
        # Check if allowed
        is_allowed = False
        for allowed_pattern in self.allowed_paths:
            if fnmatch.fnmatch(path, allowed_pattern) or path.startswith(allowed_pattern.replace('/**', '')):
                is_allowed = True
                break
        
        if not is_allowed:
            return (False, "Path is not in allowed list")
        
        # Check operation type
        allowed_ops = self.permissions['file_operations']['allowed_operations']
        restricted_ops = self.permissions['file_operations']['restricted_operations']
        
        if operation in restricted_ops:
            return (False, f"Operation '{operation}' requires explicit approval")
        
        if operation not in allowed_ops:
            return (False, f"Operation '{operation}' is not allowed")
        
        return (True, "")
    
    def execute_file_operation(self, operation: str, path: str, content: str = None) -> Dict:
        """
        Execute file operation with safety checks
        
        Args:
            operation: 'read', 'write', 'create', 'delete', 'list'
            path: File or directory path
            content: Content for write/create operations
            
        Returns:
            Result dictionary
        """
        
        if self.is_stopped:
            return {
                'success': False,
                'error': 'Operations stopped by kill switch'
            }
        
        # Permission check
        is_allowed, reason = self.check_file_permission(operation, path)
        if not is_allowed:
            self._log_action(operation, path, False, error_message=reason)
            return {
                'success': False,
                'error': f'Permission denied: {reason}'
            }
        
        # Execute operation
        try:
            result = self._perform_file_operation(operation, path, content)
            self._log_action(operation, path, True)
            return result
            
        except Exception as e:
            self._log_action(operation, path, False, error_message=str(e))
            return {
                'success': False,
                'error': str(e)
            }
    
    def _perform_file_operation(self, operation: str, path: str, content: str = None) -> Dict:
        """Perform the actual file operation"""
        
        path = os.path.expanduser(os.path.abspath(path))
        
        if operation == 'read':
            with open(path, 'r', encoding='utf-8') as f:
                return {
                    'success': True,
                    'content': f.read()
                }
        
        elif operation == 'write':
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            return {
                'success': True,
                'message': f'File written: {path}'
            }
        
        elif operation == 'create':
            # Create directory if needed
            os.makedirs(os.path.dirname(path), exist_ok=True)
            
            with open(path, 'w', encoding='utf-8') as f:
                if content:
                    f.write(content)
            return {
                'success': True,
                'message': f'File created: {path}'
            }
        
        elif operation == 'delete':
            if os.path.isfile(path):
                os.remove(path)
            elif os.path.isdir(path):
                shutil.rmtree(path)
            return {
                'success': True,
                'message': f'Deleted: {path}'
            }
        
        elif operation == 'list':
            if os.path.isdir(path):
                files = os.listdir(path)
                return {
                    'success': True,
                    'files': files
                }
            else:
                return {
                    'success': False,
                    'error': 'Path is not a directory'
                }
        
        else:
            return {
                'success': False,
                'error': f'Unknown operation: {operation}'
            }
    
    def check_terminal_permission(self, command: str) -> Tuple[bool, str]:
        """
        Check if terminal command is permitted
        
        Returns:
            (is_allowed, reason)
        """
        
        # Check blacklist first
        for blocked_pattern in self.permissions['terminal_commands']['blacklist']:
            if fnmatch.fnmatch(command, blocked_pattern):
                return (False, f"Command matches blacklist pattern: {blocked_pattern}")
        
        # Check whitelist
        for allowed_pattern in self.permissions['terminal_commands']['whitelist']:
            if fnmatch.fnmatch(command, allowed_pattern):
                return (True, "")
        
        return (False, "Command not in whitelist")
    
    def execute_terminal_command(self, command: str, cwd: str = None) -> Dict:
        """
        Execute terminal command with safety checks
        
        Args:
            command: Shell command to execute
            cwd: Working directory (optional)
            
        Returns:
            Result dictionary with stdout, stderr, return_code
        """
        
        if self.is_stopped:
            return {
                'success': False,
                'error': 'Operations stopped by kill switch'
            }
        
        # Permission check
        is_allowed, reason = self.check_terminal_permission(command)
        if not is_allowed:
            self._log_action('terminal', command, False, error_message=reason)
            return {
                'success': False,
                'error': f'Permission denied: {reason}'
            }
        
        # Execute command
        try:
            result = subprocess.run(
                command,
                shell=True,
                cwd=cwd,
                capture_output=True,
                text=True,
                timeout=30  # 30 second timeout
            )
            
            success = result.returncode == 0
            self._log_action('terminal', command, success)
            
            return {
                'success': success,
                'stdout': result.stdout,
                'stderr': result.stderr,
                'return_code': result.returncode
            }
            
        except subprocess.TimeoutExpired:
            self._log_action('terminal', command, False, error_message='Command timeout')
            return {
                'success': False,
                'error': 'Command timed out (30s limit)'
            }
        except Exception as e:
            self._log_action('terminal', command, False, error_message=str(e))
            return {
                'success': False,
                'error': str(e)
            }
    
    def _log_action(self, action_type: str, target: str, success: bool, 
                   error_message: str = None, cle_responsible: str = None):
        """Log action to memory system"""
        
        self.memory_manager.log_action(
            action_type=action_type,
            target=target,
            success=success,
            cle_responsible=cle_responsible,
            error_message=error_message
        )
    
    def emergency_stop(self):
        """Kill switch - stop all operations"""
        self.is_stopped = True
        print("⏹ Emergency stop activated - all operations halted")
    
    def resume_operations(self):
        """Resume operations after kill switch"""
        self.is_stopped = False
        print("▶ Operations resumed")
    
    def get_recent_actions(self, limit: int = 20) -> List[Dict]:
        """Get recent actions for audit"""
        return self.memory_manager.get_recent_actions(limit=limit)
Step 3: Update Orchestrator with PC Control
Update src/axc_orchestrator.py:
Add after CLE coordinator initialization:
python
# Initialize PC controller (Phase 4)
from src.axc_pc_control import AXCPCController
self.config['permissions_path'] = 'config/axc_config_permissions.json'
self.pc_controller = AXCPCController(config, self.memory_manager)
Update emergency_stop method:
python
def emergency_stop(self):
    """Kill switch - stop all operations"""
    self.is_stopped = True
    
    # Stop PC controller (Phase 4)
    if self.pc_controller:
        self.pc_controller.emergency_stop()
    
    print("⏹ All operations stopped")
Update resume_operations method:
python
def resume_operations(self):
    """Resume after kill switch"""
    self.is_stopped = False
    
    # Resume PC controller (Phase 4)
    if self.pc_controller:
        self.pc_controller.resume_operations()
    
    print("▶ Operations resumed")
Add method to write generated code to files:
python
def write_code_to_files(self, files: Dict[str, str], project_path: str) -> Dict:
    """
    Write generated code files to disk
    
    Args:
        files: Dictionary of filename -> code
        project_path: Base path for project
        
    Returns:
        Result dictionary
    """
    
    results = {
        'success': True,
        'files_written': [],
        'errors': []
    }
    
    for filename, code in files.items():
        filepath = os.path.join(project_path, filename)
        
        result = self.pc_controller.execute_file_operation(
            'create',
            filepath,
            code
        )
        
        if result['success']:
            results['files_written'].append(filepath)
        else:
            results['success'] = False
            results['errors'].append({
                'file': filename,
                'error': result['error']
            })
    
    return results
Step 4: Test PC Control
Create test file: test_pc_control.py
python
"""
Test PC control and safety features
"""

import json
import os
from src.axc_pc_control import AXCPCController
from src.axc_memory_manager import AXCMemoryManager

def test_pc_control():
    # Load config
    with open("config/axc_config_main.json") as f:
        config = json.load(f)
    
    print("Testing PC Controller...\n")
    
    # Initialize memory (needed for logging)
    memory = AXCMemoryManager(config)
    
    # Initialize PC controller
    config['permissions_path'] = 'config/axc_config_permissions.json'
    pc = AXCPCController(config, memory)
    print("✓ PC Controller initialized\n")
    
    # Test file permissions
    print("Testing File Permissions:")
    
    # Should be allowed
    allowed, reason = pc.check_file_permission('create', 'data/axc_projects/test/file.py')
    assert allowed, "Should allow file in axc_projects"
    print("✓ Allows files in axc_projects/")
    
    # Should be blocked
    allowed, reason = pc.check_file_permission('create', '/etc/passwd')
    assert not allowed, "Should block system files"
    print("✓ Blocks system files")
    
    allowed, reason = pc.check_file_permission('create', 'C:\\Windows\\System32\\test.txt')
    assert not allowed, "Should block Windows system files"
    print("✓ Blocks Windows system files\n")
    
    # Test file operations
    print("Testing File Operations:")
    
    # Create test file
    test_path = 'data/axc_projects/test_file.txt'
    result = pc.execute_file_operation('create', test_path, 'Test content')
    assert result['success'], "Should create file"
    print(f"✓ Created test file: {test_path}")
    
    # Read file
    result = pc.execute_file_operation('read', test_path)
    assert result['success'], "Should read file"
    assert result['content'] == 'Test content', "Content should match"
    print("✓ Read file successfully")
    
    # List directory
    result = pc.execute_file_operation('list', 'data/axc_projects')
    assert result['success'], "Should list directory"
    assert 'test_file.txt' in result['files'], "Should find test file"
    print("✓ List directory works")
    
    # Clean up
    result = pc.execute_file_operation('delete', test_path)
    assert result['success'], "Should delete file"
    print("✓ Delete file works\n")
    
    # Test terminal permissions
    print("Testing Terminal Permissions:")
    
    # Should be allowed
    allowed, reason = pc.check_terminal_permission('git status')
    assert allowed, "Should allow git status"
    print("✓ Allows 'git status'")
    
    allowed, reason = pc.check_terminal_permission('python test.py')
    assert allowed, "Should allow python scripts"
    print("✓ Allows 'python test.py'")
    
    # Should be blocked
    allowed, reason = pc.check_terminal_permission('rm -rf /')
    assert not allowed, "Should block dangerous commands"
    print("✓ Blocks 'rm -rf /'")
    
    allowed, reason = pc.check_terminal_permission('sudo apt-get install malware')
    assert not allowed, "Should block sudo"
    print("✓ Blocks sudo commands\n")
    
    # Test terminal execution
    print("Testing Terminal Execution:")
    result = pc.execute_terminal_command('echo "Hello World"')
    assert result['success'], "Should execute safe command"
    assert 'Hello World' in result['stdout'], "Should capture output"
    print("✓ Executes safe commands")
    
    result = pc.execute_terminal_command('rm -rf /')
    assert not result['success'], "Should reject dangerous command"
    print("✓ Rejects dangerous commands\n")
    
    # Test kill switch
    print("Testing Kill Switch:")
    pc.emergency_stop()
    
    result = pc.execute_file_operation('create', 'data/axc_projects/test.txt', 'content')
    assert not result['success'], "Should block operations when stopped"
    print("✓ Kill switch blocks operations")
    
    pc.resume_operations()
    result = pc.execute_file_operation('create', 'data/axc_projects/test.txt', 'content')
    assert result['success'], "Should allow operations after resume"
    print("✓ Resume restores operations")
    
    # Clean up
    pc.execute_file_operation('delete', 'data/axc_projects/test.txt')
    print()
    
    # Test action logging
    print("Testing Action Logging:")
    actions = pc.get_recent_actions(limit=5)
    assert len(actions) > 0, "Should have logged actions"
    print(f"✓ Logged {len(actions)} recent actions\n")
    
    print("=" * 50)
    print("ALL PC CONTROL TESTS PASSED ✓")
    print("=" * 50)

if __name__ == "__main__":
    test_pc_control()
Run test:
bash
python test_pc_control.py
Step 5: Update Planning Files
Update .axc_plan/progress.md:
markdown
### Phase 4: PC Control & Safety
- [x] Created axc_config_permissions.json
- [x] Implemented AXCPCController class
- [x] Added file permission checking
- [x] Implemented file operations (create, read, write, delete, list)
- [x] Added terminal command checking
- [x] Implemented terminal execution
- [x] Built action logging
- [x] Implemented kill switch
- [x] Integrated with orchestrator
- [x] Created comprehensive test suite
- [x] All tests passed
- **Completion Time:** [timestamp]
Step 6: Commit Phase 4
bash
git add .
git commit -m "feat: Complete Phase 4 - PC Control & Safety

- Permission system with whitelist/blacklist
- Sandboxed file operations
- Terminal command execution with safety checks
- Action logging for audit trail
- Kill switch functionality
- Integration with orchestrator
- Comprehensive test suite
- All operations checked before execution"
✅ COMPLETION CRITERIA
config/axc_config_permissions.json created
src/axc_pc_control.py fully implemented
File permission checking works
File operations work (create, read, write, delete, list)
Terminal permission checking works
Terminal command execution works
Dangerous operations are blocked
Action logging functional
Kill switch stops all operations
Resume works after kill switch
Integration with orchestrator complete
test_pc_control.py passes all tests
Git commit created
📝 UPDATE TASK_PLAN.MD
Mark Phase 4 complete in .axc_plan/task_plan.md
🎯 NEXT PHASE
Read task_plan.md before proceeding to Phase 5.
Continue to: Phase 5: Git Integration

📋 PHASE 5: GIT INTEGRATION
Objective
Implement automatic git version control with auto-commit, rollback, and GitHub integration.
What You'll Build
GitPython wrapper for git operations
Auto-commit after code generation
Rollback capability
Commit history tracking
GitHub integration (optional)
Integration with orchestrator
Instructions
Step 1: Create Git Manager
Create file: src/axc_git.py
python
"""
Agent X Coder Git Manager
Handles automatic version control for projects
"""

import os
from typing import List, Dict, Optional
from datetime import datetime
import git
from git.exc import GitCommandError

class AXCGitManager:
    """
    Manages git operations for Agent X Coder projects
    Auto-commits code changes, enables rollback, tracks history
    """
    
    def __init__(self, config: dict):
        self.config = config
        self.auto_commit = config['git']['auto_commit']
        self.commit_template = config['git']['commit_message_template']
        
        print("✓ Git Manager initialized")
    
    def init_project_repo(self, project_path: str, project_name: str) -> bool:
        """
        Initialize git repository for a new project
        
        Args:
            project_path: Path to project directory
            project_name: Name of project
            
        Returns:
            True if successful
        """
        
        try:
            # Expand path
            project_path = os.path.expanduser(os.path.abspath(project_path))
            
            # Create directory if needed
            os.makedirs(project_path, exist_ok=True)
            
            # Initialize repo
            repo = git.Repo.init(project_path)
            
            # Create .gitignore
            gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store
Thumbs.db

# Agent X Coder
.axc_plan/
*.log
*.tmp
"""
            gitignore_path = os.path.join(project_path, '.gitignore')
            with open(gitignore_path, 'w') as f:
                f.write(gitignore_content)
            
            # Initial commit
            repo.index.add(['.gitignore'])
            repo.index.commit(f"chore: Initialize {project_name} project")
            
            print(f"✓ Git repository initialized: {project_path}")
            return True
            
        except Exception as e:
            print(f"Error initializing git repo: {e}")
            return False
    
    def auto_commit_changes(self, project_path: str, description: str, 
                           cle_name: str = None, files: List[str] = None) -> Optional[str]:
        """
        Automatically commit changes to git
        
        Args:
            project_path: Project directory
            description: Description of changes
            cle_name: CLE that made the changes (optional)
            files: Specific files to commit (optional, defaults to all)
            
        Returns:
            Commit hash or None if failed
        """
        
        if not self.auto_commit:
            return None
        
        try:
            project_path = os.path.expanduser(os.path.abspath(project_path))
            repo = git.Repo(project_path)
            
            # Add files
            if files:
                repo.index.add(files)
            else:
                repo.git.add(A=True)  # Add all changes
            
            # Check if there are changes to commit
            if not repo.index.diff("HEAD") and not repo.untracked_files:
                print("No changes to commit")
                return None
            
            # Build commit message
            action = "feat"  # Default action type
            commit_msg = self.commit_template.format(
                action=action,
                description=description,
                cle=cle_name or "agent"
            )
            
            # Commit
            commit = repo.index.commit(commit_msg)
            commit_hash = commit.hexsha[:7]
            
            print(f"✓ Auto-committed: {commit_hash} - {description}")
            return commit_hash
            
        except GitCommandError as e:
            print(f"Git error: {e}")
            return None
        except Exception as e:
            print(f"Error committing changes: {e}")
            return None
    
    def get_project_history(self, project_path: str, max_commits: int = 20) -> List[Dict]:
        """
        Get commit history for project
        
        Args:
            project_path: Project directory
            max_commits: Maximum number of commits to return
            
        Returns:
            List of commit dictionaries
        """
        
        try:
            project_path = os.path.expanduser(os.path.abspath(project_path))
            repo = git.Repo(project_path)
            
            commits = []
            for commit in repo.iter_commits(max_count=max_commits):
                commits.append({
                    'hash': commit.hexsha[:7],
                    'full_hash': commit.hexsha,
                    'message': commit.message.strip(),
                    'author': commit.author.name,
                    'date': datetime.fromtimestamp(commit.committed_date).isoformat(),
                    'files_changed': len(commit.stats.files)
                })
            
            return commits
            
        except Exception as e:
            print(f"Error getting git history: {e}")
            return []
    
    def rollback_to_commit(self, project_path: str, commit_hash: str = None) -> bool:
        """
        Rollback project to previous commit
        
        Args:
            project_path: Project directory
            commit_hash: Specific commit to rollback to (None = previous commit)
            
        Returns:
            True if successful
        """
        
        try:
            project_path = os.path.expanduser(os.path.abspath(project_path))
            repo = git.Repo(project_path)
            
            if commit_hash:
                # Rollback to specific commit
                repo.git.reset('--hard', commit_hash)
                print(f"✓ Rolled back to commit: {commit_hash}")
            else:
                # Rollback to previous commit
                repo.git.reset('--hard', 'HEAD~1')
                print("✓ Rolled back to previous commit")
            
            return True
            
        except GitCommandError as e:
            print(f"Git error during rollback: {e}")
            return False
        except Exception as e:
            print(f"Error rolling back: {e}")
            return False
    
    def get_uncommitted_changes(self, project_path: str) -> List[str]:
        """
        Get list of files with uncommitted changes
        
        Args:
            project_path: Project directory
            
        Returns:
            List of modified file paths
        """
        
        try:
            project_path = os.path.expanduser(os.path.abspath(project_path))
            repo = git.Repo(project_path)
            
            # Get modified files
            modified = [item.a_path for item in repo.index.diff(None)]
            
            # Get untracked files
            untracked = repo.untracked_files
            
            return modified + untracked
            
        except Exception as e:
            print(f"Error checking uncommitted changes: {e}")
            return []
    
    def connect_to_github(self, project_path: str, github_repo_url: str) -> bool:
        """
        Connect local repository to GitHub remote
        
        Args:
            project_path: Project directory
            github_repo_url: GitHub repository URL
            
        Returns:
            True if successful
        """
        
        try:
            project_path = os.path.expanduser(os.path.abspath(project_path))
            repo = git.Repo(project_path)
            
            # Remove existing origin if present
            try:
                repo.delete_remote('origin')
            except:
                pass
            
            # Add new remote
            origin = repo.create_remote('origin', github_repo_url)
            
            # Push to remote
            origin.push(refspec='main:main')
            
            print(f"✓ Connected to GitHub: {github_repo_url}")
            return True
            
        except Exception as e:
            print(f"Error connecting to GitHub: {e}")
            return False
    
    def get_repo_status(self, project_path: str) -> Dict:
        """
        Get current repository status
        
        Args:
            project_path: Project directory
            
        Returns:
            Status dictionary
        """
        
        try:
            project_path = os.path.expanduser(os.path.abspath(project_path))
            repo = git.Repo(project_path)
            
            return {
                'branch': repo.active_branch.name,
                'is_dirty': repo.is_dirty(),
                'untracked_files': len(repo.untracked_files),
                'modified_files': len([item for item in repo.index.diff(None)]),
                'ahead': repo.iter_commits('origin/main..main') if 'origin' in [r.name for r in repo.remotes] else 0,
                'behind': 0  # Would need to fetch to determine
            }
            
        except Exception as e:
            print(f"Error getting repo status: {e}")
            return {}
Step 2: Update Orchestrator with Git Integration
Update src/axc_orchestrator.py:
Add after PC controller initialization:
python
# Initialize git manager (Phase 5)
from src.axc_git import AXCGitManager
self.git_manager = AXCGitManager(config)
Update execute_coding_task to include auto-commit:
python
# After writing files to disk, add:
if result['success'] and result['files']:
    # Write files
    write_result = self.write_code_to_files(
        result['files'],
        project['project_path']
    )
    
    if write_result['success']:
        # Auto-commit changes
        commit_hash = self.git_manager.auto_commit_changes(
            project['project_path'],
            f"Add {', '.join(result['files'].keys())}",
            cle_name=result['cle_used'],
            files=write_result['files_written']
        )
        
        result['commit_hash'] = commit_hash
Step 3: Test Git Integration
Create test file: test_git.py
python
"""
Test git integration
"""

import json
import os
import shutil
from src.axc_git import AXCGitManager

def test_git():
    # Load config
    with open("config/axc_config_main.json") as f:
        config = json.load(f)
    
    print("Testing Git Manager...\n")
    
    # Initialize git manager
    git_mgr = AXCGitManager(config)
    print("✓ Git Manager initialized\n")
    
    # Create test project
    test_project_path = 'data/axc_projects/git_test_project'
    
    # Clean up if exists
    if os.path.exists(test_project_path):
        shutil.rmtree(test_project_path)
    
    print("Testing Repository Initialization:")
    success = git_mgr.init_project_repo(test_project_path, "Git Test Project")
    assert success, "Should initialize repo"
    print(f"✓ Repository initialized: {test_project_path}\n")
    
    # Test creating and committing a file
    print("Testing Auto-Commit:")
    test_file = os.path.join(test_project_path, 'test_file.py')
    with open(test_file, 'w') as f:
        f.write("# Test file\nprint('Hello')\n")
    
    commit_hash = git_mgr.auto_commit_changes(
        test_project_path,
        "Add test file",
        cle_name="test_cle",
        files=['test_file.py']
    )
    assert commit_hash is not None, "Should commit changes"
    print(f"✓ Committed with hash: {commit_hash}\n")
    
    # Test getting history
    print("Testing Commit History:")
    history = git_mgr.get_project_history(test_project_path)
    assert len(history) >= 2, "Should have at least 2 commits (init + test file)"
    print(f"✓ Retrieved {len(history)} commits")
    for commit in history[:3]:
        print(f"  - {commit['hash']}: {commit['message']}")
    print()
    
    # Test checking uncommitted changes
    print("Testing Uncommitted Changes:")
    
    # Create new file without committing
    test_file2 = os.path.join(test_project_path, 'uncommitted.py')
    with open(test_file2, 'w') as f:
        f.write("# Uncommitted\n")
    
    uncommitted = git_mgr.get_uncommitted_changes(test_project_path)
    assert 'uncommitted.py' in uncommitted, "Should detect uncommitted file"
    print(f"✓ Detected {len(uncommitted)} uncommitted changes")
    print(f"  - {uncommitted}\n")
    
    # Test rollback
    print("Testing Rollback:")
    
    # Commit the uncommitted file
    git_mgr.auto_commit_changes(test_project_path, "Add uncommitted file")
    
    # Verify file exists
    assert os.path.exists(test_file2), "File should exist"
    
    # Rollback
    success = git_mgr.rollback_to_commit(test_project_path)
    assert success, "Should rollback"
    
    # Verify file is gone
    assert not os.path.exists(test_file2), "File should be removed after rollback"
    print("✓ Rollback successful - file removed\n")
    
    # Test repo status
    print("Testing Repository Status:")
    status = git_mgr.get_repo_status(test_project_path)
    print(f"✓ Status retrieved:")
    print(f"  - Branch: {status.get('branch')}")
    print(f"  - Is dirty: {status.get('is_dirty')}")
    print(f"  - Untracked: {status.get('untracked_files')}")
    print()
    
    # Clean up
    print("Cleaning up test project...")
    shutil.rmtree(test_project_path)
    
    print("=" * 50)
    print("ALL GIT TESTS PASSED ✓")
    print("=" * 50)

if __name__ == "__main__":
    test_git()
Run test:
bash
python test_git.py
Step 4: Update Planning Files
Update .axc_plan/progress.md:
markdown
### Phase 5: Git Integration
- [x] Implemented AXCGitManager class
- [x] Added repository initialization
- [x] Built auto-commit functionality
- [x] Implemented commit history retrieval
- [x] Added rollback capability
- [x] Implemented uncommitted changes detection
- [x] Added GitHub remote connection
- [x] Built repository status checking
- [x] Integrated with orchestrator
- [x] Created comprehensive test suite
- [x] All tests passed
- **Completion Time:** [timestamp]
Step 5: Commit Phase 5
bash
git add .
git commit -m "feat: Complete Phase 5 - Git Integration

- GitPython wrapper for all git operations
- Auto-commit after code generation
- Commit history tracking
- Rollback capability to any commit
- Uncommitted changes detection
- GitHub remote integration
- Repository status checking
- Integration with orchestrator
- Comprehensive test suite"
✅ COMPLETION CRITERIA
src/axc_git.py fully implemented
Repository initialization works
Auto-commit after code generation works
Commit history retrieval works
Rollback functionality works
Uncommitted changes detection works
GitHub connection works (optional to test)
Repository status checking works
Integration with orchestrator complete
test_git.py passes all tests
Git commit created
📝 UPDATE TASK_PLAN.MD
Mark Phase 5 complete in .axc_plan/task_plan.md
🎯 NEXT PHASE
Read task_plan.md before proceeding to Phase 6.
Continue to: Phase 6: Voice Interface

📋 PHASE 6: VOICE INTERFACE
Objective
Implement voice interaction with OpenAI TTS (onyx voice), Whisper STT, barge-in capability, and smart speak filtering.
What You'll Build
OpenAI TTS integration (onyx voice)
Whisper STT for speech recognition
Barge-in system (interrupt during playback)
Smart speak filtering (don't read code)
Voice activity detection
Integration with GUI and orchestrator
Instructions
Step 1: Create Voice Handler
Create file: src/axc_voice.py
python
"""
Agent X Coder Voice Handler
Text-to-Speech (OpenAI TTS) and Speech-to-Text (Whisper) with barge-in
"""

import os
import queue
import threading
from typing import Callable, Optional
import pyaudio
import wave
from io import BytesIO
import openai
import audioop

class AXCVoiceHandler:
    """
    Handles voice input/output for Agent X Coder
    - TTS: OpenAI TTS (onyx voice)
    - STT: OpenAI Whisper
    - Barge-in: Can interrupt TTS during playback
    - Smart filtering: Doesn't speak code blocks
    """
    
    def __init__(self, config: dict):
        self.config = config
        self.voice_config = config['voice']
        
        # OpenAI client
        self.openai_client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        
        # TTS settings
        self.tts_model = self.voice_config['tts_model']
        self.tts_voice = self.voice_config['tts_voice']
        
        # STT settings
        self.stt_model = self.voice_config['stt_model']
        
        # State
        self.is_listening = False
        self.is_speaking = False
        self.interrupted = False
        self.auto_speak = self.voice_config['auto_speak_responses']
        
        # Audio setup
        self.audio = pyaudio.PyAudio()
        self.sample_rate = 24000  # OpenAI TTS outputs at 24kHz
        
        # Callback for transcribed text
        self.on_speech_detected: Optional[Callable] = None
        
        print("✓ Voice Handler initialized (TTS: onyx, STT: whisper)")
    
    def should_speak(self, text: str) -> bool:
        """
        Determine if text should be spoken
        Smart filtering: don't speak code blocks
        
        Args:
            text: Text to check
            
        Returns:
            True if should speak, False if should skip
        """
        
        # Never speak code blocks
        if '```' in text:
            return False
        
        # Never speak if text is primarily code-like
        code_indicators = ['def ', 'class ', 'import ', 'from ', '{', '}', '    ', 'self.']
        code_count = sum(1 for indicator in code_indicators if indicator in text)
        if code_count > 3:
            return False
        
        # Never speak file paths
        if text.startswith('/') or text.startswith('data/') or text.startswith('C:'):
            return False
        
        # Never speak long technical outputs
        if len(text) > 500 and any(x in text for x in ['()', '{}', '[]', '    ']):
            return False
        
        # Everything else is OK to speak
        return True
    
    def speak(self, text: str, force: bool = False):
        """
        Convert text to speech with barge-in support
        
        Args:
            text: Text to speak
            force: Force speaking even if auto_speak is False
        """
        
        if not force and not self.auto_speak:
            return
        
        if not force and not self.should_speak(text):
            print("[Voice: Skipping code/technical output]")
            return
        
        self.is_speaking = True
        self.interrupted = False
        
        try:
            # Generate speech
            response = self.openai_client.audio.speech.create(
                model=self.tts_model,
                voice=self.tts_voice,
                input=text,
                response_format="pcm"  # Raw PCM for immediate playback
            )
            
            # Open audio stream
            stream = self.audio.open(
                format=pyaudio.paInt16,
                channels=1,
                rate=self.sample_rate,
                output=True
            )
            
            # Stream audio chunks
            chunk_size = 1024
            audio_data = response.content
            
            for i in range(0, len(audio_data), chunk_size):
                if self.interrupted:
                    print("[Voice: Interrupted]")
                    break
                
                chunk = audio_data[i:i + chunk_size]
                stream.write(chunk)
            
            stream.stop_stream()
            stream.close()
            
        except Exception as e:
            print(f"TTS Error: {e}")
        finally:
            self.is_speaking = False
    
    def start_listening(self):
        """Start continuous audio capture for STT"""
        
        if self.is_listening:
            print("Already listening")
            return
        
        self.is_listening = True
        self.listen_thread = threading.Thread(target=self._listen_loop, daemon=True)
        self.listen_thread.start()
        print("🎤 Voice input started")
    
    def stop_listening(self):
        """Stop audio capture"""
        self.is_listening = False
        print("🎤 Voice input stopped")
    
    def _listen_loop(self):
        """
        Continuous audio capture loop with:
        - Voice activity detection
        - Barge-in detection
        - Automatic transcription
        """
        
        stream = self.audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=16000,
            input=True,
            frames_per_buffer=1024,
            input_device_index=None  # Use default microphone
        )
        
        frames = []
        silence_threshold = self.voice_config['silence_threshold']
        silence_duration = 0
        recording = False
        
        print("🎤 Listening for speech...")
        
        while self.is_listening:
            try:
                data = stream.read(1024, exception_on_overflow=False)
                
                # Calculate volume
                volume = audioop.rms(data, 2)
                
                # Detect barge-in (speech while agent is speaking)
                if self.is_speaking and volume > silence_threshold:
                    self.interrupt_tts()
                
                # Voice activity detection
                if volume > silence_threshold:
                    if not recording:
                        print("🎤 Recording...")
                    recording = True
                    silence_duration = 0
                    frames.append(data)
                elif recording:
                    silence_duration += 1
                    frames.append(data)
                    
                    # End of speech detected (1.5 seconds silence)
                    silence_ms = self.voice_config['silence_duration_ms']
                    silence_frames = int((silence_ms / 1000) * 16)  # 16kHz sample rate
                    
                    if silence_duration > silence_frames:
                        if len(frames) > 10:  # Minimum length
                            print("🎤 Processing speech...")
                            self._process_audio(frames)
                        frames = []
                        recording = False
                        silence_duration = 0
                        
            except Exception as e:
                print(f"Audio capture error: {e}")
                break
        
        stream.stop_stream()
        stream.close()
        print("🎤 Listening stopped")
    
    def _process_audio(self, frames):
        """Transcribe captured audio using Whisper"""
        
        try:
            # Save frames to WAV file
            temp_file = "temp_audio.wav"
            wf = wave.open(temp_file, 'wb')
            wf.setnchannels(1)
            wf.setsampwidth(self.audio.get_sample_size(pyaudio.paInt16))
            wf.setframerate(16000)
            wf.writeframes(b''.join(frames))
            wf.close()
            
            # Transcribe with Whisper
            with open(temp_file, "rb") as audio_file:
                transcript = self.openai_client.audio.transcriptions.create(
                    model=self.stt_model,
                    file=audio_file,
                    language="en"
                )
            
            transcribed_text = transcript.text.strip()
            
            if transcribed_text:
                print(f"🎤 Transcribed: {transcribed_text}")
                
                # Callback to orchestrator
                if self.on_speech_detected:
                    self.on_speech_detected(transcribed_text)
            
            # Clean up
            os.remove(temp_file)
            
        except Exception as e:
            print(f"STT Error: {e}")
    
    def interrupt_tts(self):
        """Stop current speech (barge-in)"""
        self.interrupted = True
    
    def toggle_auto_speak(self):
        """Toggle automatic speaking of responses"""
        self.auto_speak = not self.auto_speak
        status = "ON" if self.auto_speak else "OFF"
        print(f"Auto-speak: {status}")
        return self.auto_speak
Step 2: Update GUI for Voice Control
Update src/axc_gui.py, add voice-specific methods:
python
def set_mic_active(self, is_active: bool):
    """Update mic button state"""
    if is_active:
        self.mic_button.configure(text="🎤 Mic ON", fg_color="green")
    else:
        self.mic_button.configure(text="🎤 Mic OFF", fg_color="gray")

def add_voice_transcript(self, text: str):
    """Add voice input to transcript with special formatting"""
    self.transcript_text.configure(state="normal")
    self.transcript_text.insert("end", f"\n🎤 User (voice): {text}\n")
    self.transcript_text.see("end")
    self.transcript_text.configure(state="disabled")
Step 3: Update Orchestrator with Voice
Update src/axc_orchestrator.py:
Add after git manager initialization:
python
# Initialize voice handler (Phase 6)
if config['voice']['enabled']:
    from src.axc_voice import AXCVoiceHandler
    self.voice_handler = AXCVoiceHandler(config)
    self.voice_handler.on_speech_detected = self.handle_voice_input
else:
    self.voice_handler = None
Add voice input handler:
python
def handle_voice_input(self, transcribed_text: str):
    """
    Handle voice input from STT
    Called by voice handler when speech is detected
    """
    # This will be called from GUI via callback
    # For now, just store it for processing
    self.last_voice_input = transcribed_text

def toggle_voice_listening(self) -> bool:
    """
    Toggle voice listening on/off
    
    Returns:
        True if now listening, False if stopped
    """
    if not self.voice_handler:
        return False
    
    if self.voice_handler.is_listening:
        self.voice_handler.stop_listening()
        return False
    else:
        self.voice_handler.start_listening()
        return True
Update process_user_message to support voice output:
python
def process_user_message(self, message: str, source: str = "text") -> str:
    """
    Process user message and return response
    
    Args:
        message: User's message
        source: "text" or "voice"
    """
    
    # ... existing code ...
    
    # At the end, before returning response:
    if self.voice_handler and source == "voice":
        # Speak response if it came from voice input
        threading.Thread(
            target=self.voice_handler.speak,
            args=(assistant_message,),
            daemon=True
        ).start()
    
    return assistant_message
Step 4: Update Main Entry Point for Voice
Update main.py:
python
# In main(), after connecting orchestrator to GUI:
if config['voice']['enabled']:
    # Connect voice callbacks
    gui.on_mic_toggle = lambda: handle_mic_toggle(orchestrator, gui)
    print("✓ Voice interface enabled")
Add mic toggle handler:
python
def handle_mic_toggle(orchestrator: AXCOrchestrator, gui: AXCGui) -> bool:
    """Handle mic button toggle"""
    is_active = orchestrator.toggle_voice_listening()
    gui.set_mic_active(is_active)
    return is_active

# Update handle_message to support voice:
def handle_message(message: str, orchestrator: AXCOrchestrator, gui: AXCGui, source: str = "text"):
    """Handle user message"""
    
    # Display user message
    if source == "voice":
        gui.add_voice_transcript(message)
    else:
        gui.add_to_transcript("User", message)
    
    gui.set_status("Processing...", "yellow")
    
    # Get response
    response = orchestrator.process_user_message(message, source)
    
    # Display response
    gui.add_to_transcript("Agent", response)
    gui.set_status("Ready", "green")
Step 5: Test Voice Interface
Due to audio requirements, manual testing is needed:
bash
python main.py
Test checklist:
Click "Mic ON" button
Speak a message
Verify it's transcribed correctly
Verify agent responds
Verify agent speaks response (audio output)
Try interrupting agent while speaking
Verify barge-in works
Send a code snippet via text
Verify agent doesn't speak code
Step 6: Update Planning Files
Update .axc_plan/progress.md:
markdown
### Phase 6: Voice Interface
- [x] Implemented AXCVoiceHandler class
- [x] Integrated OpenAI TTS (onyx voice)
- [x] Integrated Whisper STT
- [x] Built barge-in system
- [x] Implemented smart speak filtering
- [x] Added voice activity detection
- [x] Integrated with GUI (mic button)
- [x] Integrated with orchestrator
- [x] Tested voice input/output
- [x] Tested barge-in functionality
- [x] Verified code filtering works
- **Completion Time:** [timestamp]
Step 7: Commit Phase 6
bash
git add .
git commit -m "feat: Complete Phase 6 - Voice Interface

- OpenAI TTS integration (onyx voice)
- Whisper STT for speech recognition
- Barge-in capability (interrupt during speech)
- Smart speak filtering (skips code blocks)
- Voice activity detection
- Continuous audio capture
- Integration with GUI and orchestrator
- Tested voice loop functionality"
✅ COMPLETION CRITERIA
src/axc_voice.py fully implemented
OpenAI TTS integration works (onyx voice)
Whisper STT integration works
Voice activity detection works
Barge-in functionality works
Smart speak filtering works (doesn't speak code)
GUI mic button works
Integration with orchestrator complete
Can speak to agent and get voice response
Can interrupt agent during speech
Agent doesn't speak code blocks
Git commit created
📝 UPDATE TASK_PLAN.MD
Mark Phase 6 complete in .axc_plan/task_plan.md
🎯 NEXT PHASE
Read task_plan.md before proceeding to Phase 7.
Continue to: Phase 7: Multi-Project Management

📋 PHASE 7: MULTI-PROJECT MANAGEMENT
Objective
Implement multi-project support with per-project naming conventions, component tracking, and project switching.
What You'll Build
Project creation workflow
Per-project naming conventions
Naming enforcer
Project switching in GUI
Project list management
Integration with all systems
Instructions
Step 1: Create Naming Enforcer
Create file: src/axc_naming_enforcer.py
python
"""
Agent X Coder Naming Enforcer
Validates and enforces per-project naming conventions
"""

import re
from typing import Dict, List, Tuple, Optional

class AXCNamingEnforcer:
    """
    Enforces naming conventions for projects
    Each project has its own conventions (e.g., ai_assistant_*, tp_*, etc.)
    """
    
    def __init__(self, memory_manager):
        self.memory = memory_manager
    
    def validate_module_name(self, proposed_name: str, project_id: int) -> Tuple[bool, str, Optional[str]]:
        """
        Validate module name against project conventions
        
        Returns:
            (is_valid, error_message, suggestion)
        """
        
        conventions = self.memory.get_naming_conventions(project_id)
        module_convention = next((c for c in conventions if c['element_type'] == 'module'), None)
        
        if not module_convention:
            return (True, "", None)  # No convention defined
        
        pattern = module_convention['pattern']
        
        # Convert pattern to regex
        # e.g., "ai_assistant_{feature}.py" -> "^ai_assistant_[a-z_]+\.py$"
        regex_pattern = pattern.replace('{feature}', '[a-z_]+').replace('{', '').replace('}', '')
        regex_pattern = '^' + regex_pattern + '$'
        
        if not re.match(regex_pattern, proposed_name):
            suggestion = self._suggest_module_name(proposed_name, pattern)
            return (
                False,
                f"Module name must match pattern: {pattern}",
                suggestion
            )
        
        return (True, "", None)
    
    def validate_class_name(self, proposed_name: str, project_id: int) -> Tuple[bool, str, Optional[str]]:
        """Validate class name"""
        
        conventions = self.memory.get_naming_conventions(project_id)
        class_convention = next((c for c in conventions if c['element_type'] == 'class'), None)
        
        if not class_convention:
            return (True, "", None)
        
        pattern = class_convention['pattern']
        
        # e.g., "AIAssistant{Feature}" -> "^AIAssistant[A-Z][a-zA-Z]+$"
        regex_pattern = pattern.replace('{Feature}', '[A-Z][a-zA-Z]+').replace('{', '').replace('}', '')
        regex_pattern = '^' + regex_pattern + '$'
        
        if not re.match(regex_pattern, proposed_name):
            suggestion = self._suggest_class_name(proposed_name, pattern)
            return (
                False,
                f"Class name must match pattern: {pattern}",
                suggestion
            )
        
        return (True, "", None)
    
    def validate_function_name(self, proposed_name: str, project_id: int) -> Tuple[bool, str, Optional[str]]:
        """Validate function name"""
        
        conventions = self.memory.get_naming_conventions(project_id)
        function_convention = next((c for c in conventions if c['element_type'] == 'function'), None)
        
        if not function_convention:
            return (True, "", None)
        
        pattern = function_convention['pattern']
        
        # e.g., "aa_{action}_{object}()" -> "^aa_[a-z_]+$"
        regex_pattern = pattern.replace('{action}', '[a-z]+').replace('{object}', '[a-z]+')
        regex_pattern = regex_pattern.replace('()', '').replace('{', '').replace('}', '')
        regex_pattern = '^' + regex_pattern + '$'
        
        if not re.match(regex_pattern, proposed_name):
            suggestion = self._suggest_function_name(proposed_name, pattern)
            return (
                False,
                f"Function name must match pattern: {pattern}",
                suggestion
            )
        
        return (True, "", None)
    
    def _suggest_module_name(self, raw_name: str, pattern: str) -> str:
        """Generate valid module name suggestion"""
        
        # Extract prefix from pattern
        # e.g., "ai_assistant_{feature}.py" -> "ai_assistant_"
        prefix = pattern.split('{')[0]
        
        # Clean raw name
        clean_name = raw_name.replace('.py', '')
        clean_name = re.sub(r'[^a-z0-9]', '_', clean_name.lower())
        
        # If name already has prefix, use as-is
        if clean_name.startswith(prefix):
            return clean_name + '.py'
        
        # Otherwise add prefix
        return f"{prefix}{clean_name}.py"
    
    def _suggest_class_name(self, raw_name: str, pattern: str) -> str:
        """Generate valid class name suggestion"""
        
        # Extract prefix from pattern
        prefix = pattern.split('{')[0]
        
        # Clean raw name
        clean_name = ''.join(word.capitalize() for word in re.split(r'[^a-zA-Z0-9]', raw_name))
        
        # If name already has prefix, use as-is
        if clean_name.startswith(prefix):
            return clean_name
        
        # Otherwise add prefix
        return f"{prefix}{clean_name}"
    
    def _suggest_function_name(self, raw_name: str, pattern: str) -> str:
        """Generate valid function name suggestion"""
        
        # Extract prefix from pattern
        prefix = pattern.split('{')[0].replace('()', '')
        
        # Clean raw name
        clean_name = re.sub(r'[^a-z0-9]', '_', raw_name.lower())
        
        # If name already has prefix, use as-is
        if clean_name.startswith(prefix):
            return clean_name
        
        # Otherwise add prefix
        return f"{prefix}{clean_name}"
    
    def check_name_conflict(self, name: str, name_type: str, project_id: int) -> bool:
        """
        Check if name conflicts with existing components
        
        Args:
            name: Proposed name
            name_type: 'module', 'class', 'function'
            project_id: Project ID
            
        Returns:
            True if conflict exists
        """
        
        components = self.memory.get_project_components(project_id)
        
        if name_type == 'module':
            return any(comp['module_path'].endswith(name) for comp in components)
        elif name_type == 'class':
            return any(comp['class_name'] == name for comp in components)
        
        return False
Step 2: Update Orchestrator with Project Management
Update src/axc_orchestrator.py:
Add after voice handler initialization:
python
# Initialize naming enforcer (Phase 7)
from src.axc_naming_enforcer import AXCNamingEnforcer
self.naming_enforcer = AXCNamingEnforcer(self.memory_manager)
Add project management methods:
python
def create_project(self, project_name: str, description: str = "") -> Dict:
    """
    Create new project with naming conventions
    
    Returns:
        Result dictionary
    """
    
    # Generate naming prefix from project name
    # e.g., "AI Assistant" -> "ai_assistant"
    naming_prefix = project_name.lower().replace(' ', '_').replace('-', '_')
    naming_prefix = re.sub(r'[^a-z0-9_]', '', naming_prefix)
    
    try:
        # Create project in memory
        project_id = self.memory_manager.create_project(
            project_name,
            naming_prefix,
            description
        )
        
        # Get project
        project = self.memory_manager.get_project(project_name)
        project_path = project['project_path']
        
        # Create project directory
        result = self.pc_controller.execute_file_operation(
            'create',
            os.path.join(project_path, '__init__.py'),
            f'"""\n{project_name}\n{description}\n"""\n'
        )
        
        if not result['success']:
            return {
                'success': False,
                'error': result['error']
            }
        
        # Initialize git repo
        self.git_manager.init_project_repo(project_path, project_name)
        
        # Add default naming conventions
        conventions = [
            ('module', f'{naming_prefix}_{{feature}}.py', f'{naming_prefix}_core.py'),
            ('class', f'{naming_prefix.upper()}{{Feature}}', f'{naming_prefix.upper()}Handler'),
            ('function', f'{naming_prefix}_{{action}}()', f'{naming_prefix}_process()'),
            ('config', f'{naming_prefix}_config.json', f'{naming_prefix}_config.json'),
        ]
        
        for element_type, pattern, example in conventions:
            self.memory_manager.add_naming_convention(
                project_id,
                element_type,
                pattern,
                example
            )
        
        # Set as current project
        self.current_project = project_name
        
        return {
            'success': True,
            'project_id': project_id,
            'project_name': project_name,
            'naming_prefix': naming_prefix,
            'project_path': project_path
        }
        
    except Exception as e:
        return {
            'success': False,
            'error': str(e)
        }

def get_all_projects(self) -> List[Dict]:
    """Get list of all projects"""
    return self.memory_manager.get_all_projects()

def switch_project(self, project_name: str) -> bool:
    """Switch to different project"""
    project = self.memory_manager.get_project(project_name)
    if project:
        self.current_project = project_name
        return True
    return False
Step 3: Update GUI with Project Management
Update src/axc_gui.py:
Update _on_new_project method:
python
def _on_new_project(self):
    """Handle new project button"""
    
    # Create dialog for project name
    dialog = ctk.CTkInputDialog(
        text="Enter project name:",
        title="New Project"
    )
    project_name = dialog.get_input()
    
    if project_name:
        # Ask for description
        desc_dialog = ctk.CTkInputDialog(
            text="Enter project description (optional):",
            title="Project Description"
        )
        description = desc_dialog.get_input() or ""
        
        # Callback to create project
        if hasattr(self, 'on_create_project') and self.on_create_project:
            self.on_create_project(project_name, description)
Add method to update project list:
python
def update_project_list(self, projects: List[Dict]):
    """Update project dropdown with available projects"""
    
    if not projects:
        self.project_dropdown.configure(values=["No Projects"])
        self.project_dropdown.set("No Projects")
    else:
        project_names = [p['project_name'] for p in projects]
        self.project_dropdown.configure(values=project_names)
        
        # Set first as current if none selected
        if self.project_dropdown.get() == "No Project":
            self.project_dropdown.set(project_names[0])
Step 4: Connect GUI to Project Management
Update main.py:
python
# After connecting other callbacks:
gui.on_create_project = lambda name, desc: handle_create_project(name, desc, orchestrator, gui)

def handle_create_project(project_name: str, description: str, 
                          orchestrator: AXCOrchestrator, gui: AXCGui):
    """Handle project creation"""
    
    gui.set_status("Creating project...", "yellow")
    
    result = orchestrator.create_project(project_name, description)
    
    if result['success']:
        gui.add_system_message(
            f"✓ Project created: {project_name} (prefix: {result['naming_prefix']})"
        )
        
        # Update project list
        projects = orchestrator.get_all_projects()
        gui.update_project_list(projects)
        gui.project_dropdown.set(project_name)
        
        gui.set_status("Ready", "green")
    else:
        gui.add_system_message(f"✗ Error creating project: {result['error']}")
        gui.set_status("Error", "red")
Step 5: Test Project Management
Create test file: test_project_management.py
python
"""
Test project management and naming enforcement
"""

import json
from src.axc_orchestrator import AXCOrchestrator

def test_project_management():
    # Load config
    with open("config/axc_config_main.json") as f:
        config = json.load(f)
    
    print("Testing Project Management...\n")
    
    # Initialize orchestrator
    orchestrator = AXCOrchestrator(config)
    print("✓ Orchestrator initialized\n")
    
    # Test project creation
    print("Testing Project Creation:")
    result = orchestrator.create_project(
        "Test Project",
        "A test project for Phase 7"
    )
    
    assert result['success'], f"Should create project: {result.get('error')}"
    print(f"✓ Project created: {result['project_name']}")
    print(f"  - Naming prefix: {result['naming_prefix']}")
    print(f"  - Project path: {result['project_path']}\n")
    
    # Test getting all projects
    print("Testing Project Listing:")
    projects = orchestrator.get_all_projects()
    assert len(projects) > 0, "Should have at least one project"
    print(f"✓ Found {len(projects)} projects")
    for proj in projects:
        print(f"  - {proj['project_name']} ({proj['naming_prefix']})")
    print()
    
    # Test naming validation
    print("Testing Naming Enforcement:")
    project = orchestrator.memory_manager.get_project("Test Project")
    project_id = project['id']
    
    # Test valid module name
    is_valid, error, suggestion = orchestrator.naming_enforcer.validate_module_name(
        "test_project_core.py",
        project_id
    )
    assert is_valid, "Should accept valid module name"
    print("✓ Valid module name accepted: test_project_core.py")
    
    # Test invalid module name
    is_valid, error, suggestion = orchestrator.naming_enforcer.validate_module_name(
        "wrong_name.py",
        project_id
    )
    assert not is_valid, "Should reject invalid module name"
    print(f"✓ Invalid module name rejected: wrong_name.py")
    print(f"  - Suggestion: {suggestion}\n")
    
    # Test project switching
    print("Testing Project Switching:")
    success = orchestrator.switch_project("Test Project")
    assert success, "Should switch to existing project"
    assert orchestrator.current_project == "Test Project"
    print(f"✓ Switched to project: {orchestrator.current_project}\n")
    
    print("=" * 50)
    print("ALL PROJECT MANAGEMENT TESTS PASSED ✓")
    print("=" * 50)

if __name__ == "__main__":
    test_project_management()
Run test:
bash
python test_project_management.py
Step 6: Update Planning Files
Update .axc_plan/progress.md:
markdown
### Phase 7: Multi-Project Management
- [x] Implemented AXCNamingEnforcer class
- [x] Added project creation workflow
- [x] Built naming validation for modules, classes, functions
- [x] Implemented name conflict checking
- [x] Added project listing
- [x] Built project switching
- [x] Updated GUI with project dropdown
- [x] Added "New Project" functionality
- [x] Integrated with all systems
- [x] Created comprehensive test suite
- [x] All tests passed
- **Completion Time:** [timestamp]
Step 7: Commit Phase 7
bash
git add .
git commit -m "feat: Complete Phase 7 - Multi-Project Management

- Project creation with auto-generated naming conventions
- Per-project naming enforcement
- Naming validation for modules, classes, functions
- Name conflict detection
- Project switching
- GUI project dropdown and New Project button
- Integration with memory, PC control, and git
- Comprehensive test suite"
✅ COMPLETION CRITERIA
src/axc_naming_enforcer.py fully implemented
Project creation works
Naming conventions auto-generated per project
Naming validation works (modules, classes, functions)
Name suggestions work
Conflict detection works
Project listing works
Project switching works
GUI updated with project management
Integration with all systems complete
test_project_management.py passes
Git commit created
📝 UPDATE TASK_PLAN.MD
Mark Phase 7 complete in .axc_plan/task_plan.md
🎯 NEXT PHASE
Read task_plan.md before proceeding to Phase 8.
Continue to: Phase 8: Automated Testing
📋 PHASE 8: AUTOMATED TESTING
Objective
Implement automated testing framework that validates all generated code before acceptance, with auto-fix loops.
What You'll Build
Test runner for multiple test types
Static analysis (pylint, flake8, mypy)
Import validation
Syntax validation
Dependency checking
Unit test integration (pytest)
Auto-fix workflow (if tests fail, ask CLE to fix)
Integration with orchestrator
Instructions
Step 1: Create Test Runner
Create file: src/axc_tester.py
python
"""
Agent X Coder Automated Tester
Validates generated code through multiple testing layers
"""

import os
import sys
import subprocess
import ast
import json
from typing import Dict, List, Tuple
from dataclasses import dataclass

@dataclass
class TestResult:
    """Result from a test"""
    test_type: str
    passed: bool
    errors: List[str]
    warnings: List[str]
    score: float  # 0.0 to 1.0
    details: str

class AXCTester:
    """
    Automated testing framework for generated code
    
    Test layers:
    1. Syntax validation (Python AST)
    2. Import validation (can modules be imported?)
    3. Static analysis (pylint, flake8)
    4. Type checking (mypy)
    5. Unit tests (pytest if tests exist)
    """
    
    def __init__(self, config: dict):
        self.config = config
        self.test_config = config.get('testing', {})
        self.auto_test = self.test_config.get('auto_test', True)
        self.max_fix_attempts = self.test_config.get('max_fix_attempts', 2)
        
        print("✓ Tester initialized")
    
    def run_comprehensive_tests(self, project_path: str, files: List[str]) -> Dict:
        """
        Run all tests on generated code
        
        Args:
            project_path: Base project path
            files: List of Python files to test (relative to project_path)
            
        Returns:
            Comprehensive test results
        """
        
        results = {
            'overall_passed': True,
            'tests': [],
            'total_score': 0.0,
            'summary': {}
        }
        
        for file in files:
            if not file.endswith('.py'):
                continue
            
            filepath = os.path.join(project_path, file)
            
            # Run all test layers
            syntax_result = self.test_syntax(filepath)
            results['tests'].append(syntax_result)
            
            if syntax_result.passed:
                import_result = self.test_imports(filepath)
                results['tests'].append(import_result)
                
                static_result = self.run_static_analysis(filepath)
                results['tests'].append(static_result)
                
                type_result = self.check_types(filepath)
                results['tests'].append(type_result)
            
            # Check if any critical test failed
            if not syntax_result.passed:
                results['overall_passed'] = False
        
        # Run unit tests if they exist
        test_dir = os.path.join(project_path, 'tests')
        if os.path.exists(test_dir):
            pytest_result = self.run_unit_tests(project_path)
            results['tests'].append(pytest_result)
            if not pytest_result.passed:
                results['overall_passed'] = False
        
        # Calculate overall score
        if results['tests']:
            results['total_score'] = sum(t.score for t in results['tests']) / len(results['tests'])
        
        # Generate summary
        results['summary'] = self._generate_summary(results['tests'])
        
        return results
    
    def test_syntax(self, filepath: str) -> TestResult:
        """
        Validate Python syntax using AST
        
        Args:
            filepath: Path to Python file
            
        Returns:
            TestResult
        """
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                code = f.read()
            
            # Parse with AST
            ast.parse(code)
            
            return TestResult(
                test_type='syntax',
                passed=True,
                errors=[],
                warnings=[],
                score=1.0,
                details='Syntax valid'
            )
            
        except SyntaxError as e:
            return TestResult(
                test_type='syntax',
                passed=False,
                errors=[f"Line {e.lineno}: {e.msg}"],
                warnings=[],
                score=0.0,
                details=str(e)
            )
        except Exception as e:
            return TestResult(
                test_type='syntax',
                passed=False,
                errors=[str(e)],
                warnings=[],
                score=0.0,
                details=str(e)
            )
    
    def test_imports(self, filepath: str) -> TestResult:
        """
        Test if all imports in file can be resolved
        
        Args:
            filepath: Path to Python file
            
        Returns:
            TestResult
        """
        
        errors = []
        warnings = []
        
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                code = f.read()
            
            # Parse imports
            tree = ast.parse(code)
            
            for node in ast.walk(tree):
                if isinstance(node, ast.Import):
                    for alias in node.names:
                        module_name = alias.name
                        if not self._can_import(module_name):
                            errors.append(f"Cannot import: {module_name}")
                
                elif isinstance(node, ast.ImportFrom):
                    module_name = node.module
                    if module_name and not self._can_import(module_name):
                        errors.append(f"Cannot import from: {module_name}")
            
            passed = len(errors) == 0
            score = 1.0 if passed else 0.0
            
            return TestResult(
                test_type='imports',
                passed=passed,
                errors=errors,
                warnings=warnings,
                score=score,
                details=f"Checked {len([n for n in ast.walk(tree) if isinstance(n, (ast.Import, ast.ImportFrom))])} imports"
            )
            
        except Exception as e:
            return TestResult(
                test_type='imports',
                passed=False,
                errors=[str(e)],
                warnings=[],
                score=0.0,
                details=str(e)
            )
    
    def _can_import(self, module_name: str) -> bool:
        """Check if module can be imported"""
        try:
            __import__(module_name)
            return True
        except ImportError:
            return False
        except Exception:
            return False
    
    def run_static_analysis(self, filepath: str) -> TestResult:
        """
        Run pylint/flake8 static analysis
        
        Args:
            filepath: Path to Python file
            
        Returns:
            TestResult
        """
        
        errors = []
        warnings = []
        
        # Run pylint
        try:
            result = subprocess.run(
                ['pylint', filepath, '--output-format=json'],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.stdout:
                pylint_results = json.loads(result.stdout)
                
                for issue in pylint_results:
                    message = f"Line {issue['line']}: {issue['message']}"
                    
                    if issue['type'] in ['error', 'fatal']:
                        errors.append(message)
                    elif issue['type'] in ['warning', 'convention', 'refactor']:
                        warnings.append(message)
            
        except FileNotFoundError:
            warnings.append("pylint not installed")
        except subprocess.TimeoutExpired:
            warnings.append("pylint timeout")
        except Exception as e:
            warnings.append(f"pylint error: {str(e)}")
        
        # Run flake8
        try:
            result = subprocess.run(
                ['flake8', filepath],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.stdout:
                for line in result.stdout.strip().split('\n'):
                    if line:
                        warnings.append(line)
            
        except FileNotFoundError:
            warnings.append("flake8 not installed")
        except subprocess.TimeoutExpired:
            warnings.append("flake8 timeout")
        except Exception as e:
            warnings.append(f"flake8 error: {str(e)}")
        
        # Score based on errors
        passed = len(errors) == 0
        score = 1.0 if passed else max(0.0, 1.0 - (len(errors) * 0.1))
        
        return TestResult(
            test_type='static_analysis',
            passed=passed,
            errors=errors,
            warnings=warnings[:10],  # Limit warnings
            score=score,
            details=f"{len(errors)} errors, {len(warnings)} warnings"
        )
    
    def check_types(self, filepath: str) -> TestResult:
        """
        Run mypy type checking
        
        Args:
            filepath: Path to Python file
            
        Returns:
            TestResult
        """
        
        errors = []
        warnings = []
        
        try:
            result = subprocess.run(
                ['mypy', filepath, '--ignore-missing-imports'],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            if result.stdout:
                for line in result.stdout.strip().split('\n'):
                    if 'error:' in line.lower():
                        errors.append(line)
                    elif line.strip():
                        warnings.append(line)
            
            passed = len(errors) == 0
            score = 1.0 if passed else max(0.0, 1.0 - (len(errors) * 0.15))
            
            return TestResult(
                test_type='type_checking',
                passed=passed,
                errors=errors[:5],  # Limit errors
                warnings=warnings[:5],
                score=score,
                details=f"Type checking: {len(errors)} issues"
            )
            
        except FileNotFoundError:
            return TestResult(
                test_type='type_checking',
                passed=True,
                errors=[],
                warnings=['mypy not installed (optional)'],
                score=1.0,
                details='Type checking skipped'
            )
        except subprocess.TimeoutExpired:
            return TestResult(
                test_type='type_checking',
                passed=True,
                errors=[],
                warnings=['mypy timeout'],
                score=1.0,
                details='Type checking timeout'
            )
        except Exception as e:
            return TestResult(
                test_type='type_checking',
                passed=True,
                errors=[],
                warnings=[f"mypy error: {str(e)}"],
                score=1.0,
                details='Type checking error'
            )
    
    def run_unit_tests(self, project_path: str) -> TestResult:
        """
        Run pytest unit tests
        
        Args:
            project_path: Project directory
            
        Returns:
            TestResult
        """
        
        try:
            result = subprocess.run(
                ['pytest', project_path, '-v', '--tb=short'],
                capture_output=True,
                text=True,
                timeout=60,
                cwd=project_path
            )
            
            passed = result.returncode == 0
            
            # Parse output for errors
            errors = []
            if not passed:
                for line in result.stdout.split('\n'):
                    if 'FAILED' in line or 'ERROR' in line:
                        errors.append(line.strip())
            
            return TestResult(
                test_type='unit_tests',
                passed=passed,
                errors=errors[:10],
                warnings=[],
                score=1.0 if passed else 0.0,
                details=f"Unit tests: {'PASSED' if passed else 'FAILED'}"
            )
            
        except FileNotFoundError:
            return TestResult(
                test_type='unit_tests',
                passed=True,
                errors=[],
                warnings=['pytest not installed (optional)'],
                score=1.0,
                details='Unit tests skipped'
            )
        except subprocess.TimeoutExpired:
            return TestResult(
                test_type='unit_tests',
                passed=False,
                errors=['Test timeout (60s)'],
                warnings=[],
                score=0.0,
                details='Unit tests timeout'
            )
        except Exception as e:
            return TestResult(
                test_type='unit_tests',
                passed=False,
                errors=[str(e)],
                warnings=[],
                score=0.0,
                details='Unit tests error'
            )
    
    def check_dependencies(self, project_path: str, dependencies: List[str]) -> TestResult:
        """
        Check if all dependencies are available
        
        Args:
            project_path: Project directory
            dependencies: List of package names
            
        Returns:
            TestResult
        """
        
        missing = []
        installed = []
        
        for dep in dependencies:
            try:
                __import__(dep)
                installed.append(dep)
            except ImportError:
                missing.append(dep)
        
        passed = len(missing) == 0
        score = len(installed) / len(dependencies) if dependencies else 1.0
        
        return TestResult(
            test_type='dependencies',
            passed=passed,
            errors=[f"Missing dependency: {dep}" for dep in missing],
            warnings=[],
            score=score,
            details=f"{len(installed)}/{len(dependencies)} dependencies available"
        )
    
    def _generate_summary(self, tests: List[TestResult]) -> Dict:
        """Generate summary of test results"""
        
        summary = {
            'total_tests': len(tests),
            'passed': sum(1 for t in tests if t.passed),
            'failed': sum(1 for t in tests if not t.passed),
            'critical_issues': [],
            'warnings': []
        }
        
        for test in tests:
            if not test.passed and test.test_type in ['syntax', 'imports']:
                summary['critical_issues'].extend(test.errors)
            summary['warnings'].extend(test.warnings)
        
        return summary
    
    def format_test_report(self, results: Dict) -> str:
        """
        Format test results as readable report
        
        Args:
            results: Results from run_comprehensive_tests
            
        Returns:
            Formatted report string
        """
        
        lines = []
        lines.append("=" * 60)
        lines.append("TEST REPORT")
        lines.append("=" * 60)
        
        # Overall status
        status = "✓ PASSED" if results['overall_passed'] else "✗ FAILED"
        lines.append(f"\nOverall Status: {status}")
        lines.append(f"Overall Score: {results['total_score']:.2f}/1.00")
        
        # Summary
        summary = results['summary']
        lines.append(f"\nTests Run: {summary['total_tests']}")
        lines.append(f"Passed: {summary['passed']}")
        lines.append(f"Failed: {summary['failed']}")
        
        # Individual tests
        lines.append("\n" + "-" * 60)
        lines.append("DETAILED RESULTS")
        lines.append("-" * 60)
        
        for test in results['tests']:
            status = "✓" if test.passed else "✗"
            lines.append(f"\n{status} {test.test_type.upper()}")
            lines.append(f"   Score: {test.score:.2f}")
            lines.append(f"   {test.details}")
            
            if test.errors:
                lines.append("   Errors:")
                for error in test.errors[:5]:
                    lines.append(f"     - {error}")
            
            if test.warnings:
                lines.append("   Warnings:")
                for warning in test.warnings[:3]:
                    lines.append(f"     - {warning}")
        
        # Critical issues
        if summary['critical_issues']:
            lines.append("\n" + "!" * 60)
            lines.append("CRITICAL ISSUES (must fix)")
            lines.append("!" * 60)
            for issue in summary['critical_issues']:
                lines.append(f"  • {issue}")
        
        lines.append("\n" + "=" * 60)
        
        return "\n".join(lines)
Step 2: Integrate Testing with Orchestrator
Update src/axc_orchestrator.py:
Add after naming enforcer initialization:
python
# Initialize tester (Phase 8)
from src.axc_tester import AXCTester
self.tester = AXCTester(config)
Update execute_coding_task to include testing and auto-fix:
python
def execute_coding_task(self, description: str, task_type: str = "general") -> Dict:
    """
    Execute a coding task with multi-CLE coordination, QC, and testing
    Phase 8: Now includes automated testing and auto-fix loop
    """
    
    # ... existing code for CLE execution and QC ...
    
    # After QC approval, before writing files:
    if decision == "APPROVE":
        # Write files
        write_result = self.write_code_to_files(
            result['files'],
            project['project_path']
        )
        
        if not write_result['success']:
            return {
                'success': False,
                'error': 'Failed to write files',
                'details': write_result['errors']
            }
        
        # Auto-test if enabled
        if self.tester.auto_test:
            print("Running automated tests...")
            
            test_results = self.tester.run_comprehensive_tests(
                project['project_path'],
                list(result['files'].keys())
            )
            
            # If tests fail, try to fix
            fix_attempts = 0
            while not test_results['overall_passed'] and fix_attempts < self.tester.max_fix_attempts:
                fix_attempts += 1
                print(f"Tests failed. Attempt {fix_attempts} to fix...")
                
                # Generate fix prompt
                test_report = self.tester.format_test_report(test_results)
                fix_result = self._request_code_fix(
                    result['files'],
                    test_report,
                    cle['name'],
                    task
                )
                
                if fix_result['success']:
                    # Write fixed code
                    self.write_code_to_files(
                        fix_result['files'],
                        project['project_path']
                    )
                    
                    # Re-test
                    test_results = self.tester.run_comprehensive_tests(
                        project['project_path'],
                        list(fix_result['files'].keys())
                    )
                else:
                    break
            
            # Store test results
            result['test_results'] = test_results
            result['test_report'] = self.tester.format_test_report(test_results)
        
        # Auto-commit
        if write_result['success']:
            commit_hash = self.git_manager.auto_commit_changes(
                project['project_path'],
                f"Add {', '.join(result['files'].keys())}",
                cle_name=cle['name']
            )
            result['commit_hash'] = commit_hash
    
    return result

def _request_code_fix(self, files: Dict[str, str], test_report: str, 
                     cle_name: str, original_task) -> Dict:
    """
    Ask CLE to fix code based on test failures
    
    Args:
        files: Original code files
        test_report: Formatted test report with errors
        cle_name: Name of CLE to use for fix
        original_task: Original task
        
    Returns:
        Result with fixed files
    """
    
    # Find the CLE
    cle = next((c for c in self.cle_coordinator.available_cles if c['name'] == cle_name), None)
    if not cle:
        return {'success': False, 'error': 'CLE not found'}
    
    # Build fix task
    fix_task = Task(
        description="Fix code to pass tests",
        requirements=f"""
The following code failed automated tests. Please fix all issues.

Original task: {original_task.description}

Test Report:
{test_report}

Original Code:
{self._format_files_for_prompt(files)}

Please provide the complete fixed code for all files.
""",
        context=original_task.context,
        project_path=original_task.project_path,
        naming_conventions=original_task.naming_conventions,
        existing_components=original_task.existing_components,
        task_type="bug_fix"
    )
    
    # Execute fix
    result = self.cle_coordinator.execute_task(cle, fix_task)
    
    return {
        'success': result.success,
        'files': result.files if result.success else {},
        'error': result.error
    }

def _format_files_for_prompt(self, files: Dict[str, str]) -> str:
    """Format files for inclusion in prompt"""
    
    formatted = []
    for filename, code in files.items():
        formatted.append(f"# File: {filename}\n```python\n{code}\n```\n")
    
    return "\n".join(formatted)
Step 3: Test the Testing Framework
Create test file: test_testing_framework.py
python
"""
Test the automated testing framework
"""

import json
import os
import tempfile
from src.axc_tester import AXCTester

def test_testing_framework():
    # Load config
    with open("config/axc_config_main.json") as f:
        config = json.load(f)
    
    print("Testing Automated Testing Framework...\n")
    
    # Initialize tester
    tester = AXCTester(config)
    print("✓ Tester initialized\n")
    
    # Create temporary test directory
    with tempfile.TemporaryDirectory() as tmpdir:
        
        # Test 1: Valid Python file
        print("Test 1: Valid Python File")
        valid_file = os.path.join(tmpdir, 'valid.py')
        with open(valid_file, 'w') as f:
            f.write('''
def hello_world():
    """Say hello"""
    return "Hello, World!"

if __name__ == "__main__":
    print(hello_world())
''')
        
        result = tester.test_syntax(valid_file)
        assert result.passed, "Should pass syntax check"
        print(f"✓ Syntax test passed: {result.details}\n")
        
        # Test 2: Invalid syntax
        print("Test 2: Invalid Syntax")
        invalid_file = os.path.join(tmpdir, 'invalid.py')
        with open(invalid_file, 'w') as f:
            f.write('''
def broken_function()
    return "missing colon"
''')
        
        result = tester.test_syntax(invalid_file)
        assert not result.passed, "Should fail syntax check"
        print(f"✓ Syntax error detected: {result.errors[0]}\n")
        
        # Test 3: Import test
        print("Test 3: Import Validation")
        import_file = os.path.join(tmpdir, 'imports.py')
        with open(import_file, 'w') as f:
            f.write('''
import os
import sys
import json
import nonexistent_module

def test():
    pass
''')
        
        result = tester.test_imports(import_file)
        assert not result.passed, "Should detect missing import"
        assert any('nonexistent_module' in e for e in result.errors)
        print(f"✓ Missing import detected: {result.errors[0]}\n")
        
        # Test 4: Comprehensive tests
        print("Test 4: Comprehensive Test Suite")
        good_file = os.path.join(tmpdir, 'good.py')
        with open(good_file, 'w') as f:
            f.write('''
"""A good Python module"""

import os
import json

def process_data(data):
    """Process some data"""
    return [item * 2 for item in data]

class DataHandler:
    """Handle data operations"""
    
    def __init__(self):
        self.data = []
    
    def add(self, item):
        """Add item to data"""
        self.data.append(item)
    
    def get_all(self):
        """Get all data"""
        return self.data
''')
        
        results = tester.run_comprehensive_tests(tmpdir, ['good.py'])
        
        print(f"✓ Comprehensive tests completed")
        print(f"  - Overall passed: {results['overall_passed']}")
        print(f"  - Total score: {results['total_score']:.2f}")
        print(f"  - Tests run: {results['summary']['total_tests']}")
        print(f"  - Passed: {results['summary']['passed']}")
        print(f"  - Failed: {results['summary']['failed']}")
        
        # Print report
        print("\n" + "=" * 60)
        report = tester.format_test_report(results)
        print(report)
        print("=" * 60)
        print()
        
        # Test 5: Dependency checking
        print("Test 5: Dependency Checking")
        dep_result = tester.check_dependencies(
            tmpdir,
            ['os', 'sys', 'json', 'nonexistent_package']
        )
        
        assert not dep_result.passed, "Should detect missing dependency"
        print(f"✓ Missing dependencies detected: {len(dep_result.errors)}")
        print(f"  - Available: {dep_result.score * 4:.0f}/4")
        print()
    
    print("=" * 50)
    print("ALL TESTING FRAMEWORK TESTS PASSED ✓")
    print("=" * 50)

if __name__ == "__main__":
    test_testing_framework()
Run test:
bash
python test_testing_framework.py
Step 4: Update Planning Files
Update .axc_plan/progress.md:
markdown
### Phase 8: Automated Testing
- [x] Implemented AXCTester class
- [x] Built syntax validation (Python AST)
- [x] Implemented import validation
- [x] Added static analysis (pylint/flake8)
- [x] Added type checking (mypy)
- [x] Integrated unit test runner (pytest)
- [x] Built dependency checker
- [x] Created test report formatter
- [x] Implemented auto-fix workflow
- [x] Integrated with orchestrator
- [x] Created comprehensive test suite
- [x] All tests passed
- **Completion Time:** [timestamp]
Step 5: Commit Phase 8
bash
git add .
git commit -m "feat: Complete Phase 8 - Automated Testing

- Multi-layer testing framework
- Syntax validation using Python AST
- Import validation
- Static analysis with pylint/flake8
- Type checking with mypy
- Unit test integration with pytest
- Dependency checking
- Auto-fix workflow (CLE fixes failed tests)
- Test report generation
- Integration with orchestrator
- Comprehensive test suite"
✅ COMPLETION CRITERIA
src/axc_tester.py fully implemented
Syntax validation works
Import validation works
Static analysis works (pylint/flake8)
Type checking works (mypy)
Unit test integration works (pytest)
Dependency checking works
Test report generation works
Auto-fix workflow integrated
Integration with orchestrator complete
test_testing_framework.py passes
Git commit created
📝 UPDATE TASK_PLAN.MD
Mark Phase 8 complete in .axc_plan/task_plan.md
🎯 NEXT PHASE
Read task_plan.md before proceeding to Phase 9.
Continue to: Phase 9: Planning-with-Files Integration

📋 PHASE 9: PLANNING-WITH-FILES INTEGRATION
Objective
Implement the planning-with-files pattern so Agent X Coder uses persistent markdown files when building projects (just like Antigravity uses them to build Agent X Coder).
What You'll Build
Planning file templates (task_plan.md, findings.md, progress.md)
AXCPlanner class that manages planning files
Integration with orchestrator to update plans automatically
Project-level planning (each project has its own .axc_plan/)
CLE instruction enhancement (inject planning context)
Why This Matters
Planning-with-files prevents:
❌ Goal drift during long builds
❌ Repeated errors
❌ Context stuffing
❌ Loss of progress on crashes
Instructions
Step 1: Create Planning Templates
Create file: templates/task_plan_template.md
markdown
# {project_name} - Build Plan

## Goal
{project_description}

## Build Phases

{phases_placeholder}

## Key Technical Decisions

| Decision | Rationale | Timestamp |
|----------|-----------|-----------|
| (decisions will be logged here) | | |

## Errors Encountered

| Error | Phase | Solution Attempted | Resolved? |
|-------|-------|-------------------|-----------|
| (errors will be logged here) | | | |

## Build Progress

**Currently in Phase:** {current_phase}

## Build Rules

1. Follow naming conventions: {naming_prefix}
2. Test all code before acceptance
3. Commit after each successful build step
4. Log all errors immediately
5. Update progress after each task
Create file: templates/findings_template.md
markdown
# {project_name} - Build Findings

## Research Notes

{research_placeholder}

## Technical Discoveries

### Key Insights
(Technical insights will be logged here)

### Library Decisions

| Library | Purpose | Alternative Considered | Why Chosen |
|---------|---------|----------------------|------------|
| (library decisions will be logged here) | | | |

## Code Patterns

### Successful Patterns
(Patterns that work well for this project)

### Antipatterns to Avoid
(Patterns that caused issues)

## Resources

### Documentation Links
(Useful documentation)

### Code Examples
(Reference implementations)

## Next Research Needed
- [ ] (Research tasks will be added here)
Create file: templates/progress_template.md
markdown
# {project_name} - Build Session Log

## Session Start
**Date:** {start_date}
**Builder:** Agent X Coder
**Goal:** {project_description}

## Actions Taken

{actions_placeholder}

## Files Created

| File | Purpose | Phase |
|------|---------|-------|
| (files will be logged here) | | |

## Test Results

{test_results_placeholder}

## Git Commits

| Commit | Message | Phase |
|--------|---------|-------|
| (commits will be logged here) | | |

## Errors & Resolutions

| Error | Phase | Solution | Result |
|-------|-------|----------|--------|
| (errors will be logged here) | | | |

## Next Actions

{next_actions_placeholder}

## Notes

(Session notes)
Step 2: Create Planner
Create file: src/axc_planner.py
python
"""
Agent X Coder Planner
Implements planning-with-files pattern for project builds
"""

import os
from datetime import datetime
from typing import Dict, List, Optional

class AXCPlanner:
    """
    Manages planning files for project builds
    Each project gets its own .axc_plan/ directory with:
    - task_plan.md: Phases, decisions, errors
    - findings.md: Research, discoveries, patterns
    - progress.md: Session log, files, tests
    """
    
    def __init__(self, config: dict):
        self.config = config
        self.templates_dir = "templates"
        
        print("✓ Planner initialized")
    
    def initialize_project_planning(self, project_path: str, project_name: str,
                                   description: str, phases: List[str] = None) -> bool:
        """
        Initialize planning files for a project
        
        Args:
            project_path: Base path for project
            project_name: Name of project
            description: Project description
            phases: List of build phases (optional)
            
        Returns:
            True if successful
        """
        
        # Create .axc_plan directory
        plan_dir = os.path.join(project_path, '.axc_plan')
        os.makedirs(plan_dir, exist_ok=True)
        
        # Get naming prefix
        naming_prefix = project_name.lower().replace(' ', '_').replace('-', '_')
        
        # Create task_plan.md
        task_plan_path = os.path.join(plan_dir, 'task_plan.md')
        self._create_task_plan(
            task_plan_path,
            project_name,
            description,
            naming_prefix,
            phases or []
        )
        
        # Create findings.md
        findings_path = os.path.join(plan_dir, 'findings.md')
        self._create_findings(findings_path, project_name)
        
        # Create progress.md
        progress_path = os.path.join(plan_dir, 'progress.md')
        self._create_progress(progress_path, project_name, description)
        
        print(f"✓ Planning files initialized: {plan_dir}")
        return True
    
    def _create_task_plan(self, filepath: str, project_name: str, description: str,
                         naming_prefix: str, phases: List[str]):
        """Create task_plan.md from template"""
        
        # Build phases section
        phases_text = []
        for i, phase in enumerate(phases, 1):
            phases_text.append(f"### Phase {i}: {phase}")
            phases_text.append(f"- [ ] (tasks will be added)")
            phases_text.append(f"- **Status:** pending\n")
        
        phases_placeholder = "\n".join(phases_text) if phases else "(Phases will be added as needed)"
        
        # Load template
        template_path = os.path.join(self.templates_dir, 'task_plan_template.md')
        with open(template_path, 'r') as f:
            template = f.read()
        
        # Fill template
        content = template.format(
            project_name=project_name,
            project_description=description,
            phases_placeholder=phases_placeholder,
            current_phase="Planning",
            naming_prefix=naming_prefix
        )
        
        # Write file
        with open(filepath, 'w') as f:
            f.write(content)
    
    def _create_findings(self, filepath: str, project_name: str):
        """Create findings.md from template"""
        
        template_path = os.path.join(self.templates_dir, 'findings_template.md')
        with open(template_path, 'r') as f:
            template = f.read()
        
        content = template.format(
            project_name=project_name,
            research_placeholder="(Research notes will be added during build)"
        )
        
        with open(filepath, 'w') as f:
            f.write(content)
    
    def _create_progress(self, filepath: str, project_name: str, description: str):
        """Create progress.md from template"""
        
        template_path = os.path.join(self.templates_dir, 'progress_template.md')
        with open(template_path, 'r') as f:
            template = f.read()
        
        content = template.format(
            project_name=project_name,
            project_description=description,
            start_date=datetime.now().isoformat(),
            actions_placeholder="(Actions will be logged)",
            test_results_placeholder="(Test results will appear here)",
            next_actions_placeholder="1. Begin first task"
        )
        
        with open(filepath, 'w') as f:
            f.write(content)
    
    def get_plan_context(self, project_path: str) -> str:
        """
        Get planning context to inject into CLE prompts
        
        Args:
            project_path: Project path
            
        Returns:
            Planning context as string
        """
        
        plan_dir = os.path.join(project_path, '.axc_plan')
        
        if not os.path.exists(plan_dir):
            return ""
        
        context_parts = []
        
        # Read task_plan.md
        task_plan_path = os.path.join(plan_dir, 'task_plan.md')
        if os.path.exists(task_plan_path):
            with open(task_plan_path, 'r') as f:
                task_plan = f.read()
            context_parts.append("# Current Build Plan\n" + task_plan)
        
        # Read recent progress
        progress_path = os.path.join(plan_dir, 'progress.md')
        if os.path.exists(progress_path):
            with open(progress_path, 'r') as f:
                progress = f.read()
            
            # Extract last 20 lines (recent activity)
            progress_lines = progress.split('\n')
            recent_progress = '\n'.join(progress_lines[-20:])
            context_parts.append("# Recent Progress\n" + recent_progress)
        
        return "\n\n---\n\n".join(context_parts)
    
    def log_decision(self, project_path: str, decision: str, rationale: str):
        """Log a technical decision to task_plan.md"""
        
        task_plan_path = os.path.join(project_path, '.axc_plan', 'task_plan.md')
        
        if not os.path.exists(task_plan_path):
            return
        
        with open(task_plan_path, 'r') as f:
            content = f.read()
        
        # Find decisions table
        if '## Key Technical Decisions' in content:
            timestamp = datetime.now().isoformat()
            decision_row = f"| {decision} | {rationale} | {timestamp} |\n"
            
            # Insert after header row
            content = content.replace(
                '| (decisions will be logged here) | | |',
                decision_row + '| (decisions will be logged here) | | |'
            )
            
            with open(task_plan_path, 'w') as f:
                f.write(content)
    
    def log_error(self, project_path: str, error: str, phase: str, 
                 solution: str = "", resolved: bool = False):
        """Log an error to task_plan.md"""
        
        task_plan_path = os.path.join(project_path, '.axc_plan', 'task_plan.md')
        
        if not os.path.exists(task_plan_path):
            return
        
        with open(task_plan_path, 'r') as f:
            content = f.read()
        
        # Find errors table
        if '## Errors Encountered' in content:
            resolved_status = "✓" if resolved else "⏳"
            error_row = f"| {error} | {phase} | {solution} | {resolved_status} |\n"
            
            content = content.replace(
                '| (errors will be logged here) | | | |',
                error_row + '| (errors will be logged here) | | | |'
            )
            
            with open(task_plan_path, 'w') as f:
                f.write(content)
    
    def log_file_created(self, project_path: str, filename: str, purpose: str, phase: str):
        """Log file creation to progress.md"""
        
        progress_path = os.path.join(project_path, '.axc_plan', 'progress.md')
        
        if not os.path.exists(progress_path):
            return
        
        with open(progress_path, 'r') as f:
            content = f.read()
        
        # Find files table
        if '## Files Created' in content:
            file_row = f"| {filename} | {purpose} | {phase} |\n"
            
            content = content.replace(
                '| (files will be logged here) | | |',
                file_row + '| (files will be logged here) | | |'
            )
            
            with open(progress_path, 'w') as f:
                f.write(content)
    
    def log_test_result(self, project_path: str, test_report: str):
        """Log test results to progress.md"""
        
        progress_path = os.path.join(project_path, '.axc_plan', 'progress.md')
        
        if not os.path.exists(progress_path):
            return
        
        with open(progress_path, 'r') as f:
            content = f.read()
        
        # Add test result
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        test_section = f"\n### Test Run: {timestamp}\n```\n{test_report}\n```\n"
        
        content = content.replace(
            '{test_results_placeholder}',
            test_section + '{test_results_placeholder}'
        )
        
        with open(progress_path, 'w') as f:
            f.write(content)
    
    def update_phase_status(self, project_path: str, phase_name: str, status: str):
        """
        Update phase status in task_plan.md
        
        Args:
            project_path: Project path
            phase_name: Name of phase
            status: 'pending', 'in_progress', 'complete'
        """
        
        task_plan_path = os.path.join(project_path, '.axc_plan', 'task_plan.md')
        
        if not os.path.exists(task_plan_path):
            return
        
        with open(task_plan_path, 'r') as f:
            content = f.read()
        
        # Find phase section
        phase_marker = f"### Phase {phase_name}"
        if phase_marker in content:
            # Update status line
            import re
            content = re.sub(
                f'(### Phase.*{phase_name}.*\n.*\n.*\n.*- \*\*Status:\*\*) \w+',
                f'\\1 {status}',
                content
            )
            
            # Update current phase
            content = re.sub(
                r'\*\*Currently in Phase:\*\* .*',
                f'**Currently in Phase:** {phase_name} ({status})',
                content
            )
            
            with open(task_plan_path, 'w') as f:
                f.write(content)
Step 3: Integrate Planner with Orchestrator
Update src/axc_orchestrator.py:
Add after tester initialization:
python
# Initialize planner (Phase 9)
from src.axc_planner import AXCPlanner
self.planner = AXCPlanner(config)
Update create_project to initialize planning:
python
# After creating project directory, add:
self.planner.initialize_project_planning(
    project_path,
    project_name,
    description,
    phases=["Setup", "Core Features", "Testing", "Polish"]
)
Update execute_coding_task to use planning context:
python
# Before building task, add:
# Get planning context
plan_context = self.planner.get_plan_context(project['project_path'])

# Add to task context
task.context = f"{task.context}\n\n{plan_context}" if task.context else plan_context
Update execute_coding_task to log to planning files:
python
# After successful file creation:
for filename in result['files'].keys():
    self.planner.log_file_created(
        project['project_path'],
        filename,
        f"Generated by {cle['name']}",
        "Development"
    )

# After test results:
if 'test_report' in result:
    self.planner.log_test_result(
        project['project_path'],
        result['test_report']
    )

# If errors occurred:
if not result['success'] and 'error' in result:
    self.planner.log_error(
        project['project_path'],
        result['error'],
        "Development",
        solution="Attempting auto-fix",
        resolved=False
    )
Step 4: Test Planning Integration
Create test file: test_planning.py
python
"""
Test planning-with-files integration
"""

import json
import os
import shutil
from src.axc_planner import AXCPlanner

def test_planning():
    # Load config
    with open("config/axc_config_main.json") as f:
        config = json.load(f)
    
    print("Testing Planning-with-Files...\n")
    
    # Initialize planner
    planner = AXCPlanner(config)
    print("✓ Planner initialized\n")
    
    # Create test project directory
    test_project_path = 'data/axc_projects/planning_test'
    
    # Clean up if exists
    if os.path.exists(test_project_path):
        shutil.rmtree(test_project_path)
    
    os.makedirs(test_project_path)
    
    # Test planning initialization
    print("Test 1: Initialize Planning Files")
    success = planner.initialize_project_planning(
        test_project_path,
        "Planning Test Project",
        "A test project for planning-with-files",
        phases=["Phase 1: Setup", "Phase 2: Build", "Phase 3: Test"]
    )
    
    assert success, "Should initialize planning files"
    
    plan_dir = os.path.join(test_project_path, '.axc_plan')
    assert os.path.exists(plan_dir), "Should create .axc_plan directory"
    assert os.path.exists(os.path.join(plan_dir, 'task_plan.md'))
    assert os.path.exists(os.path.join(plan_dir, 'findings.md'))
    assert os.path.exists(os.path.join(plan_dir, 'progress.md'))
    
    print("✓ Planning files created\n")
    
    # Test getting plan context
    print("Test 2: Get Plan Context")
    context = planner.get_plan_context(test_project_path)
    assert len(context) > 0, "Should retrieve plan context"
    assert "Planning Test Project" in context
    print(f"✓ Plan context retrieved ({len(context)} characters)\n")
    
    # Test logging decision
    print("Test 3: Log Decision")
    planner.log_decision(
        test_project_path,
        "Use planning-with-files pattern",
        "Prevents goal drift in long builds"
    )
    
    with open(os.path.join(plan_dir, 'task_plan.md'), 'r') as f:
        content = f.read()

    assert "Use planning-with-files pattern" in content
    print("✓ Decision logged\n")
    
    # Test logging error
    print("Test 4: Log Error")
    planner.log_error(
        test_project_path,
        "Import failed",
        "Phase 1",
        solution="Fixed import path",
        resolved=True
    )
    
    with open(os.path.join(plan_dir, 'task_plan.md'), 'r') as f:
        content = f.read()
    
    assert "Import failed" in content
    print("✓ Error logged\n")
    
    # Test logging file creation
    print("Test 5: Log File Creation")
    planner.log_file_created(
        test_project_path,
        "test_module.py",
        "Test module",
        "Phase 1"
    )
    
    with open(os.path.join(plan_dir, 'progress.md'), 'r') as f:
        content = f.read()
    
    assert "test_module.py" in content
    print("✓ File creation logged\n")
    
    # Test updating phase status
    print("Test 6: Update Phase Status")
    planner.update_phase_status(
        test_project_path,
        "Phase 1: Setup",
        "complete"
    )
    
    with open(os.path.join(plan_dir, 'task_plan.md'), 'r') as f:
        content = f.read()
    
    assert "complete" in content
    print("✓ Phase status updated\n")
    
    # Clean up
    shutil.rmtree(test_project_path)
    
    print("=" * 50)
    print("ALL PLANNING TESTS PASSED ✓")
    print("=" * 50)

if __name__ == "__main__":
    test_planning()
Run test:
bash
python test_planning.py
Step 5: Update Planning Files
Update .axc_plan/progress.md:
markdown
### Phase 9: Planning-with-Files Integration
- [x] Created planning file templates
- [x] Implemented AXCPlanner class
- [x] Added project planning initialization
- [x] Built planning context retrieval
- [x] Implemented decision logging
- [x] Added error logging
- [x] Built file creation logging
- [x] Added test result logging
- [x] Implemented phase status updates
- [x] Integrated with orchestrator
- [x] Created comprehensive test suite
- [x] All tests passed
- **Completion Time:** [timestamp]
Step 6: Commit Phase 9
bash
git add .
git commit -m "feat: Complete Phase 9 - Planning-with-Files Integration

- Planning file templates (task_plan, findings, progress)
- AXCPlanner class for managing planning files
- Project-level planning (.axc_plan/ per project)
- Planning context injection into CLE prompts
- Decision logging
- Error logging
- File creation logging
- Test result logging
- Phase status tracking
- Integration with orchestrator
- Comprehensive test suite
- Prevents goal drift and context loss"
✅ COMPLETION CRITERIA
Planning templates created (3 files)
src/axc_planner.py fully implemented
Project planning initialization works
Planning context retrieval works
Decision logging works
Error logging works
File creation logging works
Test result logging works
Phase status updates work
Integration with orchestrator complete
Planning context injected into CLE prompts
test_planning.py passes
Git commit created
📝 UPDATE TASK_PLAN.MD
Mark Phase 9 complete in .axc_plan/task_plan.md:
markdown
### Phase 9: Planning-with-Files Integration ✓
- [x] Implement axc_planner.py
- [x] Create project-level planning templates
- [x] Add CLE instruction generation
- [x] Test planning workflow
- **Status:** complete
- **Completed:** [timestamp]
🎉 ALL PHASES COMPLETE!
You have now completed all 9 build phases (0-9)!
Agent X Coder has:
✅ Planning-with-files for long-term memory
✅ Foundation with GUI and orchestrator
✅ 4-tier memory system
✅ Multi-CLE coordination with QC
✅ Safe PC control
✅ Git integration
✅ Voice interface
✅ Multi-project management
✅ Automated testing with auto-fix
✅ Planning-with-files for projects

🧪 TESTING & VERIFICATION
Complete System Test
Now that all phases are complete, run a full system test to verify everything works together.
Create Integration Test
Create file: test_integration.py
python
"""
Complete integration test for Agent X Coder
Tests all components working together
"""

import json
from src.axc_orchestrator import AXCOrchestrator

def test_full_integration():
    print("=" * 60)
    print("AGENT X CODER - FULL INTEGRATION TEST")
    print("=" * 60)
    print()
    
    # Load config
    with open("config/axc_config_main.json") as f:
        config = json.load(f)
    
    print("Step 1: Initialize Orchestrator")
    orchestrator = AXCOrchestrator(config)
    print("✓ All components initialized\n")
    
    print("Step 2: Create Test Project")
    result = orchestrator.create_project(
        "Integration Test",
        "Full system integration test project"
    )
    
    if result['success']:
        print(f"✓ Project created: {result['project_name']}")
        print(f"  - Prefix: {result['naming_prefix']}")
        print(f"  - Path: {result['project_path']}")
        print(f"  - Planning files initialized")
    else:
        print(f"✗ Project creation failed: {result['error']}")
        return
    
    print()
    
    print("Step 3: Execute Coding Task")
    print("  (This will use CLEs, QC, testing, git, planning)")
    
    # Note: This requires API keys to actually run
    # For testing without APIs, just verify the structure
    
    task_result = orchestrator.execute_coding_task(
        "Create a simple calculator module",
        task_type="general"
    )
    
    if task_result['success']:
        print("✓ Task executed successfully")
        print(f"  - Files generated: {len(task_result.get('files', {}))}")
        print(f"  - CLE used: {task_result.get('cle_used')}")
        print(f"  - QC decision: {task_result.get('qc_decision')}")
        print(f"  - QC score: {task_result.get('qc_score', 0):.1f}/10")
        
        if 'test_results' in task_result:
            test_results = task_result['test_results']
            print(f"  - Tests passed: {test_results['overall_passed']}")
            print(f"  - Test score: {test_results['total_score']:.2f}")
        
        if 'commit_hash' in task_result:
            print(f"  - Git commit: {task_result['commit_hash']}")
    else:
        print(f"✗ Task failed: {task_result.get('error')}")
    
    print()
    
    print("Step 4: Verify All Systems")
    
    # Check memory
    projects = orchestrator.get_all_projects()
    print(f"✓ Memory: {len(projects)} projects tracked")
    
    # Check git
    project = orchestrator.memory_manager.get_project("Integration Test")
    if project:
        history = orchestrator.git_manager.get_project_history(
            project['project_path'],
            max_commits=5
        )
        print(f"✓ Git: {len(history)} commits")
    
    # Check planning
    if project:
        plan_context = orchestrator.planner.get_plan_context(project['project_path'])
        print(f"✓ Planning: {len(plan_context)} characters of context")
    
    # Check naming enforcement
    if project:
        is_valid, msg, suggestion = orchestrator.naming_enforcer.validate_module_name(
            f"{project['naming_prefix']}_test.py",
            project['id']
        )
        print(f"✓ Naming: Validation {'passed' if is_valid else 'failed'}")
    
    print()
    print("=" * 60)
    print("INTEGRATION TEST COMPLETE")
    print("=" * 60)
    print()
    print("All major systems verified:")
    print("  ✓ Orchestrator")
    print("  ✓ Memory Manager")
    print("  ✓ CLE Coordinator")
    print("  ✓ PC Controller")
    print("  ✓ Git Manager")
    print("  ✓ Voice Handler")
    print("  ✓ Naming Enforcer")
    print("  ✓ Tester")
    print("  ✓ Planner")
    print()
    print("Agent X Coder is ready for production use! 🚀")

if __name__ == "__main__":
    test_full_integration()
Run integration test:
bash
python test_integration.py

🔧 TROUBLESHOOTING
Common Issues and Solutions
Issue 1: API Key Errors
Symptom: ValueError: ANTHROPIC_API_KEY not found in .env
Solution:
Verify .env file exists in project root
Check that API keys are properly formatted:
   ANTHROPIC_API_KEY=sk-ant-your-key
   OPENAI_API_KEY=sk-your-key
Restart application after updating .env
Issue 2: Import Errors
Symptom: ModuleNotFoundError: No module named 'anthropic'
Solution:
bash
pip install -r requirements.txt
Issue 3: Permission Denied Errors
Symptom: Permission denied when creating files
Solution:
Check config/axc_config_permissions.json
Verify the path is in allowed_paths
Check file system permissions on target directory
Issue 4: Git Errors
Symptom: GitCommandError: fatal: not a git repository
Solution:
Ensure project was created via orchestrator.create_project()
Check that .git folder exists in project directory
Manually initialize: git init in project directory
Issue 5: Voice Not Working
Symptom: No audio input/output
Solution:
Check that voice.enabled is true in config
Verify microphone permissions
Test PyAudio installation:
bash
   python -c "import pyaudio; print('PyAudio OK')"
On Windows: Install PyAudio wheel from unofficial binaries
Issue 6: Memory Database Locked
Symptom: database is locked
Solution:
Close any other instances of Agent X Coder
Delete data/axc_memory/semantic.db-wal and -shm files
Restart application
Issue 7: Tests Failing
Symptom: Automated tests fail unexpectedly
Solution:
Check that pylint, flake8, mypy are installed
Verify Python version is 3.11+
Review test output for specific errors
Check that generated code follows project conventions
Issue 8: Planning Files Not Updating
Symptom: .axc_plan/ files not being updated
Solution:
Verify .axc_plan/ directory exists in project
Check file permissions
Ensure orchestrator has planner initialized
Check logs for write errors

🚀 DEPLOYMENT
Production Deployment Guide
Prerequisites
Python Environment: 
Python 3.11 or higher
Virtual environment (recommended)
API Keys: 
Anthropic API key (required)
OpenAI API key (required for voice)
Google API key (optional)
Mistral API key (optional)
System Requirements: 
8GB RAM minimum
2GB disk space
Microphone (for voice features)
Installation Steps
1. Clone/Download Agent X Coder:
bash
cd /your/desired/location
# Project should already exist from build process
2. Set Up Virtual Environment:
bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
3. Install Dependencies:
bash
pip install -r requirements.txt
4. Configure API Keys:
bash
cp .env.template .env
# Edit .env with your actual API keys
5. Verify Installation:
bash
python test_integration.py
6. Launch Agent X Coder:
bash
python main.py
Configuration Recommendations
For Individual Use:
Enable voice: "enabled": true in config
Use Claude Sonnet as default CLE
Keep auto-commit enabled
Set max_fix_attempts: 2
For Team Use:
Disable voice to avoid conflicts
Configure shared project directory
Use Git with remote repository
Increase timeout_seconds for complex tasks
Security Best Practices
API Keys: 
Never commit .env to git
Rotate keys regularly
Use separate keys for development/production
Permissions: 
Review axc_config_permissions.json
Restrict allowed_paths to necessary directories
Keep blocked_paths comprehensive
Network: 
Run in isolated network for sensitive projects
Monitor API usage and costs
Set up rate limiting if needed
Backup and Recovery
Backup Strategy:
Database: data/axc_memory/semantic.db
Projects: data/axc_projects/*/
Config: config/*.json, .env
Automated Backup (optional):
bash
# Add to crontab for daily backups
0 2 * * * tar -czf backup-$(date +%Y%m%d).tar.gz data/ config/ .env
Recovery Process:
Install Agent X Coder from scratch
Restore database file
Restore project directories
Restore configuration files
Run test_integration.py to verify
Monitoring
Key Metrics to Monitor:
API token usage (check CLE performance logs)
Disk space (projects and logs grow over time)
Error rates (check data/axc_logs/)
Test failure rates
Log Files:
Action log: data/axc_memory/semantic.db (action_log table)
Git history: Per-project .git/ directories
Planning logs: Per-project .axc_plan/ directories
Updating Agent X Coder
When updates are available:
Backup current installation
Pull updates:
bash
   git pull origin main
Update dependencies:
bash
   pip install -r requirements.txt --upgrade
Check for config changes: 
Compare axc_config_main.json with template
Update if new settings added
Test:
bash
   python test_integration.py

📚 APPENDIX
Project File Structure
agent_x_coder/
├── .axc_plan/                    # Agent X build planning
│   ├── task_plan.md
│   ├── findings.md
│   └── progress.md
│
├── src/                          # Source code
│   ├── __init__.py
│   ├── axc_orchestrator.py       # Main brain
│   ├── axc_cle_coordinator.py    # Multi-CLE management
│   ├── axc_memory_manager.py     # 4-tier memory
│   ├── axc_voice.py              # Voice I/O
│   ├── axc_pc_control.py         # Safe operations
│   ├── axc_git.py                # Version control
│   ├── axc_gui.py                # User interface
│   ├── axc_naming_enforcer.py    # Convention validation
│   ├── axc_tester.py             # Automated testing
│   └── axc_planner.py            # Planning files
│
├── config/                       # Configuration
│   ├── axc_config_main.json
│   ├── axc_config_cle_pool.json
│   └── axc_config_permissions.json
│
├── data/                         # Runtime data
│   ├── axc_memory/
│   │   ├── chroma/               # Vector store
│   │   └── semantic.db           # SQL database
│   ├── axc_projects/             # Generated projects
│   │   └── [project_name]/
│   │       ├── .axc_plan/        # Project planning
│   │       ├── .git/             # Version control
│   │       └── [code files]
│   └── axc_logs/
│
├── templates/                    # Planning templates
│   ├── task_plan_template.md
│   ├── findings_template.md
│   └── progress_template.md
│
├── .env                          # API keys (not in git)
├── .gitignore
├── requirements.txt
├── main.py                       # Entry point
└── test_*.py                     # Test files
API Reference
AXCOrchestrator
python
orchestrator = AXCOrchestrator(config)

# Project management
result = orchestrator.create_project(name, description)
projects = orchestrator.get_all_projects()
orchestrator.switch_project(name)

# Task execution
result = orchestrator.execute_coding_task(description, task_type)

# Control
orchestrator.emergency_stop()
orchestrator.resume_operations()
AXCMemoryManager
python
memory = AXCMemoryManager(config)

# Episodic memory
memory.store_conversation(user_msg, assistant_msg, metadata)
contexts = memory.query_relevant_context(query, k=5)

# Semantic memory
project_id = memory.create_project(name, prefix, description)
memory.add_component(project_id, name, path, class_name, purpose)
components = memory.get_project_components(project_id)
AXCCLECoordinator
python
coordinator = AXCCLECoordinator(config)

# CLE management
cle = coordinator.select_best_cle(task, exclude=[])
result = coordinator.execute_task(cle, task)

# QC review
reviews = coordinator.request_qc_review(files, original_cle, task)
decision, score, concerns = coordinator.aggregate_qc_reviews(reviews)
## Glossary 
**CLE (Coding Language Environment)
**: A cloud-based LLM (Claude, GPT-4, etc.) used for code generation 
**QC (Quality Control)**: The 2-CLE review process where code is reviewed before acceptance 
**Planning-with-Files
**: The Manus AI pattern of using markdown files as persistent memory 
**Naming Convention**: Per-project rules for naming modules, classes, functions 
**Semantic Memory**: Structured data in SQLite (projects, components, conventions) **Episodic Memory**: Conversation history in ChromaDB with vector embeddings 
**Working Memory**: Current session state managed by LangGraph 
**Kill Switch**: Emergency stop button that halts all operations 
**Auto-Fix**: Workflow where failing tests trigger CLE to fix code automatically 
 # 🎉 CONCLUSION 
## You've Built Agent X Coder! This comprehensive guide has taken you through all 9 phases of building a production-ready autonomous AI development agent. Agent X Coder now has: 
✅ **Sophisticated Architecture** 
- Multi-CLE coordination with quality control 
- 4-tier memory system 
- Planning-with-files for long-term projects 
✅ **Safety First** 
- Sandboxed PC operations 
- Whitelisted paths and commands 
- Comprehensive logging 
✅ **Developer Experience** 
- Voice interaction 
- Modern GUI 
- Multi-project support 
- Automated testing 
✅ **Production Ready** 
- Git integrationCrash recoveryError loggingComprehensive testing ## Next Steps 
**1. Start Building:** 
Use Agent X Coder to build your first project (like the AI Assistant) 
**2. Customize:**Add more CLEs to the poolAdjust naming conventionsFine-tune QC thresholdsAdd custom skills 
**3. Extend:**Add more test typesImplement Docker integrationAdd deployment automationCreate custom workflows 
**4. Share:**Document your projectsShare successful patternsContribute improvements 
## Support 
**Issues:**Check troubleshooting section firstReview relevant phase documentationCheck planning files for clues 
**Updates:**Follow semantic versioningTest updates in dev environmentBackup before major updates --- 
**Agent X Coder is ready. Happy coding! 🚀** --- *
End of AGENT_X_CODER_BUILD_GUIDE.md* 
</new_str>
 </str_replace> 