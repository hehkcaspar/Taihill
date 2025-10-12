# Passenger WSGI configuration for cPanel Python app
import sys
import os

# IMPORTANT: Update this path to match your cPanel username and Python version
# To find the correct path:
# 1. In cPanel, go to "Setup Python App"
# 2. Note the Python version you selected (e.g., 3.9, 3.10, 3.11)
# 3. Replace YOUR_CPANEL_USERNAME with your actual cPanel username
# Example: INTERP = "/home/taihillvc/virtualenv/public_html_admin/3.9/bin/python3"
INTERP = "/home/YOUR_CPANEL_USERNAME/virtualenv/public_html_admin/3.9/bin/python3"

# Ensure we're using the virtual environment Python interpreter
if sys.executable != INTERP:
    os.execl(INTERP, INTERP, *sys.argv)

# Add the application directory to Python path
app_dir = os.path.dirname(__file__)
sys.path.insert(0, app_dir)

# Set production mode environment variable
os.environ['PRODUCTION_MODE'] = '1'

# Import Flask application
from app import app as application
