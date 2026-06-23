\# 🔐 Secure User Authentication System

\### Internee.pk Cybersecurity Internship - Task 03



\## 📌 Objective

Strengthen user authentication and data security to protect sensitive information for Internee.pk.



\## ✅ Features Implemented

\- \*\*2FA (Two-Factor Authentication)\*\* using Google Authenticator (TOTP)

\- \*\*OAuth 2.0\*\* secure token-based authentication protocol

\- \*\*AES-256 Encryption\*\* for all sensitive user data and passwords



\## 🛠️ Tools \& Technologies

| Tool | Purpose |

|------|---------|

| Python + Flask | Web framework |

| PyOTP | Google Authenticator (TOTP) |

| PyCryptodome | AES-256 encryption |

| Authlib | OAuth 2.0 protocol |

| Mockaroo | Fake user dataset generation |



\## 📁 Project Structure

secure-auth-system/



├── app.py              # Main Flask application



├── auth/



│   ├── totp.py         # 2FA with Google Authenticator



│   ├── oauth.py        # OAuth 2.0



│   └── encryption.py   # AES-256 encryption



├── templates/



│   ├── login.html      # Login page



│   ├── verify\_2fa.html # 2FA verification page



│   └── dashboard.html  # Security dashboard



└── README.md

## 🚀 How to Run

1\. Clone the repository

2\. Create virtual environment: `python -m venv venv`

3\. Activate: `venv\\Scripts\\activate`

4\. Install dependencies: `pip install flask pyotp qrcode pillow pycryptodome authlib requests`

5\. Run: `python app.py`

6\. Open browser: `http://127.0.0.1:5000`



\## 🔑 Test Credentials

\- \*\*Email:\*\* manoj@internee.pk

\- \*\*Password:\*\* Admin1234

\- \*\*2FA:\*\* Use Google Authenticator app with the secret key shown on the 2FA page



\## 🛡️ Security Implementation Details

\- Passwords encrypted using AES-256-CBC before storage

\- TOTP codes expire every 30 seconds

\- Session-based authentication with secure secret key

\- OAuth 2.0 token-based protocol implemented



\## 📸 Screenshots

See `/screenshots` folder for system demonstration.



\## 👨‍💻 Author

\*\*Manoj\*\* - Telecommunication Engineering Student

Mehran University of Engineering \& Technology (MUET)

Internee.pk Cybersecurity Internship - 2026

