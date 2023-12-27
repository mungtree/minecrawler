from typing import List, Dict, Any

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
        

