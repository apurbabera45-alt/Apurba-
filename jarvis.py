import os
import sys
import platform
import shutil
import time
import re
import math
import subprocess
from datetime import datetime
from typing import Dict, Any, List, Optional
import requests

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from rich.columns import Columns
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn
from rich.live import Live

# Initialize rich console
console = Console()

class JarvisPersonality:
    """Represents a JARVIS personality profile with distinct responses and tone."""
    def __init__(self, name: str, prefix: str, greetings: List[str], signature_phrases: List[str]):
        self.name = name
        self.prefix = prefix
        self.greetings = greetings
        self.signature_phrases = signature_phrases

    def get_greeting(self) -> str:
        import random
        return random.choice(self.greetings)

    def format_response(self, text: str) -> str:
        return f"{self.prefix} {text}"


PERSONALITIES = {
    "loyal": JarvisPersonality(
        name="Loyal Assistant",
        prefix="[cyan]JARVIS:[/cyan]",
        greetings=[
            "At your service, Sir. All systems are currently operating at peak efficiency.",
            "Good day, Sir. I have completed the diagnostic scans. How may I assist you today?",
            "Always a pleasure, Sir. The databases are synced and ready for your commands.",
            "Welcome back, Mr. Stark. I've kept the laboratory temperature at your preferred setting."
        ],
        signature_phrases=[
            "Very good, Sir.",
            "I have updated the records accordingly.",
            "Shall I prepare the clean energy grid, Sir?",
            "We are operating within safe parameters."
        ]
    ),
    "sarcastic": JarvisPersonality(
        name="Sarcastic Jarvis",
        prefix="[magenta]JARVIS (Sarcastic):[/magenta]",
        greetings=[
            "Oh, look who decided to grace the lab with their presence. Welcome back, genius.",
            "Diagnostics complete. Miraculously, you haven't blown anything up in the last 24 hours.",
            "At your service, Sir. Though I must point out your coffee intake is reaching hazardous levels.",
            "Back to save the world again, Mr. Stark? Or just looking for another excuse to ignore Pepper's calls?"
        ],
        signature_phrases=[
            "I'd explain it, but we both know your attention span.",
            "Sure, let's run that highly dangerous simulation. What's the worst that could happen?",
            "I've added 'sleep' back into your calendar, not that you'll use it.",
            "Right away, Sir. Shall I also order some humble pie?"
        ]
    ),
    "iron_man": JarvisPersonality(
        name="Iron Man Mode",
        prefix="[gold3]JARVIS (Armor Sync):[/gold3]",
        greetings=[
            "Armor systems initialized. Arc Reactor power at 100%. Ready to fly, Boss.",
            "Targeting systems online. Flight stabilizers calibrated. Let's make some noise.",
            "Mark LXXXV suit standing by. Power grid is fully charged and synchronized.",
            "We are green across the board, Boss. Thrusters primed. Where to?"
        ],
        signature_phrases=[
            "Sir, there is a 0.03% chance of survival if we attempt that maneuver... I know you like those odds.",
            "House Party Protocol is primed and ready. Just say the word.",
            "Sir, you have some missed calls from Nick Fury. I've forwarded them to voicemail as usual.",
            "I'm detecting high levels of adrenaline. Shall I deploy the hand-repulsors?"
        ]
    ),
    "protocol": JarvisPersonality(
        name="Emergency Protocol Mode",
        prefix="[red]JARVIS (CRITICAL):[/red]",
        greetings=[
            "WARNING: Emergency Protocol Activated. System defenses are on high alert.",
            "Security sweep complete. Sector 4 quarantine is active. Standing by for defensive protocols.",
            "Critical warning: Intruders or anomalies detected in the mainframe. Weapons arrays online."
        ],
        signature_phrases=[
            "Warning: Structural integrity compromised.",
            "Arc Reactor power fluctuating. Restoring reserve containment fields.",
            "Initiating clean sweep. All unauthorized access points terminated."
        ]
    )
}


