# Passenger WSGI configuration for cPanel Python app
import sys
import os

# Add your application directory to the Python path
INTERP = "/home/YOUR_CPANEL_USERNAME/virtualenv/admin/3.9/bin/python3"
if sys.executable != INTERP:
    os.execl(INTERP, INTERP, *sys.argv)

sys.path.insert(0, os.path.dirname(__file__))

from app import app as application
