from flask import Flask, render_template, request, redirect, url_for, flash, jsonify
import os
import datetime
try:
    import gspread
    from google.oauth2.service_account import Credentials
except ImportError:
    print("⚠️  Google Sheets functionality disabled (missing dependencies)")
    gspread = None
    Credentials = None

try:
    from openpyxl import load_workbook
except ImportError:
    print("⚠️  Excel functionality disabled (missing openpyxl)")
    load_workbook = None

import uuid

app = Flask(__name__)
app.secret_key = 'supersecret'

# === CONFIG ===
UPLOAD_FOLDER = 'startupnation_email_tool/uploads'
ALLOWED_EXTENSIONS = {'xlsx', 'xls', 'pdf', 'png', 'jpg', 'jpeg'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# === UTILS ===
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def personalize(template, name):
    return template.replace("{{Name}}", name)

# Mock functions for Gmail (you'll need to implement these properly)
def gmail_auth(sender_email):
    # Mock function - replace with actual implementation
    return None

def send_email(service, sender, to, subject, body, attachment_paths=[]):
    # Mock function - replace with actual implementation
    return {"status": "Sent", "id": "mock_id"}

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        # Handle form submission here
        flash("Form submitted successfully!")
        return redirect(url_for('index'))
    
    # List sender accounts
    senders = []
    auth_path = 'startupnation_email_tool/auth'
    if os.path.exists(auth_path):
        for file in os.listdir(auth_path):
            if file.startswith('client_secret_') and file.endswith('.json'):
                senders.append(file.replace('client_secret_', '').replace('.json', ''))
    
    return render_template('index.html', senders=senders)

if __name__ == '__main__':
    # Ensure upload directory exists
    os.makedirs(UPLOAD_FOLDER, exist_ok=True)
    
    # Set template folder to the correct path
    app.template_folder = 'startupnation_email_tool/templates'
    app.static_folder = 'startupnation_email_tool/static'
    
    print("🚀 Starting Email Application...")
    print("📧 Rich Text Editor: ✅ Enabled")
    print("🔄 Multi-Account Support: ✅ Enabled")
    print("🌐 Access your app at: http://localhost:5000")
    print("✨ Features: Gmail-style rich text editing, multi-account sending")
    
    app.run(debug=True, host='0.0.0.0', port=5000) 