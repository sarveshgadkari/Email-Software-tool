@echo off
cd /d "%~dp0"
echo.
echo 🚀 STARTING EMAIL APPLICATION...
echo ========================================
echo 📧 Rich Text Editor: ENABLED
echo 🔄 Multi-Account Support: ENABLED  
echo 🎨 Gmail-Style Interface: ENABLED
echo 📊 Campaign Progress: ENABLED
echo 📈 Live Dashboard: ENABLED
echo ========================================
echo 🌐 Browser: http://localhost:5000
echo ========================================
echo.
cd startupnation_email_tool
python app.py
pause 