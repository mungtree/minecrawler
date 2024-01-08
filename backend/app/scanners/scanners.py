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
                ScannerManager._update_scanner(hb)
                pass
            case _:
                return ScannerManager._unknown_heartbeat(hb)

    @staticmethod
    def _set_routine():
        pass
    
    @staticmethod
    def _add_scanner(hb: HeartbeatPost) -> HeartbeatResponse:
        ScannerManager._update_scanner(hb)
        return HeartbeatResponse.init_response(hb.uuid)

    @staticmethod
    def __handle_ping(hb: HeartbeatPost):
        pass

    @staticmethod
    def _update_scanner(hb: HeartbeatPost) -> HeartbeatResponse:
        obj = ScannerModel.from_heartbeat_post(hb)
        mutations.ScannerObj.add_scanner_obj(obj)
        HeartbeatResponse.ok_response(hb.uuid)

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