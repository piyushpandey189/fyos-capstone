
"""
Script to install missing dependencies and run the application
"""

import subprocess
import sys
import os

def install_package(package):
    """Install a Python package using pip"""
    try:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
        print(f" {package} installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f" Failed to install {package}: {e}")
        return False

def test_imports():
    """Test if all required modules can be imported"""
    try:
        print("\nTesting imports...")
        
        
        import requests
        print(" requests imported successfully")
        
        
        from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
        print(" Flask imports successful")
        
        
        import sqlite3
        from werkzeug.security import generate_password_hash, check_password_hash
        import json
        from datetime import datetime
        import random
        print(" All other imports successful")
        
        return True
        
    except ImportError as e:
        print(f" Import error: {e}")
        return False
    except Exception as e:
        print(f" Unexpected error: {e}")
        return False

def run_application():
    """Run the Flask application"""
    try:
        print("\nStarting Flask application...")
        from app import app
        print(" App imported successfully")
        
        print("\n" + "="*60)
        print(" Starting Flask server...")
        print(" Application will be available at: http://localhost:5000")
        print(" Press Ctrl+C to stop the server")
        print("="*60)
        
        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except Exception as e:
        print(f" Error running application: {e}")
        return False

def main():
    """Main function"""
    print("="*60)
    print("Find Your Own Style - Fix Dependencies and Run")
    print("="*60)
    
    
    packages_to_install = ["requests"]
    
    for package in packages_to_install:
        if not install_package(package):
            print(f"Failed to install {package}. Please install manually:")
            print(f"pip install {package}")
            return False
    
    
    if not test_imports():
        print("\n Import test failed!")
        return False
    
    
    print("\n All dependencies are installed and working!")
    run_application()
    
    return True

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n Application stopped by user.")
    except Exception as e:
        print(f"\n Unexpected error: {e}")
        sys.exit(1)