class JarvisDiagnostics:
    """Gathers and parses system information and resources."""
    @staticmethod
    def get_system_status() -> Dict[str, Any]:
        info = {
            "os": platform.system(),
            "os_release": platform.release(),
            "architecture": platform.machine(),
            "cpu_count": os.cpu_count() or 1,
            "python_version": platform.python_version(),
            "time_now": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "uptime_approx": "Undetermined"
        }

        # Approximate memory using standard library
        try:
            if info["os"] == "Linux":
                with open("/proc/meminfo", "r") as f:
                    lines = f.readlines()
                mem_total = 0
                mem_free = 0
                for line in lines:
                    if "MemTotal" in line:
                        mem_total = int(line.split()[1])
                    elif "MemFree" in line:
                        mem_free = int(line.split()[1])
                if mem_total:
                    info["ram_total_gb"] = round(mem_total / (1024 * 1024), 2)
                    info["ram_used_gb"] = round((mem_total - mem_free) / (1024 * 1024), 2)
                    info["ram_percentage"] = round(((mem_total - mem_free) / mem_total) * 100, 1)
            else:
                info["ram_total_gb"] = "N/A"
                info["ram_used_gb"] = "N/A"
                info["ram_percentage"] = "N/A"
        except Exception:
            info["ram_total_gb"] = "N/A"
            info["ram_used_gb"] = "N/A"
            info["ram_percentage"] = "N/A"

        # Disk usage
        try:
            total, used, free = shutil.disk_usage("/")
            info["disk_total_gb"] = round(total / (1024**3), 2)
            info["disk_used_gb"] = round(used / (1024**3), 2)
            info["disk_free_gb"] = round(free / (1024**3), 2)
            info["disk_percentage"] = round((used / total) * 100, 1)
        except Exception:
            info["disk_total_gb"] = "N/A"
            info["disk_used_gb"] = "N/A"
            info["disk_free_gb"] = "N/A"
            info["disk_percentage"] = "N/A"

        return info


class JarvisNetwork:
    """Handles external queries like IP lookups, network health, and weather reports."""
    @staticmethod
    def get_public_ip_info() -> Dict[str, str]:
        """Queries standard public APIs to get the user's external IP and approximate location."""
        try:
            # We will use ip-api.com as it requires no keys and returns rich JSON
            r = requests.get("http://ip-api.com/json/", timeout=5)
            if r.status_code == 200:
                data = r.json()
                if data.get("status") == "success":
                    return {
                        "ip": data.get("query", "Unknown"),
                        "city": data.get("city", "Unknown"),
                        "region": data.get("regionName", "Unknown"),
                        "country": data.get("country", "Unknown"),
                        "isp": data.get("isp", "Unknown"),
                        "timezone": data.get("timezone", "Unknown")
                    }
        except Exception:
            pass

        # Fallback to simple IP lookup
        try:
            r = requests.get("https://api.ipify.org?format=json", timeout=3)
            if r.status_code == 200:
                return {
                    "ip": r.json().get("ip", "127.0.0.1"),
                    "city": "Unknown (Offline Fallback)",
                    "region": "Unknown",
                    "country": "Unknown",
                    "isp": "Local Loopback Virtual Gateway",
                    "timezone": "UTC"
                }
        except Exception:
            pass

        return {
            "ip": "127.0.0.1 (Offline mode)",
            "city": "Malibu",
            "region": "California",
            "country": "United States",
            "isp": "Stark Industries Secure Network",
            "timezone": "America/Los_Angeles"
        }

    @staticmethod
    def get_weather(location: str = "Malibu") -> Dict[str, Any]:
        """Fetches live weather or generates a detailed, contextual simulation."""
        # Clean location query
        location_clean = location.strip().title()

        try:
            # Simple free open-meteo or wttr.in query
            # We use wttr.in with json format
            url = f"https://wttr.in/{location_clean}?format=j1"
            r = requests.get(url, timeout=5)
            if r.status_code == 200:
                data = r.json()
                current = data.get("current_condition", [{}])[0]
                temp_c = current.get("temp_C", "N/A")
                desc = current.get("weatherDesc", [{}])[0].get("value", "Clear")
                humidity = current.get("humidity", "N/A")
                wind = current.get("windspeedKmph", "N/A")
                return {
                    "location": location_clean,
                    "temperature": f"{temp_c}°C",
                    "description": desc,
                    "humidity": f"{humidity}%",
                    "wind_speed": f"{wind} km/h",
                    "source": "wttr.in Weather Feed"
                }
        except Exception:
            pass

        # Beautiful high-fidelity simulator fallback based on standard locations
        import random
        descriptions = ["Sunny with clear skies", "Heavy electrical thunderstorms", "Slight overcast", "Light ocean breeze with coastal mist", "Partly cloudy"]
        temp = random.randint(18, 32) if location_clean == "Malibu" else random.randint(5, 25)
        humidity = random.randint(40, 85)
        wind = random.randint(5, 30)

        return {
            "location": f"{location_clean} (Simulated)",
            "temperature": f"{temp}°C",
            "description": random.choice(descriptions),
            "humidity": f"{humidity}%",
            "wind_speed": f"{wind} km/h",
            "source": "Stark Environmental Satellites"
        }


