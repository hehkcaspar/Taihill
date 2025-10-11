# Version History Feature Documentation

## Overview
Added a "Version History" button to each section (About Us, Portfolio, Team) that allows administrators to view and restore previous backup versions.

## Features

### 1. Version History Button
- Located in the header of each section (About Us, Portfolio Companies, Team Members)
- Icon: Clock with history symbol
- Shows a modal with list of all backup versions

### 2. Version History Modal
- Displays all available backup files for the selected section
- Shows:
  - Filename
  - Timestamp (formatted as "Month Day, Year, Time")
  - File size (formatted as KB/MB)
- Sorted by newest first

### 3. Restore Functionality
- Each version has a "Restore" button
- Clicking restore:
  1. Shows confirmation dialog
  2. Copies the backup content to the temp file
  3. Reloads the section data in the admin panel
  4. User can then edit and click "Publish Changes" to make it live

## How It Works

### Workflow
1. Admin clicks "Version History" button in any section
2. System fetches all backup files for that section from `/json/` folder
3. Modal displays list of available backups sorted by date
4. Admin selects a version and clicks "Restore"
5. Backup content is copied to the temp file (e.g., `portfolio_temp.json`)
6. Section data reloads automatically showing the restored version
7. Admin can review, edit if needed, then click "Publish Changes"

### Backend API Endpoints

#### GET `/api/backups/<section>`
- **Purpose**: Get list of backup files for a section
- **Parameters**: 
  - `section`: One of `portfolio`, `team`, or `about`
- **Returns**: JSON array of backup objects with:
  - `filename`: Backup file name
  - `timestamp`: ISO format timestamp
  - `size`: File size in bytes

#### POST `/api/restore/<section>`
- **Purpose**: Restore a backup version to temp file
- **Parameters**:
  - `section`: One of `portfolio`, `team`, or `about`
  - Body: `{ "filename": "portfolio.json.backup.20251010_215530" }`
- **Returns**: Success message
- **Action**: Copies backup content to corresponding temp file

### File Naming Convention
Backup files follow this pattern:
- Portfolio: `portfolio.json.backup.YYYYMMDD_HHMMSS`
- Team: `team.json.backup.YYYYMMDD_HHMMSS`
- About: `about.json.backup.YYYYMMDD_HHMMSS`

## User Interface

### Visual Design
- Clean, modern card-based layout for each version
- Hover effects on cards
- Primary button styling for restore action
- Loading state while fetching backups
- Empty state when no backups exist
- Info alert explaining the restore process

### Accessibility
- Proper ARIA labels
- Keyboard navigation support
- Clear confirmation dialogs
- Success/error toast notifications

## Technical Implementation

### Frontend (admin.html)
- New modal: `#versionHistoryModal`
- JavaScript functions:
  - `showVersionHistory(section)` - Opens modal and loads backups
  - `renderVersionHistory(section, backups)` - Renders backup list
  - `restoreVersion(section, filename)` - Handles restore action
  - `formatFileSize(bytes)` - Formats file sizes for display

### Backend (app.py)
- New routes:
  - `/api/backups/<section>` - List backups
  - `/api/restore/<section>` - Restore backup
- Security:
  - Login required for both endpoints
  - Filename sanitization with `secure_filename()`
  - JSON validation on restore

### CSS Styling
- Custom styles for version history cards
- Hover transitions
- Gradient button effects
- Responsive design

## Security Considerations

1. **Authentication**: All endpoints require login via `@login_required` decorator
2. **File Validation**: Filenames are sanitized using `secure_filename()`
3. **Path Security**: All file operations use `os.path.join()` to prevent path traversal
4. **JSON Validation**: Backup content is validated as valid JSON before restore
5. **Error Handling**: Comprehensive try-catch blocks with user-friendly error messages

## Error Handling

### Frontend
- Loading state during fetch
- Empty state when no backups found
- Toast notifications for success/error
- Confirmation dialogs before restore

### Backend
- Invalid section validation
- File not found handling
- JSON parse error handling
- Generic exception catching with logging

## Testing Checklist

- [ ] Version history button appears in all three sections
- [ ] Modal opens with correct section name
- [ ] Backup list loads and displays correctly
- [ ] Timestamps are formatted properly
- [ ] File sizes are formatted correctly
- [ ] Restore confirmation dialog appears
- [ ] Restore operation copies to temp file
- [ ] Section data reloads after restore
- [ ] Publish button works after restore
- [ ] Error handling works for missing files
- [ ] Empty state shows when no backups exist
- [ ] Modal closes properly
- [ ] Multiple restores work correctly

## Future Enhancements

Possible improvements:
1. Preview backup content before restore
2. Compare current version with backup
3. Delete old backups
4. Download backup files
5. Add notes/tags to backups
6. Automatic backup before publish
7. Backup retention policy
8. Search/filter backups by date range
9. Diff view showing changes
10. Backup statistics and insights

## Maintenance

### Backup File Management
- Backups are created automatically when publishing changes
- Files are stored in `/json/` directory
- Administrators should periodically clean old backups
- Consider implementing automatic cleanup for backups older than X days

### Monitoring
- Check disk space usage in `/json/` directory
- Monitor backup file counts
- Review restore operation logs
- Track failed restore attempts

## Support

If issues occur:
1. Check browser console for JavaScript errors
2. Check Flask app logs for backend errors
3. Verify backup files exist in `/json/` directory
4. Confirm file permissions allow reading backup files
5. Test with a small backup file first
