from pathlib import Path

# ==============================
# JARVIS Project Bootstrapper
# ==============================

ROOT = Path(__file__).parent

folders = [
    "src",
    "src/core",
    "src/brain",
    "src/database",
    "src/memory",
    "src/tools",
    "src/voice",
    "src/vision",
    "src/ui",
    "docs",
    "tests",
    "logs",
    "assets",
    "data",
    "config",
]

files = [
    "main.py",
    "README.md",
    "requirements.txt",
    ".gitignore",
    ".env",
    "src/__init__.py",
    "src/core/__init__.py",
    "src/brain/__init__.py",
    "src/database/__init__.py",
    "src/memory/__init__.py",
    "src/tools/__init__.py",
    "src/voice/__init__.py",
    "src/vision/__init__.py",
    "src/ui/__init__.py",
]

print("\n==============================")
print("   JARVIS PROJECT SETUP")
print("==============================\n")

# Create folders
for folder in folders:
    path = ROOT / folder

    if not path.exists():
        path.mkdir(parents=True)
        print(f"📁 Created : {folder}")
    else:
        print(f"✔ Exists   : {folder}")

# Create files
for file in files:
    path = ROOT / file

    if not path.exists():
        path.touch()
        print(f"📄 Created : {file}")
    else:
        print(f"✔ Exists   : {file}")

print("\n✅ JARVIS Project initialized successfully!")