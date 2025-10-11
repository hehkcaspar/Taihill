# 🎬 Image Management - Quick Start Guide

## 30-Second Tutorial

### Replace an Image in 3 Steps:

1. **Hover** over any company logo or team member photo
   ```
   Normal → Shows "Replace Image" button
   ```

2. **Click** the button
   ```
   Opens modal with two tabs:
   - Browse: Pick from existing images
   - Upload: Add new image
   ```

3. **Select** and confirm
   ```
   Browse → Click image → "Use Selected Image"
   Upload → Drag file → "Upload & Use Image"
   ```

Done! ✅ Image updated instantly.

---

## Visual Walkthrough

### Step 1: Hover to Reveal

```
┌────────────────────┐         ┌────────────────────┐
│                    │         │  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓  │
│   [Company Logo]   │  Hover  │  ▓ Replace      ▓ │
│                    │   →     │  ▓  Image   ▓    │
└────────────────────┘         └────────────────────┘
```

### Step 2: Browse Existing Images

```
📂 Browse Images Tab
┌──────────────────────────────────────┐
│ Search: [_________________]          │
├──────────────────────────────────────┤
│                                      │
│  ┌────┐ ┌────┐ ┌────┐ ┌────┐       │
│  │img1│ │img2│ │img3│ │img4│       │
│  └────┘ └────┘ └────┘ └────┘       │
│                                      │
│  ┌────┐ ┌────┐ ┌────┐ ┌────┐       │
│  │img5│ │img6│ │img7│ │img8│       │
│  └────┘ └────┘ └────┘ └────┘       │
│                                      │
└──────────────────────────────────────┘
        ↓ Click any image
┌──────────────────────────────────────┐
│  ┏━━━━┓ ┌────┐ ┌────┐ ┌────┐       │
│  ┃img2┃ │img3│ │img4│ │img5│       │ ← Purple border
│  ┗━━━━┛ └────┘ └────┘ └────┘       │
└──────────────────────────────────────┘
```

### Step 3: Upload New Image

```
☁️ Upload New Tab
┌──────────────────────────────────────┐
│  ╔════════════════════════════════╗  │
│  ║   ☁️  Drag & Drop Here        ║  │
│  ║      or click to browse        ║  │
│  ╚════════════════════════════════╝  │
│                                      │
│  [Preview of selected image]         │
│                                      │
│  Filename: [my-company-logo]         │
│  Subfolder: [Portfolio ▼]            │
│                                      │
│  📁 Will save to:                    │
│  img/portfolio/my-company-logo.png   │
└──────────────────────────────────────┘
```

---

## Feature Highlights

### ✨ Smart Features

1. **Live Search**
   - Type to filter images instantly
   - No page reload needed

2. **Duplicate Warning**
   - Real-time filename checking
   - Red warning if name exists
   ```
   Filename: [existing-logo]
   ⚠️ This filename already exists!
   ```

3. **Path Preview**
   - Shows exactly where file will be saved
   - Updates as you change subfolder
   ```
   📁 Will save to: img/portfolio/logo.png
   ```

4. **Drag & Drop**
   - Drag file from desktop
   - Drop zone highlights on hover
   - Instant preview

---

## Pro Tips 🎯

### Organizing Images

```
img/
├── portfolio/       ← Company logos
├── team/           ← Team photos
├── logo/           ← Site logos
└── (root)          ← Other images
```

### Naming Convention

**Good:**
```
✅ company-name-logo.png
✅ john-doe-headshot.jpg
✅ product-screenshot-2025.png
```

**Avoid:**
```
❌ IMG_1234.png
❌ Untitled.jpg
❌ logo (final) (1).png
```

### File Sizes

- **Logos:** < 200KB (PNG)
- **Photos:** < 500KB (JPG)
- **Screenshots:** < 1MB (PNG)

**Too large?** Compress at [TinyPNG.com](https://tinypng.com) first!

---

## Common Workflows

### 1. Adding New Portfolio Company

```
1. Add company via "Add Company" button
2. Hover over placeholder image
3. Click "Replace Image"
4. Upload → Choose company logo → Upload & Use
```

### 2. Updating Team Photo

```
1. Hover over old photo
2. Click "Replace Image"
3. Browse → Find new photo → Use Selected
```

### 3. Changing Logo

```
1. Hover over logo
2. Upload → Drag new logo → Select "logo" subfolder → Upload
```

---

## Keyboard Shortcuts ⌨️

| Action | Shortcut |
|--------|----------|
| Close modal | `Esc` |
| Focus search | `Ctrl+F` (Browse tab) |
| Navigate images | `Arrow Keys` |
| Select image | `Enter` |

---

## Troubleshooting 🔧

### Image not updating?

1. Check if you clicked "Confirm" button
2. Look for success toast notification
3. Refresh page if needed

### Can't upload file?

- Max size is **10MB**
- Allowed types: PNG, JPG, GIF, SVG, WebP
- Check filename has no special characters

### Duplicate warning stuck?

- Change filename slightly
- Or choose different subfolder
- Or delete old file first (in file manager)

---

## What You Can Do

| Feature | Available |
|---------|-----------|
| Replace existing image | ✅ Yes |
| Upload new image | ✅ Yes |
| Rename on upload | ✅ Yes |
| Choose subfolder | ✅ Yes |
| Search images | ✅ Yes |
| Preview before upload | ✅ Yes |
| Duplicate detection | ✅ Yes |
| Drag & drop | ✅ Yes |
| Delete images | ❌ Not yet |
| Crop images | ❌ Not yet |
| Bulk upload | ❌ Not yet |

---

## Examples

### Portfolio Company Image Replacement

**Before:**
```
┌──────────────────────┐
│  [Generic Placeholder]│
│                      │
│  Company Name        │
│  Description...      │
└──────────────────────┘
```

**After:**
```
┌──────────────────────┐
│  [Actual Logo]       │  ← Professional logo
│                      │
│  Company Name        │
│  Description...      │
└──────────────────────┘
```

### Team Member Photo Update

**Before:**
```
┌──────────────────────┐
│  [Old Photo]         │
│                      │
│  John Doe            │
│  CEO                 │
└──────────────────────┘
```

**After:**
```
┌──────────────────────┐
│  [New Headshot]      │  ← Updated photo
│                      │
│  John Doe            │
│  CEO                 │
└──────────────────────┘
```

---

## Success Indicators

### ✅ Everything Working When You See:

1. **Hover overlay** appears on images
2. **Modal opens** when clicking Replace Image
3. **Images load** in browse grid
4. **Upload preview** shows your selected file
5. **Toast notification** confirms "Image updated successfully!"
6. **Card refreshes** with new image

---

## Getting Started

1. **Open admin dashboard**
2. **Go to Portfolio or Team section**
3. **Find any card with an image**
4. **Hover and click "Replace Image"**
5. **Explore the modal!**

That's it! The interface guides you through the rest.

---

**Happy image managing!** 📸✨

Remember: Hover → Click → Select/Upload → Confirm → Done!
