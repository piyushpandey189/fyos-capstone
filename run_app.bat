@echo off
echo Starting Find Your Own Style Application...
echo.
echo Testing application...
python -c "from app import app; print('App imported successfully')"
echo.
echo Starting server...
echo Application will be available at: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.
python app.py

