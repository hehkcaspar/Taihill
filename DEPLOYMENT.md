# Deployment Guide - Namecheap cPanel

Complete guide to deploy Taihill Venture website to Namecheap cPanel hosting.

---

## Overview

**Frontend:** Static files → `public_html/` → https://taihill.vc
**Backend:** Python Flask app (LiteSpeed WSGI) → `public_html/admin/` → https://taihill.vc/admin
**Time:** ~60 minutes (first deployment)

**Note:** Namecheap cPanel uses **LiteSpeed WSGI** (lswsgi.py), not Passenger WSGI.

---

## Prerequisites

- [ ] Namecheap cPanel access
- [ ] Domain `taihill.vc` DNS configured
- [ ] Python 3.9+ available in cPanel
- [ ] Flask secret key generated
- [ ] Strong admin password created

**Generate secret key:**
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

---

## Part 1: Frontend Deployment (15 min)

### 1.1 Access cPanel File Manager

1. Login to Namecheap cPanel
2. Open **File Manager**
3. Navigate to `public_html` directory
4. Delete default files if present

### 1.2 Upload Files

Upload these to `public_html/`:
- `index.html`, `error.html`, `robots.txt`, `sitemap.xml`, `.htaccess`
- `css/` folder (entire)
- `js/` folder (entire)
- `json/` folder (portfolio.json, team.json, about.json)
- `img/` folder (all images)

**Methods:**
- **File Manager:** Click Upload button
- **FTP:** Use FileZilla (faster for many images)

### 1.3 Set Permissions

- Folders: `755`
- Files: `644`

### 1.4 Test Frontend

Visit `http://taihill.vc` - should show homepage

---

## Part 2: Backend Deployment (30 min)

### 2.1 Create Admin Directory

1. In `public_html/`, create folder: `admin`
2. Enter the `admin` folder

### 2.2 Upload Backend Files

Upload to `public_html/admin/`:
- `app.py`, `lswsgi.py`, `requirements.txt`
- `.htaccess`, `.env.example`, `robots.txt`
- `templates/` folder (entire)
- `static/` folder (if exists)

**Do NOT upload:** `venv/`, `__pycache__/`, `.env`, `passenger_wsgi.py`

**Note:** Namecheap uses `lswsgi.py` (LiteSpeed WSGI), not `passenger_wsgi.py`

### 2.3 Create `.env` File

1. Copy `.env.example` to `.env`
2. Edit `.env` with production values:

```env
FLASK_SECRET_KEY=<your-generated-64-char-key>
ADMIN_USERNAME=admin@taihill.vc
ADMIN_PASSWORD=<your-strong-password>
PRODUCTION_MODE=1
FLASK_ENV=production
```

3. Set `.env` permissions to `600`

### 2.4 Setup Python App

1. cPanel → **Setup Python App**
2. Click **Create Application**
3. Configure:
   - **Python Version:** 3.13.5 (or 3.9+)
   - **Application Root:** `admin`
   - **Application URL:** `admin`
   - **Application Startup File:** `lswsgi.py`
   - **Application Entry Point:** `application`
4. Click **Create**

**Important:** Namecheap cPanel uses LiteSpeed with `lswsgi.py`, not Passenger WSGI.

### 2.5 Configure lswsgi.py (Automatic)

The `lswsgi.py` file is pre-configured to:
1. Add the application directory to Python path
2. Set production mode environment variable
3. Import the Flask application

**Content of lswsgi.py:**
```python
import sys
import os

# Add the application directory to Python path
app_dir = os.path.dirname(__file__)
sys.path.insert(0, app_dir)

# Set production mode environment variable
os.environ['PRODUCTION_MODE'] = '1'

# Import Flask application
from app import app as application
```

**No manual editing required** - cPanel automatically configures the virtual environment path.

### 2.6 Install Dependencies

1. Go to **Setup Python App** → Edit your application
2. Scroll to **Run Pip Install**
3. Verify path: `/home/username/public_html/admin/requirements.txt`
4. Click **Run Pip Install**
5. Wait for completion (Flask, flask-cors, Werkzeug, python-dotenv)

### 2.7 Restart Application

Click **Restart** button in Setup Python App

### 2.8 Test Backend

Visit `http://taihill.vc/admin` - should show login page

---

## Part 3: SSL & Security (15 min)

### 3.1 Install SSL Certificate

1. cPanel → **SSL/TLS Status**
2. Select `taihill.vc`
3. Click **Install** Let's Encrypt certificate
4. Wait 1-2 minutes for installation

### 3.2 Enable HTTPS Redirect

1. Edit `public_html/.htaccess`
2. Find and uncomment (remove `#` from):
   ```apache
   # Force HTTPS
   <IfModule mod_rewrite.c>
       RewriteEngine On
       RewriteCond %{HTTPS} off
       RewriteRule ^(.*)$ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
   </IfModule>
   ```
3. Save file
4. Test: `http://taihill.vc` should redirect to `https://taihill.vc`

---

## Part 4: Testing & Verification

### Frontend Tests ✅
- [ ] Homepage loads at `https://taihill.vc`
- [ ] Portfolio section displays
- [ ] Team section displays
- [ ] About section displays
- [ ] All images load
- [ ] Navigation works
- [ ] Mobile responsive
- [ ] No console errors

### Backend Tests ✅
- [ ] Admin loads at `https://taihill.vc/admin`
- [ ] Login page displays
- [ ] Can login with credentials
- [ ] Dashboard displays
- [ ] Can view portfolio items
- [ ] Can view team members
- [ ] Can view about content
- [ ] Can upload images
- [ ] Can save drafts
- [ ] Can publish changes
- [ ] Changes appear on main site

