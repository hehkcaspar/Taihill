#!/usr/bin/env python3
"""
Taihill Admin Backend - Flask Application
Simple admin panel to edit portfolio.json and team.json
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for, send_from_directory
from flask_cors import CORS
from werkzeug.utils import secure_filename
import json
import os
from datetime import datetime
from functools import wraps
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get(
    "FLASK_SECRET_KEY",
    "18af42d46b39ecd6aa0eea9c0da1b09aed35f75e94119ec1575e8db47349291b",
)
CORS(app)

# Set production mode from environment variable
if os.environ.get('PRODUCTION_MODE') or os.environ.get('PASSENGER_APP_ENV'):
    os.environ['PRODUCTION_MODE'] = '1'

# Expose as 'application' for WSGI servers (Passenger/cPanel)
application = app

# File upload configuration
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'svg', 'webp'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

# Configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# In production (cPanel), use environment variable or assume parent is public_html
# In development, use relative parent directory
if os.environ.get('PRODUCTION_MODE'):
    # Production: Assume we're in public_html/admin, so parent is public_html
    PARENT_DIR = os.path.dirname(BASE_DIR)
else:
    # Development: Parent directory relative to admin folder
    PARENT_DIR = os.path.dirname(BASE_DIR)

JSON_DIR = os.path.join(PARENT_DIR, 'json')
PORTFOLIO_FILE = os.path.join(JSON_DIR, 'portfolio.json')
TEAM_FILE = os.path.join(JSON_DIR, 'team.json')
ABOUT_FILE = os.path.join(JSON_DIR, 'about.json')
# Temp files for draft editing
PORTFOLIO_TEMP_FILE = os.path.join(JSON_DIR, 'portfolio_temp.json')
TEAM_TEMP_FILE = os.path.join(JSON_DIR, 'team_temp.json')
ABOUT_TEMP_FILE = os.path.join(JSON_DIR, 'about_temp.json')
IMG_DIR = os.path.join(PARENT_DIR, 'img')
CSS_DIR = os.path.join(PARENT_DIR, 'css')
JS_DIR = os.path.join(PARENT_DIR, 'js')

# Log paths for debugging
print(f"BASE_DIR: {BASE_DIR}")
print(f"PARENT_DIR: {PARENT_DIR}")
print(f"JSON_DIR: {JSON_DIR}")
print(f"IMG_DIR: {IMG_DIR}")

# Authentication credentials from environment variables
ADMIN_USERNAME = os.environ.get('ADMIN_USERNAME', 'admin@taihill.vc')
ADMIN_PASSWORD = os.environ.get('ADMIN_PASSWORD', 'TaihillVC++')

def allowed_file(filename):
    """Check if file extension is allowed"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_working_file(section):
    """Get the working file path (temp if exists, otherwise live)"""
    if section == 'portfolio':
        temp_file = PORTFOLIO_TEMP_FILE
        live_file = PORTFOLIO_FILE
    elif section == 'team':
        temp_file = TEAM_TEMP_FILE
        live_file = TEAM_FILE
    else:  # about
        temp_file = ABOUT_TEMP_FILE
        live_file = ABOUT_FILE
    
    return temp_file if os.path.exists(temp_file) else live_file

def has_pending_changes(section):
    """Check if there are pending changes (temp file exists)"""
    if section == 'portfolio':
        temp_file = PORTFOLIO_TEMP_FILE
    elif section == 'team':
        temp_file = TEAM_TEMP_FILE
    else:  # about
        temp_file = ABOUT_TEMP_FILE
    
    exists = os.path.exists(temp_file)
    print(f"[has_pending_changes] Checking {section}: temp_file={temp_file}, exists={exists}")
    return exists

