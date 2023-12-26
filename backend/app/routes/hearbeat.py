from typing import List
from flask import Blueprint, request, json, jsonify
from app.db import mutations, queries, schemas
from app.db.schemas.IP import IP
from app.middleware.auth import apikey_auth

blueprint = Blueprint('heartbeat', __name__)
@blueprint.route('/heartbeat', methods=['GET'])
@apikey_auth(1)
def heartbeat_default():
    # Query Parameters: apikey
    # Query Body:
    #   Available, UUID, Timestamp
    data = request.json


