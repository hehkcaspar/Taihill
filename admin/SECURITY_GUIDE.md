# 🔒 Security Guide: Protecting Your Admin Panel

## ❓ The Question

**"If admin folder is under public_html, won't people access my Python source code?"**

## ✅ Short Answer: NO - You're Protected!

When you set up a **Python App in cPanel**, it automatically:
1. Routes all requests through your Python app
2. Prevents direct file access
3. Only serves what YOUR code decides to serve

## 🛡️ How cPanel Python App Protection Works

### **Without Python App Setup (DANGEROUS ❌)**
```
Visitor types: yourdomain.com/admin/app.py
Result: Downloads your source code! 🚨
```

### **With Python App Setup (SAFE ✅)**
```
Visitor types: yourdomain.com/admin/app.py
↓
Apache/Passenger intercepts
↓
Runs through passenger_wsgi.py
↓
Your Flask app handles request
↓
Flask returns: 404 Not Found (no such route)
```

## 🎯 cPanel Python App Configuration

When you set up Python app in cPanel:

```
┌─────────────────────────────────────────┐
│   cPanel Python App Manager             │
├─────────────────────────────────────────┤
│ App Root: /home/user/public_html/admin  │
│ App URL:  /admin                        │
│ App Entry Point: passenger_wsgi.py      │
└─────────────────────────────────────────┘
                  │
                  ▼
        ┌──────────────────┐
        │  .htaccess       │
        │  (auto-created)  │
        └──────────────────┘
                  │
                  ▼
    All /admin/* requests → passenger_wsgi.py
```

## 📋 What Gets Protected

### ✅ **These files CANNOT be accessed directly:**
- `app.py` - Your Flask application
- `requirements.txt` - Dependencies
- `passenger_wsgi.py` - Entry point
- Any `.py` files
- `templates/` folder
- Virtual environment folder

### ⚠️ **These CAN be accessed (if you serve them):**
- Static files YOU explicitly serve via Flask routes
- Only paths defined in your `@app.route()` decorators

## 🔍 Example Protection in Action

### **Scenario 1: Attacker tries to view source**
```
Request: GET /admin/app.py
         ↓
Apache checks .htaccess
         ↓
Passenger intercepts
         ↓
Runs passenger_wsgi.py → app.py
         ↓
Flask: No route for /admin/app.py
         ↓
Response: 404 Not Found ✅
```

### **Scenario 2: Attacker tries templates**
```
Request: GET /admin/templates/admin.html
         ↓
Apache checks .htaccess
         ↓
Passenger intercepts
         ↓
Flask: No route defined
         ↓
Response: 404 Not Found ✅
```

### **Scenario 3: Legit admin login**
```
Request: GET /admin/
         ↓
Apache checks .htaccess
         ↓
Passenger runs your app
         ↓
Flask route: @app.route('/')
         ↓
Response: Rendered login.html ✅
```

## 🚨 Critical Files to Never Expose

Your current setup has these sensitive items:

### **1. Credentials in app.py**
```python
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'taihill2025'  # ⚠️ CHANGE THIS!
SECRET_KEY = 'your-secret-key-here'  # ⚠️ CHANGE THIS!
```

**Status:** ✅ Protected (cannot be accessed via browser)
**Action Required:** Change these before deployment!

### **2. Session Secret**
The `SECRET_KEY` in Flask is used to encrypt session cookies.

**Status:** ✅ Protected in source code
**Recommendation:** Use strong random key

### **3. Backup files**
Your app creates `portfolio.json.backup_*` files.

**Status:** ⚠️ Potentially accessible if in public_html/json/
**Recommendation:** Store backups outside public_html/

## 🔐 Additional Security Measures

### **1. Update .htaccess (Already Included)**

Your `admin/.htaccess` should have:
```apache
# Deny access to Python files
<FilesMatch "\.(py|pyc|pyo)$">
    Order allow,deny
    Deny from all
</FilesMatch>

# Deny access to sensitive files
<FilesMatch "(passenger_wsgi|requirements|\.env)">
    Order allow,deny
    Deny from all
</FilesMatch>
```

### **2. Use Environment Variables (Recommended)**

Create `.env` file (NOT in version control):
```bash
ADMIN_USERNAME=your_username
ADMIN_PASSWORD=your_secure_password
SECRET_KEY=randomly_generated_secret_key_here
```

