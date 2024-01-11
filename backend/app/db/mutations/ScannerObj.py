
from typing import List
from sqlalchemy.dialects.mysql import insert
from app.internal.helpers.guard import guard
from app.db import db
from .util import commit
from ..schemas.Scanner import ScannerModel

def add_scanner_obj(scanner_obj: ScannerModel):
    # db.session.merge(scanner_obj)
    scanner_dict = scanner_obj.as_dict
    stmt = insert(ScannerModel).values([scanner_dict])
    stmt = stmt.on_duplicate_key_update(scanner_dict)
    db.session.execute(statement=stmt)
    commit()

def clear_scanner_objs():
    num_deleted = ScannerModel.query.delete()
    db.session.commit()
    print(f'Cleared {num_deleted} scanner objects.')
