from time import sleep
import minestat
from multiprocessing.dummy import Pool as ThreadPool
import threading
import atexit

global_lock = threading.Lock()

def scan_ip(target):
    print(f"Scanning {target[0]}")
    ms = minestat.MineStat(address=target[0], port=int(target[1]), query_protocol=minestat.SlpProtocols.JSON)
    
    res = []
    if ms.online:
        res.append(f"\nOnline: {target[0]}\n")
        res.append('\tServer is online running version %s with %s out of %s players.\n' % (ms.version, ms.current_players, ms.max_players))
        
    # Bedrock-specific attribute:
        if ms.gamemode:
            res.append('\t[Bedrock] Game mode: %s\n' % ms.gamemode)
            
        res.append('\tMOTD: %s\n' % ms.motd)
        res.append('\tLatency: %sms\n' % ms.latency)
        res.append('\tConnected using protocol: %s\n' % ms.slp_protocol)
        
        res_out = "".join(res)
        
        # wait for lock to print to file
        while global_lock.locked():
            continue
        
        global_lock.acquire()
        with open('servers.txt', 'a+') as servers:
            servers.write("".join(res_out))
            servers.flush()
        
        print(res_out)
        global_lock.release()

def run():
    # init threadpool
    pool = ThreadPool(8)
    
    # create seen and servers
    seen = set()
    with open('seen.txt', 'a+') as f: 
        pass    # Create file in case it is not created
    with open('servers.txt', 'a+'):
        pass
    with open('seen.txt', 'r') as file:
        for line in file:
            seen.add(line.strip())
    
    # set up out
    outf = open('seen.txt', mode='a+')
    
    cnt = 0
    targets = []
    
    with open('scan.txt', 'r') as file:
        for line in file:
            if cnt % 8 == 0:
                # run batch of 8
                pool.map(scan_ip, targets)
                
                # flush seen ips to the seen file
                for ip, port in targets:
                    outf.write(ip + '\n')
                    
                targets = []
                outf.flush()
                
            if line.startswith('#'):
                continue
            
            spl = line.split(' ')
            port = spl[2]
            ip = spl[3]
            
            if ip.strip() in seen:
                continue
            
            targets.append((ip, port))
            cnt += 1

    def cleanup():
        outf.close()

    atexit.register(cleanup)

run()