from flask import Blueprint, jsonify
from datetime import datetime
import os
import sys

health_bp = Blueprint('health', __name__)

@health_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint for monitoring and load balancers"""
    try:
        # Basic health checks
        health_status = {
            'status': 'healthy',
            'timestamp': datetime.utcnow().isoformat(),
            'version': '1.0.0',
            'service': 'ReadmeMagic API',
            'python_version': sys.version,
            'environment': os.getenv('FLASK_ENV', 'development')
        }
        
        # Check if OpenAI API key is configured
        openai_key = os.getenv('OPENAI_API_KEY')
        health_status['ai_enabled'] = bool(openai_key and openai_key != 'your_openai_api_key_here')
        
        return jsonify(health_status), 200
        
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'timestamp': datetime.utcnow().isoformat(),
            'error': str(e)
        }), 500

@health_bp.route('/ready', methods=['GET'])
def readiness_check():
    """Readiness check for Kubernetes deployments"""
    try:
        # Check if all required services are ready
        checks = {
            'database': True,  # Add actual database check if needed
            'ai_service': bool(os.getenv('OPENAI_API_KEY')),
            'static_files': os.path.exists(os.path.join(os.path.dirname(__file__), '..', 'static', 'index.html'))
        }
        
        all_ready = all(checks.values())
        
        return jsonify({
            'ready': all_ready,
            'checks': checks,
            'timestamp': datetime.utcnow().isoformat()
        }), 200 if all_ready else 503
        
    except Exception as e:
        return jsonify({
            'ready': False,
            'error': str(e),
            'timestamp': datetime.utcnow().isoformat()
        }), 503

