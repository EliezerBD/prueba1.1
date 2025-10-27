from flask import Flask, send_from_directory
from flask_cors import CORS
from dotenv import load_dotenv
import os
import logging

# ==================== CONFIGURACIÓN ====================
load_dotenv('.env')
app = Flask(__name__)
CORS(app)

# Configuración
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

CLIENT_ID = os.getenv('CLIENT_ID')
CLIENT_SECRET = os.getenv('CLIENT_SECRET')

# ==================== IMPORTAR RUTAS ====================
from routes.auth import auth_routes
from routes.emails import email_routes
from routes.stats import stats_routes

# ==================== REGISTRAR RUTAS ====================
app.register_blueprint(auth_routes)
app.register_blueprint(email_routes)
app.register_blueprint(stats_routes)

# ==================== RUTAS ESTÁTICAS ====================
@app.route('/')
def serve_downloader():
    return send_from_directory('../frontend/downloader', 'index.html')

@app.route('/dashboard')
def serve_dashboard():
    return send_from_directory('../frontend/dashboard', 'dashboard.html')

@app.route('/<path:filename>')
def serve_static_files(filename):
    """Sirve archivos estáticos"""
    if filename.startswith('dashboard'):
        return send_from_directory('../frontend/dashboard', filename.replace('dashboard/', '', 1))
    elif filename.startswith('frontend/'):
        clean_filename = filename.replace('frontend/', '', 1)
        return send_from_directory('../frontend', clean_filename)
    else:
        return send_from_directory('../frontend/downloader', filename)

# ==================== HEALTH CHECK ====================
@app.route('/api/health')
def health_check():
    from datetime import datetime
    return {
        'status': 'ok',
        'timestamp': datetime.now().isoformat(),
        'message': '✅ Backend funcionando correctamente'
    }

# ==================== MANEJO DE ERRORES ====================
@app.errorhandler(404)
def not_found(error):
    return {'error': 'Endpoint no encontrado'}, 404

@app.errorhandler(500)
def internal_error(error):
    logger.error(f"❌ Error interno: {str(error)}")
    return {'error': 'Error interno del servidor'}, 500

# ==================== INICIO ====================
if __name__ == '__main__':
    print("\n" + "="*50)
    print("🚀 BACKEND INICIADO - localhost:5000")
    print("="*50)
    app.run(host='0.0.0.0', port=5000, debug=False)