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
            all_channels[name] = {'id': m['id'], 'poster': m.get('poster', ''), 'cat': cat}
    except Exception as e:
        print(f'{cat}: {e}')

# Search for specific channels
searches = ['mbc', 'cbc', 'on ', 'dmc', 'al arabiya', 'bein', 'star', 'fox', 'hgtv', 'discovery', 'nat geo', 'netflix', 'prime', 'disney', 'hbo', 'apple', 'shahid', 'osn', 'starz', 'cooking', 'food', 'ramadan', 'action', 'drama', 'comedy', 'horror', 'sci', 'romance', 'thriller', 'crime', 'universal', 'warner', 'sony', 'paramount', '20th', 'lionsgate', 'a24', 'neon', 'mgm', 'universal']

for s in searches:
    matches = {k: v for k, v in all_channels.items() if s in k}
    if matches:
        print(f'\n=== {s.upper()} ({len(matches)}) ===')
        for name, info in sorted(matches.items()):
            print(f'  {info["id"]} | {name.encode("ascii","replace").decode()} | {info["poster"]}')

print(f'\nTotal unique channels: {len(all_channels)}')