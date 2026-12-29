"""Acceso de solo lectura al bucket público de Binance."""
import re, time, urllib.request, urllib.parse
B = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"

def get(u):
    for k in range(5):
        try: return urllib.request.urlopen(u, timeout=60).read()
        except Exception as e:
            err = e; time.sleep(2 ** k)
    raise err

def ls(prefix, tag, delim=""):
    out, marker = [], ""
    while True:
        q = urllib.parse.urlencode(dict(prefix=prefix, delimiter=delim, marker=marker))
        x = get(f"{B}?{q}").decode()
        r = re.findall(f"<{tag}>([^<]+)</{tag}>", x)
        if tag == "Prefix": r = r[1:]
        out += r
        if "<IsTruncated>true" not in x or not r: return out
        marker = r[-1]
