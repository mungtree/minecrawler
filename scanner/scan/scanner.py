from enum import Enum
from typing import List, Dict, Any
import copy 
import time

from .mcfinder import MCFinder
from .masscan import MasScanner
from .taskinterface import TaskInterface, ScannerTask, TaskType
# Main Scanner


    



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
    
    def exit_task(self):
        if self.current_task_interface is not None:
            self.current_task_interface.stop()
        self.current_task_interface = None


    def __swap_task(self, new_task: ScannerTask):
        self.__previous_task = self.__current_task
        self.__current_task = new_task    

    def curr_task_type(self) -> TaskType:
        return self.__current_task.type
    
    def prev_task_type(self) -> TaskType:
        return self.__previous_task.type

    def deep_current_task(self) -> ScannerTask:
        return self.__current_task.__deepcopy__()

    def deep_previous_task(self) -> ScannerTask:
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
        
    def is_complete(self):
        if self.current_task_interface is None:
            return True
        if self.current_task_interface.is_complete():
            self.current_task_interface = None
            print("COMPLETE: Setting to IDLE")
            self.set_task(ScannerTask(TaskType.IDLE))
    
    def get_heartbeat_info(self) -> str:
        if self.current_task_interface is None:
            return "N/A"
        return self.current_task_interface.heartbeat()
    

    
        