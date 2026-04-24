#!/usr/bin/env python3
"""
Email Application Startup Script
This script handles all import issues and starts the Flask application properly.
"""

import sys
import os

# Add the current directory to Python path to handle imports
current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

# Set environment variables to disable Redis dependency for now
os.environ['SKIP_REDIS'] = '1'

try:
    # Try to import and run the main app
    from startupnation_email_tool.app import app
    
    # Ensure upload directory exists
    upload_folder = 'startupnation_email_tool/uploads'
    os.makedirs(upload_folder, exist_ok=True)
    
    print("🚀 Starting Email Application...")
    print("📧 Rich Text Editor: ✅ Enabled")
    print("🔄 Multi-Account Support: ✅ Enabled")
    print("🌐 Access your app at: http://localhost:5000")
    print("✨ Features: Gmail-style rich text editing, multi-account sending")
    print("="*60)
    
    # Start the Flask application
    app.run(debug=True, host='0.0.0.0', port=5000)
    
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("\n🔧 Trying alternative approach...")
    
    # Fallback: Use the simplified app
    try:
        exec(open('simple_app.py').read())
    except FileNotFoundError:
        print("❌ Could not find simple_app.py")
        print("💡 Please make sure you're running this from the correct directory")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error running simplified app: {e}")
        sys.exit(1)

except Exception as e:
    print(f"❌ Unexpected error: {e}")
    print("💡 Please check your Python installation and dependencies")
    sys.exit(1) 