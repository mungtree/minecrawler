from typing import List
from flask import Blueprint
from app.db import mutations, queries
from app.internal.helpers.json_response import json_response
from app.middleware import apikey_auth, apikey_adminauth
from app.db.schemas.ApiKey import ApiKey
blueprint = Blueprint('apikey', __name__)

@blueprint.route('/apikey/create/<admin>')
@apikey_adminauth
def create_key(admin: str):
    adminv = False
    if admin.lower() == 'true':
        adminv = True
    key = mutations.ApiKeyMut.create_key(adminv)
    return json_response(
        {
            "key": key,
            "admin": adminv
        }
    )

@blueprint.route('/apikey/list')
@apikey_adminauth
def get_keys():
    keys: List[ApiKey] = queries.ApiKeyQuery.get_all_keys()
    return [k.as_json for k in keys]

    
