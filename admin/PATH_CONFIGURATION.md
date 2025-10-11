# 📁 File Structure & Path Configuration Guide

## 🎯 Understanding the Architecture

Your Taihill website has two components:
1. **Frontend (Static)** - HTML/CSS/JS that visitors see
2. **Admin Backend (Python Flask)** - CMS for editing content

Both need to access the **same shared data** (JSON files and images).

---

## 📂 Directory Structure

### **Local Development:**
```
Taihill/
├── admin/                      ← Backend Flask app
│   ├── app.py
│   ├── templates/
│   ├── static/
│   └── requirements.txt
├── json/                       ← SHARED data
│   ├── portfolio.json
│   └── team.json
├── img/                        ← SHARED images
│   ├── portfolio/
│   └── team/
├── css/
├── js/
└── index.html                  ← Frontend
```

### **cPanel Production:**
```
public_html/                    ← Your website root
├── admin/                      ← Python app (Setup Python App in cPanel)
│   ├── app.py
│   ├── passenger_wsgi.py
│   ├── templates/
│   └── requirements.txt
├── json/                       ← SHARED data (readable/writable by Python app)
│   ├── portfolio.json
│   └── team.json
├── img/                        ← SHARED images (served by both)
│   ├── portfolio/
│   └── team/
├── css/
├── js/
└── index.html                  ← Main website
```

---

## 🔧 How It Works

### **Path Resolution in app.py:**

```python
# Gets the directory where app.py is located
BASE_DIR = /home/username/public_html/admin

# Gets the parent directory (public_html)
PARENT_DIR = /home/username/public_html

# Constructs paths to shared resources
JSON_DIR = /home/username/public_html/json
IMG_DIR = /home/username/public_html/img
```

### **In cPanel, this means:**

1. **Python app runs in:** `/home/username/public_html/admin/`
2. **JSON files are at:** `/home/username/public_html/json/`
3. **Images are at:** `/home/username/public_html/img/`

Since `admin/` is **inside** `public_html/`, the parent directory relationship works!

---

## 🌐 URL Access in cPanel

### **Frontend (Main Site):**
- URL: `https://yourdomain.com/`
- Serves: `public_html/index.html`
- Images: `<img src="img/portfolio/company.png">`
- JSON: Fetches `/json/portfolio.json`

### **Admin Backend:**
- URL: `https://yourdomain.com/admin/`
- Runs: Python Flask app in `public_html/admin/`
- Images: Flask serves via `/img/portfolio/company.png`
- JSON: Python reads/writes `../json/portfolio.json`

---

## ✅ Why This Works in cPanel

### **1. Shared File System**
Both frontend and backend are in the **same cPanel account**, so they share the same file system:
```
/home/username/public_html/
```

### **2. Parent Directory Access**
The Python app is deployed **inside** `public_html/admin/`, so:
- `app.py` is at: `public_html/admin/app.py`
- Parent directory is: `public_html/`
- JSON files are at: `public_html/json/`

Python's `os.path.dirname(BASE_DIR)` correctly finds the parent!

### **3. Flask Serves Static Files**
The Flask routes I added:
```python
@app.route('/img/<path:filename>')
def serve_images(filename):
    return send_from_directory(IMG_DIR, filename)
```

This means when the admin panel requests `/img/portfolio/company.png`, Flask serves it from `public_html/img/portfolio/company.png`.

---

## 🚨 Potential Issues & Solutions

### **Issue 1: "JSON file not found"**

**Cause:** Incorrect path configuration

**Solution:** Check the logs when Flask starts:
```python
print(f"BASE_DIR: {BASE_DIR}")
print(f"PARENT_DIR: {PARENT_DIR}")
print(f"JSON_DIR: {JSON_DIR}")
```

You'll see these in cPanel Python app logs. Verify they point to the right place.

### **Issue 2: "Permission Denied" when saving JSON**

**Cause:** Python app can't write to JSON files

**Solution:** Set correct permissions in cPanel File Manager:
```bash
chmod 755 public_html/json/
chmod 644 public_html/json/*.json
```

Or via SSH:
```bash
cd ~/public_html
chmod 755 json
chmod 644 json/*.json
```

### **Issue 3: Images 404 in admin panel**

**Cause:** Flask not serving images correctly

**Solution:** Verify image paths in JSON are relative:
```json
{
  "image": "img/portfolio/company.png"   ← Correct
  "image": "/img/portfolio/company.png"  ← Also works
  "image": "../img/portfolio/company.png" ← Wrong!
}
```

---

## 📋 cPanel Deployment Checklist

