import urllib.request, json

catalogs = ['iptv-sa', 'iptv-sports', 'iptv-uk', 'iptv-entertainment', 'iptv-music', 'iptv-kids', 'iptv-movies', 'iptv-news', 'iptv-ae', 'iptv-freetv', 'iptv-in', 'iptv-tr']

for cat in catalogs:
    url = f'https://stremio-iptv-szie.onrender.com/catalog/tv/{cat}.json'
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            d = json.loads(r.read())
        for m in d['metas']:
            name = m.get('name', '').lower()
            if any(kw in name for kw in ['cook', 'food', 'culinary']):
                print(f'{m["id"]} | {m.get("name","")} | {m.get("poster","")}')
    except Exception as e:
        pass