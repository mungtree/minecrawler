from datetime import datetime
from enum import Enum
from typing import List, Dict
import time
from app.scanners.objects import ScannerTask, TaskType, HeartbeatResponse, HeartbeatPost, HeartbeatType
from app.db.schemas.Scanner import ScannerModel
from app.db import mutations
from app.db import queries




class ScannerManager():

    @staticmethod
    def onHeartbeat(hb: HeartbeatPost) -> HeartbeatResponse:
        """
            {
                uuid
                timestamp
                completed
            }
        """
        match hb.type:
            case HeartbeatType.INIT:
                return ScannerManager._update_scanner(hb)
            case HeartbeatType.PING:
                return ScannerManager._handle_ping(hb)
            case _:
                return ScannerManager._unknown_heartbeat(hb)

    @staticmethod
    def _set_routine(uuid: str, routine: str) -> bool:
        # Frontend Managed
        db_scanner = queries.Scanner.get_scanner(uuid)
        if db_scanner is None:
            return False    
        db_scanner.routine = routine
        mutations.ScannerObj.add_scanner_obj(db_scanner)
    
    @staticmethod
    def _add_scanner(hb: HeartbeatPost) -> HeartbeatResponse:
        ScannerManager._update_scanner(hb)
        return HeartbeatResponse.init_response(hb.uuid)

    @staticmethod
    def _handle_ping(hb: HeartbeatPost) -> HeartbeatResponse:
        db_scanner = queries.Scanner.get_scanner(hb.uuid)
        scannermodel = ScannerModel.from_heartbeat_post(hb)

        if db_scanner is None:
            mutations.ScannerObj.add_scanner_obj(scannermodel)
            return HeartbeatResponse.ok_response(hb.uuid)
        
        db_scanner.merge_from_hb(hb) # Commits to database merged data

        if hb.complete:
            # Switch routine tasks
            next_task = ScannerManager.__next_routine_task(db_scanner)
            if next_task is not None:
                return HeartbeatResponse.task_update_response(hb.uuid, next_task)
        return HeartbeatResponse.ok_response(hb.uuid)

    @staticmethod
    def __next_routine_task(dbscanner: ScannerModel) -> ScannerTask:
        routine = dbscanner.get_routine_arr()
        if routine is None or len(routine) == 0:
            return None
        next_idx = (dbscanner.routine_idx + 1) % len(routine)
        dbscanner.routine_idx = next_idx
        return routine[next_idx]

    @staticmethod
    def _update_scanner(hb: HeartbeatPost) -> HeartbeatResponse:
        obj = ScannerModel.from_heartbeat_post(hb)
        mutations.ScannerObj.add_scanner_obj(obj)
        return HeartbeatResponse.ok_response(hb.uuid)

    @staticmethod
    def _remove_scanner(uuid: str) -> bool:
        pass
    
    @staticmethod
    def _reset_scanner(uuid: str):
        pass

    @staticmethod
    def _unknown_heartbeat(hb: HeartbeatPost) -> HeartbeatResponse:
        ScannerManager._update_scanner(hb)
        return HeartbeatResponse.ok_response(hb.uuid)