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
    
    if config.get('voice', {}).get('enabled', False):
        # Connect voice callbacks
        gui.on_mic_toggle = lambda: handle_mic_toggle(orchestrator, gui)
        print("✓ Voice interface enabled")
        
        if orchestrator.voice_handler:
            # Use tkinter after method to run callback in main thread
            orchestrator.voice_handler.on_speech_detected = lambda text: gui.window.after(
                0, lambda: handle_message(text, orchestrator, gui, source="voice")
            )
    
    print(f"✓ Agent X Coder ready!")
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
