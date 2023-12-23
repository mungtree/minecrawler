from typing import List
from app.internal.helpers.guard import guard
from ..schemas.ApiKey import ApiKey

def get_all_keys() -> List[ApiKey]:
    res = ApiKey.query.all()
    return res