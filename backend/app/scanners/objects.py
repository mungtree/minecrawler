from typing import Dict, Any
from flask import jsonify
from enum import Enum
import time


class TaskType(Enum):
    EXIT = -1
    IDLE = 0
    MASSCAN = 1
    MCFINDER = 2
    DBUPDATE = 3
    BOTJOIN = 4
    REFIND = 5




class ScannerTask():
    type: TaskType
    params: Dict[str]
    def __init__(self, type: TaskType, params: Dict[str] = {}):
        self.type = type
        self.params = params

    @property
    def as_dict(self):
        return {
            "type": self.type,
            "params": self.params
        }
    


class HeartbeatPost():
    complete: bool
    curr_task: int
    prev_task: int
    timestamp: int
    uuid: str
    def __init__(self, complete: bool, curr_task: int, timestamp: int, uuid: str, prev_task: int):
        self.complete = complete
        self.curr_task = curr_task
        self.prev_task = prev_task
        self.timestamp = timestamp
        self.uuid = uuid

    @property
    def as_jsonstr(self):
        res = jsonify(
            {
                'complete': self.complete,
                'curr_task': self.curr_task,
                'prev_task': self.prev_task,
                'timestamp': self.timestamp,
                'uuid': self.uuid
            }
        )
        return res

class HeartbeatResponse():
    uuid: str
    timestamp: int
    task: ScannerTask | None
    task_dict: Dict[str, Any]
    def __init__(self, uuid: str, timestamp: int = None, task: ScannerTask = None):
        self.uuid = uuid
        
        if timestamp is None:
            timestamp = time.time()

        self.timestamp = timestamp
        self.task = task
        if task:
            self.task_dict = self.task.as_dict
        else:
            self.task_dict = None
    
    @property
    def as_jsonstr(self):

        res = jsonify(
            {
                'uuid': self.uuid,
                'timestamp': self.timestamp,
                'task': self.task_dict
            }
        )
        return res