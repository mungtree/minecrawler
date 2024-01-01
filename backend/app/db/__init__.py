from .base import db as db
from . import mutations
from . import queries
from .schemas import ApiKey, IP, Scanner

def include_object(object, name, type_, reflected, compare_to):
    if type_ == "table" and reflected and compare_to is None:
        return False
    else:
        return True
