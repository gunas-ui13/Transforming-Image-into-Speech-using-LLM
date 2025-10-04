#!/usr/bin/env python3
"""
Simple startup script for the AI Image-to-Story Converter with Authentication
"""

import os
import sys

def main():
    print("🚀 Starting AI Image-to-Story Converter with Authentication")
    print("=" * 60)
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("⚠️  .env file not found")
        print("Please create a .env file with your API tokens:")
        print("HUGGINGFACE_API_TOKEN=your_token_here")
        print("SECRET_KEY=your_secret_key_here")
        print()
    
    try:
        # Import and run the Flask app
        from app_flask import app
        print("✅ Flask application loaded successfully!")
        print("🌐 Open your browser and go to: http://localhost:5000")
        print("🔐 You'll be redirected to the login page")
        print("⏹️  Press Ctrl+C to stop the application")
        print("=" * 60)
        
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except ImportError as e:
        print(f"❌ Failed to import Flask app: {e}")
        print("Please install dependencies: pip install -r requirements_flask.txt")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n\n👋 Application stopped by user")
    except Exception as e:
        print(f"\n❌ Error starting application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()

