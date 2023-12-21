from time import sleep
import minestat


seen = set()
with open('seen.txt', 'a+') as f: 
    pass    # Create file in case it is not created
with open('servers.txt', 'a+'):
    pass
with open('seen.txt', 'r') as file:
    for line in file:
        seen.add(line.strip())

targets = []
with open('scan.txt', 'r') as file:
    for line in file:
        if line.startswith('#'):
            continue
        spl = line.split(' ')
        port = spl[2]
        ip = spl[3]
        if ip.strip() in seen:
            continue
        targets.append((ip, port))

outf = open('seen.txt', mode='a+')

print("Beginning Scanning")
for idx, target in enumerate(targets):
    if idx % 10 == 0:
        outf.flush()
    print(f"Scanning {target[0]}")
    ms = minestat.MineStat(address=target[0], port=int(target[1]), timeout=3, query_protocol=minestat.SlpProtocols.JSON)
    if ms.online:
        result = ""
        result += f"{target[0]}\t"
        result += '%s\t%s/%s\t' % (ms.version, ms.current_players, ms.max_players)
        result += ('%s\t' % ms.slp_protocol)
        result += ('%sms\t' % ms.latency)
        # Bedrock-specific attribute:
        if ms.gamemode:
            result += 'BEDROCK-%s\t' % ms.gamemode
        result += ('\n!MOTD!\n%s\n!MOTD!\n' % ms.motd)

        with open('servers.txt', 'a+') as servers:
            servers.write(result)
        print(result)
    outf.write(target[0] + '\n')

import atexit
def cleanup():
    outf.close()

atexit.register(cleanup)

