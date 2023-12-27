import json
import copy
from sqlalchemy.dialects.postgresql import TEXT
from ..base import db

class IP(db.Model):
    __tablename__ = 'ServerStatus'
    # pylint: disable=E1101
    IP = db.Column(db.String(20), nullable=False, unique=True, primary_key=True)
    Port = db.Column(db.Integer, nullable=False, primary_key=True)
    Version = db.Column(TEXT, nullable=False, unique=False)
    PlayerActive = db.Column(db.Integer, nullable=False)
    UpCount = db.Column(db.Integer, nullable=True)
    Whitelisted = db.Column(db.Boolean, nullable=True, default=None)

    def __init__(
        self,
        IP: str,
        Port: int = 25565,
        Version: str = 'N/A',
        PlayerActive: int = 0,
        UpCount: int = 1,
        Whitelisted: bool | None = None
    ):
        self.IP = IP
        self.Port = Port
        self.Version = Version
        self.PlayerActive = PlayerActive
        self.UpCount = UpCount
        self.Whitelisted = Whitelisted

    def as_dict(self):
        data = copy.deepcopy(self.__dict__)
        try:
            data.pop('_sa_instance_state')
        except:
            pass
        return data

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
