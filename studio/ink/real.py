from lib import *
import lib,os
from lib import tex0 as tex
def worn_paint(col,k=.5):
    m=pbr(col,rough=.8);n=m.node_tree;N=n.nodes;L=n.links.new;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=38;z.inputs['Detail'].default_value=9;mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.18,1);L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],z.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.42;r.inputs[2].default_value=.56;r.inputs[3].default_value=.92;r.inputs[4].default_value=k;L(z.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Alpha']);return m
def shot(name,w=640,h=1072,alpha=False,sm=48,hs=None):
    s=lib.sc;s.render.resolution_x=w;s.render.resolution_y=h;s.render.film_transparent=alpha;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if alpha else 'RGB';s.render.image_settings.color_depth='16';s.cycles.samples=int(__import__('os').environ.get('SM',sm));s.render.resolution_percentage=int(__import__('os').environ.get('PC',100));s.render.filepath=f'/tmp/claude-0/s/521923128437/scratchpad/study/{name}.png';bpy.ops.render.render(write_still=True);print('OK',name,flush=True)

