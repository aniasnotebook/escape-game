# realistic materials: every board its own grain, dirt in the corners, wear on the edges, one lamp
import sys;sys.path.insert(0,'..')
import lib;from lib import *
import bpy,random,math
def aged(name,scale=1,tint=(1,1,1),var=.25,wear=.5,dirt=.75,rough=.55,wearcol=(.75,.6,.42),shift=True,bump=1,chips=0,chipcol=(.75,.72,.65),coat=0,edge=.006,sat=1,rot=0,cs=30,ct=.63):
    m=tex(name,scale,tint=tint,rough=rough,bump=bump,rot=rot);n=m.node_tree;N=n.nodes;L=n.links.new;b=N['Principled BSDF'];mp=N['Mapping'];src=b.inputs['Base Color'].links[0].from_socket
    oi=N.new('ShaderNodeObjectInfo')
    if shift:
        c=N.new('ShaderNodeCombineXYZ')
        for i,k in enumerate((7.31,3.77,5.13)):q=N.new('ShaderNodeMath');q.operation='MULTIPLY';q.inputs[1].default_value=k;L(oi.outputs['Random'],q.inputs[0]);L(q.outputs[0],c.inputs[i])
        L(c.outputs[0],mp.inputs['Location'])
    h=N.new('ShaderNodeHueSaturation');h.inputs['Saturation'].default_value=sat;q=N.new('ShaderNodeMapRange');q.inputs[3].default_value=1-var;q.inputs[4].default_value=1+var;L(oi.outputs['Random'],q.inputs[0]);L(q.outputs[0],h.inputs['Value']);L(src,h.inputs['Color']);src=h.outputs[0]
    def mix(a,bc,f,mode='MIX'):
        x=N.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type=mode;L(a,x.inputs[6]);x.inputs[7].default_value=(*bc,1);L(f,x.inputs[0]);return x.outputs[2]
    def noise(s,lo,hi,d=6):
        z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=s;z.inputs['Detail'].default_value=d;tc=N.new('ShaderNodeTexCoord');a=N.new('ShaderNodeVectorMath');a.operation='ADD';L(tc.outputs['Object'],a.inputs[0]);L(oi.outputs['Random'],a.inputs[1]);L(a.outputs[0],z.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=lo;r.inputs[2].default_value=hi;L(z.outputs[0],r.inputs[0]);return r.outputs[0]
    def mul(a,k):
        q=N.new('ShaderNodeMath');q.operation='MULTIPLY';L(a,q.inputs[0])
        if isinstance(k,(int,float)):q.inputs[1].default_value=k
        else:L(k,q.inputs[1])
        return q.outputs[0]
    if wear:
        bv=N.new('ShaderNodeBevel');bv.samples=6;bv.inputs[0].default_value=edge;g=N.new('ShaderNodeNewGeometry');d=N.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';L(bv.outputs[0],d.inputs[0]);L(g.outputs['True Normal'],d.inputs[1]);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.985;r.inputs[2].default_value=.8;L(d.outputs['Value'],r.inputs[0]);src=mix(src,wearcol,mul(mul(r.outputs[0],noise(28,.42,.62)),wear))
    if chips:src=mix(src,chipcol,mul(noise(cs,ct,ct+.03,9),chips))
    if dirt:
        ao=N.new('ShaderNodeAmbientOcclusion');ao.samples=8;ao.inputs['Distance'].default_value=.05;r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.95;r.inputs[2].default_value=.35;L(ao.outputs['AO'],r.inputs[0]);src=mix(src,(.10,.06,.035),mul(r.outputs[0],dirt),'MULTIPLY');src=mix(src,(.45,.36,.28),mul(noise(5,.45,.75),dirt*.7),'MULTIPLY')
    L(src,b.inputs['Base Color']);b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.25;return m
def worn_paint(col,k=.5):
    m=pbr(col,rough=.8);n=m.node_tree;N=n.nodes;L=n.links.new;b=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord');z=N.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=38;z.inputs['Detail'].default_value=9;mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,.18,1);L(tc.outputs['Object'],mp.inputs[0]);L(mp.outputs[0],z.inputs['Vector']);r=N.new('ShaderNodeMapRange');r.inputs[1].default_value=.42;r.inputs[2].default_value=.56;r.inputs[3].default_value=.92;r.inputs[4].default_value=k;L(z.outputs[0],r.inputs[0]);L(r.outputs[0],b.inputs['Alpha']);return m
def shot(name,w=640,h=1072,alpha=False,sm=48,hs=None):
    s=lib.sc;s.render.resolution_x=w;s.render.resolution_y=h;s.render.film_transparent=alpha;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if alpha else 'RGB';s.render.image_settings.color_depth='16';s.cycles.samples=int(__import__('os').environ.get('SM',sm));s.render.resolution_percentage=int(__import__('os').environ.get('PC',100));s.render.filepath=f'{name}.png';bpy.ops.render.render(write_still=True);print('OK',name,flush=True)

def layers(name,w=800,h=1340,sm=16):
    s=lib.sc;s.render.resolution_x=w;s.render.resolution_y=h;v=bpy.context.view_layer
    for i,o in enumerate(x for x in s.objects if x.type in('MESH','FONT','CURVE')):o.pass_index=i+1+(4000 if o.get('hero') else 0)
    for i,m in enumerate(bpy.data.materials):
        b=m.node_tree.nodes.get('Principled BSDF') if m.use_nodes else None;m.pass_index=i+1+(1000 if b and b.inputs['Transmission Weight'].default_value>.3 else 0)
    v.use_pass_z=v.use_pass_normal=v.use_pass_position=v.use_pass_object_index=v.use_pass_material_index=v.use_pass_diffuse_color=v.use_pass_emit=True
    S=s.render.image_settings
    if hasattr(S,'media_type'):S.media_type='MULTI_LAYER_IMAGE'
    S.file_format='OPEN_EXR_MULTILAYER';S.color_depth='32';s.cycles.samples=int(os.environ.get('SM',sm));s.render.resolution_percentage=int(os.environ.get('PC',100));s.render.filepath=f'{name}.exr';bpy.ops.render.render(write_still=True);print('OK',name,flush=True)
import os