def create_temp_file(section):
    """Create temp file from live file if it doesn't exist"""
    if section == 'portfolio':
        temp_file = PORTFOLIO_TEMP_FILE
        live_file = PORTFOLIO_FILE
    elif section == 'team':
        temp_file = TEAM_TEMP_FILE
        live_file = TEAM_FILE
    else:  # about
        temp_file = ABOUT_TEMP_FILE
        live_file = ABOUT_FILE
    
    if not os.path.exists(temp_file):
        # Copy live file to temp file
        with open(live_file, 'r', encoding='utf-8') as f:
            data = f.read()
        with open(temp_file, 'w', encoding='utf-8') as f:
            f.write(data)

def publish_changes(section):
    """Publish temp file to live and create backup"""
    if section == 'portfolio':
        temp_file = PORTFOLIO_TEMP_FILE
        live_file = PORTFOLIO_FILE
    elif section == 'team':
        temp_file = TEAM_TEMP_FILE
        live_file = TEAM_FILE
    else:  # about
        temp_file = ABOUT_TEMP_FILE
        live_file = ABOUT_FILE
    
    if not os.path.exists(temp_file):
        return False, "No temp file to publish"
    
    try:
        # Create backup of current live file
        backup_file = f"{live_file}.backup.{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        with open(live_file, 'r', encoding='utf-8') as f:
            backup_data = f.read()
        with open(backup_file, 'w', encoding='utf-8') as f:
            f.write(backup_data)
        
        # Remove existing live file and move temp file to live file
        if os.path.exists(live_file):
            os.remove(live_file)
        os.rename(temp_file, live_file)
        
        return True, "Changes published successfully"
    except Exception as e:
        return False, str(e)

