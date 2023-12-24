from ..base import db
import uuid

def generate_key():
    id = uuid.uuid4()  
    return str(id)


class ApiKey(db.Model):
    __tablename__ = 'ApiKeys'
    id = db.Column(db.Integer, 
                   autoincrement=True, primary_key=True, 
                   nullable=False, unique=True)
    apikey = db.Column(db.String(37), unique=True, nullable=False)
    admin = db.Column(db.Boolean, nullable=False, default=False)
    
    def __init__(self, apikey: str = None, admin: bool = False):
        if apikey is None:
            apikey = generate_key()
        self.apikey = apikey
        self.admin = admin

    @property
    def as_json(self):
        return {
            "id": self.id,
            "apikey": self.apikey,
            "admin": self.admin
        }
    def __repr__(self) -> str:
        return repr(f"[{self.id}]-self.apikey")
    