import urllib.request
import json

catalogs = ['iptv-sa', 'iptv-sports', 'iptv-uk', 'iptv-entertainment', 'iptv-music', 'iptv-kids', 'iptv-movies', 'iptv-news', 'iptv-ae', 'iptv-freetv', 'iptv-in', 'iptv-tr']

all_channels = {}
for cat in catalogs:
    url = f'https://stremio-iptv-szie.onrender.com/catalog/tv/{cat}.json'
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            d = json.loads(r.read())
        for m in d['metas']:
            name = m.get('name', '').lower()
            all_channels[name] = {'id': m['id'], 'poster': m.get('poster', ''), 'cat': cat, 'desc': m.get('description','')}
    except Exception as e:
        print(f'{cat}: {e}')

# Print ALL channels
print(f"Total: {len(all_channels)} channels\n")
for name, info in sorted(all_channels.items()):
    print(f'{info["id"]} | {name.encode("ascii","replace").decode()}')