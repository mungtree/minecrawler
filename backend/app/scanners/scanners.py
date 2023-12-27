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

    def __init__(self, uuid: str, current_task: ScannerTask, previous_task: ScannerTask, last_ping: int | None = None):
        self.uuid = uuid
        
        if last_ping is None:
            last_ping = time.time()

        self.last_ping = last_ping
        self.complete = True
        self.current_task = current_task
        self.previous_task = previous_task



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