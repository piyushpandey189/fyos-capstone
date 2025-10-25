"""
Simple test script for Find Your Own Style application
"""

import requests
import json
import time

def test_application():
    """Test the basic functionality of the application"""
    
    base_url = "http://localhost:5000"
    
    print(" Testing Find Your Own Style Application...")
    print("=" * 50)
    
   
    print("1. Testing home page...")
    try:
        response = requests.get(f"{base_url}/")
        if response.status_code == 200:
            print("    Home page loads successfully")
        else:
            print(f"    Home page failed with status {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("   ✗ Cannot connect to application. Make sure it's running on port 5000")
        return False
    
   
    print("2. Testing login page...")
    try:
        response = requests.get(f"{base_url}/login")
        if response.status_code == 200:
            print("    Login page loads successfully")
        else:
            print(f"    Login page failed with status {response.status_code}")
    except Exception as e:
        print(f"    Login page test failed: {e}")
    
   
    print("3. Testing register page...")
    try:
        response = requests.get(f"{base_url}/register")
        if response.status_code == 200:
            print("    Register page loads successfully")
        else:
            print(f"    Register page failed with status {response.status_code}")
    except Exception as e:
        print(f"    Register page test failed: {e}")
    
   
    print("4. Testing chat API...")
    try:
        response = requests.post(f"{base_url}/chat_message", 
                               json={"message": "Hello, can you help me with fashion advice?"})
        if response.status_code == 200:
            data = response.json()
            if 'response' in data:
                print("    Chat API working successfully")
                print(f"   AI Response: {data['response'][:50]}...")
            else:
                print("    Chat API response format incorrect")
        else:
            print(f"    Chat API failed with status {response.status_code}")
    except Exception as e:
        print(f"    Chat API test failed: {e}")
    

    print("5. Testing outfit generation API...")
    try:
        response = requests.post(f"{base_url}/generate_outfit", 
                               json={"style": "casual"})
        if response.status_code == 200:
            data = response.json()
            if 'outfit' in data:
                print("    Outfit generation API working successfully")
                print(f"   Generated outfit: {data['outfit']['name']}")
            else:
                print("    Outfit generation API response format incorrect")
        else:
            print(f"    Outfit generation API failed with status {response.status_code}")
    except Exception as e:
        print(f"    Outfit generation API test failed: {e}")
    
    print("\n" + "=" * 50)
    print(" Testing completed!")
    print("\nTo test the full application:")
    print("1. Open your browser and go to http://localhost:5000")
    print("2. Register a new account or use demo credentials")
    print("3. Take the style quiz")
    print("4. Try the AI chat feature")
    print("5. View outfit recommendations")

if __name__ == '__main__':
    test_application()
