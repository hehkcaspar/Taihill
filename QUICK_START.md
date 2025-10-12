# 🎯 QUICK START GUIDE

**One-page reference for the Taihill Admin Panel**

---

## 🚀 Access

**Admin Panel:** https://taihill.vc/admin  
**Main Website:** https://taihill.vc  
**Login:** admin@taihill.vc (see `.env` for password)

---

## 📱 Basic Operations

### Add Portfolio Company
```
1. Portfolio Companies → Add Company
2. Enter: Title, Link, Description
3. Click image → Select/Upload
4. Save Draft → Publish Changes
```

### Add Team Member
```
1. Team Members → Add Member
2. Enter: Name, Title, Bio, LinkedIn
3. Click image → Upload photo (1:1 ratio)
4. Save Draft → Publish Changes
```

### Edit About Us
```
1. About Us → Edit text
2. Save Draft → Publish Changes
```

### Upload Images
```
1. Image Library → Upload
2. Select folder (portfolio/team/etc)
3. Choose file → Crop if needed
4. Upload
```

---

## 🔧 Common Tasks

| Task | Steps |
|------|-------|
| Reorder items | Drag by grip icon ⋮⋮ |
| Hide item | Click Visible → Hidden |
| Delete item | Click trash icon → Confirm |
| Restore version | Version History → Select → Restore |
| Discard draft | Click ↻ button next to Draft badge |

---

## ⚠️ Troubleshooting

| Problem | Solution |
|---------|----------|
| Publish button not showing | Ctrl+F5 (hard refresh) |
| Images not loading | Clear cache, check file permissions |
| Can't login | Check `.env` credentials, restart Python app |
| Changes not saved | Check console for errors, retry |

---

## 📁 File Locations (cPanel)

```
public_html/
├── json/                  # Content data
│   ├── portfolio.json    # Live portfolio
│   ├── team.json        # Live team
│   └── about.json       # Live about
├── img/                  # Images
│   ├── portfolio/       # Company logos
│   └── team/           # Team photos
└── admin/               # Admin panel
    ├── app.py          # Backend (Flask)
    ├── lswsgi.py       # LiteSpeed WSGI
    └── stderr.log      # Debug logs
```

---

## 🔑 Key Concepts

**Draft:** Changes saved but not live  
**Publish:** Make changes live on website  
**Temp Files:** `*_temp.json` files store drafts  
**Backup:** `*.backup.*` files created on publish  
**Hidden:** Item in database but not shown on website  

---

## 📞 Support

**Documentation:** See `DOCS.md` for all guides  
**Technical Details:** See `PRODUCTION_FIXES.md`  
**User Manual:** See `admin/USER_GUIDE.md`  
**Deployment:** See `DEPLOYMENT.md`  

---

## ⚡ Quick Commands

**Restart Python App:** cPanel → Setup Python App → Restart  
**Check Logs:** File Manager → `admin/stderr.log`  
**Backup Data:** Download `public_html/json/` folder  
**Clear Cache:** Browser → Ctrl+F5 (Windows) or Cmd+Shift+R (Mac)  

---

## 📊 Status Indicators

🟢 **Green Visible** = Item shows on website  
🟡 **Yellow Hidden** = Item in database, not visible  
🟠 **Orange Draft** = Changes not yet published  
🔴 **Red Delete** = Permanently removes item  

---

**Last Updated:** October 12, 2025  
**Version:** 1.0 Production  
**Status:** ✅ Operational  

---

**For detailed guides, see [DOCS.md](DOCS.md)**
