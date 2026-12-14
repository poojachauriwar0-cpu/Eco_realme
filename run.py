#!/usr/bin/env python3
"""
BookEasy - Python Appointment Booking System
Startup script to run the FastAPI application
"""

import os
import sys
import subprocess

def install_dependencies():
    """Install required dependencies."""
    print("📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        sys.exit(1)

def run_application():
    """Run the FastAPI application."""
    print("🚀 Starting BookEasy appointment booking system...")
    print("📱 Access your application at: http://localhost:8000")
    print("📖 API documentation at: http://localhost:8000/docs")
    print("🔧 Admin panel at: http://localhost:8000/appointments")
    print("\n🛠️  Features available:")
    print("   • User registration and login")
    print("   • Appointment booking (1-30 per day)")
    print("   • Admin dashboard for managing appointments")
    print("   • Waiting time calculation (30 min - 2 hours)")
    print("   • Queue management system")
    print("\n⚡ Starting server...\n")
    
    try:
        import uvicorn
        uvicorn.run(
            "main:app", 
            host="0.0.0.0", 
            port=8000, 
            reload=True,
            log_level="info"
        )
    except ImportError:
        print("❌ uvicorn not found. Installing dependencies first...")
        install_dependencies()
        import uvicorn
        uvicorn.run(
            "main:app", 
            host="0.0.0.0", 
            port=8000, 
            reload=True,
            log_level="info"
        )
    except KeyboardInterrupt:
        print("\n👋 Shutting down BookEasy server...")
    except Exception as e:
        print(f"❌ Error starting server: {e}")
        sys.exit(1)

if __name__ == "__main__":
    print("🏥 BookEasy - Python Appointment Booking System")
    print("=" * 50)
    
    # Check if we need to install dependencies
    if not os.path.exists("venv") and len(sys.argv) > 1 and sys.argv[1] == "--install":
        install_dependencies()
    
    run_application()
