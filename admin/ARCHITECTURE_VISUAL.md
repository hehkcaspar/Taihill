# 🎨 Visual Guide: How Admin & Frontend Share Data

## 📊 Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                    cPanel File System                        │
│           /home/username/public_html/                        │
└─────────────────────────────────────────────────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
        ▼                  ▼                  ▼
   ┌─────────┐      ┌──────────┐      ┌──────────┐
   │  admin/ │      │  json/   │      │  img/    │
   │         │      │          │      │          │
   │ app.py  │──────│portfolio │      │portfolio/│
   │         │  R/W │  .json   │      │  *.png   │
   │templates│──────│team.json │      │team/*.jpg│
   └─────────┘      └──────────┘      └──────────┘
        │                  ▲                  ▲
        │                  │                  │
        │             ┌────┴────┐        ┌───┴────┐
        │             │         │        │        │
        ▼             │         │        │        │
   ┌─────────┐       │         │        │        │
   │VISITORS │       │         │        │        │
   │   ↓     │       │         │        │        │
   │yourdomain       │         │        │        │
   │  .com   │       │         │        │        │
   └─────────┘       │         │        │        │
        │            │         │        │        │
        │            │         │        │        │
        └────────────▼─────────┴────────┴────────┘
              ┌──────────────────────┐
              │   index.html         │
              │   (Frontend)         │
              │                      │
              │ Fetches:             │
              │ - /json/portfolio    │
              │ - /img/portfolio/*   │
              └──────────────────────┘
```

## 🔄 Data Flow

### **Scenario 1: Admin Updates Portfolio**

```
1. Admin logs in
   https://yourdomain.com/admin
   ↓
2. Edits company info via Bootstrap UI
   ↓
3. Clicks "Save"
   ↓
4. JavaScript sends POST to /api/portfolio
   ↓
5. Flask app.py receives data
   ↓
6. Python writes to:
   /home/username/public_html/json/portfolio.json
   ↓
7. ✅ File updated!
```

### **Scenario 2: Visitor Views Website**

```
1. Visitor opens website
   https://yourdomain.com
   ↓
2. Browser loads index.html
   ↓
3. JavaScript fetches:
   fetch('/json/portfolio.json')
   ↓
4. Web server (Apache/Nginx) serves:
   /home/username/public_html/json/portfolio.json
   ↓
5. JavaScript renders companies
   ↓
6. ✅ Shows updated data!
```

## 🔀 Same File, Two Access Methods

```
┌──────────────────────────────────────────────────┐
│      Physical File on Server                     │
│  /home/username/public_html/json/portfolio.json  │
└──────────────────────────────────────────────────┘
                    │
            ┌───────┴───────┐
            │               │
            ▼               ▼
    ┌──────────────┐  ┌──────────────┐
    │  Admin       │  │  Frontend    │
    │  (Backend)   │  │  (Website)   │
    │              │  │              │
    │ Python       │  │ JavaScript   │
    │ Read/Write   │  │ Read Only    │
    │              │  │              │
    │ File I/O:    │  │ HTTP Fetch:  │
    │ open()       │  │ fetch()      │
    │ json.dump()  │  │ response     │
    └──────────────┘  └──────────────┘
```

## 📁 URL vs File Path

### **How URLs map to Files:**

| URL | File System Path | Who Serves? |
|-----|------------------|-------------|
| `yourdomain.com/` | `/public_html/index.html` | Web Server |
| `yourdomain.com/admin/` | `/public_html/admin/` (Python app) | Flask |
| `yourdomain.com/json/portfolio.json` | `/public_html/json/portfolio.json` | Web Server |
| `yourdomain.com/img/portfolio/logo.png` | `/public_html/img/portfolio/logo.png` | Web Server |
| `yourdomain.com/admin/img/portfolio/logo.png` | `/public_html/img/portfolio/logo.png` | Flask (via route) |

## 🎯 Key Points

### ✅ **They ARE Siblings (in cPanel)**

```
public_html/
├── admin/      ← Python app
├── json/       ← Shared data
├── img/        ← Shared images
└── index.html  ← Frontend
```

All folders are **children** of `public_html/`, making them **siblings** to each other!

### ✅ **Python Sees the Structure**

```python
BASE_DIR = /home/user/public_html/admin
PARENT_DIR = /home/user/public_html        ← Goes up one level
JSON_DIR = /home/user/public_html/json     ← Sibling folder!
```

### ✅ **Flask Acts as Proxy**

When admin panel needs images:
```
Admin HTML: <img src="/img/portfolio/company.png">
           ↓
Flask Route: @app.route('/img/<path:filename>')
           ↓
Python: send_from_directory('/public_html/img', 'portfolio/company.png')
           ↓
Browser: Gets the image! ✅
```

## 🚀 Why This is Beautiful

1. **Single Source of Truth**
   - One `portfolio.json` file
   - Admin edits it
   - Frontend reads it
   - Always in sync! ✨

2. **No Duplication**
   - Images stored once in `/img/`
   - Both admin and frontend use same files
   - No syncing needed!

3. **Simple Deployment**
   - Upload everything to `public_html/`
   - Set up Python app in `admin/`
   - Done! Everything connected!

4. **Instant Updates**
   - Edit in admin panel
   - Refresh main website
   - Changes appear immediately!

## 🧪 Quick Test

To verify the connection works:

1. **Login to admin panel**
2. **Edit a company name** (e.g., change "Lightelligence" to "Lightelligence Inc")
3. **Save**
4. **Open main website** in new tab
5. **Refresh page**
6. **See the change!** ✨

If you see the update, the shared file system is working perfectly!

---

**Bottom line:** In cPanel, `admin/` is deployed **inside** `public_html/`, so they share the same file system. The Python app just goes "up one level" to access sibling folders like `json/` and `img/`. Simple and elegant! 🎉
