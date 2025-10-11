# 📸 Image Management Feature Documentation

## Overview

The admin dashboard now includes a comprehensive image management system that allows you to:
- **Replace images** with a hover overlay on cards
- **Browse existing images** from the img/ folder
- **Upload new images** with custom naming
- **Organize images** into subfolders
- **Prevent duplicates** with filename warnings

---

## ✨ Features

### 1. **Image Hover Overlay**
- Hover over any portfolio company or team member image
- See a dark overlay with "Replace Image" button
- Click to open the image picker modal

### 2. **Two-Tab Modal System**

#### **Browse Tab:**
- Grid view of all existing images in img/ folder
- Shows image name, subfolder, and file size
- Search bar to filter images
- Click any image to select it
- Selected image highlights with purple border

#### **Upload Tab:**
- Drag & drop file upload area
- Click to browse files
- Live preview of selected image
- Custom filename input (optional)
- Subfolder selector:
  - Root (img/)
  - Portfolio (img/portfolio/)
  - Team (img/team/)
  - Logo (img/logo/)
- Path preview showing where image will be saved
- Real-time duplicate filename warning

### 3. **Smart Duplicate Detection**
- Checks if filename already exists as you type
- Shows warning icon with red text
- Prevents accidental overwrites
- Returns 409 Conflict status if duplicate detected

### 4. **Supported File Formats**
- PNG (.png)
- JPEG (.jpg, .jpeg)
- GIF (.gif)
- SVG (.svg)
- WebP (.webp)
- Max file size: 10MB

---

## 🎨 User Experience Flow

### **Scenario 1: Replace with Existing Image**

```
1. Hover over portfolio company/team member image
   ↓
2. Click "Replace Image" button in overlay
   ↓
3. Modal opens on "Browse Images" tab
   ↓
4. Search or scroll through existing images
   ↓
5. Click desired image (highlighted with purple border)
   ↓
6. Click "Use Selected Image" button
   ↓
7. Image updated instantly ✅
```

### **Scenario 2: Upload New Image**

```
1. Hover over image → Click "Replace Image"
   ↓
2. Switch to "Upload New" tab
   ↓
3. Drag & drop image OR click to browse
   ↓
4. Image preview appears
   ↓
5. (Optional) Enter custom filename
   ↓
6. Select subfolder (portfolio/team/logo/root)
   ↓
7. See warning if filename exists
   ↓
8. Click "Upload & Use Image"
   ↓
9. Image uploads and updates card ✅
```

---

## 🔧 Technical Implementation

### **Backend Endpoints (Flask)**

#### **GET /api/images/list**
- Returns all images in img/ folder
- Walks through subdirectories recursively
- Returns JSON array with:
  ```json
  {
    "success": true,
    "images": [
      {
        "name": "company-logo.png",
        "path": "img/portfolio/company-logo.png",
        "folder": "portfolio",
        "size": 45.23
      }
    ]
  }
  ```

#### **POST /api/images/upload**
- Accepts multipart/form-data
- Parameters:
  - `file`: Image file (required)
  - `filename`: Custom filename (optional)
  - `subfolder`: Target subfolder (optional)
- Returns:
  ```json
  {
    "success": true,
    "path": "img/portfolio/custom-name.png"
  }
  ```
- Returns 409 if file exists:
  ```json
  {
    "success": false,
    "error": "File already exists",
    "exists": true
  }
  ```

#### **POST /api/images/check**
- Checks if filename exists
- Parameters:
  ```json
  {
    "filename": "company-logo.png",
    "subfolder": "portfolio"
  }
  ```
- Returns:
  ```json
  {
    "exists": true,
    "filename": "company-logo.png"
  }
  ```

### **Frontend Components**

#### **CSS Classes:**
- `.item-card-image-wrapper` - Container with hover state
- `.image-overlay` - Dark overlay with button
- `.image-grid` - Grid layout for browsing images
- `.image-grid-item` - Individual image tile
- `.image-grid-item.selected` - Selected image style
- `.upload-area` - Drag & drop zone
- `.upload-area.dragover` - Active drag state
- `.upload-preview` - Image preview in upload tab
- `.filename-warning` - Duplicate warning message

#### **JavaScript Functions:**
- `openImagePicker(section, index)` - Opens modal for specific item
- `loadImageList()` - Fetches and renders image grid
- `selectImage(path)` - Selects an existing image
- `setupImagePicker()` - Initializes upload handlers
- `handleFileSelect(file)` - Processes selected/dropped file
- `uploadNewImage()` - Uploads file to server
- `updateItemImage(path)` - Updates portfolio/team data

---

## 🎯 Code Locations

### **Backend (app.py):**
- Lines 17-18: File upload configuration
- Lines 50-54: `allowed_file()` helper function
- Lines 236-269: `/api/images/list` endpoint
- Lines 271-322: `/api/images/upload` endpoint
- Lines 324-344: `/api/images/check` endpoint

### **Frontend (admin.html):**
- Lines 164-199: Image hover overlay styles
- Lines 313-411: Image picker modal styles
- Lines 606-705: Image picker modal HTML
- Lines 727-732: Global variables for image picker
- Lines 1167-1438: Complete image picker JavaScript

---

## 🔐 Security Features

### **File Validation:**
- Checks file extension against whitelist
- Validates MIME type
- Enforces 10MB max file size
- Uses `secure_filename()` to sanitize names

