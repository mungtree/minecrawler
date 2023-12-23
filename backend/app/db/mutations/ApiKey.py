from ..base import db
from ..schemas.ApiKey import ApiKey
from .util import commit

def create_key(admin: bool) -> str:
    keyObj = ApiKey(admin=admin)
    db.session.add(keyObj)
    commit()
    return keyObj.apikey



