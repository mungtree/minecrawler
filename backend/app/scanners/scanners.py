from datetime import datetime
from enum import Enum
from typing import List
import time


class TaskType():
    EXIT = -1
    PAUSE = 0
    MASSCAN = 1
    MCFINDER = 2
    DBUPDATE = 3
    BOTJOIN = 4
    REFIND = 5

class ScannerTask():
    type: TaskType
    params: List[str]
    def __init__(self, type: TaskType, params: List[str] = []):
        self.type = type
    def get_task_type(self) -> TaskType:
        return self.type
    @property
    def as_json(self):
        return {
            "Type": self.type,
            "Params": self.params
        }
    
class HeartbeatResponse():
    """
    {
        'uuid': uuid....,
        'timestamp': 129490128
        'task': {
            ....
        },
    }
    """
    uuid: str
    task: ScannerTask
    timestamp: int

    def __init__(self, uuid: str, timestamp: int | None, task: ScannerTask):
        self.uuid = uuid
        self.task = task
        if timestamp is None:
            timestamp = int(time.time())
        self.timestamp = timestamp
        
    @property
    def as_json(self):
        return {
            "uuid": self.uuid,
            "timestamp": self.timestamp,
            "task": self.task.as_json
        }


class Scanner():
    uuid: str
    last_ping: datetime
    complete: bool
    current_task: ScannerTask
    previous_task: ScannerTask

    def __init__(self, uuid: str, timestamp: int):
        self.uuid = uuid
        self.last_ping = datetime.fromtimestamp(timestamp)
        self.complete = True
        self.current_task = None
        self.previous_task = None


    def heartbeat_get(self):
        
        # If completed update current task to previous task
        # Otherwise, just continue onwards
        pass


    def heartbeat_reply(self, timestamp: int) -> str:
        """ Return JSON string to reply to the heartbeat """
        self.last_ping = datetime.fromtimestamp(timestamp)
        # Can either keep resending task even if not complete
        # Can send task if complete is false

    # Set this scanner's task
    def set_task(self, task: ScannerTask) -> bool:
        if (self.complete == False):
            return False
        if self.current_task is not None:
            self.previous_task = self.current_task
        self.current_task = task



class ScannerManager():
    def __init__():
        pass

    def onHeartbeat():
        """
            {
                uuid
                timestamp
                completed
            }
        """
        pass