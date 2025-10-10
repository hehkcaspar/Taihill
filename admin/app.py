#!/usr/bin/env python3
"""
Taihill Admin Backend - Flask Application
Simple admin panel to edit portfolio.json and team.json
"""

from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_cors import CORS
import json
import os
from datetime import datetime
from functools import wraps

app = Flask(__name__)
app.secret_key = 'change-this-to-a-random-secret-key-in-production'  # IMPORTANT: Change this!
CORS(app)

# Configuration
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PARENT_DIR = os.path.dirname(BASE_DIR)
JSON_DIR = os.path.join(PARENT_DIR, 'json')
PORTFOLIO_FILE = os.path.join(JSON_DIR, 'portfolio.json')
TEAM_FILE = os.path.join(JSON_DIR, 'team.json')

# Simple authentication - CHANGE THESE CREDENTIALS!
ADMIN_USERNAME = 'admin'
ADMIN_PASSWORD = 'taihill2025'  # CHANGE THIS!

def login_required(f):
    """Decorator to require login for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'logged_in' not in session:
            return jsonify({'error': 'Authentication required'}), 401
        return f(*args, **kwargs)
    return decorated_function

@app.route('/')
def index():
    """Main admin page"""
    if 'logged_in' not in session:
        return redirect(url_for('login_page'))
    return render_template('admin.html')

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
    """Get portfolio data"""
    try:
        with open(PORTFOLIO_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return jsonify({'success': True, 'data': data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/portfolio', methods=['POST'])
@login_required
def update_portfolio():
    """Update portfolio data"""
    try:
        data = request.get_json()
        
        # Backup current file
        backup_file = f"{PORTFOLIO_FILE}.backup.{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        with open(PORTFOLIO_FILE, 'r', encoding='utf-8') as f:
            backup_data = f.read()
        with open(backup_file, 'w', encoding='utf-8') as f:
            f.write(backup_data)
        
        # Write new data
        with open(PORTFOLIO_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        return jsonify({'success': True, 'message': 'Portfolio updated successfully'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/team', methods=['GET'])
@login_required
def get_team():
    """Get team data"""
    try:
        with open(TEAM_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return jsonify({'success': True, 'data': data})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/team', methods=['POST'])
@login_required
def update_team():
    """Update team data"""
    try:
        data = request.get_json()
        
        # Backup current file
        backup_file = f"{TEAM_FILE}.backup.{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        with open(TEAM_FILE, 'r', encoding='utf-8') as f:
            backup_data = f.read()
        with open(backup_file, 'w', encoding='utf-8') as f:
            f.write(backup_data)
        
        # Write new data
        with open(TEAM_FILE, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        
        return jsonify({'success': True, 'message': 'Team updated successfully'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'ok', 'message': 'Taihill Admin API is running'})

if __name__ == '__main__':
    # Development server
    app.run(debug=True, host='0.0.0.0', port=5000)
