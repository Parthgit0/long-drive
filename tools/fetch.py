# Fetches the free (CC0) Poly Haven models and textures into work/raw. python3 -I tools/fetch.py
import json,os,sys,subprocess,concurrent.futures as cf
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../work/raw')
def get(u): return subprocess.run(['curl','-sfL','--retry','2','-A','asset-fetch/1.0',u],check=True,capture_output=True).stdout
def save(u,p):
    p=os.path.normpath(os.path.join(R,p)); assert p.startswith(os.path.normpath(R)+os.sep)
    if not os.path.exists(p): os.makedirs(os.path.dirname(p),exist_ok=True); d=get(u); open(p+'.part','wb').write(d); os.rename(p+'.part',p)
J=[]
for i in ['fir_tree_01','fir_sapling_medium','rock_moss_set_01','rock_moss_set_02','grass_medium_01','grass_medium_02','fern_02','vintage_suitcase','metal_jerrycan_green','painted_wooden_bench','wooden_stool_02','brass_diya_lantern','tea_set_01']:
    g=json.loads(get('https://api.polyhaven.com/files/'+i))['gltf']['1k']['gltf']; J.append((g['url'],f'{i}/{i}.gltf')); J+=[(x['url'],f'{i}/{n}') for n,x in g['include'].items()]
for i in ['asphalt_02','forest_ground_04','gravel_road','leather_white','fabric_leather_01','denim_fabric','mossy_rock']:
    f=json.loads(get('https://api.polyhaven.com/files/'+i))
    for k in ('Diffuse','nor_gl','Rough'):
        if k in f and '1k' in f[k]: u=f[k]['1k']['jpg']['url']; J.append((u,f'tex/{i}_{k}.jpg'))
for i in ['grass_medium_01','grass_medium_02','fern_02']: # cut-outs and autumn colours come apart from the model
    f=json.loads(get('https://api.polyhaven.com/files/'+i))
    for k in ('Alpha','dry_diff'):
        if k in f: J.append((f[k]['1k']['jpg']['url'],f'tex/{i}_{k}.jpg'))
only=sys.argv[1:]; J=[(u,p) for u,p in J if not only or any(p.startswith(o) for o in only)] # python3 -I tools/fetch.py vintage metal: just those
with cf.ThreadPoolExecutor(6) as e: list(e.map(lambda a:save(*a),J))
print(len(J),'files')
