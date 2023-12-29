from typing import List
from flask import Blueprint, request, json, jsonify
from app.db import mutations, queries, schemas
from app.db.schemas.Scanner import ScannerModel
from app.middleware.auth import apikey_auth
from app.scanners.objects import HeartbeatPost
from app.scanners.scanners import ScannerManager


blueprint = Blueprint('heartbeat', __name__)
@blueprint.route('/heartbeat', methods=['POST'])
@apikey_auth(1)
def heartbeat_default():
    # Query Parameters: apikey
    # Query Body: HeartbeatPost
    data = request.json
    hbpost = HeartbeatPost(**data)
    
    return ScannerManager.onHeartbeat(hbpost).as_json

