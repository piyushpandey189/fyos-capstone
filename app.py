from flask import Flask, render_template, request, jsonify, session, redirect, url_for, flash, Response, abort
import os
import json
from datetime import datetime
import random
import sqlite3
import requests
from werkzeug.security import generate_password_hash, check_password_hash
from currency_converter import converter
from kaggle_dataset import fashion_dataset
from ml_recommendation_engine_simple import ml_engine


try:
    import google.generativeai as genai  
except Exception:
    genai = None  
try:
    from dotenv import load_dotenv  
except Exception:
    def load_dotenv(*args, **kwargs):
        return False

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this'


load_dotenv()
model = None
try:
    if genai is not None:
        GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
        if GEMINI_API_KEY:
            genai.configure(api_key=GEMINI_API_KEY)
            model = genai.GenerativeModel('gemini-pro')
            print(" Gemini API configured successfully.")
        else:
            print("ℹ GEMINI_API_KEY not set. AI chat will be disabled.")
    else:
        print("ℹ google-generativeai not installed. AI chat will be disabled.")
except Exception as e:
    print(f" Error configuring Gemini API: {e}")
    model = None


def init_db():
    conn = sqlite3.connect('fashion_style.db')
    cursor = conn.cursor()
    
   
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
   
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            age_range TEXT,
            gender TEXT,
            style_preference TEXT,
            color_preference TEXT,
            occasion TEXT,
            budget_range TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
   
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS recommendations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            outfit_type TEXT,
            description TEXT,
            image_url TEXT,
            price_range TEXT,
            shopping_links TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    
    conn.commit()
    conn.close()


init_db()

def get_fallback_response(user_message: str) -> str:
    """Fallback response when AI is not available"""
    message_lower = user_message.lower()
    
  
    if any(word in message_lower for word in ['party', 'night out', 'evening', 'club', 'party outfit']):
        return "For a party look, I recommend our Red Party Dress with Gold Heels - it's elegant and glamorous! You could also try the Black Party Blazer with jeans for a more casual party vibe. Don't forget to accessorize with some statement jewelry!"
    
   
    elif any(word in message_lower for word in ['formal', 'business', 'office', 'work', 'professional']):
        return "For professional attire, I suggest our Navy Suit with a White Dress Shirt and Black Dress Shoes. This classic combination is perfect for business meetings and formal occasions. You could also try the Black Blazer with Gray Dress Pants for a smart casual look."
    
    
    elif any(word in message_lower for word in ['casual', 'everyday', 'weekend', 'relaxed']):
        return "For casual wear, I love our Classic White T-Shirt with Dark Blue Jeans and White Sneakers - it's timeless and comfortable! You could also try the Black Hoodie with jeans for a more relaxed street style look."
    
   
    elif any(word in message_lower for word in ['gym', 'workout', 'athletic', 'sporty', 'exercise']):
        return "For your workout, I recommend our Athletic T-Shirt with Running Shorts and Running Shoes - perfect for performance! You could also try the Yoga Pants with an Athletic T-Shirt for a comfortable yoga session."
    
   
    elif any(word in message_lower for word in ['red', 'blue', 'black', 'white', 'color']):
        return "Great choice! I have several items in that color. Try our style quiz to get personalized recommendations based on your color preferences, or browse our recommendations page to see all available options!"
    
   
    else:
        return "I'd love to help you find the perfect outfit! Try our style quiz to get personalized recommendations, or tell me more specifically what you're looking for - like 'party outfit', 'casual wear', or 'formal attire'. I'm here to help you look amazing!"


