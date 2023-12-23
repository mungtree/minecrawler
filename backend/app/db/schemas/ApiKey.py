from ..base import db
import uuid

def generate_key():
    id = str(uuid.uuid4())
    return id


class ApiKey(db.Model):
    __tablename__ = 'ApiKeys'
    id = db.Column(db.Integer, 
                   autoincrement=True, primary_key=True, 
                   nullable=False, unique=True)
    apikey = db.Column(db.String(37), unique=True, nullable=False)
    admin = db.Column(db.Boolean, nullable=False, default=False)
    
    def __init__(self, apikey: str = generate_key(), admin: bool = False):
        self.apikey = apikey
        self.admin = False

