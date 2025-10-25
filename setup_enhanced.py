
"""
Setup script for Find Your Own Style - Enhanced Features
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("Installing required packages...")
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print(" All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f" Error installing packages: {e}")
        return False

def create_directories():
    """Create necessary directories"""
    print("Creating necessary directories...")
    
    directories = [
        "ml_models",
        "fashion_dataset",
        "static/uploads"
    ]
    
    for directory in directories:
        os.makedirs(directory, exist_ok=True)
        print(f" Created directory: {directory}")

def test_basic_functionality():
    """Test basic functionality without ML dependencies"""
    print("Testing basic functionality...")
    
    try:
       
        from currency_converter import converter
        usd_price = 50
        inr_price = converter.usd_to_inr(usd_price)
        print(f" Currency conversion: ${usd_price} = ₹{inr_price}")
        
       
        from kaggle_dataset import fashion_dataset
        items = fashion_dataset.get_items_by_style('casual')
        print(f" Kaggle dataset: Found {len(items)} casual items")
        
        print(" Basic functionality working!")
        return True
        
    except Exception as e:
        print(f" Error testing functionality: {e}")
        return False

def main():
    """Main setup function"""
    print("=" * 60)
    print("Find Your Own Style - Enhanced Features Setup")
    print("=" * 60)
    
  
    if not install_requirements():
        print(" Setup failed during package installation")
        return False
    
   
    create_directories()
    
   
    if not test_basic_functionality():
        print(" Setup failed during functionality test")
        return False
    
    print("=" * 60)
    print(" Setup completed successfully!")
    print("=" * 60)
    print("You can now run the application with: python app.py")
    print("Note: Some ML features may require additional setup if TensorFlow installation fails.")
    
    return True

if __name__ == "__main__":
    main()
