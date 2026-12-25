"""free CC0 models, textures and light from polyhaven.com -> m/ t/ h/. Add names to the lists for new stories."""
import json,sys,os,urllib.request as u
from concurrent.futures import ThreadPoolExecutor as T
def get(url):
    return u.urlopen(u.Request(url,headers={'User-Agent':'asset-fetch/1.0'}),timeout=90).read()
def model(a,res='2k'):
    d=f'm/{a}';os.makedirs(d,exist_ok=True)
    if os.path.exists(d+'/ok'):return
    try:
        f=json.loads(get('https://api.polyhaven.com/files/'+a))['gltf'];f=f.get(res,f['1k'])['gltf']
        open(f'{d}/{a}.gltf','wb').write(get(f['url']))
        for k,v in f['include'].items():
            os.makedirs(os.path.dirname(f'{d}/{k}') or '.',exist_ok=True);open(f'{d}/{k}','wb').write(get(v['url']))
        open(d+'/ok','w').close()
    except Exception as e:print('FAIL',a,e)
def tex(a,res='2k'):
    d=f't/{a}';os.makedirs(d,exist_ok=True)
    try:
        f=json.loads(get('https://api.polyhaven.com/files/'+a))
        for n,k in(('diff','Diffuse'),('rough','Rough'),('nor','nor_gl')):
            if k in f and not os.path.exists(f'{d}/{n}.jpg'):open(f'{d}/{n}.jpg','wb').write(get(f[k][res]['jpg']['url']))
        if 'Diffuse' not in f:print('nodiff',a,list(f))
    except Exception as e:print('FAIL',a,e)
def hdri(a):
    os.makedirs('h',exist_ok=True)
    try:
        if not os.path.exists(f'h/{a}.hdr'):open(f'h/{a}.hdr','wb').write(get(json.loads(get('https://api.polyhaven.com/files/'+a))['hdri']['1k']['hdr']['url']))
    except Exception as e:print('FAIL',a,e)
M="""ArmChair_01 Chandelier_02 GothicCommode_01 Ottoman_01 Lantern_01 book_encyclopedia_set_01 vintage_binocular brass_candleholders brass_goblets chemistry_set cigarette_case fancy_picture_frame_02 ornate_mirror_01 vintage_pocket_watch round_spectacles seadogs_compass side_table_01 side_table_tall_01 treasure_chest vintage_grandfather_clock_01 vintage_lighter vintage_microscope vintage_oil_lamp vintage_suitcase vintage_wooden_drawer_01 wooden_candlestick wooden_crate_01 flathead_screwdriver wooden_lantern_01 GreenChair_01 metal_toolbox wine_bottles_01 small_wooden_table_01 WoodenTable_01 barrel_stove brass_vase_03 fishermans_hat""".split()
X="dark_wood herringbone_parquet velour_velvet brown_leather walnut_veneer rosewood_veneer1 snow_02 metal_plate old_wood_floor plastered_wall_02 lacquered_cherry_wood rough_linen".split()
with T(12) as p:
    list(p.map(model,M));list(p.map(tex,X));list(p.map(hdri,"brown_photostudio_02".split()))