### Security Tests ✅
- [ ] HTTPS active
- [ ] HTTP redirects to HTTPS
- [ ] Admin requires login
- [ ] Wrong password denied
- [ ] `.env` not accessible via browser
- [ ] Python files not downloadable
- [ ] `/admin/robots.txt` exists
- [ ] No security warnings

---

## Troubleshooting

### Admin shows 500 error

**Check:**
1. Error logs: cPanel → Errors → Error Log
2. `lswsgi.py` exists in `/admin/` folder
3. All dependencies installed (re-run pip install)
4. `.env` file exists with correct format
5. Restart Python app in Setup Python App

### Changes don't appear on website

**Check:**
1. Clicked **Publish** (not just Save Draft)
2. Clear browser cache (Ctrl+F5)
3. JSON files updated (check timestamps)
4. File permissions correct (644)

### Images won't upload

**Check:**
1. `img/` folder permissions: 755
2. `img/portfolio/` and `img/team/` exist
3. File size < 10MB
4. Correct file formats (png, jpg, jpeg, gif, svg)

### Can't login to admin

**Check:**
1. `.env` file exists in `/admin/`
2. Credentials correct in `.env`
3. Browser cookies enabled
4. Try incognito/private mode

### Frontend loads but sections empty

**Check:**
1. `json/portfolio.json` exists
2. `json/team.json` exists
3. JSON files have correct content
4. Browser console for errors (F12)

---

## Post-Deployment

### Immediate Tasks
1. Test all features thoroughly
2. Submit sitemap to Google Search Console
3. Setup monitoring (UptimeRobot recommended)
4. Check error logs
5. Document admin credentials securely

### Regular Maintenance
- **Weekly:** Download JSON backups
- **Monthly:** Full cPanel backup
- **Quarterly:** Review error logs, update packages
- **As needed:** Monitor uptime, check SSL expiry

---

## Updating the Site

### Update Content (Admin Panel)
1. Login to `https://taihill.vc/admin`
2. Make changes
3. Save as draft
4. Review changes
5. Publish

### Update Code
1. Make changes locally
2. Test thoroughly
3. Upload changed files via FTP/File Manager
4. For Python changes: Restart app in Setup Python App
5. Clear browser cache

---

## File Permissions Reference

```
Folders:    755 (rwxr-xr-x) - Public read/execute
Files:      644 (rw-r--r--) - Public read
.env:       600 (rw-------) - Owner only
```

---

## cPanel Paths Reference

```
Frontend:        /home/USERNAME/public_html/
Backend:         /home/USERNAME/public_html/admin/
Virtual env:     /home/USERNAME/virtualenv/public_html_admin/3.9/
Python binary:   /home/USERNAME/virtualenv/public_html_admin/3.9/bin/python3
Error logs:      /home/USERNAME/logs/error_log
```

Replace `USERNAME` with your actual cPanel username.

---

## Security Best Practices

1. **Strong Passwords:** 20+ characters, mixed case, numbers, symbols
2. **Secret Key:** Generate new random key for production
3. **File Permissions:** Never 777, use 755/644
4. **Regular Updates:** Keep Python packages updated
5. **Monitor Logs:** Check for suspicious activity
6. **Backups:** Regular automated backups
7. **HTTPS Only:** Force HTTPS redirect
8. **`.env` Security:** Never commit to Git, permissions 600

---

## Support Resources

- **Namecheap Support:** https://www.namecheap.com/support/
- **cPanel Docs:** Available in cPanel
- **Error Logs:** cPanel → Errors → Error Log
- **Python App Logs:** Setup Python App → View Logs

---

## Quick Commands

**Check Python version:**
```bash
python3 --version
```

**View error log (last 50 lines):**
```bash
tail -n 50 ~/logs/error_log
```

**Activate virtual environment:**
```bash
source ~/virtualenv/public_html_admin/3.9/bin/activate
```

**Check installed packages:**
```bash
pip list
```

---

## Deployment Checklist

**Preparation:**
- [ ] Flask secret key generated
- [ ] Admin password created (20+ chars)
- [ ] All content finalized
- [ ] Images optimized
- [ ] Tested locally

**Frontend:**
- [ ] Files uploaded to `public_html/`
- [ ] Permissions set (755/644)
- [ ] Homepage loads

**Backend:**
- [ ] Files uploaded to `public_html/admin/`
- [ ] `.env` created with production values
- [ ] Python app created in cPanel
- [ ] `lswsgi.py` uploaded (not passenger_wsgi.py)
- [ ] Dependencies installed
- [ ] Application restarted
- [ ] Admin login works

**Security:**
- [ ] SSL certificate installed
- [ ] HTTPS redirect enabled
- [ ] `.env` permissions set to 600
- [ ] robots.txt blocking /admin/
- [ ] No sensitive files accessible

**Testing:**
- [ ] All frontend features work
- [ ] All admin features work
- [ ] Content publishing works
- [ ] Image uploads work
- [ ] No console errors
- [ ] Mobile responsive

**Final:**
- [ ] Sitemap submitted to Google
- [ ] Monitoring setup
- [ ] Backups configured
- [ ] Credentials documented
- [ ] Team trained on admin panel

---

**Deployment complete! Your site is live at https://taihill.vc** 🚀

*For admin panel usage, see [admin/USER_GUIDE.md](admin/USER_GUIDE.md)*
