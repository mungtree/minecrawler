from typing import List
from app.internal.helpers.guard import guard
from ..schemas.ApiAuth import APIAuth, APIAuthInstance
from app.db import db

def get_all_keys() -> List[APIAuthInstance]:
    MAX_KEYS = 100
    res = APIAuth.query.limit(MAX_KEYS).all()
    return [r.as_instance for r in res]