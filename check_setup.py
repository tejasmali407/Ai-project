"""
Diagnostic script to check if everything is set up correctly
Run this first to identify any issues: python check_setup.py
"""
import sys
import os

print("=" * 60)
print("Checking Project Setup...")
print("=" * 60)

# Check Python version
print(f"\n1. Python Version: {sys.version}")
if sys.version_info < (3, 8):
    print("   ⚠️  WARNING: Python 3.8+ is recommended")
else:
    print("   ✓ Python version is OK")

# Check if we're in the right directory
print(f"\n2. Current Directory: {os.getcwd()}")
required_files = ['main.py', 'agent.py', 'tools.py', 'index.html']
missing_files = []
for file in required_files:
    if os.path.exists(file):
        print(f"   ✓ {file} found")
    else:
        print(f"   ✗ {file} NOT FOUND")
        missing_files.append(file)

if missing_files:
    print(f"\n   ⚠️  Missing files: {missing_files}")
    print("   Make sure you're in the project root directory!")

# Check .env file
print(f"\n3. Environment File (.env):")
if os.path.exists('.env'):
    print("   ✓ .env file exists")
    with open('.env', 'r') as f:
        content = f.read()
        if 'GROQ_API_KEY' in content:
            print("   ✓ GROQ_API_KEY found in .env")
        else:
            print("   ⚠️  GROQ_API_KEY not found in .env")
else:
    print("   ✗ .env file NOT FOUND")
    print("   ⚠️  You need to create .env file with your GROQ_API_KEY")

# Check required packages
print(f"\n4. Checking Required Packages:")
required_packages = [
    'fastapi',
    'uvicorn',
    'langchain',
    'langchain_core',
    'langchain_groq',
    'langgraph',
    'dotenv'
]

missing_packages = []
for package in required_packages:
    try:
        __import__(package.replace('-', '_'))
        print(f"   ✓ {package} installed")
    except ImportError:
        print(f"   ✗ {package} NOT installed")
        missing_packages.append(package)

if missing_packages:
    print(f"\n   ⚠️  Missing packages: {missing_packages}")
    print("   Run: pip install -r requirements.txt")

# Try importing main modules
print(f"\n5. Testing Imports:")
try:
    import fastapi
    print("   ✓ fastapi imported successfully")
except Exception as e:
    print(f"   ✗ fastapi import failed: {e}")

try:
    import uvicorn
    print("   ✓ uvicorn imported successfully")
except Exception as e:
    print(f"   ✗ uvicorn import failed: {e}")

try:
    from main import app
    print("   ✓ main.py imported successfully")
    print(f"   ✓ FastAPI app found: {type(app)}")
except Exception as e:
    print(f"   ✗ main.py import failed: {e}")
    print("   This is the main issue! Check the error above.")

try:
    from agent import agent_app
    print("   ✓ agent.py imported successfully")
except Exception as e:
    print(f"   ✗ agent.py import failed: {e}")

print("\n" + "=" * 60)
if missing_files or missing_packages:
    print("⚠️  SETUP INCOMPLETE - Please fix the issues above")
else:
    print("✓ Setup looks good! You can try running the server now.")
print("=" * 60)

