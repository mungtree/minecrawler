from app.internal.helpers.guard import guard
from ..schemas.ApiKey import ApiKey

def get_all_keys():
    res = ApiKey.query.all()
    for key in res:
        key: ApiKey
        print(f"ID: {key.id} - {key.apikey}")