"""
Agent X Coder - Main Entry Point
"""

import json
import sys
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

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
    
    print(">> Starting Agent X Coder...")
    
    # Load configuration
    config = load_config()
    print(f"[OK] Configuration loaded")
    
    # Initialize orchestrator
    try:
        orchestrator = AXCOrchestrator(config)
        print(f"[OK] Orchestrator initialized")
    except ValueError as e:
        print(f"Error: {e}")
        print("\nPlease create .env file with your API keys:")
        print("  cp .env.template .env")
        print("  # Then edit .env with your actual API keys")
        sys.exit(1)
    
    # Initialize GUI
    gui = AXCGui(config)
    print(f"[OK] GUI initialized")
    
    # Connect orchestrator to GUI
    # Connect orchestrator to GUI
    gui.on_send_message = lambda msg: handle_message(msg, orchestrator, gui)
    gui.on_kill_switch = orchestrator.emergency_stop
    gui.on_llm_change = orchestrator.change_llm
    
    # Wrap project change to provide feedback
    def on_project_switch(name):
        if orchestrator.change_project(name):
            gui.add_system_message(f"Switched to project: {name}")
            
    gui.on_project_change = on_project_switch
    gui.on_create_project = orchestrator.create_project
    
    # Load existing projects
    projects = orchestrator.get_all_projects()
    if projects:
        project_names = [p['project_name'] for p in projects]
        gui.project_dropdown.configure(values=project_names)
    
    if config.get('voice', {}).get('enabled', False):
        # Connect voice callbacks
        gui.on_mic_toggle = lambda: handle_mic_toggle(orchestrator, gui)
        print("[OK] Voice interface enabled")
        
        if orchestrator.voice_handler:
            # Use tkinter after method to run callback in main thread
            orchestrator.voice_handler.on_speech_detected = lambda text: gui.window.after(
                0, lambda: handle_message(text, orchestrator, gui, source="voice")
            )
    
    print(f"[OK] Agent X Coder ready!")
    print(f"\nGUI is now running. Close window to exit.")
    
    # Run GUI (blocking)
    gui.run()

def handle_mic_toggle(orchestrator: AXCOrchestrator, gui: AXCGui) -> bool:
    """Handle mic button toggle"""
    is_active = orchestrator.toggle_voice_listening()
    gui.set_mic_active(is_active)
    return is_active

def handle_message(message: str, orchestrator: AXCOrchestrator, gui: AXCGui, source: str = "text"):
    """Handle user message"""
    
    # Display user message
    if source == "voice":
        gui.add_voice_transcript(message)
    else:
        gui.add_to_transcript("User", message)
    
    gui.set_status("Processing...", "yellow")
    
    # Get response from orchestrator
    response = orchestrator.process_user_message(message, source=source)
    
    # Display response
    gui.add_to_transcript("Agent", response)
    gui.set_status("Ready", "green")

if __name__ == "__main__":
    main()
