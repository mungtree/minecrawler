from typing import List
import json
import copy
from sqlalchemy import BIGINT, TEXT, JSON
from app.db import db
from app.scanners.objects import HeartbeatPost, ScannerTask
from app.db import mutations

class ScannerModel(db.Model):
    __tablename__ = 'Scanners'
    
    uuid = db.Column(db.String(40), nullable=False, primary_key=True)
    last_ping = db.Column(BIGINT, nullable=True)
    complete = db.Column(db.Boolean)
    current_task = db.Column(db.Integer, default=0)
    previous_task = db.Column(db.Integer, default=0)
    task_info = db.Column(TEXT, nullable=True, default='N/A')
    routine = db.Column(JSON, nullable=True, default=None)
    routine_idx = db.Column(db.Integer, default=-1)


    def __init__(self, uuid: str, last_ping: int, complete: bool, 
                 current_task: int, previous_task: int, task_info: str = 'N/A', 
                 routine: str = None, routine_idx: int = 0):        
        self.uuid = uuid
        self.last_ping = last_ping
        self.complete = complete
        self.current_task = current_task
        self.previous_task = previous_task
        self.task_info = task_info
        self.routine = routine
        self.routine_idx = routine_idx
    
    @staticmethod
    def from_heartbeat_post(hb_post: HeartbeatPost):
        return ScannerModel(hb_post.uuid, hb_post.timestamp,
                   hb_post.complete, hb_post.current_task,
                   hb_post.previous_task, hb_post.task_info)
    
    @property
    def as_dict(self):
        data = copy.deepcopy(self.__dict__)
        try:
            data.pop('_sa_instance_state')
        except:
            pass
        return data

    # TODO: Parses routine into a task array 
    def get_routine_arr(self) -> List[ScannerTask]:
        if self.routine is None:
            return []
        routine_json = json.loads(self.routine)
        print(routine_json)
        return routine_json

    # Modifies scanner controlled properties
    def merge_from_hb(self, hb: HeartbeatPost):
        self.previous_task = hb.previous_task
        self.current_task = hb.current_task
        self.complete = hb.complete
        self.task_info = hb.task_info
        self.last_ping = hb.timestamp
        mutations.ScannerObj.add_scanner_obj(self)