### **Step 1: Upload Files**
```
public_html/
├── admin/          ← Upload entire admin folder
├── json/           ← Upload JSON files
├── img/            ← Upload images
├── css/            ← Upload CSS
├── js/             ← Upload JS
└── index.html      ← Upload main site
```

### **Step 2: Set Up Python App**
1. cPanel → "Setup Python App"
2. Python version: 3.9+
3. Application root: `admin`
4. Application URL: `admin`
5. Application startup: `passenger_wsgi.py`
6. Application entry point: `application`

### **Step 3: Install Dependencies**
In cPanel Terminal:
```bash
source /home/username/virtualenv/admin/3.9/bin/activate
cd ~/public_html/admin
pip install -r requirements.txt
```

### **Step 4: Verify Paths**
1. Check Python app logs in cPanel
2. Look for the path debug output:
   ```
   BASE_DIR: /home/username/public_html/admin
   PARENT_DIR: /home/username/public_html
   JSON_DIR: /home/username/public_html/json
   ```
3. Ensure all paths are correct

### **Step 5: Test**
1. Visit `https://yourdomain.com/admin`
2. Login
3. Check if images load
4. Try editing a portfolio item
5. Verify changes appear on main site

---

## 🎓 Technical Details

### **How Flask Finds Files:**

```python
# In app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# Result: /home/username/public_html/admin

PARENT_DIR = os.path.dirname(BASE_DIR)
# Result: /home/username/public_html

JSON_DIR = os.path.join(PARENT_DIR, 'json')
# Result: /home/username/public_html/json

PORTFOLIO_FILE = os.path.join(JSON_DIR, 'portfolio.json')
# Result: /home/username/public_html/json/portfolio.json
```

### **How Flask Serves Images:**

1. Admin panel HTML requests: `/img/portfolio/company.png`
2. Flask route catches it: `@app.route('/img/<path:filename>')`
3. Flask serves from: `send_from_directory(IMG_DIR, filename)`
4. File location: `/home/username/public_html/img/portfolio/company.png`

---

## 🔐 Security Notes

### **File Permissions:**
- **Directories:** 755 (rwxr-xr-x) - Allow reading/execution
- **JSON files:** 644 (rw-r--r--) - Allow Python to write, others to read
- **Images:** 644 (rw-r--r--) - Public reading
- **Python files:** 644 (rw-r--r--) - cPanel will execute via Python app

### **Why This is Safe:**
1. Only authenticated admin can modify JSON via backend
2. Frontend can only READ JSON (via fetch())
3. Visitors can't write to any files (web server prevents this)
4. Python app has proper session authentication

---

## 🧪 Testing Path Configuration

### **Test 1: Check if Python can find JSON**
Add this to `app.py` temporarily:
```python
@app.route('/api/test-paths')
def test_paths():
    return jsonify({
        'BASE_DIR': BASE_DIR,
        'PARENT_DIR': PARENT_DIR,
        'JSON_DIR': JSON_DIR,
        'json_exists': os.path.exists(PORTFOLIO_FILE),
        'img_dir_exists': os.path.exists(IMG_DIR)
    })
```

Visit: `https://yourdomain.com/admin/api/test-paths`

### **Test 2: Check if images are accessible**
Visit: `https://yourdomain.com/admin/img/portfolio/lightelligence.png`

Should display the image!

---

## 💡 Alternative Deployment Options

If you face issues with the parent directory approach, here are alternatives:

### **Option 1: Absolute Path Configuration**
Edit `app.py` to use absolute paths:
```python
JSON_DIR = '/home/your_cpanel_username/public_html/json'
IMG_DIR = '/home/your_cpanel_username/public_html/img'
```

### **Option 2: Symlinks (Advanced)**
Create symbolic links in admin folder:
```bash
cd ~/public_html/admin
ln -s ../json json
ln -s ../img img
```

### **Option 3: Environment Variable**
Set in cPanel Python App config:
```
PARENT_DIR=/home/username/public_html
```

Then in `app.py`:
```python
PARENT_DIR = os.environ.get('PARENT_DIR', os.path.dirname(BASE_DIR))
```

---

## ✅ Summary

**The structure works because:**
1. ✅ Both frontend and backend are in the same cPanel file system
2. ✅ Admin is a **subfolder** of public_html (not separate)
3. ✅ Python can access parent directory using `os.path.dirname()`
4. ✅ Flask serves shared assets via custom routes
5. ✅ JSON files are truly shared (same physical files)

**When you edit in admin panel:**
1. Admin saves to `/public_html/json/portfolio.json`
2. Frontend reads from `/json/portfolio.json` (relative URL)
3. Both point to the **same physical file**
4. Changes appear instantly! ✨

---

Need help troubleshooting? Check the Python app error logs in cPanel!
