import os
from dotenv import load_dotenv

load_dotenv(os.path.join(os.path.dirname(__file__), '.env'))

os.environ.setdefault('DATABASE_URL', 'sqlite:////var/www/loftdc/loftdc.db')

from app import create_app
application = create_app()
