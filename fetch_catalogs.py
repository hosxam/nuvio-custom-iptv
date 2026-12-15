import urllib.request
import json

catalogs = ['iptv-sa', 'iptv-sports', 'iptv-uk', 'iptv-entertainment', 'iptv-music', 'iptv-kids', 'iptv-movies', 'iptv-news', 'iptv-ae', 'iptv-freetv', 'iptv-in', 'iptv-tr']

for cat in catalogs:
    url = f'https://stremio-iptv-szie.onrender.com/catalog/tv/{cat}.json'
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            d = json.loads(r.read())
        print(f'\n=== {cat} ({len(d["metas"])} channels) ===')
        for m in d['metas'][:5]:
            print(f'  {m["id"]} | {m["name"]} | {m["poster"]}')
    except Exception as e:
        print(f'{cat}: {e}')