#!/usr/bin/env python3
"""
Startup script for the AI Image-to-Story Converter Web Application
"""

import os
import sys
import subprocess
import importlib.util

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version.split()[0]}")
    return True

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'flask',
        'flask_cors',
        'transformers',
        'torch',
        'PIL',
        'gtts',
        'dotenv'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        if package == 'PIL':
            spec = importlib.util.find_spec('PIL')
        elif package == 'gtts':
            spec = importlib.util.find_spec('gtts')
        elif package == 'dotenv':
            spec = importlib.util.find_spec('dotenv')
        else:
            spec = importlib.util.find_spec(package)
            
        if spec is None:
            missing_packages.append(package)
        else:
            print(f"✅ {package} is installed")
    
    if missing_packages:
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Please install them using:")
        print("pip install -r requirements_flask.txt")
        return False
    
    return True

def check_env_file():
    """Check if .env file exists"""
    if not os.path.exists('.env'):
        print("\n⚠️  .env file not found")
        print("Please create a .env file with your API tokens:")
        print("HUGGINGFACE_API_TOKEN=your_token_here")
        print("OPENAI_API_KEY=your_key_here (optional)")
        return False
    
    print("✅ .env file found")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, '-m', 'pip', 'install', '-r', 'requirements_flask.txt'])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to install dependencies")
        return False

def main():
    """Main startup function"""
    print("🚀 Starting AI Image-to-Story Converter Web Application")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Check dependencies
    if not check_dependencies():
        print("\n💡 Would you like to install missing dependencies? (y/n): ", end="")
        response = input().lower().strip()
        if response in ['y', 'yes']:
            if not install_dependencies():
                sys.exit(1)
        else:
            print("❌ Cannot start without required dependencies")
            sys.exit(1)
    
    # Check environment file
    check_env_file()
    
    print("\n🎯 Starting Flask application...")
    print("🌐 Open your browser and go to: http://localhost:5000")
    print("⏹️  Press Ctrl+C to stop the application")
    print("=" * 60)
    
    try:
        # Import and run the Flask app
        from app_flask import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except ImportError as e:
        print(f"❌ Failed to import Flask app: {e}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

