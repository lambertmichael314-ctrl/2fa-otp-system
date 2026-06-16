**# Secure Access // 2FA Verification Portal**



A defensive security implementation demonstrating Multi-Factor Authentication (MFA) using the industry-standard TOTP (Time-based One-Time Password) protocol. This system provides a secondary layer of identity verification that is resistant to replay attacks and credential stuffing.



**## Project Structure**

```text

2fa-otp-system/

├── app.py                # TOTP Engine (pyotp Verification)

├── requirements.txt      # Dependencies

├── static/

│   ├── css/style.css     # Banking-Grade Auth UI

│   └── js/main.js        # Payload Handling \& Verification Logic

└── templates/

&nbsp;   └── index.html        # 2FA Verification Dashboard



**Cryptographic Implementation**

* **TOTP Protocol (RFC 6238)**: Algorithmic generation of 6-digit codes based on a shared secret and the current Unix timestamp.
* **Time-Step Synchronization**: Codes are rotated every 30 seconds. The server validates the code within the current time window to ensure non-repudiation.
* **Shared Secret Entropy**: Utilizes a Base32 encoded secret key, which is required by the client to generate synchronized tokens.
* **Identity Hardening**: Demonstrates the primary defense mechanism against automated Brute Force and Credential Stuffing attacks.



**Setup \& Verification**

Initialize Engine:

├── python app.py

&nbsp;	├── *The system operates on Port 5009.*



Client Synchronization:

* Copy the 'Developer Test Secret' from the UI.
* Enter the secret into a TOTP generator (e.g., Google Authenticator, Authy, or totp.app).
* Input the generated 6-digit code into the portal to grant access.



**Building the Portable Auth Portal**

Windows Command: pyinstaller --onefile --noconsole --add-data "templates;templates" --add-data "static;static" app.py



**Security Insight**

2FA/MFA is widely considered the single most effective control in preventing account takeover (ATO). This project illustrates that even with a 'perfectly' guessed password, an attacker cannot bypass the time-synchronized shared secret.



