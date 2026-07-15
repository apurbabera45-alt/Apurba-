#!/usr/bin/env python3
"""
J.A.R.V.I.S. (Just A Rather Very Intelligent System) Main Interface
Created to assist Tony Stark in managing local resources, security, and information.
"""

import sys
import time
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from jarvis import JarvisAssistant

console = Console()

def print_welcome_sequence(assistant: JarvisAssistant):
    """Plays a beautiful high-tech system load animation sequence."""
    console.clear()

    # Grid startup visualization
    welcome_banner = """
    ██╗  ██╗██████╗ ██████╗  ██████╗     ██╗  ██╗██╗   ██╗██████╗
    ██║  ██║██╔══██╗██╔══██╗██╔════╝     ██║  ██║██║   ██║██╔══██╗
    ███████║██║  ██║██████╔╝██║  ███╗    ███████║██║   ██║██║  ██║
    ██╔══██║██║  ██║██╔══██╗██║   ██║    ██╔══██║██║   ██║██║  ██║
    ██║  ██║██████╔╝██║  ██║╚██████╔╝    ██║  ██║╚██████╔╝██████╔╝
    ╚═╝  ╚═╝╚═════╝ ╚═╝  ╚═╝ ╚═════╝     ╚═╝  ╚═╝ ╚═════╝ ╚═════╝
    """

    console.print(Text(welcome_banner, style="bold cyan"))
    console.print("[dim cyan]Initializing Neural Network Synapses...[/dim cyan]")
    time.sleep(0.15)
    console.print("[dim cyan]Syncing with Stark Industries Global Network Nodes...[/dim cyan]")
    time.sleep(0.15)
    console.print("[dim cyan]Establishing Satellite Uplink (STARK-SAT-04)...[/dim cyan]")
    time.sleep(0.15)
    console.print("[dim green]Handshake complete. Mainframe established.[/dim green]\n")
    time.sleep(0.1)

    # Display HUD Panel
    console.print(assistant.get_hud_header())
    console.print()

    # Introduce Jarvis
    assistant.typewriter_speak(assistant.personality.get_greeting())

def main():
    # Instantiate the Jarvis system
    assistant = JarvisAssistant()

    # Start the welcome HUD sequence
    try:
        print_welcome_sequence(assistant)
    except KeyboardInterrupt:
        console.print("\n[bold red]Initialization Interrupted by Host.[/bold red]")
        sys.exit(1)

    # Enter main user interactive loop
    while True:
        try:
            # Render a high-tech Stark input prompt
            prompt_symbol = f"[bold gold3]Tony Stark[/bold gold3] [bold cyan]➔[/bold cyan] "
            user_input = console.input(prompt_symbol)

            # Check for exit conditions
            input_clean = user_input.strip().lower()
            if input_clean in ["exit", "quit", "power down", "shut down", "goodnight jarvis"]:
                assistant.typewriter_speak("Powering down primary sub-processors and going offline. Sleep well, Mr. Stark.")
                break

            # Process command via assistant logic
            assistant.process_command(user_input)
            console.print() # spacer

            # Update HUD and display every turn to keep the high-tech interface feeling live
            console.print(assistant.get_hud_header())
            console.print()

        except KeyboardInterrupt:
            console.print("\n")
            assistant.typewriter_speak("Session suspended abruptly. Saving all local cache logs and standby routines... Goodnight, Sir.")
            break
        except Exception as e:
            console.print(f"\n[bold red]Mainframe Parsing Error:[/bold red] {str(e)}")
            console.print("[dim]Re-initializing input listeners...[/dim]\n")

if __name__ == "__main__":
    main()
