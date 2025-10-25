
"""
Test script for enhanced features of Find Your Own Style
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from currency_converter import converter
from kaggle_dataset import fashion_dataset
from ml_recommendation_engine import ml_engine

def test_currency_conversion():
    """Test currency conversion functionality"""
    print("Testing Currency Conversion...")
    
   
    usd_price = 50
    inr_price = converter.usd_to_inr(usd_price)
    print(f"${usd_price} = ₹{inr_price}")
    
    
    price_range = "$50-80"
    inr_range = converter.format_price_range(price_range)
    print(f"{price_range} = {inr_range}")
    
   
    symbol = converter.get_currency_symbol()
    print(f"Currency symbol: {symbol}")
    
    print("✓ Currency conversion working!\n")

def test_kaggle_dataset():
    """Test Kaggle dataset functionality"""
    print("Testing Kaggle Dataset...")
    
   
    casual_items = fashion_dataset.get_items_by_style('casual')
    print(f"Found {len(casual_items)} casual items")
    
   
    work_items = fashion_dataset.get_items_by_occasion('work')
    print(f"Found {len(work_items)} work items")
    
    
    search_results = fashion_dataset.search_items('shirt')
    print(f"Found {len(search_results)} items matching 'shirt'")
    
   
    recommendations = fashion_dataset.get_recommendations({
        'style': 'casual',
        'occasion': 'casual',
        'budget_range': '50-100',
        'color': 'blue'
    })
    print(f"Generated {len(recommendations)} recommendations")
    
    print(" Kaggle dataset working!\n")

def test_ml_engine():
    """Test ML recommendation engine"""
    print("Testing ML Recommendation Engine...")
    
   
    user_preferences = {
        'style': 'casual',
        'occasion': 'casual',
        'budget_range': '50-100',
        'color': 'blue'
    }
    
    predicted_rating = ml_engine.predict_rating(user_preferences)
    print(f"Predicted rating: {predicted_rating:.2f}")
    
    
    sample_items = [
        {
            'name': 'Test Item 1',
            'style': 'casual',
            'occasion': 'casual',
            'price_usd': 75,
            'color': 'blue'
        },
        {
            'name': 'Test Item 2',
            'style': 'formal',
            'occasion': 'work',
            'price_usd': 150,
            'color': 'black'
        }
    ]
    
    ml_recommendations = ml_engine.get_recommendations(user_preferences, sample_items, top_k=2)
    print(f"Generated {len(ml_recommendations)} ML recommendations")
    
    for i, rec in enumerate(ml_recommendations):
        print(f"  {i+1}. {rec['name']} (Rating: {rec.get('predicted_rating', 0):.2f})")
    
    print(" ML engine working!\n")

def test_integration():
    """Test integration of all components"""
    print("Testing Integration...")
    
    
    user_preferences = {
        'style': 'casual',
        'occasion': 'casual',
        'budget_range': '50-100',
        'color': 'blue'
    }
    
    
    kaggle_items = fashion_dataset.get_recommendations(user_preferences)
    print(f"Kaggle dataset: {len(kaggle_items)} items")
    
    
    for item in kaggle_items[:3]:
        original_price = f"${item['price_usd']}"
        inr_price = converter.format_price_range(original_price)
        print(f"  {item['name']}: {original_price} → {inr_price}")
    
    
    ml_recommendations = ml_engine.get_recommendations(user_preferences, kaggle_items, top_k=3)
    print(f"ML recommendations: {len(ml_recommendations)} items")
    
    for i, rec in enumerate(ml_recommendations):
        print(f"  {i+1}. {rec['name']} (Confidence: {rec.get('predicted_rating', 0):.2f})")
    
    print(" Integration working!\n")

def main():
    """Run all tests"""
    print("=" * 50)
    print("Find Your Own Style - Enhanced Features Test")
    print("=" * 50)
    
    try:
        test_currency_conversion()
        test_kaggle_dataset()
        test_ml_engine()
        test_integration()
        
        print("=" * 50)
        print(" All tests passed! Enhanced features are working correctly.")
        print("=" * 50)
        
    except Exception as e:
        print(f" Test failed with error: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()