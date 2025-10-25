
"""
Simple test to check if the application can start without errors
"""

import sys
import os

def test_imports():
    """Test if all required modules can be imported"""
    try:
        print("Testing imports...")
        
        
        from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash
        print(" Flask imports successful")
        
        
        import sqlite3
        print(" SQLite3 import successful")
        
        from werkzeug.security import generate_password_hash, check_password_hash
        print(" Werkzeug security import successful")
        
        import json
        import requests
        from datetime import datetime
        import random
        print(" Standard library imports successful")
        
        return True
        
    except ImportError as e:
        print(f" Import error: {e}")
        return False
    except Exception as e:
        print(f" Unexpected error: {e}")
        return False

def test_app_creation():
    """Test if the Flask app can be created"""
    try:
        print("\nTesting Flask app creation...")
        
      
        from app import app
        print("✓ App imported successfully")
        
      
        from flask import Flask
        if isinstance(app, Flask):
            print(" App is a valid Flask instance")
        else:
            print(" App is not a Flask instance")
            return False
            
        return True
        
    except Exception as e:
        print(f" App creation error: {e}")
        return False

def test_database_creation():
    """Test if database can be created"""
    try:
        print("\nTesting database creation...")
        
       
        from app import init_db
        
       
        init_db()
        print(" Database initialization successful")
        
       
        if os.path.exists('fashion_style.db'):
            print(" Database file created")
        else:
            print(" Database file not found")
            return False
            
        return True
        
    except Exception as e:
        print(f" Database creation error: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("Testing Find Your Own Style Application")
    print("=" * 50)
    
    tests = [
        test_imports,
        test_app_creation,
        test_database_creation
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 50)
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print(" All tests passed! Application should work correctly.")
        return True
    else:
        print(" Some tests failed. Check the errors above.")
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)

