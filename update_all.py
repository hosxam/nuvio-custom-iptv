import urllib.request, json, os

catalog_files = [
    'catalog/tv/live-arabic.json',
    'catalog/tv/live-sports.json',
    'catalog/tv/live-english.json',
    'catalog/tv/streaming.json',
    'catalog/tv/cooking.json',
    'catalog/series/ramadan.json',
    'catalog/movie/studios.json',
    'catalog/movie/genres.json',
    'catalog/movie/categories.json',
    'catalog/movie/arab-countries.json',
    'catalog/movie/world-cinema.json',
    'catalog/movie/classics.json',
    'catalog/movie/featured-arabic.json',
    'catalog/movie/top-new.json',
]

all_ids = set()
for cf in catalog_files:
    try:
        with open(cf, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for m in data.get('metas', []):
            all_ids.add(m['id'])
        print(f"{cf}: {len(data.get('metas', []))} channels")
    except Exception as e:
        print(f"{cf}: ERROR {e}")

print(f"\nTotal unique channel IDs: {len(all_ids)}")

os.makedirs('meta/tv', exist_ok=True)
os.makedirs('stream/tv', exist_ok=True)

count = 0
for mid in all_ids:
    meta_url = f'https://stremio-iptv-szie.onrender.com/meta/tv/{mid}.json'
    try:
        with urllib.request.urlopen(meta_url, timeout=10) as r:
            meta_data = json.loads(r.read())
        with open(f'meta/tv/{mid}.json', 'w', encoding='utf-8') as f:
            json.dump(meta_data, f, ensure_ascii=False, indent=2)
    except:
        with open(f'meta/tv/{mid}.json', 'w', encoding='utf-8') as f:
            json.dump({"id": mid, "type": "tv", "name": "Unknown", "poster": "", "description": ""}, f, ensure_ascii=False, indent=2)

    stream_url = f'https://stremio-iptv-szie.onrender.com/stream/tv/{mid}.json'
    try:
        with urllib.request.urlopen(stream_url, timeout=10) as r:
            stream_data = json.loads(r.read())
        with open(f'stream/tv/{mid}.json', 'w', encoding='utf-8') as f:
            json.dump(stream_data, f, ensure_ascii=False, indent=2)
    except:
        with open(f'stream/tv/{mid}.json', 'w', encoding='utf-8') as f:
            json.dump({"streams": []}, f)

    count += 1
    if count % 10 == 0:
        print(f"Processed {count}/{len(all_ids)}...")

print(f"\nDone! {count} channels processed.")