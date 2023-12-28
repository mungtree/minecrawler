import copy
from typing import List, Dict, Any
from enum import Enum


class HeartbeatType():
    PING = 'PING'
    INIT = 'INIT'
    EXIT = 'EXIT'
    RESET = 'RESET'
    OK = 'OK'
    

class TaskInterface():
    def start(args: List[str]):
        pass

    def stop(args: Dict[str, Any]):
        """ Will be used to cause a 'exit' from this task """
        pass

    def heartbeat() -> str:
        """ Task can return information to the heartbeat handler
            and be used to poll the task
        """
        pass

    def is_complete() -> bool:
        """ Is this task complete? """
        pass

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
    @property
    def as_json(self):
        return {
            "Type": self.type,
            "Params": self.params
        }
    def __deepcopy__(self):
        return ScannerTask(self.type, copy.deepcopy(self.params))
        

