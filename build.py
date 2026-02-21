"""
Agent X Coder - Build Script
Creates a deployable distribution package.

Usage:
    python build.py           # Build everything
    python build.py --exe     # Build PyInstaller executable only
    python build.py --dist    # Build distributable zip only
    python build.py --test    # Run tests before building
"""

import subprocess
import sys
import os
import shutil
import zipfile
from pathlib import Path
from datetime import datetime

PROJECT_ROOT = Path(__file__).parent
BUILD_DIR = PROJECT_ROOT / "build"
DIST_DIR = PROJECT_ROOT / "dist"
VERSION = "1.0.0"
APP_NAME = "AgentXCoder"


def run_cmd(cmd, description, cwd=None):
    """Run a command and print status."""
    print(f"\n{'='*60}")
    print(f"  {description}")
    print(f"{'='*60}")
    result = subprocess.run(
        cmd,
        cwd=cwd or str(PROJECT_ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        print(f"[FAIL] {description}")
        print(f"STDOUT: {result.stdout[-500:]}" if result.stdout else "")
        print(f"STDERR: {result.stderr[-500:]}" if result.stderr else "")
        return False
    print(f"[OK] {description}")
    return True


def run_tests():
    """Run all unit tests."""
    print("\n" + "=" * 60)
    print("  PHASE 1: Running Tests")
    print("=" * 60)

    python = str(PROJECT_ROOT / "venv" / "Scripts" / "python.exe")
    test_files = [
        "test_memory.py",
        "test_graph.py",
        "test_git.py",
        "test_pc_control.py",
        "test_planning.py",
        "test_project_management.py",
        "test_voice_logic.py",
        "test_automated_testing.py",
    ]

    # Filter to only existing test files
    existing_tests = []
    for tf in test_files:
        if (PROJECT_ROOT / tf).exists():
            existing_tests.append(tf)
        else:
            print(f"  [SKIP] {tf} (not found)")

    if not existing_tests:
        print("[WARNING] No test files found, skipping tests")
        return True

    result = subprocess.run(
        [python, "-m", "pytest"] + existing_tests + ["-v", "--tb=short"],
        capture_output=True,
        text=True,
        cwd=str(PROJECT_ROOT),
        encoding="utf-8",
        errors="replace",
    )

    if result.returncode == 0:
        print(f"[OK] All {len(existing_tests)} tests passed!")
        return True
    else:
        print("[FAIL] Tests failed!")
        print(result.stdout[-1000:] if result.stdout else "")
        print(result.stderr[-500:] if result.stderr else "")
        return False


def build_exe():
    """Build PyInstaller executable."""
    print("\n" + "=" * 60)
    print("  PHASE 2: Building Executable (PyInstaller)")
    print("=" * 60)

    python = str(PROJECT_ROOT / "venv" / "Scripts" / "python.exe")

    # Clean previous builds
    for d in [BUILD_DIR, DIST_DIR]:
        if d.exists():
            print(f"  Cleaning {d}...")
            shutil.rmtree(d, ignore_errors=True)

    cmd = [
        python, "-m", "PyInstaller",
        str(PROJECT_ROOT / "agent_x_coder.spec"),
        "--noconfirm",
        "--clean",
    ]

    return run_cmd(cmd, "PyInstaller Build")


def build_dist_zip():
    """Create a distributable ZIP package (no PyInstaller needed)."""
    print("\n" + "=" * 60)
    print("  PHASE 3: Creating Distribution Package")
    print("=" * 60)

    dist_name = f"{APP_NAME}-{VERSION}"
    dist_path = DIST_DIR / dist_name
    zip_path = DIST_DIR / f"{dist_name}.zip"

    # Create dist directory
    DIST_DIR.mkdir(exist_ok=True)
    if dist_path.exists():
        shutil.rmtree(dist_path)
    dist_path.mkdir()

    # Files/dirs to include
    include_files = [
        "main.py",
        "requirements.txt",
        ".env.template",
        "pyproject.toml",
    ]

    include_dirs = [
        "src",
        "config",
        "templates",
    ]

    # Copy files
    for f in include_files:
        src = PROJECT_ROOT / f
        if src.exists():
            shutil.copy2(src, dist_path / f)
            print(f"  Copied: {f}")

    # Copy directories
    for d in include_dirs:
        src = PROJECT_ROOT / d
        if src.exists():
            shutil.copytree(
                src, dist_path / d,
                ignore=shutil.ignore_patterns(
                    "__pycache__", "*.pyc", ".pytest_cache"
                ),
            )
            print(f"  Copied: {d}/")

    # Create data directory structure
    data_dirs = [
        "data/axc_projects",
        "data/axc_memory",
        "data/axc_logs",
    ]
    for d in data_dirs:
        (dist_path / d).mkdir(parents=True, exist_ok=True)
        (dist_path / d / ".gitkeep").touch()

    # Create launcher scripts
    _create_launcher_bat(dist_path)
    _create_readme(dist_path)
    _create_install_script(dist_path)

    # Create ZIP
    print(f"\n  Creating ZIP: {zip_path.name}")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, dirs, files in os.walk(dist_path):
            # Skip __pycache__
            dirs[:] = [d for d in dirs if d != "__pycache__"]
            for file in files:
                filepath = Path(root) / file
                arcname = filepath.relative_to(DIST_DIR)
                zf.write(filepath, arcname)

    size_mb = zip_path.stat().st_size / (1024 * 1024)
    print(f"[OK] Distribution package created: {zip_path}")
    print(f"     Size: {size_mb:.1f} MB")
    return True


def _create_launcher_bat(dist_path):
    """Create Windows launcher batch file."""
    bat_content = '''@echo off
title Agent X Coder
echo ============================================
echo         Agent X Coder - Launcher
echo ============================================
echo.

REM Check for Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found! Please install Python 3.10+
    echo         https://www.python.org/downloads/
    pause
    exit /b 1
)

REM Check for virtual environment
if not exist "venv\\Scripts\\python.exe" (
    echo [INFO] Creating virtual environment...
    python -m venv venv
    echo [INFO] Installing dependencies...
    venv\\Scripts\\pip.exe install -r requirements.txt
    echo [OK] Setup complete!
)

REM Check for .env
if not exist ".env" (
    echo [WARNING] No .env file found!
    echo          Copying .env.template to .env
    echo          Please edit .env with your API keys.
    copy .env.template .env
    echo.
    echo [ACTION REQUIRED] Edit .env with your API keys, then run this again.
    pause
    exit /b 0
)

echo [OK] Starting Agent X Coder...
venv\\Scripts\\python.exe main.py
if errorlevel 1 (
    echo.
    echo [ERROR] Agent X Coder crashed! Check error output above.
    pause
)
'''
    launcher = dist_path / "launch.bat"
    launcher.write_text(bat_content, encoding="utf-8")
    print("  Created: launch.bat")


def _create_install_script(dist_path):
    """Create install/setup script."""
    install_content = '''@echo off
title Agent X Coder - Setup
echo ============================================
echo       Agent X Coder - First Time Setup
echo ============================================
echo.

REM Check Python version
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found!
    echo         Please install Python 3.10 or higher from:
    echo         https://www.python.org/downloads/
    echo.
    echo         Make sure to check "Add Python to PATH" during install.
    pause
    exit /b 1
)

echo [OK] Python found
echo.

REM Create virtual environment
echo [STEP 1/3] Creating virtual environment...
python -m venv venv
echo [OK] Virtual environment created

REM Install dependencies
echo.
echo [STEP 2/3] Installing dependencies (this may take a few minutes)...
venv\\Scripts\\pip.exe install --upgrade pip
venv\\Scripts\\pip.exe install -r requirements.txt
echo [OK] Dependencies installed

REM Setup .env
echo.
echo [STEP 3/3] Configuration setup...
if not exist ".env" (
    copy .env.template .env
    echo [OK] Created .env from template
    echo.
    echo ============================================
    echo  IMPORTANT: Edit .env with your API keys!
    echo  At minimum, you need:
    echo    - ANTHROPIC_API_KEY (for Claude)
    echo    - OPENAI_API_KEY (for GPT + Voice)
    echo ============================================
) else (
    echo [OK] .env already exists
)

echo.
echo ============================================
echo  Setup complete! Run launch.bat to start.
echo ============================================
pause
'''
    install = dist_path / "install.bat"
    install.write_text(install_content, encoding="utf-8")
    print("  Created: install.bat")


def _create_readme(dist_path):
    """Create README for the distribution."""
    readme_content = f"""# Agent X Coder v{VERSION}

**AI-Powered Software Engineering Assistant**

## Quick Start

### Windows
1. Run `install.bat` to set up the environment
2. Edit `.env` with your API keys
3. Run `launch.bat` to start

### Manual Setup
```bash
# Create virtual environment
python -m venv venv

# Activate it
venv\\Scripts\\activate   # Windows
source venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Copy and configure environment
cp .env.template .env
# Edit .env with your API keys

# Run
python main.py
```

## API Keys Required

| Provider | Key Name | Required For |
|----------|----------|-------------|
| Anthropic | `ANTHROPIC_API_KEY` | Claude (primary CLE) |
| OpenAI | `OPENAI_API_KEY` | GPT-4, TTS, STT |
| Google | `GOOGLE_API_KEY` | Gemini (optional) |
| Mistral | `MISTRAL_API_KEY` | Mistral (optional) |

## Features

- **Multi-LLM Coordination**: Uses multiple AI models (Claude, GPT-4, Gemini, Mistral) with QC review
- **Memory System**: Episodic (ChromaDB) + Semantic (SQLite) memory for context-aware coding
- **LangGraph State Machine**: Structured agent workflow with planning, execution, and review
- **Git Integration**: Automatic commits, branching, rollback
- **Voice Interface**: TTS/STT with barge-in support (optional)
- **Project Management**: Multi-project support with naming conventions
- **PC Control**: Sandboxed file and terminal operations
- **Automated Testing**: Built-in pytest and pylint integration
- **Planning System**: "Planning-with-Files" methodology for complex tasks

## System Requirements

- Python 3.10+
- Windows 10/11 (primary), macOS, Linux
- 4GB+ RAM
- Internet connection (for LLM APIs)

## Project Structure

```
AgentXCoder/
  main.py                 # Entry point
  requirements.txt        # Dependencies
  .env.template          # API keys template
  config/                # Configuration files
    axc_config_main.json  # Main config
    axc_config_cle_pool.json  # CLE pool config
    axc_config_permissions.json  # Security config
  src/                   # Source code
    axc_orchestrator.py   # Central brain
    axc_gui.py           # GUI (CustomTkinter)
    axc_graph.py         # LangGraph state machine
    axc_state.py         # State definitions
    axc_memory_manager.py # Memory system
    axc_cle_coordinator.py # Multi-LLM coordination
    axc_pc_control.py    # PC operations
    axc_git.py           # Git integration
    axc_voice.py         # Voice I/O
    axc_naming_enforcer.py # Naming rules
    axc_planner.py       # Planning system
    axc_test_runner.py   # Test runner
  templates/             # Planning templates
  data/                  # Runtime data
    axc_projects/        # User projects
    axc_memory/          # Memory databases
    axc_logs/            # Activity logs
```

Built: {datetime.now().strftime('%Y-%m-%d')}
"""
    readme_path = dist_path / "README.md"
    readme_path.write_text(readme_content, encoding="utf-8")
    print("  Created: README.md")


def main():
    args = sys.argv[1:]

    print("=" * 60)
    print(f"  Agent X Coder Build System v{VERSION}")
    print(f"  {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    do_test = "--test" in args or not args
    do_exe = "--exe" in args
    do_dist = "--dist" in args or not args

    success = True

    # Run tests
    if do_test:
        if not run_tests():
            print("\n[ABORT] Tests failed. Fix tests before building.")
            sys.exit(1)

    # Build executable
    if do_exe:
        if not build_exe():
            success = False
            print("[WARNING] Executable build failed")

    # Build distribution ZIP
    if do_dist:
        if not build_dist_zip():
            success = False
            print("[WARNING] Distribution package failed")

    # Summary
    print("\n" + "=" * 60)
    print("  BUILD SUMMARY")
    print("=" * 60)

    if success:
        print("[OK] Build complete!")
        if do_dist:
            zip_path = DIST_DIR / f"{APP_NAME}-{VERSION}.zip"
            if zip_path.exists():
                print(f"\n  Distribution: {zip_path}")
                print(f"  Size: {zip_path.stat().st_size / (1024*1024):.1f} MB")
        if do_exe:
            exe_dir = DIST_DIR / APP_NAME
            if exe_dir.exists():
                print(f"\n  Executable: {exe_dir / 'AgentXCoder.exe'}")
    else:
        print("[WARNING] Build completed with warnings")

    print()


if __name__ == "__main__":
    main()
