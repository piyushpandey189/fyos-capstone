import json
import os
import csv
from typing import List, Dict, Any

class KaggleFashionDataset:
    def __init__(self):
        self.dataset_path = "fashion_dataset"
        self.outfits_data = []
        self.load_dataset()
    
    def load_dataset(self):
        """Load fashion dataset from JSON files"""
        try:
            
            if not os.path.exists(self.dataset_path):
                self.create_sample_dataset()
            
            
            with open(f"{self.dataset_path}/fashion_items.json", 'r') as f:
                self.outfits_data = json.load(f)

            
            csv_items_path = f"{self.dataset_path}/fashion_items.csv"
            if os.path.exists(csv_items_path):
                try:
                    with open(csv_items_path, newline='', encoding='utf-8') as cf:
                        reader = csv.DictReader(cf)
                        for row in reader:
                            try:
                                item = {
                                    'id': int(row.get('id') or 0) or len(self.outfits_data) + 1,
                                    'name': row.get('name') or 'Unknown',
                                    'category': row.get('category') or 'misc',
                                    'subcategory': row.get('subcategory') or '',
                                    'style': (row.get('style') or 'casual').lower(),
                                    'color': (row.get('color') or 'neutral').lower(),
                                    'brand': row.get('brand') or 'Generic',
                                    'price_usd': float(row.get('price_usd') or 0),
                                    'size': row.get('size') or 'M',
                                    'material': row.get('material') or '',
                                    'occasion': (row.get('occasion') or 'casual').lower(),
                                    'season': row.get('season') or 'all',
                                    'image_url': row.get('image_url') or '',
                                    'description': row.get('description') or '',
                                    'tags': (row.get('tags') or '').lower()
                                }
                                self.outfits_data.append(item)
                            except Exception:
                                continue
                except Exception as e:
                    print(f"Error loading CSV items: {e}")
            
        except Exception as e:
            print(f"Error loading dataset: {e}")
            self.create_sample_dataset()
            self.load_dataset()
    
    def create_sample_dataset(self):
        """Create a comprehensive fashion dataset"""
        os.makedirs(self.dataset_path, exist_ok=True)
        
        
        fashion_data = [
            
            {
                'id': 1,
                'name': 'Classic White T-Shirt',
                'category': 'tops',
                'subcategory': 't-shirts',
                'style': 'casual',
                'color': 'white',
                'brand': 'Uniqlo',
                'price_usd': 19.99,
                'size': 'M',
                'material': 'cotton',
                'occasion': 'casual',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=400',
                'description': 'Essential white cotton t-shirt for everyday wear',
                'tags': 'basic,comfortable,versatile'
            },
            {
                'id': 2,
                'name': 'Dark Blue Jeans',
                'category': 'bottoms',
                'subcategory': 'jeans',
                'style': 'casual',
                'color': 'blue',
                'brand': 'Levi\'s',
                'price_usd': 79.99,
                'size': '32',
                'material': 'denim',
                'occasion': 'casual',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1542272604-787c3835535d?w=400',
                'description': 'Classic dark blue denim jeans',
                'tags': 'comfortable,durable,versatile'
            },
            {
                'id': 3,
                'name': 'White Sneakers',
                'category': 'footwear',
                'subcategory': 'sneakers',
                'style': 'casual',
                'color': 'white',
                'brand': 'Nike',
                'price_usd': 99.99,
                'size': '10',
                'material': 'canvas',
                'occasion': 'casual',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1549298916-b41d501d3772?w=400',
                'description': 'Classic white canvas sneakers',
                'tags': 'comfortable,trendy,versatile'
            },
            {
                'id': 4,
                'name': 'Denim Jacket',
                'category': 'outerwear',
                'subcategory': 'jackets',
                'style': 'casual',
                'color': 'blue',
                'brand': 'Gap',
                'price_usd': 69.99,
                'size': 'M',
                'material': 'denim',
                'occasion': 'casual',
                'season': 'spring',
                'image_url': 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=400',
                'description': 'Classic blue denim jacket',
                'tags': 'casual,trendy,versatile'
            },
            {
                'id': 5,
                'name': 'Black Hoodie',
                'category': 'tops',
                'subcategory': 'hoodies',
                'style': 'casual',
                'color': 'black',
                'brand': 'Champion',
                'price_usd': 49.99,
                'size': 'L',
                'material': 'cotton',
                'occasion': 'casual',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?w=400',
                'description': 'Comfortable black hoodie for relaxed days',
                'tags': 'comfortable,cozy,street'
            },
            
            
            {
                'id': 6,
                'name': 'White Dress Shirt',
                'category': 'tops',
                'subcategory': 'shirts',
                'style': 'formal',
                'color': 'white',
                'brand': 'Zara',
                'price_usd': 39.99,
                'size': 'M',
                'material': 'cotton',
                'occasion': 'work',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=400',
                'description': 'Classic white cotton shirt perfect for office wear',
                'tags': 'professional,clean,versatile'
            },
            {
                'id': 7,
                'name': 'Black Blazer',
                'category': 'outerwear',
                'subcategory': 'blazers',
                'style': 'formal',
                'color': 'black',
                'brand': 'H&M',
                'price_usd': 89.99,
                'size': 'L',
                'material': 'wool',
                'occasion': 'work',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
                'description': 'Professional black blazer for formal occasions',
                'tags': 'professional,sharp,elegant'
            },
            {
                'id': 8,
                'name': 'Navy Suit',
                'category': 'suits',
                'subcategory': 'business_suits',
                'style': 'formal',
                'color': 'navy',
                'brand': 'Hugo Boss',
                'price_usd': 399.99,
                'size': 'L',
                'material': 'wool',
                'occasion': 'work',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
                'description': 'Professional navy business suit',
                'tags': 'professional,high-quality,formal'
            },
            {
                'id': 9,
                'name': 'Black Dress Shoes',
                'category': 'footwear',
                'subcategory': 'dress_shoes',
                'style': 'formal',
                'color': 'black',
                'brand': 'Cole Haan',
                'price_usd': 199.99,
                'size': '10',
                'material': 'leather',
                'occasion': 'work',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1544966503-7cc4a7b6e8e5?w=400',
                'description': 'Professional black leather dress shoes',
                'tags': 'professional,formal,quality'
            },
            {
                'id': 10,
                'name': 'Gray Dress Pants',
                'category': 'bottoms',
                'subcategory': 'dress_pants',
                'style': 'formal',
                'color': 'gray',
                'brand': 'Banana Republic',
                'price_usd': 79.99,
                'size': '32',
                'material': 'wool',
                'occasion': 'work',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
                'description': 'Professional gray dress pants',
                'tags': 'professional,formal,versatile'
            },
            
            
            {
                'id': 11,
                'name': 'Red Party Dress',
                'category': 'dresses',
                'subcategory': 'party_dresses',
                'style': 'party',
                'color': 'red',
                'brand': 'Forever 21',
                'price_usd': 59.99,
                'size': 'M',
                'material': 'polyester',
                'occasion': 'party',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1515372039744-b8f02a3ae446?w=400',
                'description': 'Elegant red party dress for special occasions',
                'tags': 'party,elegant,colorful'
            },
            {
                'id': 12,
                'name': 'Black Party Blazer',
                'category': 'outerwear',
                'subcategory': 'blazers',
                'style': 'party',
                'color': 'black',
                'brand': 'Zara',
                'price_usd': 99.99,
                'size': 'L',
                'material': 'silk',
                'occasion': 'party',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
                'description': 'Stylish black blazer for party occasions',
                'tags': 'party,stylish,elegant'
            },
            {
                'id': 13,
                'name': 'Gold Heels',
                'category': 'footwear',
                'subcategory': 'heels',
                'style': 'party',
                'color': 'gold',
                'brand': 'Steve Madden',
                'price_usd': 89.99,
                'size': '8',
                'material': 'synthetic',
                'occasion': 'party',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1543163521-1bf539c55dd2?w=400',
                'description': 'Elegant gold heels for party nights',
                'tags': 'party,elegant,glamorous'
            },
            {
                'id': 14,
                'name': 'Sequined Top',
                'category': 'tops',
                'subcategory': 'party_tops',
                'style': 'party',
                'color': 'silver',
                'brand': 'H&M',
                'price_usd': 39.99,
                'size': 'M',
                'material': 'polyester',
                'occasion': 'party',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=400',
                'description': 'Sparkling sequined top for party nights',
                'tags': 'party,sparkly,glamorous'
            },
            
            
            {
                'id': 15,
                'name': 'Athletic T-Shirt',
                'category': 'tops',
                'subcategory': 'athletic_tops',
                'style': 'sporty',
                'color': 'black',
                'brand': 'Nike',
                'price_usd': 29.99,
                'size': 'L',
                'material': 'polyester',
                'occasion': 'sporty',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
                'description': 'Moisture-wicking athletic t-shirt',
                'tags': 'athletic,performance,comfortable'
            },
            {
                'id': 16,
                'name': 'Running Shorts',
                'category': 'bottoms',
                'subcategory': 'shorts',
                'style': 'sporty',
                'color': 'blue',
                'brand': 'Adidas',
                'price_usd': 39.99,
                'size': 'M',
                'material': 'polyester',
                'occasion': 'sporty',
                'season': 'summer',
                'image_url': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
                'description': 'Comfortable running shorts',
                'tags': 'athletic,comfortable,performance'
            },
            {
                'id': 17,
                'name': 'Running Shoes',
                'category': 'footwear',
                'subcategory': 'running_shoes',
                'style': 'sporty',
                'color': 'white',
                'brand': 'Nike',
                'price_usd': 129.99,
                'size': '10',
                'material': 'synthetic',
                'occasion': 'sporty',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1549298916-b41d501d3772?w=400',
                'description': 'High-performance running shoes',
                'tags': 'athletic,performance,comfortable'
            },
            {
                'id': 18,
                'name': 'Yoga Pants',
                'category': 'bottoms',
                'subcategory': 'leggings',
                'style': 'sporty',
                'color': 'black',
                'brand': 'Lululemon',
                'price_usd': 98.99,
                'size': 'M',
                'material': 'spandex',
                'occasion': 'sporty',
                'season': 'all',
                'image_url': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
                'description': 'Comfortable yoga pants for workouts',
                'tags': 'athletic,comfortable,flexible'
            }
        ]
        
        
        with open(f"{self.dataset_path}/fashion_items.json", 'w') as f:
            json.dump(fashion_data, f, indent=2)
        
        
        outfit_combinations = [
            
            {
                'id': 1,
                'name': 'Casual Weekend Look',
                'style': 'casual',
                'occasion': 'casual',
                'items': [1, 2, 3],  
                'description': 'Perfect casual outfit for weekend outings',
                'price_range': '$100-200',
                'image_url': 'https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=400',
                'tags': 'casual,comfortable,weekend'
            },
            {
                'id': 2,
                'name': 'Street Style Casual',
                'style': 'casual',
                'occasion': 'casual',
                'items': [5, 2, 3],  
                'description': 'Trendy street style for casual days',
                'price_range': '$150-250',
                'image_url': 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?w=400',
                'tags': 'casual,street,trendy'
            },
            {
                'id': 3,
                'name': 'Spring Casual',
                'style': 'casual',
                'occasion': 'casual',
                'items': [1, 2, 4],  
                'description': 'Light spring casual outfit',
                'price_range': '$120-200',
                'image_url': 'https://images.unsplash.com/photo-1551028719-00167b16eac5?w=400',
                'tags': 'casual,spring,versatile'
            },
            
            
            {
                'id': 4,
                'name': 'Business Professional',
                'style': 'formal',
                'occasion': 'work',
                'items': [6, 7, 9],  
                'description': 'Complete professional look for business meetings',
                'price_range': '$300-400',
                'image_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
                'tags': 'professional,business,formal'
            },
            {
                'id': 5,
                'name': 'Executive Look',
                'style': 'formal',
                'occasion': 'work',
                'items': [8, 6, 9],  
                'description': 'High-end executive business attire',
                'price_range': '$500-700',
                'image_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
                'tags': 'professional,executive,formal'
            },
            {
                'id': 6,
                'name': 'Smart Casual Office',
                'style': 'formal',
                'occasion': 'work',
                'items': [6, 10, 3],  
                'description': 'Modern smart casual for office',
                'price_range': '$150-250',
                'image_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
                'tags': 'professional,smart-casual,modern'
            },
            
        
            {
                'id': 7,
                'name': 'Elegant Party Look',
                'style': 'party',
                'occasion': 'party',
                'items': [11, 13],  
                'description': 'Stunning party dress with elegant heels',
                'price_range': '$150-250',
                'image_url': 'https://images.unsplash.com/photo-1515372039744-b8f02a3ae446?w=400',
                'tags': 'party,elegant,glamorous'
            },
            {
                'id': 8,
                'name': 'Party Blazer Look',
                'style': 'party',
                'occasion': 'party',
                'items': [12, 2, 3],  
                'description': 'Stylish party outfit with blazer',
                'price_range': '$200-300',
                'image_url': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
                'tags': 'party,stylish,trendy'
            },
            {
                'id': 9,
                'name': 'Sparkling Party Top',
                'style': 'party',
                'occasion': 'party',
                'items': [14, 2, 13],  
                'description': 'Glamorous party look with sequins',
                'price_range': '$130-200',
                'image_url': 'https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=400',
                'tags': 'party,sparkly,glamorous'
            },
            
            
            {
                'id': 10,
                'name': 'Gym Ready',
                'style': 'sporty',
                'occasion': 'sporty',
                'items': [15, 16, 17],   
                'description': 'Complete workout outfit',
                'price_range': '$200-300',
                'image_url': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
                'tags': 'athletic,performance,comfortable'
            },
            {
                'id': 11,
                'name': 'Yoga Outfit',
                'style': 'sporty',
                'occasion': 'sporty',
                'items': [15, 18],  
                'description': 'Comfortable yoga and fitness outfit',
                'price_range': '$130-200',
                'image_url': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
                'tags': 'athletic,yoga,comfortable'
            },
            {
                'id': 12,
                'name': 'Running Outfit',
                'style': 'sporty',
                'occasion': 'sporty',
                'items': [15, 16, 17], 
                'description': 'High-performance running outfit',
                'price_range': '$200-300',
                'image_url': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
                'tags': 'athletic,running,performance'
            }
        ]
        
        with open(f"{self.dataset_path}/outfit_combinations.json", 'w') as f:
            json.dump(outfit_combinations, f, indent=2)
    
    def get_items_by_style(self, style: str) -> List[Dict[str, Any]]:
        """Get fashion items by style"""
        return [item for item in self.outfits_data if item['style'] == style]
    
    def get_items_by_occasion(self, occasion: str) -> List[Dict[str, Any]]:
        """Get fashion items by occasion"""
        return [item for item in self.outfits_data if item['occasion'] == occasion]
    
    def get_items_by_price_range(self, min_price: float, max_price: float) -> List[Dict[str, Any]]:
        """Get fashion items by price range"""
        return [item for item in self.outfits_data 
                if min_price <= item['price_usd'] <= max_price]
    
    def search_items(self, query: str) -> List[Dict[str, Any]]:
        """Search fashion items by name, brand, or tags"""
        query = query.lower()
        results = []
        
        for item in self.outfits_data:
            if (query in item['name'].lower() or 
                query in item['brand'].lower() or 
                query in item['tags'].lower() or
                query in item['description'].lower()):
                results.append(item)
        
        return results
    
    def get_recommendations(self, user_preferences: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Get personalized recommendations based on user preferences"""
        recommendations = []
        
       
        style = user_preferences.get('style', 'casual')
        occasion = user_preferences.get('occasion', 'casual')
        color = user_preferences.get('color', 'neutral')
        budget_range = user_preferences.get('budget_range', '50-100')
        
      
        style_items = self.get_items_by_style(style)
        
       
        if occasion and occasion != 'casual':
            occasion_items = [item for item in style_items if item['occasion'] == occasion]
            if occasion_items:
                style_items = occasion_items
        
        
        min_price, max_price = self._get_budget_range_prices(budget_range)
        budget_items = [item for item in style_items if min_price <= item['price_usd'] <= max_price]
        
        if budget_items:
            recommendations = budget_items
        else:
            recommendations = style_items
        
      
        if not recommendations:
            recommendations = self.outfits_data[:5]
        
       
        outfit_combos = self.get_outfit_combinations_by_style(style)
        for combo in outfit_combos[:3]:  
            recommendations.append({
                'id': f"outfit_{combo['id']}",
                'name': combo['name'],
                'description': combo['description'],
                'price_range': combo['price_range'],
                'image_url': combo['image_url'],
                'tags': combo['tags'],
                'style': combo['style'],
                'occasion': combo['occasion'],
                'season': 'all',
                'brand': 'Outfit Combination',
                'price_usd': self._extract_price_from_range(combo['price_range']),
                'category': 'outfit',
                'subcategory': 'complete_look',
                'color': 'mixed',
                'size': 'one_size',
                'material': 'mixed',
                'is_outfit': True
            })
        
        return recommendations[:8]  
    
    def get_outfit_combinations_by_style(self, style: str) -> List[Dict[str, Any]]:
        """Get outfit combinations by style"""
        try:
            with open(f"{self.dataset_path}/outfit_combinations.json", 'r') as f:
                combinations = json.load(f)
           
            csv_combos_path = f"{self.dataset_path}/outfit_combinations.csv"
            if os.path.exists(csv_combos_path):
                try:
                    with open(csv_combos_path, newline='', encoding='utf-8') as cf:
                        reader = csv.DictReader(cf)
                        for row in reader:
                            try:
                                import ast
                                combos_item_ids = ast.literal_eval(row.get('items') or '[]')
                                combinations.append({
                                    'id': int(row.get('id') or 0) or len(combinations) + 1,
                                    'name': row.get('name') or 'Outfit',
                                    'style': (row.get('style') or 'casual').lower(),
                                    'occasion': (row.get('occasion') or 'casual').lower(),
                                    'items': combos_item_ids,
                                    'description': row.get('description') or '',
                                    'price_range': row.get('price_range') or '$100-200',
                                    'image_url': row.get('image_url') or '',
                                    'tags': (row.get('tags') or '').lower()
                                })
                            except Exception:
                                continue
                except Exception as e:
                    print(f"Error loading CSV combos: {e}")
            return [combo for combo in combinations if combo['style'] == style]
        except:
            return []
    
    def _get_budget_range_prices(self, budget_range: str) -> tuple:
        """Convert budget range to min/max prices"""
        if budget_range == 'under-50':
            return (0, 50)
        elif budget_range == '50-100':
            return (50, 100)
        elif budget_range == '100-200':
            return (100, 200)
        elif budget_range == '200+':
            return (200, 1000)
        else:
            return (0, 1000)
    
    def _extract_price_from_range(self, price_range: str) -> float:
        """Extract average price from price range string"""
        try:
           
            import re
            numbers = re.findall(r'\d+', price_range)
            if len(numbers) >= 2:
                return (int(numbers[0]) + int(numbers[1])) / 2
            elif len(numbers) == 1:
                return int(numbers[0])
            else:
                return 100.0
        except:
            return 100.0


fashion_dataset = KaggleFashionDataset()
