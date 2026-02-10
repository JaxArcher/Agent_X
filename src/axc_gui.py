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
        self.on_create_project: Optional[Callable] = None
        
        self._initialize_window()
        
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
        dialog = ctk.CTkInputDialog(
            text="Enter Project Name:",
            title="New Project"
        )
        project_name = dialog.get_input()
        
        if project_name:
            # Ask for description
            desc_dialog = ctk.CTkInputDialog(
                text="Enter Project Description (optional):",
                title="Project Description"
            )
            description = desc_dialog.get_input() or ""
            
            if self.on_create_project:
                self.set_status("Creating project...", "yellow")
                result = self.on_create_project(project_name, description)
                
                if result.get('success'):
                    self.add_system_message(f"✅ Project '{project_name}' created successfully")
                    self.set_status("Project Created", "green")
                    
                    # Update dropdown
                    current_values = list(self.project_dropdown.cget("values"))
                    if "No Project" in current_values and len(current_values) == 1:
                        current_values = []
                    
                    if project_name not in current_values:
                        current_values.append(project_name)
                        self.project_dropdown.configure(values=current_values)
                    
                    self.project_dropdown.set(project_name)
                    
                    # Trigger change
                    self._on_project_changed(project_name)
                    
                else:
                    self.add_system_message(f"❌ Failed to create project: {result.get('error')}")
                    self.set_status("Error", "red")
    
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
