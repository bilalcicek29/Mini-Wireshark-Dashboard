from collections import defaultdict
import ipaddress
import time


class TrafficStats:
    def __init__(self):
        self.ip_counts = defaultdict(int)  # Her hedef IP'nin görülme sayacı
        self.last_seen = {}  # Her IP'nin son görüldüğü saat

    @staticmethod
    def is_private_ip(ip: str) -> bool:
        # IP yerel ağa aitse True döner
        try:
            return ipaddress.ip_address(ip).is_private
        except ValueError:
            return True

    def record(self, dst_ip: str, size: int = 1):
        # Yerel IP'leri "Local (...)" etiketiyle grupla
        if self.is_private_ip(dst_ip):
            key = f"Local ({dst_ip})"
        else:
            key = dst_ip
        self.ip_counts[key] += size
        self.last_seen[key] = time.strftime("%H:%M:%S")

    def top_destinations(self, limit: int = 10):
        # En çok görülen IP'leri çoktan aza sırala
        ranked = sorted(self.ip_counts.items(), key=lambda x: x[1], reverse=True)
        return [
            {"target": ip, "volume": vol, "last_seen": self.last_seen.get(ip, "-")}
            for ip, vol in ranked[:limit]
        ]