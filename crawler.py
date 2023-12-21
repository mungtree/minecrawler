from time import sleep
import masscan
import minestat

mas = masscan.PortScanner()
host = '192.168.1.1'
ports = '25565, 25566'
arguments = '--max-rate 1000'

# sleep(5)

print(mas.scan_result)