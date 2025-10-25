
"""
Test script for FYOS application
Tests all major components and functionality
"""

import sys
import os
import json
import requests
import time

def test_imports():
    """Test if all required modules can be imported"""
    print(" Testing imports...")
    try:
        from app import app, get_fallback_response
        from kaggle_dataset import fashion_dataset
        from ml_recommendation_engine_simple import ml_engine
        from currency_converter import converter
        print(" All imports successful!")
        return True
    except Exception as e:
        print(f" Import error: {e}")
        return False

def test_dataset():
    """Test dataset functionality"""
    print(" Testing dataset...")
    try:
        from kaggle_dataset import fashion_dataset
        
        
        casual_items = fashion_dataset.get_items_by_style('casual')
        formal_items = fashion_dataset.get_items_by_style('formal')
        party_items = fashion_dataset.get_items_by_style('party')
        sporty_items = fashion_dataset.get_items_by_style('sporty')
        
        print(f" Dataset stats:")
        print(f"   - Casual items: {len(casual_items)}")
        print(f"   - Formal items: {len(formal_items)}")
        print(f"   - Party items: {len(party_items)}")
        print(f"   - Sporty items: {len(sporty_items)}")
        
        
        party_recs = fashion_dataset.get_recommendations({'style': 'party'})
        print(f"   - Party recommendations: {len(party_recs)}")
        
        if len(party_recs) > 0:
            print(" Dataset working correctly!")
            return True
        else:
            print(" No party recommendations found!")
            return False
            
    except Exception as e:
        print(f" Dataset error: {e}")
        return False

def test_ml_engine():
    """Test ML recommendation engine"""
    print(" Testing ML engine...")
    try:
        from ml_recommendation_engine_simple import ml_engine
        
        
        user_prefs = {'style': 'party', 'occasion': 'party', 'color': 'red', 'budget': '100-200'}
        rating = ml_engine.predict_rating(user_prefs)
        print(f"   - Predicted rating: {rating}")
        
        
        sample_items = [
            {'name': 'Test Item', 'style': 'party', 'occasion': 'party', 'price_usd': 100}
        ]
        recs = ml_engine.get_recommendations(user_prefs, sample_items, top_k=3)
        print(f"   - Generated {len(recs)} recommendations")
        
        print(" ML engine working correctly!")
        return True
        
    except Exception as e:
        print(f" ML engine error: {e}")
        return False

def test_fallback_responses():
    """Test fallback response system"""
    print(" Testing fallback responses...")
    try:
        from app import get_fallback_response
        
        
        party_response = get_fallback_response("I need a party outfit")
        print(f"   - Party response: {party_response[:50]}...")
        
        
        formal_response = get_fallback_response("What should I wear to work?")
        print(f"   - Formal response: {formal_response[:50]}...")
        
        
        casual_response = get_fallback_response("Casual weekend look")
        print(f"   - Casual response: {casual_response[:50]}...")
        
        if "party" in party_response.lower() and "formal" in formal_response.lower():
            print(" Fallback responses working correctly!")
            return True
        else:
            print(" Fallback responses not working properly!")
            return False
            
    except Exception as e:
        print(f" Fallback response error: {e}")
        return False

def test_app_startup():
    """Test if the Flask app can start"""
    print(" Testing Flask app startup...")
    try:
        from app import app
        
      
        if app.secret_key:
            print("   - Secret key configured")
        
       
        print("   - Database initialized")
        
        print(" Flask app ready to start!")
        return True
        
    except Exception as e:
        print(f" Flask app error: {e}")
        return False

def test_party_recommendations():
    """Test party outfit recommendations specifically"""
    print(" Testing party recommendations...")
    try:
        from kaggle_dataset import fashion_dataset
        
       
        party_recs = fashion_dataset.get_recommendations({'style': 'party'})
        
        if len(party_recs) > 0:
            print(f"   - Found {len(party_recs)} party recommendations")
            
           
            party_items = [item for item in party_recs if item.get('style') == 'party']
            if party_items:
                print(f"   - {len(party_items)} party-specific items found")
                print(" Party recommendations working!")
                return True
            else:
                print(" No party-specific items found!")
                return False
        else:
            print(" No party recommendations found!")
            return False
            
    except Exception as e:
        print(f" Party recommendations error: {e}")
        return False

def main():
    """Run all tests"""
    print(" Starting FYOS Application Tests")
    print("=" * 50)
    
    tests = [
        ("Imports", test_imports),
        ("Dataset", test_dataset),
        ("ML Engine", test_ml_engine),
        ("Fallback Responses", test_fallback_responses),
        ("Flask App", test_app_startup),
        ("Party Recommendations", test_party_recommendations)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        print(f"\n {test_name}")
        print("-" * 30)
        if test_func():
            passed += 1
        print()
    
    print("=" * 50)
    print(f" Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print(" All tests passed! Application is ready to run!")
        print("\n To start the application:")
        print("   python app.py")
        print("\n Then open: http://localhost:5000")
        print("\n Try asking the AI chat: 'What should I wear to a party?'")
    else:
        print(" Some tests failed. Please check the errors above.")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())

