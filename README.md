# Taihill Venture Website

Modern venture capital website with a secure admin panel for content management.

🌐 **Live:** https://taihill.vc | 🔐 **Admin:** https://taihill.vc/admin

---

## Overview

**Frontend:** Static single-page website showcasing portfolio companies and team
**Backend:** Flask-based admin panel for content management
**Hosting:** Namecheap cPanel with Passenger WSGI

---

## Quick Start

### Local Development

```bash
# Backend (Admin Panel)
cd admin/
python -m venv venv
venv\Scripts\activate  # Windows
pip install -r requirements.txt
cp .env.example .env   # Edit with your credentials
python app.py          # Runs on http://localhost:5000

# Frontend (Static Site)
# Open index.html in browser or use:
python -m http.server 8000  # http://localhost:8000
```

### Production Deployment

**See [DEPLOYMENT.md](DEPLOYMENT.md)** for complete cPanel deployment guide.

**Quick summary:**
1. Upload frontend files to `public_html/`
2. Upload admin files to `public_html/admin/`
3. Setup Python App in cPanel
4. Configure `.env` with production credentials
5. Install SSL and enable HTTPS

⏱️ **Time:** ~60 minutes first deployment

---

## Project Structure

```
Taihill/
├── index.html              # Main website
├── css/, js/, json/, img/  # Static assets
├── robots.txt, sitemap.xml # SEO
├── .htaccess               # Security & caching
│
└── admin/                  # Backend (Python Flask)
    ├── app.py              # Main application
    ├── passenger_wsgi.py   # cPanel WSGI config
    ├── requirements.txt    # Dependencies
    ├── .env.example        # Config template
    ├── templates/          # HTML templates
    └── static/             # Admin assets
```

---

## Features

### Frontend
- Responsive Bootstrap 5 design
- Dynamic content from JSON
- Portfolio showcase with filtering
- Team member profiles
- SEO optimized

### Admin Panel
- Secure authentication
- Portfolio management (add/edit/delete/reorder)
- Team management (add/edit/delete/reorder)
- About content editing
- Image upload with cropping
- Draft/publish workflow
- Version history & backups

---

## Technology Stack

**Frontend:** HTML5, CSS3, JavaScript (ES6), Bootstrap 5
**Backend:** Python 3.9+, Flask 3.0, python-dotenv
**Hosting:** cPanel, Passenger WSGI, Apache
**SSL:** Let's Encrypt

---

## Configuration

### Environment Variables (`.env`)

```env
FLASK_SECRET_KEY=<generate-with-python-secrets>
ADMIN_USERNAME=admin@taihill.vc
ADMIN_PASSWORD=<strong-password>
PRODUCTION_MODE=1
FLASK_ENV=production
```

Generate secret key:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

---

## Security

✅ Environment variables for credentials
✅ Flask session encryption
✅ File upload validation
✅ Admin area blocked from search engines
✅ .htaccess file protection
✅ HTTPS with force redirect
✅ Security headers (XSS, clickjacking)

---

## Documentation

- **[DEPLOYMENT.md](DEPLOYMENT.md)** - Complete cPanel deployment guide
- **[admin/USER_GUIDE.md](admin/USER_GUIDE.md)** - Admin panel usage guide
- **[admin/.env.example](admin/.env.example)** - Configuration template

---

## Deployment Checklist

- [ ] Generate Flask secret key
- [ ] Create strong admin password
- [ ] Upload frontend to `public_html/`
- [ ] Upload admin to `public_html/admin/`
- [ ] Create `.env` with production values
- [ ] Setup Python App in cPanel
- [ ] Update `passenger_wsgi.py` with correct path
- [ ] Install dependencies via pip
- [ ] Install SSL certificate
- [ ] Enable HTTPS redirect
- [ ] Test all functionality

**Detailed steps:** See [DEPLOYMENT.md](DEPLOYMENT.md)

---

## Maintenance

### Update Content
1. Login to https://taihill.vc/admin
2. Edit portfolio, team, or about
3. Save as draft to preview
4. Publish when ready

### Backup
- Admin creates automatic backups on publish
- Manually download JSON files weekly
- Use cPanel backup feature monthly

### Updates
- Frontend: Upload changed files via FTP
- Backend: Upload changes + restart Python app
- Dependencies: Re-run pip install if requirements.txt changed

---

## Troubleshooting

**Admin 500 error?**
→ Check cPanel error logs
→ Verify `passenger_wsgi.py` Python path
→ Re-run pip install

**Changes don't appear?**
→ Click "Publish" (not just Save)
→ Clear browser cache (Ctrl+F5)

**Can't upload images?**
→ Check folder permissions: 755
→ Verify file size < 10MB

**More help:** See [DEPLOYMENT.md](DEPLOYMENT.md) troubleshooting section

---

## Support

- **Namecheap Support:** https://www.namecheap.com/support/
- **Error Logs:** cPanel → Errors → Error Log
- **Issues:** Check documentation or contact your developer

---

## License

Proprietary - Taihill Venture

---

**Status:** ✅ Production Ready | **Last Updated:** October 2025
