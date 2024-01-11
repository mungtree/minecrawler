from typing import Dict, Any
from flask import jsonify
import json
from enum import Enum
import time

class HeartbeatType():
    PING = 'PING'   # cause task changes
    INIT = 'INIT'   # initialize
    OK = 'OK'   # maintain connection 
    EXIT = 'EXIT'   # signal end / exit of scanner
    RESET = 'RESET' # cause remote scanner to reset itself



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
    params: Dict[str, Any]
    def __init__(self, type: TaskType, params: Dict[str, Any] = {}):
        self.type = type
        self.params = params

    @staticmethod
    def from_int(type_int: int, params: Dict[str, Any] = {}):
        return ScannerTask(TaskType(type_int), params=params)

    @staticmethod
    def masscan_task(duration: int):
        return ScannerTask(TaskType.MASSCAN, {'duration': duration})
    

    @property
    def as_dict(self):
        return {
            "type": self.type,
            "params": self.params
        }
    


class HeartbeatPost():
    complete: bool
    current_task: int
    previous_task: int
    timestamp: int
    type: str
    uuid: str
    task_info: str

    def __init__(self, type: str, complete: bool, current_task: int, timestamp: int, uuid: str, previous_task: int, task_info: str):
        self.type = type
        self.complete = complete
        self.current_task = current_task
        self.previous_task = previous_task
        self.timestamp = timestamp
        self.uuid = uuid
        self.task_info = task_info

    @property
    def as_jsonstr(self) -> str:
        res = json.dumps(
            {
                'type': self.type,
                'complete': self.complete,
                'current_task': self.current_task,
                'previous_task': self.previous_task,
                'timestamp': self.timestamp,
                'uuid': self.uuid,
                'task_info': self.task_info
            }
        )
        return res
    @property
    def as_json_response(self):
        return jsonify(
            {
                'type': self.type,
                'complete': self.complete,
                'current_task': self.current_task,
                'previous_task': self.previous_task,
                'timestamp': self.timestamp,
                'uuid': self.uuid,
                'task_info': self.task_info
            }
        )

class HeartbeatResponse():
    uuid: str
    timestamp: int
    task: ScannerTask | None
    type: str
    task_dict: Dict[str, Any]
    def __init__(self, uuid: str, type: str, timestamp: int = None, task: ScannerTask = None):
        self.uuid = uuid
        self.type = type

        if timestamp is None:
            timestamp = int(time.time())

        self.timestamp = timestamp
        self.task = task
        if task:
            self.task_dict = self.task.as_dict
        else:
            self.task_dict = None
    
    @property
    def as_json(self):

        res = jsonify(
            {
                'uuid': self.uuid,
                'type': self.type,
                'timestamp': self.timestamp,
                'task': self.task_dict
            }
        )
        return res
    

    @staticmethod
    def init_response(uuid: str):
        return HeartbeatResponse(uuid=uuid, type=HeartbeatType.INIT)
    
    @staticmethod
    def masscan_response(uuid: str, duration: int):
        return HeartbeatResponse(uuid=uuid, type=HeartbeatType.PING, task=ScannerTask)

    @staticmethod
    def ok_response(uuid: str):
        return HeartbeatResponse(uuid=uuid, type=HeartbeatType.OK) 
    
    @staticmethod
    def task_update_response(uuid: str, task: ScannerTask):
        return HeartbeatResponse(uuid=uuid, type=HeartbeatType.PING, task=ScannerTask)