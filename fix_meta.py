import json, os, glob

os.makedirs('meta/tv', exist_ok=True)
os.makedirs('stream/tv', exist_ok=True)

for cf in glob.glob('catalog/**/*.json', recursive=True):
    with open(cf, encoding='utf-8') as f:
        data = json.load(f)
    for m in data.get('metas', []):
        mid = m['id']
        safe = mid.replace(':', '_')
        ctype = m.get('type', 'tv')
        mp = f'meta/{ctype}/{safe}.json'
        sp = f'stream/{ctype}/{safe}.json'
        os.makedirs(os.path.dirname(mp), exist_ok=True)
        if not os.path.exists(mp):
            json.dump({"id": mid, "type": ctype, "name": m['name'], "poster": m.get('poster',''), "description": m.get('description','')}, open(mp,'w',encoding='utf-8'), ensure_ascii=False)
        if not os.path.exists(sp):
            json.dump({"streams": []}, open(sp,'w',encoding='utf-8'))
            print(f'created {sp}')
print('done')