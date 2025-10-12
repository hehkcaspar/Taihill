import sys
import os


# Add the application directory to Python path
app_dir = os.path.dirname(__file__)
sys.path.insert(0, app_dir)

# Set production mode environment variable
os.environ['PRODUCTION_MODE'] = '1'

# Import Flask application
from app import app as application