### **Path Security:**
- All paths use `os.path.join()` to prevent traversal
- Subfolder names sanitized with `secure_filename()`
- Files stored within img/ directory only

### **Authentication:**
- All API endpoints require `@login_required` decorator
- No public access to upload/list endpoints

---

## 📊 Visual Examples

### **Image Hover State:**
```
┌─────────────────────────────────┐
│                                 │
│         [Company Logo]          │  ← Normal state
│                                 │
└─────────────────────────────────┘

    Hover ↓

┌─────────────────────────────────┐
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │
│  ▓▓▓▓ [Replace Image] ▓▓▓▓▓  │  ← Dark overlay
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓ │
└─────────────────────────────────┘
```

### **Modal Layout:**
```
┌─────────────────────────────────────────────────────┐
│  📸 Replace Image                          [X]      │
├─────────────────────────────────────────────────────┤
│  [Browse Images] [Upload New]                       │
├─────────────────────────────────────────────────────┤
│                                                     │
│  Browse Tab:                                        │
│  ┌─────────────────────────────────────────────┐  │
│  │ Search: [____________]                      │  │
│  ├─────────────────────────────────────────────┤  │
│  │ [img1] [img2] [img3] [img4]                │  │
│  │ [img5] [img6] [img7] [img8]                │  │
│  │ [img9] [img10] [img11] [img12]             │  │
│  └─────────────────────────────────────────────┘  │
│                                                     │
│  Upload Tab:                                        │
│  ┌─────────────────────────────────────────────┐  │
│  │    ☁️ Drag & Drop Image Here               │  │
│  │       or click to browse                    │  │
│  └─────────────────────────────────────────────┘  │
│  Filename: [company-logo]                          │
│  Subfolder: [Portfolio ▼]                          │
│  Path: img/portfolio/company-logo.png              │
│                                                     │
├─────────────────────────────────────────────────────┤
│                           [Cancel] [Select Image]   │
└─────────────────────────────────────────────────────┘
```

---

## 🧪 Testing Checklist

### **Image Hover:**
- [ ] Hover shows overlay with button
- [ ] Overlay fades in smoothly
- [ ] Button animates from bottom
- [ ] Click opens modal

### **Browse Tab:**
- [ ] Images load in grid
- [ ] Search filters correctly
- [ ] Click selects image (purple border)
- [ ] Selected image persists
- [ ] Scrolls smoothly with many images

### **Upload Tab:**
- [ ] Drag & drop works
- [ ] Click to browse works
- [ ] Preview shows correctly
- [ ] Custom filename optional
- [ ] Subfolder selector works
- [ ] Path preview updates live
- [ ] Duplicate warning appears
- [ ] Invalid files rejected
- [ ] Large files rejected (>10MB)

### **Integration:**
- [ ] Selected image updates card
- [ ] Uploaded image updates card
- [ ] Toast notification shows
- [ ] Card re-renders with new image
- [ ] Works for portfolio companies
- [ ] Works for team members

---

## 🚀 Usage Tips

### **Best Practices:**
1. **Organize by type:** Use subfolders (portfolio/team/logo)
2. **Name descriptively:** Use clear names like "company-name-logo.png"
3. **Check sizes:** Keep images under 1MB for fast loading
4. **Use consistent formats:** PNG for logos, JPG for photos
5. **Preview before upload:** Check image quality in preview

### **Keyboard Shortcuts:**
- `Esc` - Close modal
- `Ctrl+F` / `Cmd+F` - Focus search (in browse tab)

### **Performance:**
- Images lazy-load in browse grid
- Upload shows progress indicator
- Search filters client-side (instant)

---

## 🐛 Troubleshooting

### **Images not loading in browse tab:**
```
Check:
1. Flask server is running
2. /api/images/list endpoint returns data
3. Browser console for errors
4. img/ folder has correct permissions (755)
```

### **Upload fails:**
```
Check:
1. File size < 10MB
2. File type is supported
3. Folder has write permissions
4. Filename doesn't contain special characters
```

### **Duplicate warning doesn't show:**
```
Check:
1. /api/images/check endpoint works
2. Network tab shows POST request
3. JavaScript console for errors
```

### **Image doesn't update after selection:**
```
Check:
1. /api/portfolio or /api/team PUT request succeeds
2. Browser console for errors
3. Refresh page to see if backend was updated
```

---

## 🔄 Future Enhancements (Optional)

### **Potential Features:**
1. **Image cropping:** Built-in crop tool before upload
2. **Bulk upload:** Select multiple images at once
3. **Image optimization:** Auto-compress large images
4. **Delete images:** Remove unused images from server
5. **Image metadata:** Show dimensions, upload date
6. **Folder creation:** Create new subfolders dynamically
7. **Image history:** Track previous images for rollback
8. **CDN integration:** Upload directly to cloud storage

### **UI Improvements:**
1. **Thumbnails:** Generate thumbnails for faster loading
2. **Infinite scroll:** Lazy load images as you scroll
3. **Lightbox:** Click image to view full size
4. **Grid/List toggle:** Switch between view modes
5. **Sort options:** By name, date, size, folder

---

## 📚 Related Documentation

- **DEPLOYMENT_GUIDE.md** - Deploying to cPanel
- **SECURITY_GUIDE.md** - Security best practices
- **PATH_CONFIGURATION.md** - File system architecture

---

**Enjoy the new image management system!** 🎨✨

Need help? The image picker is intuitive and guides you through each step. Just hover, click, and upload!
