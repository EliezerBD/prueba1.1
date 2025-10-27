import os
from dotenv import load_dotenv

load_dotenv('.env')

class Config:
    CLIENT_ID = os.getenv('CLIENT_ID')
    CLIENT_SECRET = os.getenv('CLIENT_SECRET')
    REDIRECT_URI = 'http://localhost:5000/auth/callback'
    FRONTEND_BASE_URL = 'http://localhost:5000'