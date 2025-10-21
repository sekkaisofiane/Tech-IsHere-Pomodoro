# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.1.0] - 2025-10-09

### Added

- **Session Import Feature**: Import data from CSV files with file dialog selection
- **Session Reset Button**: Complete session reset with safety confirmation
- **Extended Keyboard Shortcuts**: Ctrl+I for import, Ctrl+Shift+R for session reset
- **Visual Always-on-Top Indicator**: Lock icon (🔒) shows when window is always on top
- **Bilingual Interface**: French/English toggle button with full translation support
- **Structure Corrections**: Project reorganization with app.py at root and fixed relative imports
- **Enhanced Icon Management**: Robust icon support for both Tkinter interface and PyInstaller executable
- **Project Cleanup**: Removed temporary development files for publication readiness

### Modified

- **Project Structure**: Complete reorganization following Python best practices
- **Import Management**: Replaced relative imports with absolute imports
- **Resource Management**: Improved PyInstaller support with dynamic paths
- **User Interface**: Added dedicated buttons for new features and visual indicators

### Fixed

- **Relative Import Issues**: Complete resolution of relative import errors
- **Inadequate Package Structure**: Fixed project organization issues
- **Resource Management**: Reliable icon and asset support in executable

## [1.0.0] - 2025-01-09

### Added

- **Complete Pomodoro Timer** with state machine for managing work/break cycles
- **Tkinter Graphical Interface** with automatic light/dark theme based on time of day
- **Customizable Configuration** with JSON persistence in user directory
- **Cycle Statistics** with automatic tracking and CSV export
- **Cross-platform Sound Notifications** (Windows: winsound, Unix: system beep)
- **Keyboard Shortcuts** for quick control (Space, Ctrl+R, Ctrl+S, Ctrl+T)
- **Always on Top Function** to keep window visible
- **Unit Tests** with unittest for timer logic and persistence
- **PyInstaller Build Script** for creating one-file executables
- **GitHub Actions CI/CD Workflow** with multi-platform matrix
- **Complete Documentation** with installation and usage instructions

### Features

- **Configurable Cycles**: 25 minutes work, 5 minutes short break, 15 minutes long break
- **Automatic Transitions**: Long break after 4 cycles
- **Automatic Persistence**: Settings and statistics saved automatically
- **Data Export**: CSV format for external analysis
- **Responsive Interface**: Adapts to time of day
- **Multi-platform Support**: (Linux, macOS, Windows)
- **Zero External Dependencies**: Standard library only

### Technical

- Modular architecture with clear separation of responsibilities
- Use of dataclasses for configuration and statistics
- Threaded state machine for precise timing management
- Callback interface to decouple business logic from GUI
- Robust error handling with default values
- PEP 8 compatible code with type annotations

### Deployment

- **Standalone Executables** generated with PyInstaller (--onefile --windowed)
- **Multi-platform Distribution** via GitHub Actions
- **Integrity Verification** with SHA256 checksums for each deliverable
- **Simple Installation**: No additional system requirements

### Notes

Initial complete version of the Tech Is Here Pomodoro project.
Standalone application running with Python standard library only.
Suitable for development or production environments.