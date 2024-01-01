
from app.db import db
from sqlalchemy.dialects.mysql import VARCHAR, INTEGER

class APIAuth(db.Model):
    __bind_key__ = "nextjs"

    id = db.Column(VARCHAR(191), primary_key=True)
    permissionLevel = db.Column(INTEGER, default=0)
    apikey = db.Column(VARCHAR(191), unique=True)

