from functools import wraps
from flask import request, jsonify
import logging

logger = logging.getLogger(__name__)

# NO importar user_tokens aquí - lo pasaremos como parámetro
def require_auth(user_tokens_storage):
    """Decorador para verificar autenticación"""
    def decorator(f):
        @wraps(f)
        def decorated_function(*args, **kwargs):
            user_state = request.args.get('state') or (request.json and request.json.get('state'))
            
            if not user_state or user_state not in user_tokens_storage:
                return jsonify({'error': 'No autenticado'}), 401
            
            if not user_tokens_storage[user_state]:
                return jsonify({'error': 'Token inválido'}), 401
                
            return f(*args, **kwargs)
        return decorated_function
    return decorator