"""
Simple script to run the FastAPI server
Run this file directly: python run_server.py
"""
import sys
import os

# Add current directory to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    import uvicorn
except ImportError:
    print("ERROR: uvicorn is not installed!")
    print("Please run: pip install uvicorn")
    sys.exit(1)

# Test if we can import the app
try:
    from main import app
    print("✓ Successfully imported FastAPI app")
except Exception as e:
    print(f"ERROR: Cannot import app from main.py")
    print(f"Error details: {e}")
    print("\nPlease run 'python check_setup.py' to diagnose the issue.")
    sys.exit(1)

if __name__ == "__main__":
    print("=" * 60)
    print("Starting the AI Chatbot Server...")
    print("Server will be available at: http://127.0.0.1:8000")
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    print()
    
    try:
        uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
    except KeyboardInterrupt:
        print("\n\nServer stopped by user.")
    except Exception as e:
        print(f"\nERROR: Failed to start server: {e}")
        print("\nPlease run 'python check_setup.py' to diagnose the issue.")
        sys.exit(1)

