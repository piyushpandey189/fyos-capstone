from typing import List, Dict, Any
import json
import os
import random

class SimpleMLRecommendationEngine:
    def __init__(self):
        self.model_path = "ml_models"
        self.training_data = []
       
        self.priority_by_style = {
          
            'formal': [
                'Navy Suit',
                'Black Blazer',
                'Black Party Blazer',
                'Gray Dress Pants'
            ],
           
            'casual': [
                'Classic White T-Shirt',
                'White Sneakers',
                'Dark Blue Jeans',
                'White Dress Shirt'
            ],
         
            'party': [
                'Denim Jacket',
                'Black Dress Shoes',
                'Dark Blue Jeans',
                'Classic White T-Shirt'
            ]
        }
        self.load_or_create_model()
    
    def load_or_create_model(self):
        """Load existing model or create a new one"""
        os.makedirs(self.model_path, exist_ok=True)
        
        try:
          
            with open(f"{self.model_path}/training_data.json", 'r') as f:
                self.training_data = json.load(f)
            print("Loaded existing ML model")
        except:
            print("Creating new ML model")
            self.create_model()
    
    def create_model(self):
        """Create a new recommendation model"""
      
        self.create_sample_data()
        
       
        self.save_model()
    
    def create_sample_data(self):
        """Create sample training data"""
        self.training_data = [
            {'user_id': 1, 'style': 'casual', 'occasion': 'casual', 'color': 'blue', 'budget': '50-100', 'rating': 5},
            {'user_id': 1, 'style': 'formal', 'occasion': 'work', 'color': 'black', 'budget': '200+', 'rating': 4},
            {'user_id': 2, 'style': 'casual', 'occasion': 'casual', 'color': 'white', 'budget': '50-100', 'rating': 5},
            {'user_id': 2, 'style': 'party', 'occasion': 'party', 'color': 'red', 'budget': '100-200', 'rating': 4},
            {'user_id': 3, 'style': 'formal', 'occasion': 'work', 'color': 'navy', 'budget': '200+', 'rating': 5},
            {'user_id': 3, 'style': 'casual', 'occasion': 'casual', 'color': 'blue', 'budget': '50-100', 'rating': 3},
            {'user_id': 4, 'style': 'party', 'occasion': 'party', 'color': 'black', 'budget': '100-200', 'rating': 5},
            {'user_id': 4, 'style': 'casual', 'occasion': 'casual', 'color': 'white', 'budget': '50-100', 'rating': 4},
        ]
    
    def save_model(self):
        """Save the trained model and encoders"""
        with open(f"{self.model_path}/training_data.json", 'w') as f:
            json.dump(self.training_data, f, indent=2)
    
    def predict_rating(self, user_preferences: Dict[str, Any]) -> float:
        """Predict rating for given user preferences using simple matching"""
        try:
            
            style = user_preferences.get('style', 'casual')
            occasion = user_preferences.get('occasion', 'casual')
            color = user_preferences.get('color', 'blue')
            budget = user_preferences.get('budget', '50-100')
            
            
            matches = []
            for data in self.training_data:
                score = 0
                if data['style'] == style:
                    score += 2
                if data['occasion'] == occasion:
                    score += 2
                if data['color'] == color:
                    score += 1
                if data['budget'] == budget:
                    score += 1
                
                if score > 0:
                    matches.append((score, data['rating']))
            
            if matches:
               
                total_weight = sum(score for score, _ in matches)
                weighted_rating = sum(score * rating for score, rating in matches) / total_weight
                return min(5, max(1, weighted_rating))
            else:
                return 3.0  
            
        except Exception as e:
            print(f"Error in prediction: {e}")
            return 3.0  
    
    def get_recommendations(self, user_preferences: Dict[str, Any], available_items: List[Dict[str, Any]], top_k: int = 5) -> List[Dict[str, Any]]:
        """Get top-k recommendations for user"""
        recommendations = []
        
        for item in available_items:
          
            item_preferences = {
                'style': item.get('style', 'casual'),
                'occasion': item.get('occasion', 'casual'),
                'color': item.get('color', 'blue'),
                'budget': self._get_budget_range(item.get('price_usd', 50))
            }
            
           
            predicted_rating = self.predict_rating(item_preferences)
            
          
            try:
                desired_style = user_preferences.get('style', 'casual')
                priority_names = self.priority_by_style.get(desired_style, [])
            except Exception:
                desired_style = 'casual'
                priority_names = self.priority_by_style.get('casual', [])
            
            name = item.get('name') or item.get('title') or ''
            boost = 0.0
            if isinstance(name, str) and name in priority_names:
              
                boost = 2.5
            
            final_score = min(5.0, predicted_rating + boost)
            
           
            item_copy = item.copy()
            item_copy['predicted_rating'] = final_score
            if boost > 0:
                item_copy['priority_boost'] = True
            recommendations.append(item_copy)
        
      
        recommendations.sort(key=lambda x: x['predicted_rating'], reverse=True)
        return recommendations[:top_k]
    
    def _get_budget_range(self, price: float) -> str:
        """Convert price to budget range"""
        if price < 50:
            return 'under-50'
        elif price < 100:
            return '50-100'
        elif price < 200:
            return '100-200'
        else:
            return '200+'
    
    def update_user_feedback(self, user_id: int, item_id: int, rating: int):
        """Update model with user feedback"""
    
        feedback_file = f"{self.model_path}/user_feedback.json"
        
        try:
            with open(feedback_file, 'r') as f:
                feedback_data = json.load(f)
        except:
            feedback_data = []
        
        from datetime import datetime
        feedback_data.append({
            'user_id': user_id,
            'item_id': item_id,
            'rating': rating,
            'timestamp': datetime.now().isoformat()
        })
        
        with open(feedback_file, 'w') as f:
            json.dump(feedback_data, f)


ml_engine = SimpleMLRecommendationEngine()
