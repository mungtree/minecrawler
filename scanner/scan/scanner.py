from enum import Enum
from typing import List, Dict, Any
import copy 
import time

from .mcfinder import MCFinder
from .masscan import MasScanner
from .taskinterface import TaskInterface
# Main Scanner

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

    



class Scanner():
    uuid: str
    
    current_task_interface: TaskInterface
    masscanner: MasScanner | TaskInterface
    mcfinder: MCFinder | TaskInterface
    



    __current_task: ScannerTask
    __previous_task: ScannerTask


    def __init__(self, uuid: str, masscanner: MasScanner, mcfinder: MCFinder):
        self.uuid = uuid
        self.masscanner = masscanner
        self.mcfinder = mcfinder
        
        self.__current_task = ScannerTask(TaskType.IDLE)
        self.__previous_task = ScannerTask(TaskType.IDLE)
        self.current_task_interface = None


    def set_task(self, task: ScannerTask) -> bool:
        if task.type == TaskType.EXIT:
            self.exit_task()
            self.current_task_interface = None
            self.__swap_task(task)
            return True

        if not self.is_complete():
            return False
        
        match task.type:
            case TaskType.IDLE:
                self.current_task_interface = None
                self.__swap_task(task)
                return True
            case TaskType.MASSCAN:
                self.current_task_interface = self.masscanner
                self.__swap_task(task)
                if 'duration' in task.params:
                    self.masscanner.start(task.params['duration'])
                else:
                    self.masscanner.start()
                return True
    
    async def exit_task(self):
        if self.current_task_interface is not None:
            await self.current_task_interface.stop()
        self.current_task_interface = None


    def __swap_task(self, new_task: ScannerTask):
        self.__previous_task = self.__current_task
        self.__current_task = new_task    


    def get_current_task(self) -> ScannerTask:
        return self.__current_task.__deepcopy__()

    def get_previous_task(self) -> ScannerTask:
        return self.__previous_task.__deepcopy__()
    
    def __repr__(self) -> str:
        ctask = self.current_task_interface
        if self.current_task_interface is None:
            ctask = self.__current_task.type
        args = (self.uuid, ctask, self.__previous_task.type, self.is_complete())
        return('''
              Scanner {0}
                Current Task:  {1}
                Previous Task: {2}
                Complete:      {3}  
              '''.format(*args))
        
    
    def get_heartbeat(self) -> Dict[str, Any]:
        data = {
            'uuid': self.uuid,
            'timestamp': int(time.time()),
            'complete': self.__is_complete,
            'task': self.get_current_task().type.value,
        }
        return data

    def is_complete(self):
        if self.current_task_interface is None:
            return True
        if self.current_task_interface.is_complete():
            self.current_task_interface = None
            print("COMPLETE: Setting to IDLE")
            self.set_task(ScannerTask(TaskType.IDLE))

    
        