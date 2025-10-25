
"""
Test script to verify the requests import error is fixed
"""

def test_app_import():
    """Test if the app can be imported without errors"""
    try:
        print("Testing app import...")
        from app import app
        print(" App imported successfully!")
        print(" The requests import error has been fixed!")
        return True
    except ImportError as e:
        print(f" Import error: {e}")
        return False
    except Exception as e:
        print(f" Unexpected error: {e}")
        return False

def test_app_functionality():
    """Test if the app can be created and basic functionality works"""
    try:
        print("\nTesting app functionality...")
        from app import app, init_db
        
        
        init_db()
        print(" Database initialization works")
        
        
        from flask import Flask
        if isinstance(app, Flask):
            print(" App is a valid Flask instance")
        else:
            print(" App is not a Flask instance")
            return False
        
        print(" All functionality tests passed!")
        return True
        
    except Exception as e:
        print(f" Functionality test error: {e}")
        return False

def main():
    """Main test function"""
    print("=" * 50)
    print("Testing Fix for Requests Import Error")
    print("=" * 50)
    

    if not test_app_import():
        print("\n Import test failed!")
        return False
    

    if not test_app_functionality():
        print("\n Functionality test failed!")
        return False
    
    print("\n" + "=" * 50)
    print(" ALL TESTS PASSED!")
    print(" The requests import error has been successfully fixed!")
    print(" The application is ready to run!")
    print("\nTo run the application:")
    print("python app.py")
    print("or")
    print("python run.py")
    print("=" * 50)
    
    return True

if __name__ == '__main__':
    success = main()
    exit(0 if success else 1)

