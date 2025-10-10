# Taihill Admin Panel - Deployment Guide

## 🚀 Complete Admin System Created!

This admin panel allows you to edit portfolio.json and team.json files directly from a web interface.

### ✅ What's Included:

```
admin/
├── app.py                    # Flask backend application
├── passenger_wsgi.py         # cPanel Python app configuration
├── requirements.txt          # Python dependencies
├── .htaccess                # Apache configuration (optional protection)
├── templates/
│   ├── login.html           # Login page
│   └── admin.html           # Admin dashboard
└── static/                  # For any additional assets
```

---

## 📋 Deployment Steps for Namecheap cPanel

### Step 1: Upload Files to cPanel

1. **Login to cPanel File Manager**
2. **Navigate to `public_html` directory**
3. **Upload the entire `admin` folder** from your local machine

Your structure should look like:
```
public_html/
├── admin/
│   ├── app.py
│   ├── passenger_wsgi.py
│   ├── requirements.txt
│   ├── .htaccess
│   └── templates/
├── json/
│   ├── portfolio.json
│   └── team.json
├── index.html
└── ...other files
```

---

### Step 2: Set Up Python Application in cPanel

1. **Go to cPanel Dashboard → "Setup Python App"** (look in Software section)

2. **Click "Create Application"**

3. **Fill in the form:**
   - **Python Version**: Select Python 3.9 or higher
   - **Application Root**: `admin`
   - **Application URL**: `admin` (will be accessible at yourdomain.com/admin)
   - **Application Startup File**: `passenger_wsgi.py`
   - **Application Entry Point**: `application`

4. **Click "Create"**

---

### Step 3: Install Python Dependencies

1. In the Python App settings, find the **"Enter to the virtual environment"** command
2. **Copy the command** (looks like: `source /home/username/virtualenv/admin/3.9/bin/activate`)
3. **Open cPanel Terminal** (in Advanced section)
4. **Run the activation command** you copied
5. **Navigate to admin directory:**
   ```bash
   cd ~/public_html/admin
   ```
6. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

---

### Step 4: Configure File Permissions

Make sure the JSON files are writable:

1. **In File Manager, right-click on `json` folder**
2. **Select "Change Permissions"**
3. **Set to 755 for the folder**
4. **Set 644 for portfolio.json and team.json**

Or via Terminal:
```bash
chmod 755 ~/public_html/json
chmod 644 ~/public_html/json/*.json
```

---

### Step 5: Update Configuration

1. **Edit `admin/app.py`**:
   - Change `app.secret_key` to a random string
   - Change `ADMIN_USERNAME` (currently: "admin")
   - Change `ADMIN_PASSWORD` (currently: "taihill2025")

2. **Edit `admin/passenger_wsgi.py`**:
   - Replace `YOUR_CPANEL_USERNAME` with your actual cPanel username
   - Update Python version if needed (check what cPanel installed)

---

### Step 6: Test the Application

1. **Visit**: `https://yourdomain.com/admin`
2. **You should see the login page**
3. **Login with the credentials** you set in app.py
4. **Test editing portfolio and team data**

---

## 🔐 Security Recommendations

### 1. Change Default Credentials
**CRITICAL**: Edit `admin/app.py` and change:
```python
ADMIN_USERNAME = 'your_secure_username'
ADMIN_PASSWORD = 'your_very_secure_password_here'
```

### 2. Use HTTPS
- Ensure your site has an SSL certificate (Namecheap usually provides free SSL)
- The admin panel will only work properly over HTTPS for session security

### 3. Additional Protection (Optional)
Add HTTP Basic Authentication by:
1. Creating `.htpasswd` file:
   ```bash
   htpasswd -c /home/username/public_html/admin/.htpasswd admin
   ```
2. Uncomment the lines in `admin/.htaccess`
3. Update the path to your `.htpasswd` file

### 4. IP Whitelisting (Optional)
Add to `.htaccess`:
```apache
Order Deny,Allow
Deny from all
Allow from YOUR_IP_ADDRESS
```

---

## 🧪 Local Testing (Optional)

Test locally before deploying:

1. **Navigate to admin folder:**
   ```powershell
   cd "c:\Users\kenxp\OneDrive\Taihill\website\Taihill\admin"
   ```

2. **Create virtual environment:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Run the app:**
   ```powershell
   python app.py
   ```

5. **Open browser**: http://localhost:5000

---

## 📝 Usage Guide

### Editing Portfolio Companies

1. Login to admin panel
2. Click "Portfolio Companies" tab
3. Click "Edit" on any company to modify
4. Click "+ Add New Company" to add
5. Click "Delete" to remove (with confirmation)
6. Changes are saved immediately and backed up

### Editing Team Members

1. Click "Team Members" tab
2. Same workflow as portfolio
3. Edit/Add/Delete team members
4. Changes reflected immediately on main site

### Backups

- **Automatic backups** are created before each save
- Located in `json/` folder
- Format: `portfolio.json.backup.YYYYMMDD_HHMMSS`
- Format: `team.json.backup.YYYYMMDD_HHMMSS`

---

## 🐛 Troubleshooting

### "500 Internal Server Error"

1. Check Python app is running in cPanel
2. Verify passenger_wsgi.py has correct paths
3. Check error logs in cPanel

### "Authentication Required"

1. Verify credentials in app.py
2. Clear browser cookies
3. Try incognito/private mode

### "Permission Denied" when saving

1. Check file permissions on json folder
2. Ensure web server can write to json files
3. Run: `chmod 644 ~/public_html/json/*.json`

### Can't access admin panel

1. Verify Python app is active in cPanel
2. Check .htaccess isn't blocking access
3. Ensure URL is correct: yourdomain.com/admin

---

## 🔄 Updating the Admin Panel

To update the admin panel in the future:

1. **Restart Python App** in cPanel after any code changes
2. **Clear browser cache** if changes don't appear
3. **Check error logs** in cPanel Python App section

---

## 📱 Features

✅ Secure login system
✅ Edit portfolio companies
✅ Edit team members
✅ Add new entries
✅ Delete entries
✅ Automatic backups
✅ Responsive design
✅ Real-time updates
✅ Form validation

---

## 🆘 Support

If you encounter issues:

1. Check cPanel error logs
2. Verify Python version compatibility
3. Ensure all file paths are correct
4. Test JSON file write permissions
5. Verify Flask is properly installed

---

## 📄 Files You Need to Customize

Before deploying, customize these files:

1. **`admin/app.py`** - Lines 18-20 (credentials and secret key)
2. **`admin/passenger_wsgi.py`** - Line 6 (cPanel username)
3. **`admin/.htaccess`** - Line 5 (if using HTTP auth)

---

## ✨ Done!

Your admin panel is ready to deploy! This is a production-ready solution that will allow you to manage your website content without touching code or JSON files directly.

**Default Login:**
- Username: `admin`
- Password: `taihill2025`

**⚠️ IMPORTANT: Change these credentials in `app.py` before deploying!**
