from app.internal.helpers.guard import guard
from app.db import db
from app.db.mutations.util import commit
from ..schemas.IP import IP

def add_ip(ip: str):
    ipObj = IP(ip, 25565)
    db.session.add(ipObj)
    commit()
    return ipObj.as_json
