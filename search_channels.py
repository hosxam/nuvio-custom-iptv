import urllib.request, json, sys

sys.stdout.reconfigure(encoding='utf-8', errors='replace')

catalogs = ['iptv-sa', 'iptv-sports', 'iptv-uk', 'iptv-entertainment', 'iptv-music', 'iptv-kids', 'iptv-movies', 'iptv-news', 'iptv-ae', 'iptv-freetv', 'iptv-in', 'iptv-tr']

all_channels = {}
for cat in catalogs:
    url = f'https://stremio-iptv-szie.onrender.com/catalog/tv/{cat}.json'
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            d = json.loads(r.read())
        for m in d['metas']:
            name = m.get('name', '')
            all_channels[name.lower()] = {'id': m['id'], 'poster': m.get('poster', ''), 'cat': cat, 'desc': m.get('description',''), 'name': name}
    except Exception as e:
        print(f'{cat}: {e}')

print(f"Total: {len(all_channels)} channels\n")

print("=== ARABIC CHANNELS ===")
for name, info in sorted(all_channels.items()):
    if any(kw in name for kw in ['mbc', 'cbc', 'al arabiya', 'rotana', 'osn', 'bein', 'aflam', 'al jameela', 'al hayat', 'abouna']):
        print(f'{info["id"]} | {info["name"]} | {info["poster"]}')

print("\n=== MOVIE CHANNELS ===")
for name, info in sorted(all_channels.items()):
    if any(kw in name for kw in ['movie', 'action', 'drama', 'comedy', 'thriller', 'crime', 'horror', 'classic', 'western']):
        print(f'{info["id"]} | {info["name"]} | {info["poster"]}')

print("\n=== COOKING CHANNELS ===")
for name, info in sorted(all_channels.items()):
    if any(kw in name for kw in ['cook', 'food', 'culinary']):
        print(f'{info["id"]} | {info["name"]} | {info["poster"]}')

print("\n=== SPORTS CHANNELS ===")
for name, info in sorted(all_channels.items()):
    if 'sport' in name:
        print(f'{info["id"]} | {info["name"]} | {info["poster"]}')