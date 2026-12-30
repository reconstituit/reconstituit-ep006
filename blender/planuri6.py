"""Planurile 3D ale ep. 006. PLAN=d_langa FR=1-150 SB_RES SB_SAMPLES SB_OUT. Sufix _v = vertical. Linie simplă, neelectrificată, câmp, noapte de iulie.
Trenul: 060-DA + vagoane de călători (24,5 x 2,83 x 4,05 m). Pozițiile sunt relative la X0; Dacia merge spre +X."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import bpy,math
from mathutils import Vector,Matrix
def ss(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def L(a,b,t): return tuple(p+(q-p)*t for p,q in zip(a,b))
X0=-150.
NOP=dict(NOAPTE='1',CAMP='1',UNIC='1',LEMN='1',HAZE='.0030',CER_N='1.15',LUNA='2.3'); STUD=dict(studio='1')
tr=lambda t,f=1:(.012*math.sin(t*23*f)+.007*math.sin(t*41*f))      # tremurul camerei montate pe mașină
P={
# trenul 313 trece, camera jos lângă linie
"d_tren":   dict(n=150,env=NOP,tren=lambda t:-62+27*t,cam=lambda t:((9,-4.6,1.0),(-14+3*t,.2,2.1),27),blur=.5),
# după tren: două faruri mici, pe șine
"d_apare":  dict(n=150,env=NOP,s=lambda t:-46+8.5*t,far=1,cam=lambda t:((3.5,-1.9,.42),(-20,-.1,.75),58),fs=5.6),
"d_langa":  dict(n=150,env=NOP,s=lambda t:-10+11*t,far=1,cam=lambda t:((-10+11*t+4.6-1.7*t/5*2,-5.6,1.25+tr(t)*.4),(-10+11*t-1.0,0,.72),32),blur=.45),
"d_roata":  dict(n=120,env=NOP,s=lambda t:11*t,far=1,lum=1,cam=lambda t:((11*t+.95,-2.05,.30+tr(t)*.3),(11*t-.08,-.80,.20),38),blur=.35,fs=5.6),
"d_sofer":  dict(n=150,env=NOP,s=lambda t:-20+12*t,far=1.6,cam=lambda t:((-20+12*t-.28,-.05,1.33+tr(t)*.35),(-20+12*t+14,0,.05),24),blur=.4,fs=11),
"d_sus":    dict(n=150,env=NOP,s=lambda t:-14+11*t,far=1.5,cam=lambda t:((-14+11*t-7.5+2*t,-7,15-1.0*t),(-14+11*t+5,0,0),30)),
"d_granita":dict(n=150,env=NOP,s=lambda t:-34+12*t,far=1,borna=1,cam=lambda t:((7.0,3.9,1.15),(-6+1.5*t,.4,1.0),28),blur=.45),
"d_final":  dict(n=210,env=NOP,s=lambda t:2+7*t+.4*t*t,far=1,cam=lambda t:((-7.5,-.1,.62+.10*ss(t/7)),(20,0,.62),40),fs=5.6),
"d_foisor": dict(n=150,env=NOP,s=lambda t:-24+12*t,far=1.4,foisor=1,cam=lambda t:((-9.5,-12.5,1.9),(-3+1.6*t,1.0,3.0),24)),
# trecerea de nivel
"d_astept": dict(n=150,env=dict(NOP,DRUM='-150'),drum=1,tren=lambda t:-70+27*t,parc=(-0.4,-8.6,math.pi/2),cam=lambda t:((-4.6,-14.5,1.55),(1.4,-1.0,1.7),27),blur=.45),
"d_pe_linie":dict(n=150,env=dict(NOP,DRUM='-150'),drum=1,s=lambda t:-1.6+3.6*ss(t/5),far=0,cam=lambda t:((6.2,-4.6,.95),(.3+1.2*ss(t/5),0,.62),32)),
"d_drum":   dict(n=120,env=dict(NOP,DRUM='-150'),drum=1,parcv=lambda t:(-.2,-34+20*ss(t/4.6)*1.0,math.pi/2),far=1.2,normal=1,cam=lambda t:((3.4,-5.0,1.05),(-.4,-17,.8),30)),
# atelier: fundal închis, lumină de atelier
"d_piese":  dict(n=150,env=STUD,explod=lambda t:ss((t-.7)/3.2),sina=1,armat=1,cam=lambda t:((4.6-.5*t/5,-5.0,2.3),(-1.0,0,.72),30),fs=11),
"d_ecart":  dict(n=150,env=STUD,ecart=lambda t:ss((t-2.2)/1.0),sine=1,cam=lambda t:((4.4,-.0,.62),(0,0,.34),44),fs=11),
"d_jante":  dict(n=150,env=STUD,doar='jante',cam=lambda t:((.05,-2.1,.62),(.0,0,.32),40),fs=8),
"d_potriv": dict(n=120,env=STUD,sine=1,sina=1,armat=0,cobor=lambda t:.55*(1-ss(t/2.2)),cam=lambda t:((3.6-.6*t/4,-2.4,.75),(-.05,-.35,.30),40),fs=8),
"d_grilaj": dict(n=120,env=STUD,sina=0,armat=2,gril=lambda t:ss((t-.3)/1.6),cam=lambda t:((3.3-.35*t/4,-2.1,.62),(.7,0,.36),36),fs=8),
"d_foi":    dict(n=150,env=STUD,sina=0,armat=1,foi=lambda t,k:ss((t-.4-k*.95)/.9),cam=lambda t:((1.9-1.1*t/5,-4.6,1.45),(-1.45,0,.72),32),fs=8),
"d_intreg": dict(n=150,env=STUD,sine=1,sina=1,armat=1,cam=lambda t:((-.9+6.6*math.cos(math.radians(-68+9*t)),6.6*math.sin(math.radians(-68+9*t)),1.55),(-1.0,0,.60),33),fs=11),
# ---- unghiuri noi, ca nicio scenă să nu se repete (ADR 009) ----
"d_apare2": dict(n=150,env=NOP,s=lambda t:-58+9*t,far=1,cam=lambda t:((9,1.5,2.5),(-30+4*t,0,.5),88),fs=5.6),
"d_titlu":  dict(n=150,env=NOP,s=lambda t:-5+8*t,far=1,cam=lambda t:((-7.0,4.6,.85),(4+6.4*t,0,.95),30),blur=.4),
"d_banda2": dict(n=120,env=NOP,s=lambda t:11*t,far=1,lum=1,cam=lambda t:((11*t+1.75,-1.75,.26+tr(t)*.3),(11*t-.1,-.76,.24),36),blur=.35,fs=5.6),
"d_tren2":  dict(n=150,env=NOP,tren=lambda t:-105+26*t,cam=lambda t:((22,2.9,1.5),(-30,.2,2.3),66),blur=.5),
"d_tren_spate":dict(n=120,env=NOP,tren=lambda t:219+24*t,cam=lambda t:((-9,-2.9,1.5),(22+12*t,-.2,2.0),36),blur=.4),
"d_tren3":  dict(n=150,env=NOP,tren=lambda t:-52+27*t,cam=lambda t:((3,5.0,.35),(-9+2.2*t,.3,2.7),22),blur=.5),
"d_astept2":dict(n=120,env=dict(NOP,DRUM='-150'),drum=1,tren=lambda t:-20+27*t,parc=(-0.4,-8.6,math.pi/2),cam=lambda t:((2.7,-3.6,.95+.05*t),(-.8,-9.2,.75),32),blur=.45),
"d_pe_linie2":dict(n=150,env=dict(NOP,DRUM='-150'),drum=1,s=lambda t:-1.6+3.6*ss(t/5),far=0,lum=1,cam=lambda t:((-9.5,3.6,1.5),(1.0+1.0*ss(t/5),0,.6),36)),
"d_fata":   dict(n=150,env=NOP,s=lambda t:-10+11*t,far=.7,cam=lambda t:((-10+11*t+7.2,1.5,.62+tr(t)*.3),(-10+11*t,0,.72),40),blur=.4),
"d_spate":  dict(n=150,env=NOP,s=lambda t:-10+11*t,far=1.2,cam=lambda t:((-10+11*t-9.6+.4*t,.9,1.15+tr(t)*.3),(-10+11*t+5,0,.7),34),blur=.4),
"d_sofer2": dict(n=120,env=NOP,s=lambda t:-20+12*t,far=1.6,cam=lambda t:((-20+12*t-2.6,.0,2.15+tr(t)*.3),(-20+12*t+15,0,.0),24),blur=.4,fs=11),
"d_sina_fuge":dict(n=90,env=NOP,s=lambda t:-20+12*t,far=1.6,cam=lambda t:((-20+12*t+1.15,-.25,.42+tr(t)*.25),(-20+12*t+6.5,-.72,.0),20),blur=.45,fs=8),
"d_lateral":dict(n=90,env=NOP,s=lambda t:-16+11*t,far=1,cam=lambda t:((8,-24,2.0),(-17+11*t,0,.85),92),blur=.45),
"d_foisor2":dict(n=120,env=NOP,s=lambda t:-26+12*t,far=1.4,foisor=1,cam=lambda t:((-1.0,8.25,7.95),(-20+11*t,0,.4),30)),
"d_foisor3":dict(n=120,env=NOP,s=lambda t:1+11*t,far=1.4,foisor=1,cam=lambda t:((-13,-5.0,1.4),(6+7*t,1.6,2.0),28)),
"d_final2": dict(n=150,env=NOP,s=lambda t:1+9*t,far=1.3,cam=lambda t:((-7+3*t,-.4,8.5+1.3*t),(12+9*t,0,0),34)),
"d_final3": dict(n=150,env=NOP,s=lambda t:-22+9*t,far=1.2,cam=lambda t:((2,-30,1.0),(-4+1.5*t,0,4.2),36)),
"d_sub":    dict(n=120,env=STUD,sine=1,sina=1,armat=0,cam=lambda t:((2.9,-.35+.25*t/4,.16),(-1.4,.05,.34),30),fs=11),
"d_cauciuc":dict(n=90,env=STUD,sina=0,armat=0,cam=lambda t:((1.05-.25*t/3,-2.25,.42),(0,-.72,.29),58),fs=8),
"d_aluneca":dict(n=120,env=STUD,ecart=lambda t:ss((t-1.0)/1.0),sine=1,cam=lambda t:((2.5,-2.2,.52),(0,-.42,.16),46),fs=11),
"d_aliniere":dict(n=150,env=STUD,sine=1,sina=1,armat=1,cobor=lambda t:.60*(1-ss(t/3.4)),cam=lambda t:((1.2,-1.6,5.4),(-1.15,0,0),36),fs=11),
"d_intreg2":dict(n=150,env=STUD,sine=1,sina=1,armat=1,cam=lambda t:((-1.1+6.4*math.cos(math.radians(122+8*t)),6.4*math.sin(math.radians(122+8*t)),2.3),(-1.1,0,.62),33),fs=11),
"d_potriv2":dict(n=120,env=STUD,sine=1,sina=1,armat=1,cam=lambda t:((-4.9+.5*t/4,-2.5,.62),(-2.35,-.45,.30),40),fs=8),
}
def vagon_cal(M,n):
    from kit import Mesh; import wagon as W,loco as LO
    r=LO.radacina(n); m=Mesh(); Lg=12.25
    V=M['cal_v']; m.box(-Lg,Lg,-1.415,1.415,1.10,3.35,V,.04)
    pr=[(1.40*math.cos(a),3.33+.72*math.sin(a)) for a in(math.radians(i*180/16) for i in range(17))]; m.strip(pr,-Lg,Lg,M['cal_a'],.02); m.poly([(-Lg,3.3),(-Lg,3.30001),(Lg,3.30001),(Lg,3.3)],-1.4,1.4,V)
    for e in(-1,1): m.poly([(e*(Lg-.02),3.3),(e*(Lg-.02),3.9),(e*Lg,3.9),(e*Lg,3.3)],-1.0,1.0,V); m.box(min(e*Lg,e*(Lg+.32)),max(e*Lg,e*(Lg+.32)),-.55,.55,1.25,3.2,M['cal_n'],.02); m.box(min(e*Lg,e*(Lg+.55)),max(e*Lg,e*(Lg+.55)),-.95,.95,.92,1.10,M['cal_n'],.02)
    m.box(-Lg+.2,Lg-.2,-1.2,1.2,.86,1.12,M['cal_n'],.03); m.box(-3.2,3.0,-1.1,1.1,.42,.88,M['cal_n'],.05)
    for i in range(10):
        x=-8.55+i*1.9; on=(i*7+len(n)*3+int(n[-1])*5)%4
        for sg in(-1,1): m.box(x-.60,x+.60,min(sg*1.405,sg*1.422),max(sg*1.405,sg*1.422),2.02,2.95,M['cal_n'],.01); m.box(x-.55,x+.55,min(sg*1.41,sg*1.428),max(sg*1.41,sg*1.428),2.07,2.90,M['cal_l' if on else 'cal_s'],.01)
    for x in(-10.9,10.9):
        for sg in(-1,1): m.box(x-.42,x+.42,min(sg*1.40,sg*1.421),max(sg*1.40,sg*1.421),1.15,3.2,M['cal_n'],.01); m.box(x-.40,x+.40,min(sg*1.40,sg*1.425),max(sg*1.40,sg*1.425),1.17,3.18,V,.01); m.box(x-.25,x+.25,min(sg*1.41,sg*1.43),max(sg*1.41,sg*1.43),2.15,2.95,M['cal_l'],.01)
    m.obj(n+'_c',r); s=Mesh()
    for cx in(-8.6,8.6): W.bogie(s,M,cx)
    s.obj(n+'_b',r); return r
def emis(n,c,f):
    m=bpy.data.materials.new(n); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*[q*.3 for q in c],1); b.inputs['Emission Color'].default_value=(*c,1); b.inputs['Emission Strength'].default_value=f; return m
def spot(p,tg,e,col,marime,rz=.1,par=None,bl=.8):
    l=D.lights.new('sp','SPOT'); l.energy=e; l.color=col; l.spot_size=marime; l.spot_blend=bl; l.shadow_soft_size=rz; o=D.objects.new('sp',l); bpy.context.scene.collection.objects.link(o); o.parent=par; o.location=p; o.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y').to_euler(); return o
def arie(p,tg,e,col,a,b):
    l=D.lights.new('ar','AREA'); l.energy=e; l.color=col; l.shape='RECTANGLE'; l.size=a; l.size_y=b; o=D.objects.new('ar',l); bpy.context.scene.collection.objects.link(o); o.location=p; o.rotation_euler=(Vector(tg)-Vector(p)).to_track_quat('-Z','Y').to_euler(); return o
if __name__=='__main__':
    pn=os.environ['PLAN']; VERT=pn.endswith('_v'); S=dict(P[pn] if pn in P else P[pn[:-2]]); ST='studio' in S['env']
    for k,v in S['env'].items(): os.environ.setdefault(k,v)
    from kit import *
    import wagon as W,loco as LO,scena,dacia as DA,time; t0=time.time(); W.D=D; W.bpy=bpy
    fr=os.environ.get('FR','1'); FR=list(range(int(fr.split('-')[0]),int(fr.split('-')[1])+1)) if '-' in fr else [int(q) for q in fr.split(',')]
    reset(); sc=bpy.context.scene; M=LO.mats(W.materials()); W.alte_materiale(M); MD=DA.mats_d(); cam_=S['cam']; mis=[]      # mis: funcții t -> pune pozițiile, cu obiectele lor
    M['cal_v']=paint('cal_v',(.045,.085,.060),rust=.12,dust=.25); M['cal_a']=paint('cal_a',(.20,.20,.19),rust=.3); M['cal_n']=simple('cal_n',(.02,.02,.021),(.045,.043,.04),14,.8); M['cal_l']=emis('cal_l',(1,.74,.40),4.5); M['cal_s']=simple('cal_s',(.012,.016,.018),(.02,.022,.024),4,.06)
    def cheie(o,f,*d): [o.keyframe_insert(k,frame=f) for k in d]
    if not ST:
        xs=[cam_((f-1)/30)[0][0]+X0 for f in FR]; scena.scena(M,False,min(xs)-(40 if 'tren' in S else 0),max(xs)+(0 if 'tren' in S else 45))
    else:
        s=Mesh(); s.box(-90,90,-90,90,-.75,-.262 if S.get('sine') else 0,simple('podea',(.045,.045,.047),(.075,.073,.07),2.2,.55,0,.004),0); s.obj('podea'); w=D.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[0].default_value=(.0016,.0020,.0028,1); w.node_tree.nodes['Background'].inputs[1].default_value=1
        arie((1.5,-4.5,5.2),(-1,0,.4),420,(1,.86,.68),4.5,2.0); arie((-7,4.5,3.8),(-1,0,.7),330,(.55,.70,1),2.2,3.2); arie((6.5,3.0,2.4),(0,0,.5),150,(1,.93,.84),1.2,2.4)
        sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; sc.view_settings.exposure=float(os.environ.get('EXP','.1'))
        if S.get('sine'):
            s=Mesh(); ot=simple('sina_st',(.36,.33,.30),(.22,.17,.13),9,.42,.85); su=simple('sina_su',(.62,.61,.59),(.45,.43,.41),5,.2,1); tl=simple('trav_st',(.12,.085,.055),(.06,.045,.03),6,.85,0,.01,(8,.6,8))
            for q in(-1,1): y=q*.7525; s.box(-9,9,y-.036,y+.036,-.045,0,su,.008); s.box(-9,9,y-.0085,y+.0085,-.14,-.04,ot); s.box(-9,9,y-.07,y+.07,-.172,-.145,ot,.004)
            for i in range(-14,15): s.box(i*.6-.13+.3,i*.6+.13+.3,-1.25,1.25,-.40,-.172,tl,.02)
            s.obj('cale_st')
    # ---- trenul 313 ----
    if 'tren' in S:
        c=LO.radacina('tren'); lc=LO.da(M); lc.parent=c; f_=emis('far_t',(1,.88,.66),70)
        for y,z,x,e in((-.115,3.80,7.52,3600),(.115,3.80,7.52,3600),(.86,1.92,8.05,900),(-.86,1.92,8.05,900)): q=Mesh(); q.cyl((x,y,z),(x+.012,y,z),.075,f_,20); q.obj('f',lc); spot((x+.06,y,z),(x+10,y,z-.55),e,(1,.88,.66),.42,.06,lc,.7)
        x=-8.5-13
        for k in range(8 if 'd_tren' in pn else 7): v=vagon_cal(M,f'cal{k}'); v.location.x=x; v.parent=c; x-=25.6
        if 'spate' in pn:      # felinarele roșii de la coada trenului
            fr_=emis('coada_r',(1,.05,.02),40); q=Mesh(); [q.cyl((-12.62,y,1.75),(-12.60,y,1.75),.07,fr_,16) for y in(-1.05,1.05)]; q.obj('coada',v); [spot((-12.7,y,1.75),(-20,y,.2),60,(1,.06,.03),1.4,.05,v) for y in(-1.05,1.05)]
        def tren(t,f): c.location.x=X0+S['tren'](t); cheie(c,f,'location')
        mis.append(tren)
    # ---- Dacia ----
    if S.get('doar')!='jante':
        sina=S.get('sina',0 if S.get('normal') or 'parc' in S or 'ecart' in S else 1); arm=S.get('armat',0 if 'ecart' in S else 1); car,RO=DA.dacia(MD,armat=bool(arm),sina=sina,aprins=S.get('far',0))
        if sina:
            for o in car.children:
                if not o.name.startswith('ax'): o.location.z+=DA.RS-DA.RT
        if 'explod' in S: 
            for o in list(car.children): o['b']=list(o.location)
        def masina(t,f):
            z=0; x=y=0; r=0; d=0
            if 's' in S: x=S['s'](t); d=x
            if 'parc' in S: x,y,r=S['parc']; z=-.52
            if 'parcv' in S: x,y,r=S['parcv'](t); d=y; z=-.52
            if 'rot' in S: r=S['rot'](t)
            if 'cobor' in S: z=S['cobor'](t)
            an=0
            if 'ecart' in S: u=S['ecart'](t); an=math.radians(7.4*u*u); y=.05*u+.656*(1-math.cos(an)); z=-.656*math.sin(an)
            car.location=((0 if ST else X0)+x,y,z); car.rotation_euler=(0,0,r)
            if 's' in S and S['s'](1)!=S['s'](0): car.location.z+=.004*math.sin(t*17); car.rotation_euler.x=.003*math.sin(t*5.3)
            car.rotation_euler.x+=an; cheie(car,f,'location','rotation_euler'); rr=DA.RS if sina else DA.RT
            for q in RO: q.rotation_euler.y=q['sg']*d/rr; cheie(q,f,'rotation_euler')
            if 'explod' in S:
                u=S['explod'](t); o_=lambda n:next(o for o in car.children if o.name.startswith(n)); EX={}
                for n,d_ in EX.items(): o=o_(n); b=Vector(o['b']); o.location=b+Vector(d_)*u; cheie(o,f,'location')
                for o in car.children:
                    if o.name.startswith('ax'): b=Vector(o['b']); o.location=b+Vector((.0,math.copysign(.85,b.y)*u,.0)); cheie(o,f,'location')
        mis.append(masina)
        if 'tren' in S and 'parc' not in S: [setattr(o,'hide_render',True) for o in car.children_recursive]      # trenul trece singur
        if S.get('lum'): spot((X0,0,0),(X0,0,-1),1,(1,1,1),.1); l=spot((1.7,-1.9,1.0),(0,-.75,.2),38,(.62,.74,1),1.1,.3,car)
        A=next((o for o in car.children if o.name.startswith('armura')),None)
        if A and('foi' in S or 'gril' in S or 'explod' in S):      # armura, ruptă în piese: fiecare vine la locul ei
            bpy.ops.object.select_all(action='DESELECT'); A.select_set(True); bpy.context.view_layer.objects.active=A; bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='LOOSE'); bpy.ops.object.mode_set(mode='OBJECT'); BU=[o for o in car.children if o.name.startswith('armura')]
            G={}
            for o in BU:
                c_=sum((Vector(v) for v in o.bound_box),Vector())/8
                k='g' if c_.x>.35 else ('f',1 if c_.y>0 else -1,0 if c_.x>-1.405 else 1 if c_.x>-2.025 else 2); G.setdefault(k,[]).append(o); o['b']=list(o.location)
            def piese(t,f):
                for k,O in G.items():
                    if k=='g': u=S['gril'](t) if 'gril' in S else 1-S['explod'](t) if 'explod' in S else 1; d=Vector((.95,0,-.05))
                    else: u=S['foi'](t,k[2]) if 'foi' in S else 1-S['explod'](t) if 'explod' in S else 1; d=Vector((0,k[1]*(1.15 if 'foi' in S else .55),.0))
                    for o in O:
                        o.location=Vector(o['b'])+d*(1-u); o.hide_render=(S.get('armat')==2 and k!='g'); cheie(o,f,'location')
            mis.append(piese)
            if S.get('armat')==2: [setattr(o,'hide_render',True) for k,O in G.items() if k!='g' for o in O]
        if 'ecart' in S:      # se vede doar puntea: caroseria devine o umbră subțire
            for o in car.children:
                if o.name.startswith(('caros','cabina','detalii')): o.hide_render=True
            s=Mesh(); s.cyl((0,-.64,DA.RT),(0,.64,DA.RT),.035,MD['otel'],20); s.obj('osie',car)
            for q in RO:
                if q.parent.location.x<-1: q.hide_render=True
    else:
        a=DA.roata_drum(MD); b=DA.roata_sina(MD)
        def jante(t,f):
            for o,x,r_ in((a,-.36,DA.RT),(b,.34,DA.RS+.024)): o.location=(x,0,r_); o.rotation_euler=(0,0,math.pi+math.radians(-34+t*17)); cheie(o,f,'rotation_euler','location')
        mis.append(jante)
    # ---- decor propriu ----
    if S.get('drum'):
        s=Mesh(); pm=simple('drum_p',(.20,.155,.105),(.30,.245,.17),2.4,.95,0,.03); i=s.mi(pm); hz=lambda y:-.03 if abs(y)<1.9 else -.03-.50*ss((abs(y)-1.9)/5.5); Y=[-60+j*.4 for j in range(301)]; G_=[[s.bm.verts.new((X0+x+.25*math.sin(y*.13),y,hz(y)+.025*math.sin(x*2.6+y*.7)+.018*math.sin(y*2.3+x)-(.05 if abs(abs(x)-.75)<.22 and abs(y)>2.2 else 0)-.80*ss((abs(x)-1.9)/1.7))) for x in(k*.2-3.6 for k in range(37))] for y in Y]
        for p,q in zip(G_,G_[1:]):
            for k in range(36):
                if abs(p[k].co.y)<.95: continue
                f=s.bm.faces.new((p[k],p[k+1],q[k+1],q[k])); f.material_index=i; f.smooth=True
        ld=simple('dulapi',(.16,.125,.09),(.08,.062,.045),4,.9,0,.02,(.6,8,8))
        for k in range(6): s.box(X0-2.4,X0+2.4,-.64+k*.216,-.64+k*.216+.20,-.16,-.012,ld,.012)
        for sg in(-1,1): s.box(X0-2.4,X0+2.4,min(sg*.83,sg*1.02),max(sg*.83,sg*1.02),-.16,-.012,ld,.012)
        al=simple('sant_alb',(.55,.54,.50),(.34,.32,.28),6,.8); ro=simple('sant_rosu',(.42,.03,.025),(.25,.03,.02),6,.7)       # crucea Sf. Andrei
        for xx,yy in((3.0,-4.2),(-3.0,4.2)):
            s.cyl((X0+xx,yy,-.7),(X0+xx,yy,2.7),.045,M['steel'],12); fy=-.05 if yy<0 else .05
            for an in(.5,-.5):
                R_=Matrix.Rotation(an,3,'Y'); s.box(X0+xx-.55,X0+xx+.55,yy+fy-.012,yy+fy+.012,2.38,2.53,al,.004,R_,(X0+xx,yy,2.455))
                for e in(-1,1): s.box(X0+xx+e*.43-.12,X0+xx+e*.43+.12,yy+fy-.016,yy+fy+.016,2.38,2.53,ro,.004,R_,(X0+xx,yy,2.455))
        s.obj('drum')
    if S.get('borna'):
        s=Mesh(); al=simple('b_alb',(.60,.59,.55),(.42,.40,.36),7,.85)
        for k,cc in enumerate([(.012,.05,.22),(.62,.46,.03),(.42,.025,.03)]*2): s.box(X0-.09,X0+.09,2.75,2.93,-.6+k*.36,-.6+(k+1)*.36,simple(f'b{k}',cc,tuple(q*.7 for q in cc),7,.75),.006)
        s.box(X0-.11,X0+.11,2.73,2.95,1.56,1.62,al,.01); 
        for x in range(-40,60,6): s.box(X0+.6,X0+.7,-60+0,-60+.1,-.6,.9,al) if x==-40 else None
        for q in range(4,40,3): [s.box(X0+.3,X0+.38,sg*q-.04,sg*q+.04,-.7,1.35,al,.006) for sg in(-1,1)]
        for q in range(4,37,3):
            for sg in(-1,1): [s.cyl((X0+.34,sg*q,z),(X0+.34,sg*(q+3),z),.004,M['steel'],5) for z in(.1,.5,.9,1.25)]
        s.obj('granita')
    if S.get('foisor'):
        s=Mesh(); lm=simple('f_lemn',(.17,.13,.09),(.09,.07,.05),7,.92,0,.01,(8,8,.7)); X_,Y_=X0-1.0,9.5; h=6.2
        for a in(-1,1):
            for b in(-1,1): s.cyl((X_+a*1.35,Y_+b*1.35,-.7),(X_+a*.95,Y_+b*.95,h),.085,lm,10)
            s.cyl((X_+a*1.3,Y_-1.3,.4),(X_+a*1.0,Y_+1.0,h-.6),.04,lm,8); s.cyl((X_-1.3,Y_+a*1.3,.4),(X_+1.0,Y_+a*1.0,h-.6),.04,lm,8)
        s.box(X_-1.3,X_+1.3,Y_-1.3,Y_+1.3,h,h+.10,lm,.01)
        for k in range(9): s.box(X_-1.25+k*.28,X_-1.0+k*.28,Y_-1.28,Y_-1.24,h+.1,h+1.05,lm,.006); s.box(X_-1.28,X_-1.24,Y_-1.25+k*.28,Y_-1.0+k*.28,h+.1,h+1.05,lm,.006); s.box(X_+1.24,X_+1.28,Y_-1.25+k*.28,Y_-1.0+k*.28,h+.1,h+1.05,lm,.006)
        for a in(-1,1):
            for b in(-1,1): s.cyl((X_+a*1.2,Y_+b*1.2,h),(X_+a*1.2,Y_+b*1.2,h+2.2),.06,lm,8)
        A_=[s.bm.verts.new((X_+a*1.7,Y_+b*1.7,h+2.15)) for a,b in((-1,-1),(1,-1),(1,1),(-1,1))]; T_=s.bm.verts.new((X_,Y_,h+3.0)); i=s.mi(lm)
        for a,b in zip(A_,A_[1:]+A_[:1]): s.bm.faces.new((a,b,T_)).material_index=i
        s.bm.faces.new(A_).material_index=i
        for k in range(18): s.cyl((X_+1.6-.2,Y_-1.75+k*.028-.0,-.4+k*.37),(X_+1.6+.3,Y_-1.75+k*.028,-.4+k*.37),.022,lm,6)
        for q in(1.38,1.92): s.cyl((X_+q,Y_-1.75,-.7),(X_+q,Y_-1.25,h+.9),.035,lm,8)
        s.obj('foisor'); l=D.lights.new('felinar','POINT'); l.energy=26; l.color=(1,.66,.33); l.shadow_soft_size=.06; o=D.objects.new('felinar',l); sc.collection.objects.link(o); o.location=(X_,Y_+.4,h+1.9)
    # ---- camera ----
    cd=D.cameras.new('cam'); cam=D.objects.new('cam',cd); sc.collection.objects.link(cam); sc.camera=cam; cam.rotation_mode='QUATERNION'; cd.dof.use_dof=True; cd.dof.aperture_fstop=S.get('fs',8); last=None; bz=0 if ST else X0
    for f in sorted({g for q in FR for g in(q-1,q,q+1)}):
        t=(f-1)/30; p,tg,le=cam_(t); p=Vector(p)+Vector((bz,0,0)); tg=Vector(tg)+Vector((bz,0,0)); cam.location=p; q=(tg-p).to_track_quat('-Z','Y')
        if last and last.dot(q)<0: q.negate()
        last=q; cam.rotation_quaternion=q; cd.lens=le*(.80 if VERT else 1); cd.dof.focus_distance=(tg-p).length; cheie(cam,f,'location','rotation_quaternion'); cd.dof.keyframe_insert('focus_distance',frame=f); cd.keyframe_insert('lens',frame=f)
        for m in mis: m(t,f)
    scena.setari(); W_,H_=sc.render.resolution_x,sc.render.resolution_y
    if VERT and W_>H_: sc.render.resolution_x,sc.render.resolution_y=H_,W_
    sc.render.use_motion_blur='blur' in S; sc.render.motion_blur_shutter=S.get('blur',.4); sc.render.fps=30; sc.frame_end=700
    out=os.environ.get('SB_OUT','/tmp/d6/')+pn+'_'; os.makedirs(os.path.dirname(out),exist_ok=True); print('construit',round(time.time()-t0),flush=True)
    for f in FR: sc.frame_set(f); sc.render.filepath=f'{out}{f:04d}'; bpy.ops.render.render(write_still=True); print('gata',f,round(time.time()-t0),flush=True)
