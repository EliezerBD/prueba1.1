from flask import Blueprint, request, jsonify, redirect
from google_auth_oauthlib.flow import Flow
import os
import logging

auth_routes = Blueprint('auth_routes', __name__)
logger = logging.getLogger(__name__)

# Configuración
CLIENT_ID = os.getenv('CLIENT_ID')
CLIENT_SECRET = os.getenv('CLIENT_SECRET')
REDIRECT_URI = 'http://localhost:5000/auth/callback'

# Almacenamiento en memoria
user_tokens = {}

def create_flow():
    return Flow.from_client_config(
        {
            "web": {
                "client_id": CLIENT_ID,
                "client_secret": CLIENT_SECRET,
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token"
            }
        },
        scopes=['https://www.googleapis.com/auth/gmail.readonly'],
        redirect_uri=REDIRECT_URI
    )

@auth_routes.route('/auth/google', methods=['GET'])
def google_auth():
    try:
        flow = create_flow()
        auth_url, state = flow.authorization_url(prompt='consent')
        user_tokens[state] = None
        logger.info(f"🔐 Autenticación iniciada: {state}")
        return jsonify({'authUrl': auth_url, 'state': state})
    except Exception as e:
        logger.error(f"❌ Error auth: {str(e)}")
        return jsonify({'error': 'Error en autenticación'}), 500

@auth_routes.route('/auth/callback', methods=['GET'])
def google_callback():
    try:
        code = request.args.get('code')
        state = request.args.get('state')
        
        if not code or not state:
            return redirect('http://localhost:5000/#auth_error')
        
        flow = create_flow()
        flow.fetch_token(code=code)
        credentials = flow.credentials
        
        user_tokens[state] = credentials.token
        logger.info(f"✅ Auth exitosa: {state}")
        return redirect('http://localhost:5000/#auth_success')
        
    except Exception as e:
        logger.error(f"❌ Error callback: {str(e)}")
        return redirect('http://localhost:5000/#auth_error')