Update `app.py`:
```python
import os
from dotenv import load_dotenv

load_dotenv()

ADMIN_USERNAME = os.getenv('ADMIN_USERNAME', 'admin')
ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'default')
SECRET_KEY = os.getenv('SECRET_KEY', 'default-secret')
```

Install dependency:
```bash
pip install python-dotenv
```

### **3. Move Backups Outside public_html**

Update backup location in `app.py`:
```python
# Instead of:
backup_path = json_path.replace('.json', f'.json.backup_{timestamp}')

# Use:
BACKUP_DIR = '/home/username/backups'  # Outside public_html
os.makedirs(BACKUP_DIR, exist_ok=True)
backup_filename = f"{type}_{timestamp}.json"
backup_path = os.path.join(BACKUP_DIR, backup_filename)
```

### **4. Add Rate Limiting**

Prevent brute force attacks:
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(
    app=app,
    key_func=get_remote_address,
    default_limits=["200 per day", "50 per hour"]
)

@app.route('/api/login', methods=['POST'])
@limiter.limit("5 per minute")  # Max 5 login attempts per minute
def login():
    # ... existing code
```

Install:
```bash
pip install Flask-Limiter
```

## 🧪 Security Testing Checklist

Before going live, test these:

### **✅ Test 1: Source Code Protection**
```bash
# Try to access Python files
curl https://yourdomain.com/admin/app.py
# Expected: 404 or 403, NOT source code
```

### **✅ Test 2: Template Protection**
```bash
curl https://yourdomain.com/admin/templates/admin.html
# Expected: 404, NOT HTML source
```

### **✅ Test 3: Requirements Protection**
```bash
curl https://yourdomain.com/admin/requirements.txt
# Expected: 404 or 403, NOT file contents
```

### **✅ Test 4: Unauthorized API Access**
```bash
curl https://yourdomain.com/admin/api/portfolio
# Expected: Redirect to login or 401 Unauthorized
```

### **✅ Test 5: Login Rate Limiting**
```bash
# Try 10 failed logins rapidly
# Expected: Rate limit error after 5 attempts
```

## 🎯 Security Best Practices Summary

| Item | Status | Action Required |
|------|--------|----------------|
| Python files protected | ✅ Auto (via cPanel) | None |
| Templates protected | ✅ Auto (via cPanel) | None |
| Strong password | ⚠️ Needs update | Change in app.py |
| Random secret key | ⚠️ Needs update | Generate new key |
| Environment variables | ❌ Not implemented | Recommended |
| Rate limiting | ❌ Not implemented | Recommended |
| Backup location | ⚠️ In public_html | Move outside |
| HTTPS enabled | ❓ Check cPanel | Enable SSL certificate |

## 🔑 Generate Secure Keys

### **For SECRET_KEY:**
```python
import secrets
print(secrets.token_hex(32))
# Output: a8f5f167f44f4964e6c998dee827110c...
```

### **For Password:**
```python
import secrets
import string
alphabet = string.ascii_letters + string.digits + string.punctuation
password = ''.join(secrets.choice(alphabet) for i in range(20))
print(password)
# Output: X7$mK9#pL2@qR5&vN8!
```

## 🚀 Pre-Deployment Security Checklist

Before uploading to cPanel:

- [ ] Change `ADMIN_USERNAME` to something other than "admin"
- [ ] Generate and set strong `ADMIN_PASSWORD`
- [ ] Generate and set random `SECRET_KEY`
- [ ] (Optional) Implement environment variables
- [ ] (Optional) Add rate limiting
- [ ] Test all security measures locally
- [ ] Enable HTTPS/SSL in cPanel
- [ ] Verify Python app is set up (not just uploaded files)
- [ ] Test source code protection after deployment
- [ ] Remove any test/debug print statements
- [ ] Set proper file permissions (644 for files, 755 for folders)

## 📚 Additional Resources

- [cPanel Python Application Setup](https://docs.cpanel.net/knowledge-base/web-services/how-to-install-a-python-wsgi-application/)
- [Flask Security Best Practices](https://flask.palletsprojects.com/en/2.3.x/security/)
- [OWASP Top 10 Web Security Risks](https://owasp.org/www-project-top-ten/)

---

**Remember:** The protection comes from setting up a **Python Application** in cPanel, not just uploading files. Always use the Python App Manager! 🛡️