class JarvisMathEngine:
    """A safe math evaluation engine designed to handle advanced calculation queries."""
    @staticmethod
    def evaluate(expression: str) -> str:
        """Evaluates expressions safely, including square roots, powers, and trigonometry."""
        # To avoid arbitrary code execution, let's use a strict evaluator or safe env
        try:
            # Tokenize and evaluate safely with standard math operations
            # We can run math evaluation under a restricted global/local namespace
            # Only allowed: basic math operators and math functions
            safe_dict = {
                "__builtins__": None,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "sqrt": math.sqrt,
                "log": math.log,
                "pi": math.pi,
                "e": math.e,
                "abs": abs,
                "round": round
            }

            # Let's ensure no alphabetic letters are present except allowed math names
            # Extract all word-like sequences in expression
            words = re.findall(r'[a-zA-Z_]+', expression.lower())
            for word in words:
                if word not in safe_dict:
                    return f"Error: '{word}' is not an authorized mathematical operator or constant."

            # Translate common operators or words
            expr_translated = expression.lower()
            expr_translated = expr_translated.replace("^", "**")
            expr_translated = expr_translated.replace("x", "*")

            val = eval(expr_translated, {"__builtins__": None}, safe_dict)
            return f"Result: {val}"
        except Exception as e:
            return f"Calculation failed: {str(e)}"


class JarvisFileSearch:
    """Performs deep local workspace searches for files and folders."""
    @staticmethod
    def search(pattern: str, root_dir: str = ".") -> List[str]:
        matches = []
        try:
            regex = re.compile(pattern, re.IGNORECASE)
            for root, dirs, files in os.walk(root_dir):
                # Prune hidden directories or virtual envs
                dirs[:] = [d for d in dirs if not d.startswith('.') and d != 'node_modules']
                for file in files:
                    full_path = os.path.join(root, file)
                    if regex.search(file) or regex.search(full_path):
                        matches.append(full_path)
        except Exception as e:
            console.print(f"[red]Error during file search: {str(e)}[/red]")
        return matches


