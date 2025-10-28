import hmac, hashlib, os, json
from flask import request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from .models import db, User, Account, LedgerEntry

SECRET_HEADER = 'X-FLWL-SIGN'  # example header name for signature


def verify_signature(secret, payload_body, signature_header):
    # Example HMAC SHA256 verification
    computed = hmac.new(secret.encode(), payload_body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(computed, signature_header)


def register_routes(app):
    @app.route('/auth/login', methods=['POST'])
    def login():
        data = request.get_json() or {}
        phone = data.get('phone'); password = data.get('password')
        # Simplified: in prod, check hashed password
        user = User.query.filter_by(phone=phone).first()
        if not user:
            return jsonify({'msg':'invalid credentials'}), 401
        access = create_access_token(identity=phone)
        return jsonify({'access_token': access}), 200

    @app.route('/webhooks/payment-provider', methods=['POST'])
    def payment_webhook():
        # verify signature
        sig = request.headers.get(SECRET_HEADER, '')
        secret = os.getenv('PAYMENT_PROVIDER_SECRET', 'test')
        if not verify_signature(secret, request.data, sig):
            return jsonify({'error':'invalid signature'}), 400
        payload = request.get_json() or {}
        # process event (simplified)
        # Map virtual account to user, create ledger entries
        return jsonify({'status':'processed'}), 200

    @app.route('/health', methods=['GET'])
    def health():
        return jsonify({'status':'ok'}), 200
