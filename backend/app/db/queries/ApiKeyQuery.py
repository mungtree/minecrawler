from typing import List
from app.internal.helpers.guard import guard
from ..schemas.ApiKey import ApiKey, ApiKeyInstance
from app.db import db

def get_all_keys() -> List[ApiKeyInstance]:
    MAX_KEYS = 100
    res = ApiKey.query.limit(MAX_KEYS).all()
    return [r.as_instance for r in res]

def get_key(keyuuid: str) -> ApiKeyInstance:
    try:
        key = db.session.query(ApiKey).filter(ApiKey.apikey == keyuuid).one()
        return key.as_instance
    except:
        return None