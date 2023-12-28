from minestat import SlpProtocols
from dotenv import load_dotenv
import os

load_dotenv()

class MassScanSettings():
    BASE_EXCLUDE_FILE: str = './scan/files/base_exclude.txt'
    GEN_EXCLUDE_FILE: str = './scan/files/gen_exclude.txt'
    SEEN_FILE: str = './scan/files/seen.txt'


    MAX_RATE: int = 1000
    SCAN_OUTPUT_FILE: str = './scan/files/scan.txt'
    EXTRA_ARGS: str = '-e tun0'
    SCAN_PORT: int = 25565
    SCAN_IP: str = '0.0.0.0/0'
    SCAN_CMD = f"sudo masscan {SCAN_IP} -p{SCAN_PORT} --max-rate {MAX_RATE} -oL {SCAN_OUTPUT_FILE} --excludefile {GEN_EXCLUDE_FILE} {EXTRA_ARGS}"


class MCFindSettings():
    THREADS: int = 1000
    CHUNK_SIZE: int = 500   # How frequent to dump to file
    SEEN_FILE: str = './scan/files/seen.txt'
    SCAN_FILE: str = './scan/files/scan.txt'
    RESULTS_FILE: str = './scan/files/results.txt'
    RESCAN_FILE: str = './scan/files/rescan.txt'

    TIMEOUT: int = 5
    SLP_PROTOCOL: SlpProtocols = SlpProtocols.JSON

class ENV_VARS():
    API_KEY = os.environ.get('API_KEY')
    SUDO_PW = os.environ.get('SUDO_PASSWORD')
    BACKEND_IP = os.environ.get('BACKEND_CONN')
    BACKEND_PORT = os.environ.get('BACKEND_PORT')
    SCANNER_UUID = os.environ.get('SCANNER_UUID')