from typing import List
from flask import Blueprint
from app.db import mutations, queries
from app.internal.helpers.json_response import json_response
from app.middleware.auth import apikey_auth
from app.db.schemas.ApiKey import ApiKeyInstance
blueprint = Blueprint('apikey', __name__)

@blueprint.route('/apikey/create/<admin>')
@apikey_auth(3)
def create_key(admin: int):
    key = mutations.ApiKeyMut.create_key(admin)
    return json_response(
        {
            "key": key,
            "admin": admin
        }
    )

@blueprint.route('/apikey/list')
@apikey_auth(2)
def get_keys():
    keys: List[ApiKeyInstance] = queries.ApiKeyQuery.get_all_keys()
    return [k.as_json for k in keys]

    
