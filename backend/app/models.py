from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

def init_db(app):
    db.init_app(app)
    with app.app_context():
        db.create_all()

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    phone = db.Column(db.String(32), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)
    kyc_status = db.Column(db.String(32), default='none')
    balance = db.Column(db.Numeric(18,2), default=0.00)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Account(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    account_type = db.Column(db.String(32), default='wallet')
    currency = db.Column(db.String(8), default='NGN')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class LedgerEntry(db.Model):
    id = db.Column(db.BigInteger, primary_key=True)
    account_id = db.Column(db.Integer, db.ForeignKey('account.id'))
    entry_type = db.Column(db.String(16), nullable=False) # credit/debit
    amount = db.Column(db.Numeric(18,2), nullable=False)
    currency = db.Column(db.String(8), default='NGN')
    reference = db.Column(db.String(128))
    metadata = db.Column(db.JSON)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
