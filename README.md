# J.A.R.V.I.S. (Just A Rather Very Intelligent System)

Welcome to **J.A.R.V.I.S.**, a terminal-based, highly-interactive, and elegant AI Assistant designed to emulate Tony Stark’s home/suit AI system from the Iron Man films.

Equipped with system diagnostics, network diagnostics, weather forecasting, a safe math/calculation engine, local search protocols, personality profile selectors, and shell orchestration capabilities, JARVIS is the ultimate command center right inside your terminal.

---

## 🛠️ Features & Capabilities

- **💻 High-Tech HUD & Visual UI**: Built using the Python `rich` library to present system metrics, power states, dynamic progress bars, and status logs in a beautifully stylized layout.
- **🗣️ Dynamic Personalities (Voice Sub-routines)**:
  - `loyal` (Standard helpful, polite assistant)
  - `sarcastic` (Witty, sarcastic remarks and humorous banter)
  - `iron_man` (Armor sync mode, flight diagnostics, Avengers references)
  - `protocol` (Emergency lockdown state, critical mainframe responses)
- **⚙️ Deep System Diagnostics**: Live polling of OS, CPU cores, System RAM usage, and Mainframe storage disk spaces with a high-tech terminal scanning progress sequence.
- **🛰️ Atmospheric Weather Reports**: Fetches live weather conditions for any city worldwide using satellite telemetry (wttr.in API), with robust fallback simulations for offline operations.
- **📐 Secure Math & Computation Engine**: Parses and safely computes mathematical formulas (including trigonometry, roots, constants like `pi` and `e`) with sandboxed sanitization parameters.
- **🌐 Network Integrity & Geolocation Trace**: Queries external nodes to trace public IP, ISP details, city, region, country, and timezone.
- **🔍 Database File Scan**: Scans current project workspaces or systems using regular expressions to locate files instantly.
- **🐚 Authorized Shell Execution**: Runs terminal commands with explicit Tony Stark confirmation prompt and formatted exit stdout/stderr feeds.
- **🚀 Protocol Commands**: Includes simulated suit diagnostics (`suit status`), `house party protocol` (vanguard armor deployment sequence), and `clean sweep` (standby state reset).

---

## 🚀 Quick Start

Ensure you have Python 3.12+ and dependencies installed:

```bash
# Install dependencies
pip install rich requests

# Run the J.A.R.V.I.S. interface
python3 main.py
```

---

## 📖 Operational Commands

While inside the interactive JARVIS prompt, you can use the following commands:

| Command | Description | Security Level |
|---------|-------------|----------------|
| `help` | Displays the operational commands cheat sheet | Unrestricted |
| `diagnostics` | Performs full mainframe system and memory diagnostics | Unrestricted |
| `weather <city>` | Queries satellite atmospheric parameters for specified city | Unrestricted |
| `calculate <expr>` | Evaluates mathematical formulas (e.g. `calculate sqrt(144) + pi`) | Unrestricted |
| `network` / `ip` | Traces local IP address, geolocation, and ISP routing | Secure Node |
| `search <pattern>` | Scans workspace directories for matching files | Secure Node |
| `shell <command>` | Executes terminal shell commands with authorization confirmation | Tony Stark Admin |
| `set personality <profile>` | Switches verbal sub-routines (`loyal`, `sarcastic`, `iron_man`, `protocol`) | Unrestricted |
| `suit status` | Queries tactical armory nanoparticle and power sync level | Avenger Core |
| `house party protocol` | Launches all tactical suits to orbit and secure the perimeter | Iron Man Prime |
| `clean sweep` | Resets security posture, power metrics, and vocal sub-routines | Unrestricted |

---

## 🧪 Testing and Verification

JARVIS includes a robust and complete suite of unit tests verifying all sub-systems, including network API fallback modes, computation safety, personality management, and diagnostic parsing.

Run the test suite using `unittest`:

```bash
python3 -m unittest test_jarvis.py
```

---

## 🌌 "Sometimes you gotta run before you can walk." — Tony Stark
Enjoy your private JARVIS assistant!
