# Tech Is Here Pomodoro

A simple and effective Pomodoro timer built with Python and Tkinter.

## Features

- **Classic Pomodoro Timer**: 25 minutes of work followed by 5 minutes of break
- **Configurable Long Breaks**: 15 minutes after 4 completed cycles
- **Intuitive Graphical Interface** with Tkinter
- **Automatic Theme**: Light/dark mode according to the time of day
- **Keyboard Shortcuts** for quick control
- **Optional Sound Notifications** (Windows and Unix support)
- **Cycle Statistics** with automatic persistence
- **CSV Export** of usage statistics
- **Session Import** from CSV files to restore data
- **Session Reset** to start over with confirmation
- **Always on Top** window (toggle with Ctrl+T)
- **Customizable Configuration** via JSON file

## Installation

### Prerequisites

- Python 3.10 or higher
- No external dependencies at runtime (uses only the standard library)

### Local Usage

The project is designed for direct local use. No GitHub repository is required.

```bash
# Navigate to the project directory
cd "C:\Users\Sofiane\Desktop\Tech IsHere\OSSTechIsHere\tech_ishere_pomodoro"

# Launch the application
python app.py
```

## Project Structure

The project contains all necessary files in a single directory:

- `app.py` - Main application with graphical interface
- `config.py` - User configuration management
- `timer_logic.py` - Pomodoro timer logic
- `sound.py` - Sound notification management
- `version.py` - Version information
- `assets/` - Resources (icons, CSV examples)
- `README.md` - This documentation
- `README_EN.md` - English documentation
- `CHANGELOG.md` - Version history

## Usage

### Launch

```bash
python app.py
```

### Keyboard Shortcuts

- **Space**: Start/Pause timer
- **Ctrl+R**: Reset timer
- **Ctrl+S**: Skip to next cycle
- **Ctrl+T**: Toggle "Always on Top"
- **Ctrl+I**: Import session from CSV file
- **Ctrl+Shift+R**: Reset session completely

### Menu

- **File > Import Session**: Import session data from CSV file
- **File > Export Stats as CSV**: Export statistics to CSV format
- **File > Reset Session**: Reset session completely with confirmation
- **File > Exit**: Quit the application

## Configuration

Configuration is automatically saved in your user directory (`~/.techishere_pomodoro.json`).

You can customize:
- Work duration (default: 25 minutes)
- Short break duration (default: 5 minutes)
- Long break duration (default: 15 minutes)
- Number of cycles before long break (default: 4)
- Sound notifications enabled (default: disabled)

## Creating an Executable (Optional)

To create a standalone executable file:

```bash
# Install PyInstaller if necessary
pip install pyinstaller

# Create the executable
py -m PyInstaller -F -w -n "TechIsHere-Pomodoro" -i assets\app.ico --clean --add-data "assets;assets" app.py
```

The executable will be created in the `dist/` folder.

## Support

- **Platforms**: Linux, macOS, Windows
- **Python**: 3.10+
- **Graphical Interface**: Tkinter (included with Python)

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Author

2025 Tech Is Here — Sofiane SEKKAI

## Version

Current version: 1.1.0

---

*Tech Is Here Pomodoro* - A simple and effective tool to boost your productivity!