import json, os

os.makedirs('meta/movie', exist_ok=True)
os.makedirs('meta/series', exist_ok=True)
os.makedirs('stream/movie', exist_ok=True)
os.makedirs('stream/series', exist_ok=True)

# Movie/series catalog files
catalogs = {
    'movie': [
        'catalog/movie/studios.json',
        'catalog/movie/genres.json',
        'catalog/movie/categories.json',
        'catalog/movie/arab-countries.json',
        'catalog/movie/world-cinema.json',
        'catalog/movie/classics.json',
        'catalog/movie/featured-arabic.json',
    ],
    'series': [
        'catalog/series/ramadan.json',
    ],
}

count = 0
for ctype, files in catalogs.items():
    for cf in files:
        with open(cf, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for m in data.get('metas', []):
            mid = m['id']
            name = m['name']
            poster = m.get('poster', '')
            desc = m.get('description', '')
            
            # Create meta file
            meta_data = {
                "id": mid,
                "type": ctype,
                "name": name,
                "poster": poster,
                "description": desc,
                "releaseInfo": "",
                "genres": m.get('genres', []),
                "background": m.get('background', ''),
                "logo": m.get('logo', '')
            }
            with open(f'meta/{ctype}/{mid.replace(":", "_")}.json', 'w', encoding='utf-8') as f:
                json.dump(meta_data, f, ensure_ascii=False, indent=2)
            
            # Create stream file (empty streams for now)
            stream_data = {"streams": []}
            with open(f'stream/{ctype}/{mid.replace(":", "_")}.json', 'w', encoding='utf-8') as f:
                json.dump(stream_data, f, ensure_ascii=False, indent=2)
            
            count += 1

print(f"Created {count} meta+stream files for movie/series channels")