import urllib.request, json, os

sys_stdout = open('nul', 'w')
import sys
sys.stdout = sys_stdout

catalogs = ['iptv-sa', 'iptv-sports', 'iptv-uk', 'iptv-entertainment', 'iptv-music', 'iptv-kids', 'iptv-movies', 'iptv-news', 'iptv-ae', 'iptv-freetv', 'iptv-in', 'iptv-tr']

all_channels = {}
for cat in catalogs:
    url = f'https://stremio-iptv-szie.onrender.com/catalog/tv/{cat}.json'
    try:
        with urllib.request.urlopen(url, timeout=10) as r:
            d = json.loads(r.read())
        for m in d['metas']:
            mid = m['id']
            all_channels[mid] = m
    except Exception as e:
        pass

print(f"Total channels: {len(all_channels)}")

# Create meta and stream directories
os.makedirs('meta/tv', exist_ok=True)
os.makedirs('stream/tv', exist_ok=True)

# Fetch meta and stream for each channel
count = 0
for mid, meta in all_channels.items():
    # Fetch meta
    meta_url = f'https://stremio-iptv-szie.onrender.com/meta/tv/{mid}.json'
    try:
        with urllib.request.urlopen(meta_url, timeout=10) as r:
            meta_data = json.loads(r.read())
        with open(f'meta/tv/{mid}.json', 'w', encoding='utf-8') as f:
            json.dump(meta_data, f, ensure_ascii=False, indent=2)
    except:
        # Fallback: create minimal meta
        meta_data = {
            "id": mid,
            "type": "tv",
            "name": meta.get('name', 'Unknown'),
            "poster": meta.get('poster', ''),
            "description": meta.get('description', ''),
            "releaseInfo": ""
        }
        with open(f'meta/tv/{mid}.json', 'w', encoding='utf-8') as f:
            json.dump(meta_data, f, ensure_ascii=False, indent=2)

    # Fetch stream
    stream_url = f'https://stremio-iptv-szie.onrender.com/stream/tv/{mid}.json'
    try:
        with urllib.request.urlopen(stream_url, timeout=10) as r:
            stream_data = json.loads(r.read())
        with open(f'stream/tv/{mid}.json', 'w', encoding='utf-8') as f:
            json.dump(stream_data, f, ensure_ascii=False, indent=2)
    except:
        # Fallback: empty stream
        with open(f'stream/tv/{mid}.json', 'w', encoding='utf-8') as f:
            json.dump({"streams": []}, f)

    count += 1
    if count % 100 == 0:
        print(f"Processed {count} channels...")

print(f"Done! {count} channels processed.")