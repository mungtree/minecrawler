from typing import List
from app.internal.helpers.guard import guard
from app.db.schemas.Scanner import ScannerModel
from app.db import db

def get_scanner(uuid: str) -> ScannerModel | None:
    try:
        scanner = db.session.query(ScannerModel).filter(ScannerModel.uuid == uuid).one()
        return scanner
    except:
        return None
    