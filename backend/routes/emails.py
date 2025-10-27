from flask import Blueprint, request, jsonify, send_file
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
import zipfile
import io
import re
import logging
from datetime import datetime

email_routes = Blueprint('email_routes', __name__)
logger = logging.getLogger(__name__)

# Importar tokens del auth
from routes.auth import user_tokens
from utils.decorators import require_auth

def get_gmail_service(access_token):
    credentials = Credentials(token=access_token)
    return build('gmail', 'v1', credentials=credentials)

@email_routes.route('/search', methods=['POST'])
@require_auth(user_tokens)
def search_emails():
    try:
        data = request.json or {}
        search_term = data.get('search', '')
        user_state = data.get('state')
        
        access_token = user_tokens[user_state]
        service = get_gmail_service(access_token)
        
        keywords = ["factura", "invoice", "recibo", "comprobante"]
        base_query = " OR ".join(keywords)
        query = f"({base_query}) {search_term}" if search_term else base_query
        
        results = service.users().messages().list(userId='me', q=query, maxResults=20).execute()
        messages = results.get('messages', [])
        emails_found = []
        
        for msg in messages:
            try:
                message = service.users().messages().get(
                    userId='me', id=msg['id'], format='metadata',
                    metadataHeaders=['Subject', 'From', 'Date']
                ).execute()
                
                headers = {h['name']: h['value'] for h in message.get('payload', {}).get('headers', [])}
                emails_found.append({
                    'id': msg['id'],
                    'subject': headers.get('Subject', 'Sin asunto'),
                    'from': headers.get('From', 'Desconocido'),
                    'date': headers.get('Date', '')[:10],
                    'snippet': message.get('snippet', '')[:100] + '...'
                })
            except Exception as e:
                continue
        
        return jsonify({
            'success': True,
            'emails': emails_found,
            'total': len(emails_found),
            'searchTerm': search_term
        })
        
    except Exception as e:
        logger.error(f"❌ Error búsqueda: {str(e)}")
        return jsonify({'error': 'Error buscando emails'}), 500

@email_routes.route('/download-batch', methods=['POST'])
@require_auth(user_tokens)
def download_batch():
    try:
        data = request.json or {}
        selected_emails = data.get('emails', [])
        user_state = data.get('state')
        
        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, 'w', zipfile.ZIP_DEFLATED) as zip_file:
            for email in selected_emails:
                content = f"""Factura: {email.get('subject', 'N/A')}
De: {email.get('from', 'N/A')}
Fecha: {email.get('date', 'N/A')}
ID: {email.get('id', 'N/A')}
"""
                safe_filename = re.sub(r'[^\w\-_.]', '_', f"factura_{email.get('id', 'unknown')}.txt")
                zip_file.writestr(safe_filename, content)
        
        zip_buffer.seek(0)
        return send_file(
            zip_buffer,
            as_attachment=True,
            download_name=f'facturas_{datetime.now().strftime("%Y%m%d_%H%M")}.zip',
            mimetype='application/zip'
        )
        
    except Exception as e:
        logger.error(f"❌ Error descarga: {str(e)}")
        return jsonify({'error': 'Error generando ZIP'}), 500