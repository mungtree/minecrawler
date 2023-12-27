from datetime import datetime
from enum import Enum
from typing import List
import time
from app.scanners.objects import ScannerTask, TaskType, HeartbeatResponse, HeartbeatPost


class Scanner():
    uuid: str
    last_ping: datetime
    complete: bool
    current_task: ScannerTask
    previous_task: ScannerTask

    def __init__(self, uuid: str, last_ping: int | None = None):
        self.uuid = uuid
        
        if last_ping is None:
            last_ping = time.time()

        self.last_ping = last_ping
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