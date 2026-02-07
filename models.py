from __init__ import db
from flask_login import UserMixin
from datetime import datetime
import re

class User(db.Model, UserMixin):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(200), nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    contacts = db.relationship('Contact', backref='owner', lazy=True)
    
    @property
    def is_authenticated(self):
        return True
    
    @property
    def is_anonymous(self):
        return False
    
    def get_id(self):
        return str(self.id)
    
    def validate_email(self):
        """Valide le format de l'email"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, self.email) is not None
    
    def __repr__(self):
        return f'User(id={self.id}, nom={self.nom}, email={self.email})'


class Contact(db.Model):
    __tablename__ = 'contacts'
    
    id = db.Column(db.Integer, primary_key=True)
    nom = db.Column(db.String(150), nullable=False)
    email = db.Column(db.String(150))
    telephone = db.Column(db.String(20), nullable=False)
    category = db.Column(db.String(50), default='personal')  # personal, work, family
    
    # Contrainte unique : un utilisateur ne peut pas avoir deux contacts avec le même nom
    __table_args__ = (
        db.UniqueConstraint('user_id', 'nom', name='unique_contact_per_user'),
    )
    
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    
    @property
    def formatted_phone(self):
        """Formate le numéro de téléphone pour l'affichage"""
        phone = self.telephone.replace(' ', '').replace('-', '').replace('.', '')
        if len(phone) == 10:
            return f'{phone[:2]} {phone[2:4]} {phone[4:6]} {phone[6:8]} {phone[8:]}'
        return phone
    
    def validate_phone(self):
        """Valide le format du téléphone"""
        # Supprime tous les caractères non numériques
        digits = ''.join(filter(str.isdigit, self.telephone))
        return len(digits) >= 8 and len(digits) <= 15


# Fonction utilitaire pour créer les tables
def init_db():
    """Initialise la base de données"""
    db.create_all()
    print("Tables créées avec succès.")


