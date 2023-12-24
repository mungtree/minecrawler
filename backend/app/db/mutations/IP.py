from app.internal.helpers.guard import guard
from app.db import db
from .util import commit
from ..schemas.IP import IP

def add_ip_obj(ip: IP):
    db.session.add(ip)
    commit()
    return ip.as_json


def add_ip(ip: str, port:int=25565, version:str='N/A', players_active:int = 0):
    ipObj = IP(ip=ip, Port=port, Version=version, PlayerActive=players_active, UpCount=1)
    db.session.add(ipObj)
    commit()
    return ipObj.as_json
