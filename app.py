import os
import sys
import pyotp
import webbrowser
from threading import Timer
from flask import Flask, render_template, request, jsonify

VERSION = "1.0.0"

# --- APP CONFIG ---
if getattr(sys, 'frozen', False):
    base_path = sys._MEIPASS
    template_folder = os.path.join(base_path, 'templates')
    static_folder = os.path.join(base_path, 'static')
    app = Flask(__name__, template_folder=template_folder, static_folder=static_folder)
else:
    app = Flask(__name__)

# Logic: Generate a permanent secret for our "Test User"
# In a real app, this would be stored in a database alongside the user's password hash
USER_2FA_SECRET = "JBSWY3DPEHPK3PXP" # Manual secret for this demo
totp = pyotp.TOTP(USER_2FA_SECRET)

@app.route('/')
def index():
    # Show the secret so the user can "manually" verify the math
    # Or use an online TOTP generator to test it
    return render_template('index.html', version=VERSION, secret=USER_2FA_SECRET)

@app.route('/verify', methods=['POST'])
def verify():
    user_code = request.json.get('code', '')
    
    # Check if the 6-digit code is currently valid
    if totp.verify(user_code):
        return jsonify({
            "status": "success", 
            "message": "AUTHENTICATION GRANTED. Access Token Issued."
        })
    else:
        return jsonify({
            "status": "fail", 
            "message": "INVALID CODE. Verification sequence failed."
        })

def open_browser():
    webbrowser.open_new('http://127.0.0.1:5009/')

if __name__ == '__main__':
    Timer(1, open_browser).start()
    app.run(host='127.0.0.1', port=5009, debug=False)
