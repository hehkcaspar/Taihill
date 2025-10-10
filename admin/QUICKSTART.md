# Quick Start - Running Admin Panel Locally

## Test the admin panel on your local machine:

### 1. Open PowerShell and navigate to the admin folder:
```powershell
cd "c:\Users\kenxp\OneDrive\Taihill\website\Taihill\admin"
```

### 2. Create a virtual environment:
```powershell
python -m venv venv
```

### 3. Activate the virtual environment:
```powershell
.\venv\Scripts\activate
```

### 4. Install dependencies:
```powershell
pip install -r requirements.txt
```

### 5. Run the application:
```powershell
python app.py
```

### 6. Open your browser and go to:
```
http://localhost:5000
```

### 7. Login with:
- Username: `admin`
- Password: `taihill2025`

## What You Can Do:

- ✅ View all portfolio companies
- ✅ Edit existing companies
- ✅ Add new companies
- ✅ Delete companies
- ✅ View all team members
- ✅ Edit team member info
- ✅ Add new team members
- ✅ Delete team members

## Important Notes:

1. **Changes are saved to the actual JSON files** in the `json/` folder
2. **Automatic backups** are created before each save
3. **Stop the server** with `Ctrl+C` in PowerShell when done
4. **Remember to change the password** in `app.py` before deploying to production!

## For Production Deployment:

See the detailed `DEPLOYMENT_GUIDE.md` for cPanel deployment instructions.
