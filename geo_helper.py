import ipaddress
import json
import urllib.request

cache = {}  # Aynı IP için tekrar tekrar istek atmamak için hafıza


def get_ip_info(ip):
    # Daha önce sorgulandıysa doğrudan hafızadan döndür
    if ip in cache:
        return cache[ip]

    # Yerel (LAN) ve loopback IP'leri dış internete sormadan işaretle
    try:
        ip_obj = ipaddress.ip_address(ip)
        if ip_obj.is_private or ip_obj.is_loopback:
            result = {"country": "Local", "org": "Local Network"}
            cache[ip] = result
            return result
    except ValueError:
        return {"country": "Unknown", "org": "Unknown"}

    # Dış IP ise ülke ve kurum bilgisini çek
    try:
        url = f"http://ip-api.com/json/{ip}?fields=status,country,org"
        response = urllib.request.urlopen(url, timeout=2)
        data = json.loads(response.read().decode("utf-8"))

        if data.get("status") == "success":
            result = {
                "country": data.get("country", "Unknown"),
                "org": data.get("org", "Unknown"),
            }
            cache[ip] = result
            return result
    except Exception:
        pass

    result = {"country": "Unknown", "org": "Unknown"}
    cache[ip] = result
    return result