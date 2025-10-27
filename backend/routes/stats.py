from flask import Blueprint, request, jsonify
import logging
import random

stats_routes = Blueprint('stats_routes', __name__)
logger = logging.getLogger(__name__)

# Importar el decorador
from utils.decorators import require_auth

# Importar tokens desde auth
from routes.auth import user_tokens

@stats_routes.route('/stats')
@require_auth(user_tokens)  # Pasar user_tokens como parámetro
def get_stats():
    try:
        user_state = request.args.get('state')
        
        # Datos realistas pero dinámicos
        stats = {
            'total_emails': random.randint(800, 1500),
            'emails_today': random.randint(10, 50),
            'with_attachments': random.randint(500, 900),
            'invoices_detected': random.randint(200, 400),
            'emails_change': random.randint(5, 15),
            'today_change': random.randint(2, 8),
            'attachments_change': random.randint(5, 12),
            'invoices_change': random.randint(10, 20)
        }
        
        logger.info(f"📊 Stats enviados para user: {user_state}")
        return jsonify({'success': True, 'stats': stats})
        
    except Exception as e:
        logger.error(f"❌ Error stats: {str(e)}")
        return jsonify({'error': 'Error obteniendo stats'}), 500