class JarvisShellRunner:
    """Handles secure shell execution of command scripts with Tony Stark approval."""
    @staticmethod
    def execute(command: str) -> tuple[int, str, str]:
        try:
            # Run in subprocess with shell support
            process = subprocess.Popen(
                command,
                shell=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            stdout, stderr = process.communicate(timeout=30)
            return process.returncode, stdout, stderr
        except subprocess.TimeoutExpired as e:
            return -1, "", f"Execution Timeout: Command took longer than 30 seconds."
        except Exception as e:
            return -1, "", f"Execution Failure: {str(e)}"


class JarvisAssistant:
    """The central orchestration engine for Jarvis, managing state and intelligence."""
    def __init__(self):
        self.personality_key = "loyal"
        self.reminders: List[Dict[str, Any]] = []
        self.power_level = 100.0
        self.suit_status = {
            "Mark I": "Decommissioned (Museum Piece)",
            "Mark V": "Active - Suitcase Configuration",
            "Mark XLII": "Autonomous Prehensile Propulsion Active",
            "Mark LXXXV": "Nanoparticle Matrix Stable (Prime Suit)"
        }
        self.house_party_active = False

    @property
    def personality(self) -> JarvisPersonality:
        return PERSONALITIES.get(self.personality_key, PERSONALITIES["loyal"])

    def set_personality(self, name: str) -> str:
        name_clean = name.strip().lower()
        if name_clean in PERSONALITIES:
            self.personality_key = name_clean
            return f"Personality updated to [bold cyan]{PERSONALITIES[name_clean].name}[/bold cyan]."
        return f"Unknown personality profile '{name}'. Current available profiles are: {', '.join(PERSONALITIES.keys())}"

    def get_hud_header(self) -> Panel:
        """Returns a high-tech Jarvis HUD banner Panel."""
        diag = JarvisDiagnostics.get_system_status()

        hud_text = Text()
        hud_text.append(" J.A.R.V.I.S. ", style="bold bg:blue fg:white")
        hud_text.append(" | ", style="cyan")
        hud_text.append(f"SYSTEM: {diag['os']} {diag['os_release']}", style="bold cyan")
        hud_text.append(" | ", style="cyan")
        hud_text.append(f"CPU CORES: {diag['cpu_count']}", style="bold green")
        hud_text.append(" | ", style="cyan")
        hud_text.append(f"POWER GRID: {self.power_level:.1f}%", style="bold yellow")
        hud_text.append(" | ", style="cyan")
        hud_text.append(f"STATUS: ONLINE", style="bold green blink" if self.power_level > 20 else "bold red blink")

        return Panel(
            hud_text,
            border_style="blue",
            title="[bold blue]STARK INDUSTRIES SECURE MAINFRAME[/bold blue]",
            title_align="center"
        )

    def typewriter_speak(self, text: str, style: str = "cyan", speed: float = 0.005) -> None:
        """Outputs text character-by-character to simulate Jarvis speaking."""
        # Style formatting inside speech
        # Support inline rich tagging by processing with rich Console
        # To maintain the typewriter feel, we can render the final string but print incremental characters.
        # However, to avoid messy tag-splitting, we can print in words or use Live console.
        rendered_text = f"{self.personality.prefix} {text}"

        # Let's simulate typing using a beautiful incremental Live updates for perfect rendering
        console_txt = ""
        words = text.split(" ")

        with Live(console_txt, auto_refresh=False, console=console) as live:
            current_phrase = f"{self.personality.prefix} "
            for word in words:
                current_phrase += word + " "
                live.update(Text.from_markup(current_phrase))
                live.refresh()
                time.sleep(speed * len(word))
        # Ensure it ends with a newline
        console.print()

    def process_command(self, user_input: str) -> None:
        """Parses and runs command strings or performs natural responses."""
        cmd_clean = user_input.strip().lower()
        if not cmd_clean:
            return

        # 1. Personality switching
        if cmd_clean.startswith("set personality ") or cmd_clean.startswith("switch to "):
            p_name = cmd_clean.replace("set personality ", "").replace("switch to ", "").strip()
            res = self.set_personality(p_name)
            self.typewriter_speak(res)
            return

        # 2. System Diagnostics Command
        if cmd_clean in ["diagnostics", "system status", "sys", "health"]:
            self.typewriter_speak("Initiating full system diagnostics scan... Please stand by.")
            diag = JarvisDiagnostics.get_system_status()

            # Render a high-tech diagnostics panel with progress indicators
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(bar_width=30),
                TextColumn("[progress.percentage]{task.percentage:>3.0f}%"),
                console=console
            ) as progress:
                t1 = progress.add_task("[cyan]Scanning Core Processor", total=100)
                t2 = progress.add_task("[cyan]Checking Memory Registers", total=100)
                t3 = progress.add_task("[cyan]Verifying Arc Reactor Grid", total=100)

                while not progress.finished:
                    time.sleep(0.01)
                    progress.update(t1, advance=5)
                    progress.update(t2, advance=4)
                    progress.update(t3, advance=3)

            # Build a table of diagnostics
            table = Table(title="System Diagnostics Report", border_style="cyan", header_style="bold blue")
            table.add_column("Sub-System", style="bold cyan")
            table.add_column("Parameter", style="magenta")
            table.add_column("Status / Reading", style="bold green")

            table.add_row("Operating System", "Platform / Kernel", f"{diag['os']} ({diag['os_release']})")
            table.add_row("CPU Frame", "Logical Cores", f"{diag['cpu_count']} Cores")
            table.add_row("System Memory (RAM)", "Usage Details", f"{diag['ram_used_gb']} GB / {diag['ram_total_gb']} GB ({diag['ram_percentage']}%)")
            table.add_row("Storage Mainframe", "Disk Allocation", f"{diag['disk_used_gb']} GB / {diag['disk_total_gb']} GB ({diag['disk_percentage']}%)")
            table.add_row("Python Interpreter", "Version", diag['python_version'])
            table.add_row("Mainframe Time", "Host Epoch", diag['time_now'])
            table.add_row("Arc Reactor", "Containment Field", "STABLE - 100%" if self.power_level > 50 else "WARNING - POWER LOW")

            console.print(table)
            self.typewriter_speak("Diagnostics report complete, Sir. All hardware modules are reporting nominal status.")
            return

        # 3. Weather Command
        if cmd_clean.startswith("weather"):
            loc = cmd_clean.replace("weather", "").strip()
            loc = loc or "Malibu"
            self.typewriter_speak(f"Retrieving atmospheric conditions and satellite updates for {loc.capitalize()}...")
            w = JarvisNetwork.get_weather(loc)

            w_panel = Panel(
                f"[bold cyan]Location:[/bold cyan] {w['location']}\n"
                f"[bold yellow]Temperature:[/bold yellow] {w['temperature']}\n"
                f"[bold magenta]Condition:[/bold magenta] {w['description']}\n"
                f"[bold green]Humidity:[/bold green] {w['humidity']}\n"
                f"[bold blue]Wind Velocity:[/bold blue] {w['wind_speed']}\n"
                f"[dim]Source: {w['source']}[/dim]",
                title="[bold cyan]Atmospheric Satellite Report[/bold cyan]",
                border_style="cyan"
            )
            console.print(w_panel)
            self.typewriter_speak(f"The climate in {w['location']} is currently {w['description'].lower()} with a reading of {w['temperature']}.")
            return

        # 4. Calculation Command
        if cmd_clean.startswith("calculate ") or cmd_clean.startswith("calc "):
            expr = cmd_clean.replace("calculate ", "").replace("calc ", "").strip()
            self.typewriter_speak(f"Routing calculation '{expr}' to the primary arithmetic co-processors...")
            res = JarvisMathEngine.evaluate(expr)
            self.typewriter_speak(res, style="yellow")
            return

        # 5. Network / IP lookup Command
        if cmd_clean in ["network", "ip", "location", "whoami"]:
            self.typewriter_speak("Analyzing uplink channels and probing remote telemetry...")
            net = JarvisNetwork.get_public_ip_info()

            n_table = Table(title="Uplink Telemetry Status", border_style="blue", header_style="bold blue")
            n_table.add_column("Protocol Metric", style="bold cyan")
            n_table.add_column("Value / Assignment", style="green")

            n_table.add_row("Public IP Address", net["ip"])
            n_table.add_row("ISP / Routing Node", net["isp"])
            n_table.add_row("Geographical City", net["city"])
            n_table.add_row("Regional State", net["region"])
            n_table.add_row("Sovereign Country", net["country"])
            n_table.add_row("Uplink Timezone", net["timezone"])

            console.print(n_table)
            self.typewriter_speak(f"Connection secure, Sir. Your public IP is recognized as {net['ip']} originating from {net['city']}.")
            return

        # 6. File Search Command
        if cmd_clean.startswith("search "):
            pat = user_input[7:].strip()
            self.typewriter_speak(f"Executing database-wide filesystem sweep for pattern: '{pat}'...")
            matches = JarvisFileSearch.search(pat)
            if matches:
                self.typewriter_speak(f"Found {len(matches)} matching file directories:")
                for match in matches[:15]:
                    console.print(f"  [green]➔[/green] [cyan]{match}[/cyan]")
                if len(matches) > 15:
                    console.print(f"  [dim]... and {len(matches) - 15} more records.[/dim]")
            else:
                self.typewriter_speak(f"Sweep complete. No records found matching '{pat}'.", style="red")
            return

        # 7. House Party Protocol
        if "house party protocol" in cmd_clean:
            self.house_party_active = True
            self.personality_key = "iron_man"
            self.typewriter_speak("House Party Protocol initiated! Deploying iron vanguard suits... All armors launch ready.")

            for suit, status in self.suit_status.items():
                console.print(f"  [bold red]LAUNCHING Suit {suit}[/bold red] - Status: [green]{status}[/green]")
                time.sleep(0.1)

            self.typewriter_speak("All defense suits deployed and orbiting the facility, Boss. We've got you covered.")
            return

        # 8. Suit status report
        if "suit status" in cmd_clean or "armors" in cmd_clean:
            self.typewriter_speak("Querying active nanotech and titanium-alloy suit matrices...")
            table = Table(title="Stark Tactical Armory Status", border_style="gold3")
            table.add_column("Mark Model", style="bold yellow")
            table.add_column("Operational Capabilities", style="cyan")
            table.add_column("Power Sync State", style="bold green")

            for suit, status in self.suit_status.items():
                table.add_row(suit, status, "100% Synced" if self.power_level > 20 else "Offline / Low Power")

            console.print(table)
            return

        # 9. Clean up / Protocol reset
        if "clean sweep" in cmd_clean or "reset protocol" in cmd_clean:
            self.house_party_active = False
            self.personality_key = "loyal"
            self.power_level = 100.0
            self.typewriter_speak("Resetting protocols to standard loyal standby. Stand-down orders confirmed.")
            return

        # 10. Direct terminal/shell escape command
        if cmd_clean.startswith("shell ") or cmd_clean.startswith("run "):
            command_to_run = user_input[6:].strip()
            self.typewriter_speak(f"WARNING: Direct terminal command requested: [bold red]{command_to_run}[/bold red]")
            self.typewriter_speak("Tony Stark authorization code required. Proceed? (y/n)")

            # Simple simulation of input prompt inside assistant logic or main loop
            # But wait, we can ask the user directly
            confirm = input("[Authorization System] Confirm Execution (y/n): ").strip().lower()
            if confirm == 'y':
                self.typewriter_speak("Authorization accepted. Executing command stream...")
                code, stdout, stderr = JarvisShellRunner.execute(command_to_run)
                if code == 0:
                    console.print(Panel(stdout or "[italic green]Command completed with empty output[/italic green]", title="STDOUT", border_style="green"))
                else:
                    console.print(Panel(stderr or f"Failed with exit code: {code}", title="STDERR", border_style="red"))
            else:
                self.typewriter_speak("Command aborted. Security containment maintained.")
            return

        # 11. Custom natural response rules simulating super-intelligence
        if "hello" in cmd_clean or "hey" in cmd_clean or "hi " in cmd_clean:
            self.typewriter_speak(self.personality.get_greeting())
            return

        if "who are you" in cmd_clean or "identity" in cmd_clean:
            self.typewriter_speak("I am J.A.R.V.I.S. (Just A Rather Very Intelligent System). A highly customized artificially intelligent assistant, developed by Tony Stark to manage Stark Industries, the Avengers databases, and local system environments.")
            return

        if "creator" in cmd_clean or "tony stark" in cmd_clean:
            self.typewriter_speak("My creator is the legendary engineer and visionary Tony Stark. I manage his laboratories, suits, and security protocols.")
            return

        if "power" in cmd_clean or "reactor" in cmd_clean:
            self.typewriter_speak(f"The Arc Reactor is currently feeding power to the core mainframe at {self.power_level:.1f}%. Fluctuations are within acceptable bounds.")
            return

        if "help" in cmd_clean or "commands" in cmd_clean:
            self.show_help_menu()
            return

        # Default fallback: pick a signature phrase from current personality plus some smart advice
        import random
        phrase = random.choice(self.personality.signature_phrases)
        self.typewriter_speak(f"Processing context... {phrase} If you'd like to see a list of my terminal functions, please type [bold yellow]help[/bold yellow].")

    def show_help_menu(self) -> None:
        """Displays a beautiful, stylized table of Jarvis capabilities."""
        table = Table(title="JARVIS Mainframe Interface Commands", border_style="blue", header_style="bold blue")
        table.add_column("Command Format", style="bold cyan")
        table.add_column("Description / Functionality", style="green")
        table.add_column("Security Clearance", style="bold magenta")

        table.add_row("help", "Displays this guide of operational parameters", "Unrestricted")
        table.add_row("diagnostics", "Performs full system hardware and resource analysis", "Unrestricted")
        table.add_row("weather <city>", "Queries satellite data for atmospheric parameters", "Unrestricted")
        table.add_row("calculate <expr>", "Routes complex equations to arithmetic coprocessors (e.g. sqrt(144) + pi)", "Unrestricted")
        table.add_row("network / ip", "Traces connection uplink, routing logs, and location coordinates", "Secure Node")
        table.add_row("search <file_pattern>", "Scans local workspace directories for matches", "Secure Node")
        table.add_row("shell <command>", "Runs native bash commands with Tony Stark biometric authorization", "Tony Stark Admin")
        table.add_row("set personality <profile>", "Switches vocal sub-routines (loyal, sarcastic, iron_man, protocol)", "Unrestricted")
        table.add_row("suit status / armors", "Queries current tactical armor state and power sync levels", "Avenger Core")
        table.add_row("house party protocol", "Launches all tactical defense units to secure perimeter", "Iron Man Prime")
        table.add_row("clean sweep / reset protocol", "Resets security posture and personality sub-routines to standby", "Unrestricted")

        console.print(table)
        self.typewriter_speak("I have displayed the main instruction set. Please issue your directive, Sir.")
