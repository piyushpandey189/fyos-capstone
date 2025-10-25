
"""
Start script for Find Your Own Style application
"""

import sys
import os

def main():
    """Start the application"""
    print("=" * 60)
    print("Find Your Own Style - Starting Application")
    print("=" * 60)
    
    try:
        
        print("Testing imports...")
        from app import app
        print("✓ App imported successfully")
        
        
        print("Initializing database...")
        from app import init_db
        init_db()
        print(" Database initialized")
        
        print("\n" + "=" * 60)
        print(" Starting Flask server...")
        print(" Application will be available at: http://localhost:5000")
        print(" Press Ctrl+C to stop the server")
        print("=" * 60)
        

        app.run(debug=True, host='0.0.0.0', port=5000)
        
    except ImportError as e:
        print(f" Import error: {e}")
        print("Please make sure all dependencies are installed:")
        print("pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f" Error starting application: {e}")
        return False

if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n Application stopped by user.")
    except Exception as e:
        print(f"\n Unexpected error: {e}")
        sys.exit(1)

