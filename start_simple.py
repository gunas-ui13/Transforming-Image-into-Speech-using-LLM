#!/usr/bin/env python3
"""
Startup script for the Simplified AI Image-to-Story Converter
This version works without heavy AI models for testing purposes
"""

import os
import sys

def main():
    print("🚀 Starting Simplified AI Image-to-Story Converter")
    print("=" * 60)
    print("⚠️  This is a demo version without AI models")
    print("📚 Uses pre-written sample stories instead")
    print("🔐 Full authentication system included")
    print("=" * 60)
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("⚠️  .env file not found")
        print("Creating a basic .env file for you...")
        
        # Create a basic .env file
        with open('.env', 'w') as f:
            f.write("SECRET_KEY=your-secret-key-change-this-in-production\n")
            f.write("# This is a simplified version - no AI tokens needed\n")
        
        print("✅ Created .env file with basic configuration")
        print()
    
    try:
        # Import and run the simplified Flask app
        from app_flask_simple import app
        print("✅ Simplified Flask application loaded successfully!")
        print("🌐 Open your browser and go to: http://localhost:5000")
        print("🔐 You'll be redirected to the login page")
        print("📝 Create an account to test the system")
        print("⏹️  Press Ctrl+C to stop the application")
        print("=" * 60)
        
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except ImportError as e:
        print(f"❌ Failed to import Flask app: {e}")
        print("Please install dependencies: pip install -r requirements_flask_minimal.txt")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