def get_outfit_database():
    return {
        'casual': [
            {
                'name': 'Casual Summer Look',
                'description': 'Light blue jeans with white t-shirt and white sneakers - perfect for a sunny day',
                'price_range': converter.format_price_range('$50-80'),
                'image': 'https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=400',
                'shopping_links': {
                    'jeans': 'https://www.zara.com/in/en/jeans-c358002.html',
                    't-shirt': 'https://www.hm.com/in/en/men/tshirts-tanks.html',
                    'sneakers': 'https://www.nike.com/in/w/mens-shoes-6n8yezy7ok'
                },
                'tags': ['summer', 'comfortable', 'everyday'],
                'weather': 'warm',
                'occasion': 'casual',
                'ai_confidence': 0.85
            },
            {
                'name': 'Weekend Casual',
                'description': 'Dark jeans with striped shirt and brown loafers - great for weekend outings',
                'price_range': converter.format_price_range('$80-120'),
                'image': 'https://cdn.shopify.com/s/files/1/0696/1303/files/home-featured-Venture_Hoodie_480x480.jpg?v=1716126351',
                'shopping_links': {
                    'jeans': 'https://www.levi.com/IN/en_IN/',
                    'shirt': 'https://www.uniqlo.com/in/en/men/tops',
                    'shoes': 'https://www.clarks.com/in/mens/shoes'
                },
                'tags': ['weekend', 'smart-casual', 'versatile'],
                'weather': 'all-season',
                'occasion': 'casual',
                'ai_confidence': 0.92
            },
            {
                'name': 'Cozy Fall Outfit',
                'description': 'Sweater with chinos and boots - perfect for autumn weather',
                'price_range': converter.format_price_range('$90-140'),
                'image': 'https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=400',
                'shopping_links': {
                    'sweater': 'https://www.gap.com/in/browse/category.do?cid=1046524',
                    'chinos': 'https://www.bananarepublic.com/in/mens-clothing/pants/',
                    'boots': 'https://www.timberland.com/in/shop/mens-boots'
                },
                'tags': ['fall', 'warm', 'cozy'],
                'weather': 'cool',
                'occasion': 'casual',
                'ai_confidence': 0.78
            },
            {
                'name': 'Street Style Casual',
                'description': 'Oversized hoodie with joggers and high-top sneakers - trendy street style',
                'price_range': converter.format_price_range('$60-100'),
                'image': 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?w=400',
                'shopping_links': {
                    'hoodie': 'https://www.adidas.com/in/men-hoodies',
                    'joggers': 'https://www.nike.com/in/w/mens-pants-tights-6n8yezy7ok',
                    'sneakers': 'https://www.nike.com/in/w/mens-shoes-6n8yezy7ok'
                },
                'tags': ['street', 'trendy', 'comfortable'],
                'weather': 'all-season',
                'occasion': 'casual',
                'ai_confidence': 0.88
            }
        ],
        'formal': [
            {
                'name': 'Business Professional',
                'description': 'Navy suit with white shirt and black dress shoes - perfect for important meetings',
                'price_range': converter.format_price_range('$200-400'),
                'image': 'https://d1fufvy4xao6k9.cloudfront.net/images/blog/posts/2019/11/ig_fw19_suit_6.jpg',
                'shopping_links': {
                    'suit': 'https://www.josbank.com/in/mens-suits',
                    'shirt': 'https://www.brooksbrothers.com/in/mens-shirts',
                    'shoes': 'https://www.aldoshoes.com/in/men/dress-shoes',
                    'tie': 'https://www.tiffany.com/in/jewelry/accessories/ties'
                },
                'tags': ['professional', 'business', 'formal'],
                'weather': 'all-season',
                'occasion': 'work',
                'ai_confidence': 0.95
            },
            {
                'name': 'Executive Look',
                'description': 'Charcoal suit with light blue shirt and brown dress shoes - executive style',
                'price_range': converter.format_price_range('$300-500'),
                'image': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
                'shopping_links': {
                    'suit': 'https://www.hugoboss.com/in/mens-suits',
                    'shirt': 'https://www.ctshirts.com/in/mens-shirts',
                    'shoes': 'https://www.aldoshoes.com/in/men/dress-shoes'
                },
                'tags': ['executive', 'sophisticated', 'high-end'],
                'weather': 'all-season',
                'occasion': 'work',
                'ai_confidence': 0.89
            },
            {
                'name': 'Modern Business Casual',
                'description': 'Blazer with chinos and loafers - perfect for modern office environments',
                'price_range': converter.format_price_range('$150-250'),
                'image': 'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?w=400',
                'shopping_links': {
                    'blazer': 'https://www.zara.com/in/en/men/blazers-c358001.html',
                    'chinos': 'https://www.bananarepublic.com/in/mens-clothing/pants/',
                    'shoes': 'https://www.colehaan.com/in/mens-shoes'
                },
                'tags': ['business-casual', 'modern', 'versatile'],
                'weather': 'all-season',
                'occasion': 'work',
                'ai_confidence': 0.82
            }
        ],
        'party': [
            {
                'name': 'Night Out',
                'description': 'Black blazer with dark jeans and dress shoes - perfect for a night out',
                'price_range': converter.format_price_range('$150-250'),
                'image': 'https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=400',
                'shopping_links': {
                    'blazer': 'https://www.zara.com/in/en/men/blazers-c358001.html',
                    'jeans': 'https://www.hm.com/in/en/men/jeans.html',
                    'shoes': 'https://www.aldoshoes.com/in/men/dress-shoes'
                },
                'tags': ['night-out', 'stylish', 'trendy'],
                'weather': 'all-season',
                'occasion': 'party',
                'ai_confidence': 0.91
            },
            {
                'name': 'Cocktail Party',
                'description': 'Dark suit with patterned shirt and loafers - sophisticated party look',
                'price_range': converter.format_price_range('$200-350'),
                'image': 'https://images.unsplash.com/photo-1441986300917-64674bd600d8?w=400',
                'shopping_links': {
                    'suit': 'https://www.express.com/in/mens/suits',
                    'shirt': 'https://www.tommy.com/in/mens/shirts',
                    'shoes': 'https://www.colehaan.com/in/mens-shoes'
                },
                'tags': ['cocktail', 'elegant', 'sophisticated'],
                'weather': 'all-season',
                'occasion': 'party',
                'ai_confidence': 0.87
            },
            {
                'name': 'Festival Look',
                'description': 'Colorful shirt with ripped jeans and sneakers - perfect for music festivals',
                'price_range': converter.format_price_range('$80-150'),
                'image': 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?w=400',
                'shopping_links': {
                    'shirt': 'https://www.uniqlo.com/in/en/men/tops',
                    'jeans': 'https://www.hm.com/in/en/men/jeans.html',
                    'sneakers': 'https://www.nike.com/in/w/mens-shoes-6n8yezy7ok'
                },
                'tags': ['festival', 'colorful', 'trendy'],
                'weather': 'warm',
                'occasion': 'party',
                'ai_confidence': 0.83
            }
        ],
        'sporty': [
            {
                'name': 'Athletic Casual',
                'description': 'Performance t-shirt with joggers and running shoes - active lifestyle look',
                'price_range': converter.format_price_range('$60-100'),
                'image': 'https://images.unsplash.com/photo-1594633312681-425c7b97ccd1?w=400',
                'shopping_links': {
                    't-shirt': 'https://www.nike.com/in/w/mens-tops-t-shirts',
                    'joggers': 'https://www.adidas.com/in/men-joggers',
                    'shoes': 'https://www.nike.com/in/w/mens-shoes-6n8yezy7ok'
                },
                'tags': ['athletic', 'comfortable', 'active'],
                'weather': 'all-season',
                'occasion': 'casual',
                'ai_confidence': 0.94
            },
            {
                'name': 'Gym Ready',
                'description': 'Moisture-wicking tank with shorts and cross-training shoes',
                'price_range': converter.format_price_range('$40-80'),
                'image': 'https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?w=400',
                'shopping_links': {
                    'tank': 'https://www.nike.com/in/w/mens-tops-t-shirts',
                    'shorts': 'https://www.adidas.com/in/men-shorts',
                    'shoes': 'https://www.nike.com/in/w/mens-shoes-6n8yezy7ok'
                },
                'tags': ['gym', 'workout', 'performance'],
                'weather': 'all-season',
                'occasion': 'sporty',
                'ai_confidence': 0.96
            },
            {
                'name': 'Outdoor Adventure',
                'description': 'Hiking pants with moisture-wicking shirt and trail shoes',
                'price_range': converter.format_price_range('$100-180'),
                'image': 'https://images.unsplash.com/photo-1551698618-1dfe5d97d256?w=400',
                'shopping_links': {
                    'pants': 'https://www.columbia.com/in/mens-pants',
                    'shirt': 'https://www.patagonia.com/in/mens-tops',
                    'shoes': 'https://www.merrell.com/in/mens-shoes'
                },
                'tags': ['outdoor', 'hiking', 'adventure'],
                'weather': 'all-season',
                'occasion': 'sporty',
                'ai_confidence': 0.89
            }
        ]
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/proxy_image')
def proxy_image():
    image_url = request.args.get('url', type=str)
    if not image_url:
        abort(400)
    try:
        resp = requests.get(image_url, timeout=15)
        resp.raise_for_status()
        content_type = resp.headers.get('Content-Type', 'image/jpeg')
        headers = {
            'Content-Type': content_type,
            'Cache-Control': 'public, max-age=86400'
        }
        return Response(resp.content, headers=headers)
    except Exception:
        abort(502)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        conn = sqlite3.connect('fashion_style.db')
        cursor = conn.cursor()
        cursor.execute('SELECT id, password_hash FROM users WHERE username = ?', (username,))
        user = cursor.fetchone()
        conn.close()
        
        if user and check_password_hash(user[1], password):
            session['user_id'] = user[0]
            session['username'] = username
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        email = request.form['email']
        password = request.form['password']
        
        conn = sqlite3.connect('fashion_style.db')
        cursor = conn.cursor()
        
        try:
            password_hash = generate_password_hash(password)
            cursor.execute('INSERT INTO users (username, email, password_hash) VALUES (?, ?, ?)',
                           (username, email, password_hash))
            conn.commit()
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        except sqlite3.IntegrityError:
            flash('Username or email already exists', 'error')
        finally:
            conn.close()
    
    return render_template('register.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    # Get user profile
    conn = sqlite3.connect('fashion_style.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM user_profiles WHERE user_id = ?', (session['user_id'],))
    profile = cursor.fetchone()
    conn.close()
    
    return render_template('dashboard.html', profile=profile)

@app.route('/quiz')
def quiz():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('quiz.html')

@app.route('/submit_quiz', methods=['POST'])
def submit_quiz():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    conn = sqlite3.connect('fashion_style.db')
    cursor = conn.cursor()
    
   
    cursor.execute('SELECT id FROM user_profiles WHERE user_id = ?', (session['user_id'],))
    profile = cursor.fetchone()
    
    if profile:
        
        cursor.execute('''
            UPDATE user_profiles 
            SET age_range = ?, gender = ?, style_preference = ?, 
                color_preference = ?, occasion = ?, budget_range = ?
            WHERE user_id = ?
        ''', (data['age'], data['gender'], data['style'], data['color'], 
              data['occasion'], data['budget'], session['user_id']))
    else:
       
        cursor.execute('''
            INSERT INTO user_profiles 
            (user_id, age_range, gender, style_preference, color_preference, occasion, budget_range)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (session['user_id'], data['age'], data['gender'], data['style'], 
              data['color'], data['occasion'], data['budget']))
    
    conn.commit()
    conn.close()
    
    return jsonify({'success': True, 'message': 'Profile updated successfully!'})

@app.route('/recommendations')
def recommendations():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
   
    conn = sqlite3.connect('fashion_style.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM user_profiles WHERE user_id = ?', (session['user_id'],))
    profile = cursor.fetchone()
    conn.close()
    
    if not profile:
        return redirect(url_for('quiz'))
    
  
    style_pref = profile[3] if profile else 'casual'
    color_pref = profile[5] if profile else 'neutral'
    budget_range = profile[7] if profile else '100-200'
    occasion = profile[6] if profile else 'casual'
    
   
    outfit_db = get_outfit_database()
    
   
    kaggle_items = fashion_dataset.get_recommendations({
        'style': style_pref,
        'occasion': occasion,
        'budget_range': budget_range,
        'color': color_pref
    })
    
   
    kaggle_outfits = []
    for item in kaggle_items[:5]:  
        outfit = {
            'name': item['name'],
            'description': item['description'],
            'price_range': converter.format_price_range(f"${item['price_usd']}"),
            'image': item['image_url'],
            'shopping_links': {
                'item': f"https://www.{item['brand'].lower().replace(' ', '')}.com"
            },
            'tags': item['tags'].split(','),
            'weather': item['season'],
            'occasion': item['occasion'],
            'ai_confidence': 0.85,
            'source': 'kaggle_dataset'
        }
        kaggle_outfits.append(outfit)
    
   
    base_recommendations = outfit_db.get(style_pref, outfit_db['casual'])
    
    
    user_preferences = {
        'style': style_pref,
        'occasion': occasion,
        'budget_range': budget_range,
        'color': color_pref
    }
    
   
    ml_recommendations = ml_engine.get_recommendations(
        user_preferences, 
        base_recommendations + kaggle_outfits, 
        top_k=8
    )
    
   
    for outfit in ml_recommendations:
        outfit['personalized'] = True
        outfit['ai_reason'] = f"AI recommended based on your {style_pref} style preference and {budget_range} budget"
        if 'predicted_rating' in outfit:
            outfit['ai_confidence'] = outfit['predicted_rating'] / 5.0
    
   
    try:
        session['last_recs'] = ml_recommendations
    except Exception:
        session['last_recs'] = []

    return render_template('recommendations.html', 
                           recommendations=ml_recommendations,
                           user_profile=profile,
                           currency_symbol=converter.get_currency_symbol())

@app.route('/chat')
def chat():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('chat.html')


@app.route('/chat_message', methods=['POST'])
def chat_message():
    if 'user_id' not in session:
        return jsonify({'error': 'Unauthorized. Please log in.'}), 401
    
    data = request.get_json()
    user_message = data.get('message')

    if not model:
       
        return jsonify({'response': get_fallback_response(user_message)})

    if not user_message:
        return jsonify({'error': 'No message was provided.'}), 400

    try:
      
        query_generation_prompt = f"""
            You are an expert fashion assistant that converts user requests into structured search queries.
            Analyze the user's message for fashion keywords and convert them to search parameters.
            
            IMPORTANT MAPPINGS:
            - "party", "party outfit", "party look", "night out", "evening", "club" → style: "party"
            - "formal", "business", "office", "work", "professional" → style: "formal" 
            - "casual", "everyday", "weekend", "relaxed" → style: "casual"
            - "sporty", "gym", "workout", "athletic", "exercise" → style: "sporty"
            - "red", "blue", "black", "white", "colorful" → color preferences
            - "cheap", "budget", "affordable" → budget_range: "under-50"
            - "expensive", "luxury", "high-end" → budget_range: "200+"
            
            User message: "{user_message}"
            
            Return ONLY a JSON object with relevant parameters. Examples:
            - "I need a party outfit" → {{"style": "party"}}
            - "What should I wear to a party?" → {{"style": "party"}}
            - "Casual red outfit" → {{"style": "casual", "color": "red"}}
            - "Formal business attire" → {{"style": "formal", "occasion": "work"}}
            - "Gym clothes" → {{"style": "sporty"}}
            
            If no clear fashion keywords are found, return: {{}}
        """
        response = model.generate_content(query_generation_prompt)
       
        json_text = response.text.strip().replace("```json", "").replace("```", "")
        search_params = json.loads(json_text)
        print(f" AI generated search params: {search_params}")

       
        recommendations = []
        if search_params:
            recommendations = fashion_dataset.get_recommendations(search_params)
        
       
        if recommendations:
            top_recs = recommendations[:3] 
            items_text = "\n".join([f"- {item['name']}: {item['description']} (${item.get('price_usd', 'N/A')})" for item in top_recs])
            
            response_generation_prompt = f"""
                You are 'FYOS', a friendly and expert AI fashion stylist.
                A user asked: "{user_message}"
                
                Based on our collection, I found these perfect items for you:
                {items_text}
                
                Write a helpful, enthusiastic response that:
                1. Acknowledges their request
                2. Mentions 1-2 specific items by name as recommendations
                3. Gives a brief styling tip
                4. Keeps it conversational and encouraging
                5. If it's a party request, emphasize the glamorous/party aspects
                
                Keep it under 100 words and make it sound like a personal stylist.
            """
        else:
           
            response_generation_prompt = f"""
                You are 'FYOS', a friendly and expert AI fashion stylist.
                A user asked: "{user_message}"
                
                I want to help you find the perfect outfit! While I don't have exact matches in our current collection, here's some great fashion advice:
                
                Write a helpful response that:
                1. Acknowledges their request
                2. Provides relevant fashion tips for their specific need
                3. Suggests they try our style quiz for personalized recommendations
                4. Keeps it encouraging and helpful
                
                Keep it under 80 words and make it sound like a personal stylist.
            """
            
        final_response = model.generate_content(response_generation_prompt)
        ai_response = final_response.text

        return jsonify({'response': ai_response})

    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from AI response: {response.text}")
        return jsonify({'response': "I had a little trouble understanding that. Could you try rephrasing?"})
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return jsonify({'response': 'Sorry, I am having a moment. Please try again in a little bit.'})

@app.route('/analytics')
def analytics():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    return render_template('analytics.html')

@app.route('/generate_outfit', methods=['POST'])
def generate_outfit():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400
    
    style = (data.get('style', 'casual') or 'casual').lower()
    
   
    conn = sqlite3.connect('fashion_style.db')
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM user_profiles WHERE user_id = ?', (session['user_id'],))
    profile = cursor.fetchone()
    conn.close()
    
   
    outfit_db = get_outfit_database()
    outfits = outfit_db.get(style, outfit_db['casual'])
    
    
    kaggle_items = fashion_dataset.get_items_by_style(style)
    kaggle_outfits = []
    for item in kaggle_items[:3]:  
        outfit = {
            'name': item['name'],
            'description': item['description'],
            'price_range': converter.format_price_range(f"${item['price_usd']}"),
            'image': item['image_url'],
            'shopping_links': {
                'item': f"https://www.{item['brand'].lower().replace(' ', '')}.com"
            },
            'tags': item['tags'].split(','),
            'weather': item['season'],
            'occasion': item['occasion'],
            'ai_confidence': 0.85,
            'source': 'kaggle_dataset'
        }
        kaggle_outfits.append(outfit)
    
   
    all_outfits = outfits + kaggle_outfits

   
    filtered_items = [i for i in all_outfits if i.get('style', style) == style]
    requested_occasion = (profile[6] if profile else None)
    if requested_occasion:
        occ_items = [i for i in filtered_items if i.get('occasion') == requested_occasion]
        if occ_items:
            filtered_items = occ_items
    
   
    if profile:
        user_preferences = {
            'style': style,
            'occasion': profile[6] if profile else 'casual',
            'budget_range': profile[7] if profile else '100-200',
            'color': profile[5] if profile else 'neutral'
        }
        
       
        ml_recommendations = ml_engine.get_recommendations(
            user_preferences, 
            all_outfits, 
            top_k=5
        )
        
       
        candidates = filtered_items if filtered_items else all_outfits
        ml_recommendations = ml_engine.get_recommendations(
            user_preferences,
            candidates,
            top_k=5
        )
        if ml_recommendations:
            selected_outfit = ml_recommendations[0]
        else:
            selected_outfit = random.choice(candidates)
    else:
        candidates = filtered_items if filtered_items else all_outfits
        selected_outfit = random.choice(candidates)
    
   
    styling_tips = [
        "Make sure to iron your clothes for a polished look!",
        "Add a belt to define your waist and complete the outfit.",
        "Don't forget to match your shoes with your belt color.",
        "Roll up your sleeves for a more casual, relaxed look.",
        "Layer with a light jacket or cardigan for added style.",
        "Accessorize with a watch or simple jewelry to elevate your look.",
        "Try different color combinations to express your personality!",
        "Consider the weather and occasion when choosing your outfit.",
        "Mix and match different textures for a more interesting look.",
        "Don't be afraid to experiment with different styles!"
    ]
    
    selected_outfit['styling_tips'] = random.choice(styling_tips)
    selected_outfit['ai_generated'] = True
    selected_outfit['currency_symbol'] = converter.get_currency_symbol()
    
    return jsonify({
        'outfit': selected_outfit,
        'image_url': selected_outfit['image'],
        'shopping_links': selected_outfit['shopping_links'],
        'styling_tips': selected_outfit['styling_tips'],
        'ai_confidence': selected_outfit.get('ai_confidence', 0.8)
    })

@app.route('/analytics_data')
def analytics_data():
    recs = session.get('last_recs', []) or []
    total = len(recs)
   
    def price_to_inr_num(item):
        pr = item.get('price_range') or ''
        if isinstance(pr, str) and '₹' in pr:
            import re
            nums = re.findall(r'₹([\d,]+)', pr)
            if nums:
                vals = [int(n.replace(',', '')) for n in nums]
                return sum(vals) // len(vals)
        usd = item.get('price_usd')
        if isinstance(usd, (int, float)):
            return int(converter.usd_to_inr(usd))
        return 0

    avg_price = int(sum(price_to_inr_num(i) for i in recs) / total) if total else 0

   
    color_prefs = {}
    occasion_breakdown = {}
    style_counts = {}
    for i in recs:
        style = (i.get('style') or 'casual').lower()
        style_counts[style] = style_counts.get(style, 0) + 1
        occ = (i.get('occasion') or 'casual').lower()
        occasion_breakdown[occ] = occasion_breakdown.get(occ, 0) + 1
        for tag in (i.get('tags') or []):
            t = str(tag).lower()
            if t in ['red','blue','green','black','white','gray','brown']:
                color_prefs[t] = color_prefs.get(t, 0) + 1

    most_common_style = max(style_counts, key=style_counts.get) if style_counts else 'casual'

    return jsonify({
        'totalOutfits': total,
        'mostCommonStyle': most_common_style,
        'averagePrice': avg_price,
        'colorPreferences': color_prefs,
        'occasionBreakdown': occasion_breakdown
    })

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

