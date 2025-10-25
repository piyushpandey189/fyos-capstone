
"""
Simple test to verify the application works without running the server
"""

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
        print(" App imported successfully")
        
       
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
        
        
        import os
        if os.path.exists('fashion_style.db'):
            print(" Database file created")
        else:
            print(" Database file not found")
            return False
            
        return True
        
    except Exception as e:
        print(f" Database creation error: {e}")
        return False

def test_routes():
    """Test if all routes are defined"""
    try:
        print("\nTesting route definitions...")
        
        from app import app
        
        
        routes = []
        for rule in app.url_map.iter_rules():
            routes.append(rule.rule)
        
        expected_routes = [
            '/',
            '/login',
            '/register',
            '/logout',
            '/dashboard',
            '/quiz',
            '/submit_quiz',
            '/recommendations',
            '/chat',
            '/chat_message',
            '/generate_outfit'
        ]
        
        missing_routes = []
        for route in expected_routes:
            if route not in routes:
                missing_routes.append(route)
        
        if missing_routes:
            print(f" Missing routes: {missing_routes}")
            return False
        else:
            print(" All expected routes are defined")
            return True
            
    except Exception as e:
        print(f" Route test error: {e}")
        return False

def test_templates():
    """Test if all required templates exist"""
    try:
        print("\nTesting template files...")
        
        import os
        
        required_templates = [
            'templates/base.html',
            'templates/index.html',
            'templates/login.html',
            'templates/register.html',
            'templates/dashboard.html',
            'templates/quiz.html',
            'templates/chat.html',
            'templates/recommendations.html'
        ]
        
        missing_templates = []
        for template in required_templates:
            if not os.path.exists(template):
                missing_templates.append(template)
        
        if missing_templates:
            print(f" Missing templates: {missing_templates}")
            return False
        else:
            print(" All required templates exist")
            return True
            
    except Exception as e:
        print(f" Template test error: {e}")
        return False

def test_static_files():
    """Test if static files exist"""
    try:
        print("\nTesting static files...")
        
        import os
        
        required_static = [
            'static/css/style.css',
            'static/js/main.js'
        ]
        
        missing_static = []
        for static_file in required_static:
            if not os.path.exists(static_file):
                missing_static.append(static_file)
        
        if missing_static:
            print(f" Missing static files: {missing_static}")
            return False
        else:
            print(" All required static files exist")
            return True
            
    except Exception as e:
        print(f" Static file test error: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("Find Your Own Style - Application Test")
    print("=" * 60)
    
    tests = [
        test_imports,
        test_app_creation,
        test_database_creation,
        test_routes,
        test_templates,
        test_static_files
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        if test():
            passed += 1
        print()
    
    print("=" * 60)
    print(f"Tests passed: {passed}/{total}")
    
    if passed == total:
        print(" All tests passed! Application should work correctly.")
        print("\nTo run the application:")
        print("1. Run: python app.py")
        print("2. Or run: python run.py")
        print("3. Open your browser and go to: http://localhost:5000")
        return True
    else:
        print(" Some tests failed. Check the errors above.")
        return False

if __name__ == '__main__':
    success = main()
    exit(0 if success else 1)

