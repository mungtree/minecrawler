import json
from sqlalchemy.dialects.postgresql import TEXT
from ..base import db

class IP(db.Model):
    __tablename__ = 'ServerStatus'
    # pylint: disable=E1101
    IP = db.Column(TEXT, nullable=False, unique=True, primary_key=True)
    Port = db.Column(db.Integer, nullable=False, primary_key=True)
    Version = db.Column(TEXT, nullable=False, unique=True)
    PlayerActive = db.Column(db.Integer, nullable=False)
    UpCount = db.Column(db.Integer, nullable=True)
    Whitelisted = db.Column(db.Boolean, nullable=False, default=False)

    def __init__(
        self,
        IP=None,
        Port=None,
        Version=None,
        PlayerActive=None,
        UpCount=None,
        Whitelisted=False
    ):
        self.IP = IP
        self.Port = Port
        self.Version = Version
        self.PlayerActive = PlayerActive
        self.UpCount = UpCount
        self.Whitelisted = Whitelisted

    @property
    def as_json(self):
        return {
            "IP": self.IP,
            "Port": self.Port,
            "Version": self.Version,
            "PlayerActive": self.PlayerActive,
            "UpCount": self.UpCount,
            "Whitelisted": self.Whitelisted
        }
