# Find Your Own Style - Setup Instructions

## Overview
This is a Flask-based web application that provides AI-powered fashion recommendations and style advice.

## Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

## Installation & Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Application

#### Option 1: Using the start script (Recommended)
```bash
python start_app.py
```

#### Option 2: Using the original run script
```bash
python run.py
```

#### Option 3: Direct execution
```bash
python app.py
```

#### Option 4: Using batch file (Windows)
```bash
run_app.bat
```

### 3. Access the Application
Once the server starts, open your web browser and go to:
- **Local URL**: http://localhost:5000
- **Network URL**: http://0.0.0.0:5000

## Features

###  Core Features
- **User Registration & Login**: Create an account and manage your profile
- **Style Quiz**: Complete a quiz to define your fashion preferences
- **AI Chat Assistant**: Get instant fashion advice from an AI stylist
- **Outfit Recommendations**: Receive personalized outfit suggestions
- **Shopping Links**: Direct links to purchase recommended items

###  Technical Features
- **SQLite Database**: Stores user profiles and recommendations
- **Responsive Design**: Works on desktop and mobile devices
- **Bootstrap UI**: Modern, clean interface
- **Session Management**: Secure user authentication
- **Error Handling**: Robust error handling throughout the application

## Application Structure

```
├── app.py                 # Main Flask application
├── run.py                 # Alternative run script
├── start_app.py           # Recommended start script
├── config.py              # Configuration settings
├── demo_data.py           # Demo data population script
├── test_app.py            # Application testing script
├── requirements.txt       # Python dependencies
├── templates/             # HTML templates
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── login.html        # Login page
│   ├── register.html     # Registration page
│   ├── dashboard.html    # User dashboard
│   ├── quiz.html         # Style quiz
│   ├── chat.html         # AI chat interface
│   └── recommendations.html # Outfit recommendations
├── static/               # Static files
│   ├── css/
│   │   └── style.css     # Custom styles
│   └── js/
│       └── main.js       # JavaScript functionality
└── fashion_style.db      # SQLite database (created automatically)
```

## Testing the Application

### 1. Run the test script
```bash
python test_app_simple.py
```

### 2. Manual testing
1. Open http://localhost:5000 in your browser
2. Register a new account
3. Complete the style quiz
4. Try the AI chat feature
5. View outfit recommendations

## Demo Accounts
The application includes demo data with pre-created accounts:
- **Username**: demo_user, **Password**: password123
- **Username**: fashion_lover, **Password**: style123
- **Username**: style_expert, **Password**: fashion123

## Troubleshooting

### Common Issues

1. **Port already in use**
   - Change the port in `app.py` or `start_app.py`
   - Kill any process using port 5000

2. **Database errors**
   - Delete `fashion_style.db` and restart the application
   - The database will be recreated automatically

3. **Import errors**
   - Make sure all dependencies are installed: `pip install -r requirements.txt`
   - Check Python version compatibility

4. **Template not found errors**
   - Ensure all template files exist in the `templates/` directory
   - Check file permissions

### Getting Help
If you encounter any issues:
1. Check the console output for error messages
2. Verify all files are in the correct locations
3. Ensure Python and pip are properly installed
4. Try running the test script to identify specific issues

## Development

### Adding New Features
1. Add new routes in `app.py`
2. Create corresponding templates in `templates/`
3. Update static files as needed
4. Test thoroughly before deployment

### Database Schema
The application uses three main tables:
- `users`: User account information
- `user_profiles`: User style preferences
- `recommendations`: Generated outfit recommendations

## License
This project is for educational and demonstration purposes.

