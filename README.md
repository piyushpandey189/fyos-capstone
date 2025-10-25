# Find Your Own Style - AI-Powered Personal Stylist

A modern web application that provides personalized fashion recommendations using AI technology. This is an enhanced version (100% functionality) of an AI-powered personal stylist system with advanced machine learning capabilities.

## Features

### Current Features (100% Implementation)
- **User Authentication**: Register, login, and user profile management
- **Style Quiz**: Interactive quiz to understand user preferences
- **AI Chat Assistant**: Chat with AI for fashion advice and recommendations
- **Outfit Recommendations**: Get personalized outfit suggestions with ML-powered recommendations
- **Shopping Integration**: Direct links to purchase recommended items
- **Responsive Design**: Modern, mobile-friendly interface with enhanced UI
- **Currency Conversion**: Real-time USD to Indian Rupee conversion
- **Kaggle Dataset Integration**: Diverse fashion items from Kaggle datasets
- **Machine Learning Engine**: TensorFlow-based recommendation system
- **Style Analytics Dashboard**: Comprehensive analytics and insights
- **AI Confidence Scoring**: Confidence levels for all recommendations
- **Enhanced UI/UX**: Modern design with animations and better user experience

### Recent Enhancements (30% Additional Features)
- **Real-time Currency Conversion**: Automatic USD to INR conversion with live exchange rates
- **Kaggle Dataset Integration**: 8+ fashion items with detailed attributes
- **TensorFlow ML Model**: Neural network for better outfit recommendations
- **Style Analytics**: Comprehensive dashboard with charts and insights
- **AI Confidence Indicators**: Visual confidence scores for recommendations
- **Enhanced UI**: Modern gradients, animations, and improved user experience
- **Outfit Comparison**: Compare different outfit options
- **Style Personality Analysis**: AI-powered style personality insights
- **Color Preference Tracking**: Track and analyze color preferences
- **Export Analytics**: Export style analytics as JSON reports

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap 5
- **Database**: SQLite (for development)
- **AI/ML**: TensorFlow, scikit-learn, pandas, numpy
- **Currency API**: Real-time exchange rate conversion
- **Dataset**: Kaggle fashion dataset integration
- **Styling**: Custom CSS with modern design principles and animations
- **Charts**: Chart.js for analytics visualization

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Step 1: Clone the Repository
```bash
git clone <repository-url>
cd find-your-own-style
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

The application will be available at `http://localhost:5000`

## Usage

### Getting Started
1. **Register**: Create a new account or login with existing credentials
2. **Take Style Quiz**: Complete the style quiz to personalize recommendations
3. **Get Recommendations**: View AI-generated outfit suggestions
4. **Chat with AI**: Ask questions about fashion and style
5. **Shop**: Click on shopping links to purchase recommended items

### AI Chat Features
The AI assistant can help with:
- Outfit recommendations for different occasions
- Color and style advice
- Budget-friendly fashion tips
- Seasonal dressing suggestions
- Shopping recommendations

### Style Quiz
The quiz covers:
- Age range and gender
- Style preferences (casual, formal, party, sporty)
- Color preferences
- Typical occasions
- Budget range

## Project Structure

```
find-your-own-style/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   ├── dashboard.html    # User dashboard
│   ├── quiz.html         # Style quiz
│   ├── recommendations.html # Outfit recommendations
│   └── chat.html         # AI chat interface
└── static/               # Static files
    ├── css/
    │   └── style.css     # Custom styles
    └── js/
        └── main.js       # JavaScript functionality
```

## Database Schema

The application uses SQLite with the following tables:

- **users**: User account information
- **user_profiles**: User style preferences and quiz results
- **recommendations**: Generated outfit recommendations

## API Endpoints

- `GET /` - Home page
- `GET/POST /login` - User login
- `GET/POST /register` - User registration
- `GET /dashboard` - User dashboard
- `GET /quiz` - Style quiz page
- `POST /submit_quiz` - Submit quiz answers
- `GET /recommendations` - View outfit recommendations
- `GET /chat` - AI chat interface
- `POST /chat_message` - Send message to AI
- `POST /generate_outfit` - Generate new outfit

## Customization

### Adding New Outfit Styles
Edit the `OUTFIT_DATABASE` in `app.py` to add new outfit categories and items.

### Modifying AI Responses
Update the responses dictionary in the `chat_message` route to customize AI responses.

### Styling Changes
Modify `static/css/style.css` to change the visual appearance.

## Future Enhancements

### Phase 2 Features (Next 50%)
1. **Advanced AI Integration**
   - Machine learning models for better recommendations
   - Image recognition for clothing items
   - Natural language processing for chat

2. **Enhanced User Experience**
   - Virtual try-on functionality
   - Weather-based recommendations
   - Social features and sharing

3. **Data Analytics**
   - User behavior tracking
   - Recommendation accuracy metrics
   - Style trend analysis

4. **Mobile App**
   - React Native or Flutter mobile application
   - Push notifications
   - Camera integration for outfit photos

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For support and questions:
- Create an issue in the repository
- Contact the development team

## Acknowledgments

- Inspired by modern fashion recommendation systems
- Uses Unsplash for sample images
- Bootstrap for responsive design components
- Font Awesome for icons

---

**Note**: This is a simplified version for demonstration purposes. The full implementation would include advanced AI features, machine learning models, and more sophisticated recommendation algorithms.
