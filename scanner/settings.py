from minestat import SlpProtocols
class ScanSettings():
    THREADS: int = 1000
    CHUNK_SIZE: int = 500   # How frequent to dump to file
    SEEN_FILE: str = './scan/seen.txt'
    SCAN_FILE: str = './scan/scan.txt'
    RESULTS_FILE: str = './scan/results.txt'
    TIMEOUT: int = 5
    SLP_PROTOCOL: SlpProtocols = SlpProtocols.JSON
