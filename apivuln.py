import urllib.request
import json


def api_parse(target):
    try:
        response = urllib.request.urlopen(target, timeout=5)
        return dict(json.load(response))
    except Exception as e:
        return f"[ERROR] {e}"


target = "http://api.0x10.cloud"
hdr = api_parse(target)
for i in hdr:
    if i == 'endpoints':
        for e in hdr[i]:
            print("-" * 70)
            print(f"[{target}{e}]")
            print(api_parse(f"{target}{e}"))