def login_required(f):
    """Decorator to require login for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in session:
            return jsonify({'error': 'Authentication required'}), 401
        return f(*args, **kwargs)
    return decorated_function

# Security headers middleware
@app.after_request
def add_security_headers(response):
    """Add security headers to all responses"""
    # Permissions Policy - disable unload tracking
    response.headers['Permissions-Policy'] = 'unload=()'
    
    # Additional security headers
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'SAMEORIGIN'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    
    # Prevent caching of API responses
    try:
        if request.path.startswith('/admin/api/') or request.path.startswith('/api/'):
            response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, max-age=0, private'
            response.headers['Pragma'] = 'no-cache'
            response.headers['Expires'] = '0'
    except Exception:
        pass
    
    return response

@app.route('/')
def index():
    """Main admin page"""
    if 'logged_in' not in session:
        return redirect(url_for('login_page'))
    return render_template('admin.html')

@app.route('/home')
def home():
    """Serve the main website homepage for preview"""
    return send_from_directory(PARENT_DIR, 'index.html')

@app.route('/login')
def login_page():
    """Login page"""
    return render_template('login.html')

@app.route('/api/login', methods=['POST'])
def login():
    """Handle login"""
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    if username == ADMIN_USERNAME and password == ADMIN_PASSWORD:
        session['logged_in'] = True
        session['username'] = username
        return jsonify({'success': True, 'message': 'Login successful'})
    else:
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401

@app.route('/api/logout', methods=['POST'])
def logout():
    """Handle logout"""
    session.pop('logged_in', None)
    session.pop('username', None)
    return jsonify({'success': True, 'message': 'Logged out successfully'})

@app.route('/api/portfolio', methods=['GET'])
@login_required
def get_portfolio():
    """Get portfolio data (from temp if exists, otherwise live)"""
    try:
        working_file = get_working_file('portfolio')
        with open(working_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        has_changes = has_pending_changes('portfolio')
        return jsonify({'success': True, 'data': data, 'has_pending_changes': has_changes})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/portfolio', methods=['POST', 'PUT'])
@login_required
def update_portfolio():
    """Update portfolio data (works with temp file)"""
    try:
        data = request.get_json()
        
        print(f"[update_portfolio] Saving portfolio data...")
        print(f"[update_portfolio] PORTFOLIO_TEMP_FILE={PORTFOLIO_TEMP_FILE}")
        
        # Create temp file if it doesn't exist
        create_temp_file('portfolio')
        
        # Write to temp file
        with open(PORTFOLIO_TEMP_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        # Verify file was created
        exists = os.path.exists(PORTFOLIO_TEMP_FILE)
        print(f"[update_portfolio] Temp file created/updated, exists={exists}")
        
        return jsonify({'success': True, 'message': 'Portfolio draft updated successfully'})
    except Exception as e:
        print(f"[update_portfolio] ERROR: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/team', methods=['GET'])
@login_required
def get_team():
    """Get team data (from temp if exists, otherwise live)"""
    try:
        working_file = get_working_file('team')
        with open(working_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        has_changes = has_pending_changes('team')
        return jsonify({'success': True, 'data': data, 'has_pending_changes': has_changes})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/team', methods=['POST', 'PUT'])
@login_required
def update_team():
    """Update team data (works with temp file)"""
    try:
        data = request.get_json()
        
        print(f"[update_team] Saving team data...")
        print(f"[update_team] TEAM_TEMP_FILE={TEAM_TEMP_FILE}")
        
        # Create temp file if it doesn't exist
        create_temp_file('team')
        
        # Write to temp file
        with open(TEAM_TEMP_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        # Verify file was created
        exists = os.path.exists(TEAM_TEMP_FILE)
        print(f"[update_team] Temp file created/updated, exists={exists}")
        
        return jsonify({'success': True, 'message': 'Team draft updated successfully'})
    except Exception as e:
        print(f"[update_team] ERROR: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/about', methods=['GET'])
@login_required
def get_about():
    """Get about data (from temp if exists, otherwise live)"""
    try:
        working_file = get_working_file('about')
        with open(working_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        has_changes = has_pending_changes('about')
        return jsonify({'success': True, 'data': data, 'has_pending_changes': has_changes})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/about', methods=['POST', 'PUT'])
@login_required
def update_about():
    """Update about data (works with temp file)"""
    try:
        data = request.get_json()
        
        print(f"[update_about] Saving about data...")
        print(f"[update_about] ABOUT_TEMP_FILE={ABOUT_TEMP_FILE}")
        
        # Create temp file if it doesn't exist
        create_temp_file('about')
        
        # Write to temp file
        with open(ABOUT_TEMP_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        # Verify file was created
        exists = os.path.exists(ABOUT_TEMP_FILE)
        print(f"[update_about] Temp file created/updated, exists={exists}")
        
        return jsonify({'success': True, 'message': 'About draft updated successfully'})
    except Exception as e:
        print(f"[update_about] ERROR: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/publish/<section>', methods=['POST'])
@login_required
def publish_section(section):
    """Publish changes for a section (move temp to live)"""
    if section not in ['portfolio', 'team', 'about']:
        return jsonify({'success': False, 'error': 'Invalid section'}), 400
    
    try:
        success, message = publish_changes(section)
        if success:
            return jsonify({'success': True, 'message': message})
        else:
            return jsonify({'success': False, 'error': message}), 500
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/pending-changes', methods=['GET'])
@login_required
def get_pending_changes():
    """Get status of pending changes for all sections"""
    try:
        print(f"[get_pending_changes] Checking pending changes...")
        print(f"[get_pending_changes] JSON_DIR={JSON_DIR}")
        print(f"[get_pending_changes] PORTFOLIO_TEMP_FILE={PORTFOLIO_TEMP_FILE}")
        print(f"[get_pending_changes] TEAM_TEMP_FILE={TEAM_TEMP_FILE}")
        print(f"[get_pending_changes] ABOUT_TEMP_FILE={ABOUT_TEMP_FILE}")
        
        portfolio_changes = has_pending_changes('portfolio')
        team_changes = has_pending_changes('team')
        about_changes = has_pending_changes('about')
        
        print(f"[get_pending_changes] Results: portfolio={portfolio_changes}, team={team_changes}, about={about_changes}")
        
        return jsonify({
            'success': True,
            'portfolio': portfolio_changes,
            'team': team_changes,
            'about': about_changes,
            'has_any_changes': portfolio_changes or team_changes or about_changes
        })
    except Exception as e:
        print(f"[get_pending_changes] ERROR: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/discard/<section>', methods=['POST'])
@login_required
def discard_draft(section):
    """Discard draft changes for a section (delete temp file)"""
    if section not in ['portfolio', 'team', 'about']:
        return jsonify({'success': False, 'error': 'Invalid section'}), 400
    
    try:
        if section == 'portfolio':
            temp_file = PORTFOLIO_TEMP_FILE
        elif section == 'team':
            temp_file = TEAM_TEMP_FILE
        else:  # about
            temp_file = ABOUT_TEMP_FILE
        
        # Delete temp file if it exists
        if os.path.exists(temp_file):
            os.remove(temp_file)
            return jsonify({'success': True, 'message': f'{section.capitalize()} draft discarded successfully'})
        else:
            return jsonify({'success': False, 'error': 'No draft to discard'}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'message': 'Taihill Admin API is running'})

@app.route('/img/<path:filename>')
def serve_images(filename):
    """Serve images from parent img directory"""
    return send_from_directory(IMG_DIR, filename)

@app.route('/css/<path:filename>')
def serve_css(filename):
    """Serve CSS from parent css directory"""
    return send_from_directory(CSS_DIR, filename)

@app.route('/js/<path:filename>')
def serve_js(filename):
    """Serve JS from parent js directory"""
    return send_from_directory(JS_DIR, filename)

@app.route('/json/<path:filename>')
def serve_json(filename):
    """Serve JSON from parent json directory"""
    return send_from_directory(JSON_DIR, filename)

@app.route('/api/images/list', methods=['GET'])
@login_required
def list_images():
    """List all images in img/ folder and subfolders"""
    try:
        images = []
        
        # Walk through all subdirectories in img/
        for root, dirs, files in os.walk(IMG_DIR):
            for file in files:
                if allowed_file(file):
                    # Get relative path from IMG_DIR
                    full_path = os.path.join(root, file)
                    rel_path = os.path.relpath(full_path, IMG_DIR)
                    # Convert to forward slashes for web
                    web_path = rel_path.replace('\\', '/')
                    
                    # Get file size
                    file_size = os.path.getsize(full_path)
                    size_kb = round(file_size / 1024, 2)
                    
                    images.append({
                        'name': file,
                        'path': f'img/{web_path}',
                        'folder': os.path.dirname(web_path) or 'root',
                        'size': size_kb
                    })
        
        # Sort by folder then name
        images.sort(key=lambda x: (x['folder'], x['name']))
        
        return jsonify({'success': True, 'images': images})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/images/upload', methods=['POST'])
@login_required
def upload_image():
    """Upload a new image to img/ folder"""
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'error': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'success': False, 'error': f'Invalid file type. Allowed: {", ".join(ALLOWED_EXTENSIONS)}'}), 400
        
        # Get custom filename and subfolder from form
        custom_name = request.form.get('filename', '').strip()
        subfolder = request.form.get('subfolder', '').strip()
        
        # If no custom name, use original filename
        if not custom_name:
            custom_name = secure_filename(file.filename)
        else:
            # Add original extension if not provided
            original_ext = file.filename.rsplit('.', 1)[1].lower()
            if '.' not in custom_name:
                custom_name = f"{secure_filename(custom_name)}.{original_ext}"
            else:
                custom_name = secure_filename(custom_name)
        
        # Determine target directory
        if subfolder:
            target_dir = os.path.join(IMG_DIR, secure_filename(subfolder))
            os.makedirs(target_dir, exist_ok=True)
        else:
            target_dir = IMG_DIR
        
        # Full file path
        file_path = os.path.join(target_dir, custom_name)
        
        # Check if file already exists
        overwrite = request.form.get('overwrite', '').lower() == 'true'
        if os.path.exists(file_path) and not overwrite:
            return jsonify({
                'success': False, 
                'error': f'File "{custom_name}" already exists in {subfolder or "root"} folder',
                'exists': True
            }), 409
        
        # Save file (overwrite if allowed)
        file.save(file_path)
        
        # Return web path
        if subfolder:
            web_path = f'img/{subfolder}/{custom_name}'
        else:
            web_path = f'img/{custom_name}'
        
        return jsonify({
            'success': True, 
            'message': 'Image uploaded successfully',
            'path': web_path
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/images/check', methods=['POST'])
@login_required
def check_image_exists():
    """Check if an image filename already exists"""
    try:
        data = request.json
        filename = data.get('filename', '').strip()
        subfolder = data.get('subfolder', '').strip()
        
        if not filename:
            return jsonify({'exists': False})
        
        # Secure the filename
        filename = secure_filename(filename)
        
        # Determine target directory
        if subfolder:
            target_dir = os.path.join(IMG_DIR, secure_filename(subfolder))
        else:
            target_dir = IMG_DIR
        
        file_path = os.path.join(target_dir, filename)
        exists = os.path.exists(file_path)
        
        return jsonify({'exists': exists, 'filename': filename})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/images/folders', methods=['GET'])
@login_required
def get_images_by_folder():
    """Get all images organized by folder"""
    try:
        folders = {}
        
        # Helper function to get image info
        def get_image_info(filepath, relative_path):
            try:
                stat = os.stat(filepath)
                return {
                    'name': os.path.basename(filepath),
                    'path': relative_path.replace('\\', '/'),
                    'size': stat.st_size,
                    'modified': datetime.fromtimestamp(stat.st_mtime).isoformat()
                }
            except Exception as e:
                print(f"Error getting info for {filepath}: {e}")
                return None
        
        # Check if IMG_DIR exists
        if not os.path.exists(IMG_DIR):
            return jsonify({
                'success': True,
                'folders': {},
                'total_count': 0
            })
        
        # Get root level images
        root_images = []
        for item in os.listdir(IMG_DIR):
            item_path = os.path.join(IMG_DIR, item)
            if os.path.isfile(item_path) and item.lower().endswith(tuple(f'.{ext}' for ext in ALLOWED_EXTENSIONS)):
                relative_path = f'img/{item}'
                info = get_image_info(item_path, relative_path)
                if info:
                    root_images.append(info)
        
        if root_images:
            folders['root'] = root_images
        
        # Get images from subfolders
        for folder_name in os.listdir(IMG_DIR):
            folder_path = os.path.join(IMG_DIR, folder_name)
            if os.path.isdir(folder_path):
                folder_images = []
                
                # Walk through the subfolder
                for root, dirs, files in os.walk(folder_path):
                    for file in files:
                        if file.lower().endswith(tuple(f'.{ext}' for ext in ALLOWED_EXTENSIONS)):
                            file_path = os.path.join(root, file)
                            # Get relative path from IMG_DIR
                            rel_path = os.path.relpath(file_path, PARENT_DIR)
                            relative_path = rel_path.replace('\\', '/')
                            info = get_image_info(file_path, relative_path)
                            if info:
                                folder_images.append(info)
                
                if folder_images:
                    folders[folder_name] = folder_images
        
        # Sort images within each folder by name
        for folder in folders.values():
            folder.sort(key=lambda x: x['name'].lower())
        
        # Calculate total count
        total_count = sum(len(images) for images in folders.values())
        
        return jsonify({
            'success': True,
            'folders': folders,
            'total_count': total_count
        })
        
    except Exception as e:
        print(f"Error getting images by folder: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/images/delete', methods=['POST'])
@login_required
def delete_image():
    """Delete an image file"""
    try:
        data = request.json
        image_path = data.get('path', '').strip()
        
        if not image_path:
            return jsonify({'success': False, 'error': 'Image path is required'}), 400
        
        # Security: Ensure path is within img directory
        # Remove leading slash if present
        if image_path.startswith('/'):
            image_path = image_path[1:]
        
        # Construct full path
        full_path = os.path.join(PARENT_DIR, image_path)
        
        # Normalize paths and check if file is within IMG_DIR
        full_path = os.path.normpath(full_path)
        img_dir_norm = os.path.normpath(IMG_DIR)
        
        if not full_path.startswith(img_dir_norm):
            return jsonify({'success': False, 'error': 'Invalid image path'}), 403
        
        # Check if file exists
        if not os.path.exists(full_path):
            return jsonify({'success': False, 'error': 'Image not found'}), 404
        
        # Check if it's a file (not a directory)
        if not os.path.isfile(full_path):
            return jsonify({'success': False, 'error': 'Path is not a file'}), 400
        
        # Delete the file
        os.remove(full_path)
        
        return jsonify({
            'success': True,
            'message': f'Image deleted successfully'
        })
        
    except Exception as e:
        print(f"Error deleting image: {str(e)}")
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/backups/<section>', methods=['GET'])
@login_required
def get_backups(section):
    """Get list of backup files for a section"""
    try:
        # Map section names to file patterns
        section_files = {
            'portfolio': 'portfolio.json.backup.',
            'team': 'team.json.backup.',
            'about': 'about.json.backup.'
        }
        
        if section not in section_files:
            return jsonify({'error': 'Invalid section'}), 400
        
        # Get all backup files
        backup_pattern = section_files[section]
        backups = []
        
        for filename in os.listdir(JSON_DIR):
            if filename.startswith(backup_pattern):
                filepath = os.path.join(JSON_DIR, filename)
                stat = os.stat(filepath)
                
                # Extract timestamp from filename (format: *.backup.YYYYMMDD_HHMMSS)
                timestamp_str = filename.split('.')[-1]
                try:
                    # Parse timestamp: YYYYMMDD_HHMMSS
                    dt = datetime.strptime(timestamp_str, '%Y%m%d_%H%M%S')
                    timestamp = dt.isoformat()
                except:
                    timestamp = datetime.fromtimestamp(stat.st_mtime).isoformat()
                
                backups.append({
                    'filename': filename,
                    'timestamp': timestamp,
                    'size': stat.st_size
                })
        
        # Sort by timestamp, newest first
        backups.sort(key=lambda x: x['timestamp'], reverse=True)
        
        return jsonify(backups)
        
    except Exception as e:
        print(f"Error getting backups: {str(e)}")
        return jsonify({'error': str(e)}), 500

@app.route('/api/restore/<section>', methods=['POST'])
@login_required
def restore_backup(section):
    """Restore a backup version to temp file"""
    try:
        data = request.json
        filename = data.get('filename')
        
        if not filename:
            return jsonify({'error': 'Filename is required'}), 400
        
        # Map sections to temp files
        temp_files = {
            'portfolio': PORTFOLIO_TEMP_FILE,
            'team': TEAM_TEMP_FILE,
            'about': ABOUT_TEMP_FILE
        }
        
        if section not in temp_files:
            return jsonify({'error': 'Invalid section'}), 400
        
        # Secure the filename
        filename = secure_filename(filename)
        backup_path = os.path.join(JSON_DIR, filename)
        
        # Check if backup exists
        if not os.path.exists(backup_path):
            return jsonify({'error': 'Backup file not found'}), 404
        
        # Read backup content
        with open(backup_path, 'r', encoding='utf-8') as f:
            backup_content = json.load(f)
        
        # Write to temp file
        temp_file = temp_files[section]
        with open(temp_file, 'w', encoding='utf-8') as f:
            json.dump(backup_content, f, indent=2)
        
        return jsonify({
            'success': True,
            'message': f'Version restored successfully to draft. Click "Publish Changes" to make it live.'
        })
        
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid backup file format'}), 400
    except Exception as e:
        print(f"Error restoring backup: {str(e)}")
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    # Development server
    app.run(debug=True, host='0.0.0.0', port=5000)
