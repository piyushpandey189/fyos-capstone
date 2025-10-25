
"""
Simple test runner for the Find Your Own Style application
"""

import sys
import os
import time
import threading
import requests
from app import app

def test_app_startup():
    """Test if the app can start without errors"""
    try:
        print("Testing app startup...")
        
       
        from app import init_db
        init_db()
        print(" Database initialized successfully")
        
       
        print(" Flask app created successfully")
        
        return True
    except Exception as e:
        print(f" App startup failed: {e}")
        return False

def run_server():
    """Run the Flask server in a separate thread"""
    try:
        app.run(debug=False, host='127.0.0.1', port=5000, use_reloader=False)
    except Exception as e:
        print(f"Server error: {e}")

def test_endpoints():
    """Test if the application endpoints work"""
    try:
        print("\nTesting endpoints...")
        
       
        time.sleep(2)
        
       
        response = requests.get('http://127.0.0.1:5000/', timeout=5)
        if response.status_code == 200:
            print(" Home page working")
        else:
            print(f" Home page failed: {response.status_code}")
            return False
        
       
        response = requests.get('http://127.0.0.1:5000/login', timeout=5)
        if response.status_code == 200:
            print(" Login page working")
        else:
            print(f" Login page failed: {response.status_code}")
            return False
        
       
        response = requests.get('http://127.0.0.1:5000/register', timeout=5)
        if response.status_code == 200:
            print(" Register page working")
        else:
            print(f" Register page failed: {response.status_code}")
            return False
        
        return True
        
    except requests.exceptions.ConnectionError:
        print(" Could not connect to server")
        return False
    except Exception as e:
        print(f" Endpoint test failed: {e}")
        return False

def main():
    """Main test function"""
    print("=" * 60)
    print("Find Your Own Style - Application Test")
    print("=" * 60)
    
   
    if not test_app_startup():
        print("\n Application startup failed!")
        return False
    
   
    print("\nStarting server for endpoint testing...")
    server_thread = threading.Thread(target=run_server, daemon=True)
    server_thread.start()
    
   
    if test_endpoints():
        print("\n All tests passed! Application is working correctly.")
        print("\nYou can now access the application at: http://127.0.0.1:5000")
        print("Press Ctrl+C to stop the server")
        
      
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\nServer stopped.")
        
        return True
    else:
        print("\n Some tests failed!")
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)

