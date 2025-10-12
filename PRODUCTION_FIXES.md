# Production Fixes (October 2025)

This document records the fixes applied to resolve production deployment issues.

---

## Issues Fixed

### 1. Image Loading Failures ✅
**Problem:** Images failed to load in the admin panel with incorrect URLs containing extra `/admin/` prefix.

**Root Cause:** When deployed at `/admin/`, absolute image paths like `/img/photo.jpg` were resolved as `/admin/img/photo.jpg` instead of `/img/photo.jpg`.

**Solution:** Changed all image paths from absolute to relative:
```javascript
// Before
<img src="/${img.path}">
<img src="${img.path}">

// After
<img src="../${img.path}">
```

**Files Modified:**
- `admin/templates/admin.html` (lines ~1262, ~1304, ~1508, ~1575)

---

### 2. Publish Button Not Appearing ✅
**Problem:** After saving changes, the "Publish Changes" button did not appear because the API returned stale cached responses.

**Root Cause:** Browser/proxy was caching `/admin/api/pending-changes` responses, causing the UI to show outdated draft status.

**Solution:** Applied two-layer caching prevention:

#### Server-side (Flask):
```python
@app.after_request
def add_security_headers(response):
    # Prevent caching of API responses
    if request.path.startswith('/admin/api/') or request.path.startswith('/api/'):
        response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0, private'
        response.headers['Pragma'] = 'no-cache'
        response.headers['Expires'] = '0'
    return response
```

#### Client-side (JavaScript):
```javascript
// Add cache-busting timestamps
fetch('/admin/api/pending-changes?t=' + Date.now(), { credentials: 'same-origin' })
```

**Files Modified:**
- `admin/app.py` (lines ~162-180)
- `admin/templates/admin.html` (lines ~1379, ~1412)

---

## Verification

After applying these fixes:

1. ✅ All images load correctly in Image Library, Portfolio, and Team sections
2. ✅ Publish button appears immediately after saving changes
3. ✅ Publish button shows only when there are actual pending changes
4. ✅ Publishing applies changes correctly to live site
5. ✅ Draft/live status displays accurately

---

## Technical Details

### Image Path Resolution
When admin panel runs at `https://taihill.vc/admin/`:
- Relative path `../img/photo.jpg` resolves to `https://taihill.vc/img/photo.jpg` ✅
- Absolute path `/img/photo.jpg` would also work, but relative is more portable

### Cache Prevention
The two-layer approach ensures:
1. **Server headers** prevent HTTP caching at proxy/CDN/browser level
2. **Client timestamps** force new requests even if headers are ignored
3. **credentials: 'same-origin'** ensures session cookies are sent with requests

### Draft Detection Flow
1. User saves changes → temp JSON files created (e.g., `team_temp.json`)
2. Frontend calls `/api/pending-changes?t=<timestamp>`
3. Backend checks if temp files exist
4. Backend returns `{has_any_changes: true, team: true, ...}`
5. Frontend shows "Publish Changes" button
6. User clicks publish → backend moves temp files to live files

---

## Deployment Checklist

When deploying to a new environment:

- [ ] Ensure relative paths `../img/` are used in admin panel
- [ ] Verify no-cache headers are present in `app.py`
- [ ] Check cache-busting timestamps in API calls
- [ ] Test in production: save → button appears → publish works
- [ ] Hard refresh browser (Ctrl+F5) after deploying HTML changes

---

## Maintenance Notes

**If publish button doesn't appear:**
1. Check browser console for API errors
2. Verify temp files exist: `ls ~/public_html/json/*temp*`
3. Check Python logs: `~/public_html/admin/stderr.log`
4. Verify API returns correct status: `fetch('/admin/api/pending-changes?t=' + Date.now())`
5. Hard refresh browser to clear any cached JavaScript

**If images don't load:**
1. Check Network tab in DevTools for 404 errors
2. Verify image paths use `../img/` not `/admin/img/`
3. Check file permissions: `chmod 644 ~/public_html/img/**/*`
4. Clear browser cache (Ctrl+F5)

---

## Related Documentation

- [DEPLOYMENT.md](DEPLOYMENT.md) - Complete deployment guide
- [admin/USER_GUIDE.md](admin/USER_GUIDE.md) - Admin panel usage guide
- [README.md](README.md) - Project overview and quick start

---

**Last Updated:** October 12, 2025  
**Status:** Production-ready ✅
