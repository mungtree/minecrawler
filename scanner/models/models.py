from dataclasses import dataclass
from minestat import SlpProtocols
@dataclass
class ServerStat():
    ip: str
    port: int
    version: str
    online: int
    max_players: int
    protocol: SlpProtocols
    latency: int

    def __repr__(self) -> str:
        res = ""    
        res += (f"{self.ip}\t")
        res += ('(%s)\t%s/%s\t' % (self.version, self.online, self.max_players))
        res += ('%s\t' % self.protocol)
        res += ('%sms' % self.latency)
        return res