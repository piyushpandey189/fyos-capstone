# FYOS - Find Your Own Style - Run Instructions

##  Quick Start Guide

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation & Setup

1. **Navigate to the project directory:**
   ```bash
   cd "C:\Users\pande\OneDrive\Desktop\New folder  fyos (2)\New folder  fyos\New folder (2)\New folder (2)"
   ```

2. **Install required packages:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Access the application:**
   - Open your web browser
   - Go to: `http://localhost:5000`
   - Or: `http://127.0.0.1:5000`

##  Features Overview

###  What's Working Now:

1. **User Authentication**
   - User registration and login
   - Secure password hashing
   - Session management

2. **Style Quiz**
   - Comprehensive style assessment
   - Age, gender, style preferences
   - Color and budget preferences
   - Occasion-based recommendations

3. **AI-Powered Recommendations**
   - Personalized outfit suggestions
   - ML-based recommendation engine
   - Style-based filtering (Casual, Formal, Party, Sporty)
   - Budget-aware recommendations

4. **AI Chat Assistant**
   - Intelligent fashion advice
   - Context-aware responses
   - Party outfit recommendations
   - Fallback responses when AI is unavailable

5. **Comprehensive Dataset**
   - 18+ fashion items across all styles
   - 12+ complete outfit combinations
   - Real product images and descriptions
   - Shopping links and price ranges

##  How to Use the Application

### 1. **Get Started**
   - Register a new account or login
   - Complete the style quiz for personalized recommendations

### 2. **Style Quiz**
   - Answer questions about your preferences
   - Get AI-powered style analysis
   - Receive personalized recommendations

### 3. **AI Chat**
   - Ask questions like:
     - "What should I wear to a party?"
     - "I need a formal outfit"
     - "Casual weekend look"
     - "Gym outfit ideas"

### 4. **Recommendations**
   - Browse personalized outfit suggestions
   - Filter by style (Casual, Formal, Party, Sporty)
   - View shopping links and styling tips
   - Save favorite outfits

##  Advanced Configuration

### Optional: Enable AI Chat (Gemini API)
1. Get a Gemini API key from Google AI Studio
2. Create a `.env` file in the project root:
   ```
   GEMINI_API_KEY=your_api_key_here
   ```
3. Install additional dependencies:
   ```bash
   pip install google-generativeai python-dotenv
   ```

### Database
- SQLite database is automatically created
- No additional setup required
- Data persists between sessions

##  Troubleshooting

### Common Issues:

1. **Port already in use:**
   ```bash
   # Kill process using port 5000
   netstat -ano | findstr :5000
   taskkill /PID <PID_NUMBER> /F
   ```

2. **Missing dependencies:**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

3. **Database errors:**
   - Delete `fashion_style.db` file
   - Restart the application

4. **AI Chat not working:**
   - Check if `.env` file exists with GEMINI_API_KEY
   - Application will use fallback responses if AI is unavailable

##  Application Structure

```
├── app.py                          # Main Flask application
├── kaggle_dataset.py              # Fashion dataset management
├── ml_recommendation_engine_simple.py  # ML recommendation engine
├── currency_converter.py          # Currency conversion utilities
├── templates/                      # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── quiz.html
│   ├── recommendations.html
│   ├── chat.html
│   └── analytics.html
├── static/                        # Static files
│   ├── css/style.css
│   └── js/main.js
├── fashion_dataset/               # Fashion data
│   ├── fashion_items.json
│   └── outfit_combinations.json
├── ml_models/                     # ML model files
└── requirements.txt              # Python dependencies
```

##  Key Features Demonstrated

### Party Outfit Recommendations
- When you ask "party outfit" in the chat, you'll get:
  - Red Party Dress with Gold Heels
  - Black Party Blazer combinations
  - Sequined party tops
  - Complete outfit suggestions

### Quiz-Based Recommendations
- Complete the style quiz
- Get personalized recommendations based on your preferences
- AI analyzes your style and suggests matching outfits

### Smart Filtering
- Filter recommendations by style
- Budget-aware suggestions
- Occasion-based recommendations

##  Production Deployment

For production deployment:

1. **Set environment variables:**
   ```bash
   export FLASK_ENV=production
   export SECRET_KEY=your_secret_key_here
   ```

2. **Use a production WSGI server:**
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```

3. **Configure reverse proxy (nginx):**
   ```nginx
   server {
       listen 80;
       location / {
           proxy_pass http://127.0.0.1:5000;
       }
   }
   ```

##  Support

If you encounter any issues:
1. Check the console output for error messages
2. Verify all dependencies are installed
3. Ensure Python 3.8+ is being used
4. Check that port 5000 is available

##  Success!

Your FYOS application is now running! You can:
- Register and login
- Take the style quiz
- Get AI-powered recommendations
- Chat with the AI assistant
- Browse personalized outfits
- Get shopping links and styling tips

The application now properly handles party requests and provides comprehensive fashion recommendations based on user preferences!

