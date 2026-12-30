"""Vagon Habbins CFR Marfă (seria 2770), după fotografia trenului real (Giurgiu, 17 iul 2011) și datele de pe transport-in-comun.ro:
23,264 m peste tampoane; 17,724 m între pivoții boghiurilor; boghiu Y25, ampatament 1,8 m; roată 0,92 m; cutie utilă 22 m.
x = lungul trenului, z=0 la fața superioară a șinei. Două pereți culisanți pe fiecare parte."""
import math,random
from kit import *
LOB=23.264; PIV=8.862; BL=11.08; FL=1.22
def materials():
    M={}
    M['wall']=paint('perete',(.235,.24,.222),rust=.6,dust=.45)
    M['rib']=paint('nervura',(.33,.30,.215),rust=.75,dust=.55,off=40)
    M['beam']=paint('grinda',(.31,.30,.26),rust=.45,off=11)
    M['roof']=paint('acoperis',(.25,.23,.185),rust=.6,dust=.55,off=60,low=(-9,-8))
    M['frame']=paint('sasiu',(.21,.205,.185),rust=.75,low=(.4,1.3),off=80)
    M['post']=paint('stalp',(.56,.57,.56),rust=.25,dust=.15,off=33)
    M['end']=paint('capat',(.27,.265,.235),rust=.5,off=95)
    M['bogie']=simple('boghiu',(.035,.028,.022),(.11,.07,.042),14,.9,.1,.012)
    M['steel']=simple('otel',(.05,.045,.04),(.13,.10,.075),20,.62,.7,.004)
    M['tread']=simple('bandaj',(.42,.41,.40),(.28,.26,.24),30,.28,1,.001)
    M['wood']=simple('podea',(.20,.145,.09),(.085,.06,.04),5,.9,0,.008,(7,.4,7))
    M['inner']=paint('interior',(.24,.24,.22),rust=.5,off=120,low=(1.2,1.7))
    M['blue']=worn('litere',(.03,.10,.34),.62)
    M['white']=worn('inscriptii',(.62,.62,.58),.62)
    M['tb']=worn('t_albastru',(.05,.12,.33),.63);M['ty']=worn('t_galben',(.62,.36,.02),.66);M['tr']=worn('t_rosu',(.42,.045,.03),.63)
    M['yel']=simple('galben',(.55,.33,.03),(.25,.13,.03),12,.6)
    M['sigiliu']=simple('sigiliu',(.55,.56,.56),(.35,.35,.35),60,.4,.6,.001)
    return M
def prof(y=1.44,z0=1.13,zc=3.02,top=(.36,4.17),n=14):
    """peretele: drept până la streașină, apoi curbă spre coamă"""
    P=[(y,z0),(y,zc)]
    # sfert de super-elipsă
    ty,tz=top
    for i in range(1,n+1):
        a=i/n*math.pi/2; P.append((ty+(y-ty)*math.cos(a)**.80,zc+(tz-zc)*math.sin(a)**.92))
    return P
def wall(M,side,half,letters='',sigiliu='intact'):
    """un perete culisant; originea lui e chiar vagonul, ca să se poată deplasa pe x"""
    s=Mesh(); sg=side; x0,x1=(-BL+.03,-.055) if half<0 else (.055,BL-.03)
    P=prof(); sgn=lambda p:[(sg*y,z) for y,z in p]
    k=1 if sg>0 else -1
    lo=[(1.44,1.50),(1.44,3.02)]; hi=P[1:]
    inn=-.03 if sg<0 else .03
    s.strip(sgn([(1.405,1.42),(1.405,3.0)]),x0,x1,M['wall'],thick=inn,smooth=False)
    s.strip(sgn(prof(1.42)[1:]),x0,x1,M['roof'],thick=inn)
    # grinda de jos, cu buza rabatuta
    y=lambda a,b:(min(sg*a,sg*b),max(sg*a,sg*b))
    s.box(x0+.006,x1-.006,*y(1.36,1.475),1.13,1.43,M['beam'],.012)
    s.box(x0+.01,x1-.01,*y(1.40,1.50),1.105,1.145,M['beam'],.006)
    s.box(x0+.008,x1-.008,*y(1.37,1.468),2.98,3.10,M['beam'],.014)
    n=10; w=(x1-x0)/n; xs=[x0+i*w for i in range(n+1)]
    for i,x in enumerate(xs):
        e=i in(0,n); a=.05 if e else .032; xx=min(max(x,x0+a),x1-a)
        s.box(xx-a,xx+a,*y(1.40,1.478 if e else 1.462),1.40,3.0,M['post'] if (e and ((half<0)==(i==n))) else M['rib'],.007)
    # nervuri curbe pe acoperis
    pr=[(yy+.018*(1 if j<9 else .4),z+.02*(j/14)) for j,(yy,z) in enumerate(prof(1.42)[1:])]
    for i,x in enumerate(xs):
        a=.045 if i in(0,n) else .022; xx=min(max(x,x0+a),x1-a); s.strip(sgn(pr),xx-a,xx+a,M['post'] if (i in(0,n) and ((half<0)==(i==n))) else M['roof'],thick=inn*1.4)
    # suruburi pe grinda, role si carlige dedesubt
    for i in range(n):
        for d in (.28,.40,.52): s.cyl((xs[i]+w*d,sg*1.475,1.33),(xs[i]+w*d,sg*1.484,1.33),.011,M['bogie'],8)
    for x in (x0+.9,x0+3.6,x1-3.6,x1-.9):
        s.poly([(x-.10,1.12),(x+.10,1.12),(x+.02,.985),(x-.06,.985)],*y(1.38,1.46),M['steel'])
    # maner cu bara de inchidere la capatul dinspre mijloc
    xm=(x1-.16) if half<0 else (x0+.16)
    s.cyl((xm,sg*1.50,1.30),(xm,sg*1.50,2.55),.016,M['steel'],10)
    for z in (1.36,1.9,2.48): s.box(xm-.035,xm+.035,*y(1.46,1.525),z-.03,z+.03,M['steel'],.005)
    s.box(xm-.02,xm+.02,*y(1.515,1.55),1.62,1.86,M['steel'],.006)
    # sigiliul: sarma trecuta prin incuietoare + discul de plumb. rupt = sarma desfacuta, atarna
    s.cyl((xm,sg*1.54,1.70),(xm,sg*1.602,1.70),.0065,M['steel'],10); s.cyl((xm,sg*1.600,1.70),(xm,sg*1.607,1.70),.012,M['steel'],12)
    if sigiliu=='rupt':
        Q=[Vector(q) for q in ((xm+.012,sg*1.585,1.722),(xm+.02,sg*1.55,1.70),(xm+.036,sg*1.574,1.64),(xm+.027,sg*1.58,1.56),(xm+.055,sg*1.575,1.49),(xm+.075,sg*1.57,1.44))]
        s.tube([.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3) for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:]) for t in [k/12 for k in range(13)]],.0021,M['sigiliu'],8); s.cyl((xm+.055,sg*1.566,1.475),(xm+.055,sg*1.582,1.475),.018,M['sigiliu'],20)
    else:
        P=[(xm+.026*math.sin(a),sg*1.578,1.656+.053*math.cos(a)) for a in [k*math.pi/8 for k in range(17)]]; s.tube(P,.0024,M['sigiliu'],6); s.cyl((xm,sg*1.566,1.594),(xm,sg*1.584,1.594),.021,M['sigiliu'],24); s.torus((xm,sg*1.584,1.594),.015,.0016,M['sigiliu'],'Y',20,5)
    o=s.obj(f'perete_{side}_{half}')
    # inscriptii: cate o litera pe panou
    k=0
    for ch,pi in letters:
        cx=xs[pi]+w/2; t=D.curves.new('lit','FONT'); t.body=ch; t.size=.62; t.align_x='CENTER'; t.shear=.22; t.offset=.012
        ob=D.objects.new('lit',t); bpy.context.scene.collection.objects.link(ob); ob.data.materials.append(M['blue'])
        ob.rotation_euler=(math.pi/2,0,0 if sg<0 else math.pi); ob.location=(cx,sg*1.4085,2.34); ob.parent=o
    s2=Mesh()
    if half>0 or 1:
        c=xs[4 if half*sg<0 else 1]+w*.5; e=1.409
        for j,mm in enumerate(('tb','ty','tr')): s2.box(c-.27,c+.27,*y(e,e+.0015),2.02-.075*j-.07,2.02-.075*j,M[mm])
        rnd=random.Random(5+half); c=xs[8 if half>0 else 0]+w*.5
        for r in range(9):
            xa=c-.34
            while xa<c+.25:
                L=rnd.uniform(.03,.11)
                if rnd.random()<.75: s2.box(xa,xa+L,*y(e,e+.0015),2.05-r*.075,2.05-r*.075+.035,M['white'])
                xa+=L+.025
    s2.obj('inscr',o)
    return o
def bogie(s,M,cx):
    for ax in (cx-.9,cx+.9):
        s.cyl((ax,-.98,.46),(ax,.98,.46),.075,M['steel'],16)
        for sg in (-1,1):
            s.cyl((ax,sg*.685,.46),(ax,sg*.82,.46),.46,M['tread'],48); s.cyl((ax,sg*.675,.46),(ax,sg*.69,.46),.49,M['steel'],48)
            s.cyl((ax,sg*.815,.46),(ax,sg*.832,.46),.415,M['bogie'],40); s.cyl((ax,sg*.82,.46),(ax,sg*.86,.46),.12,M['bogie'],20)
            y=lambda a,b:(min(sg*a,sg*b),max(sg*a,sg*b))
            s.box(ax-.17,ax+.17,*y(.90,1.13),.33,.60,M['bogie'],.03); s.cyl((ax,sg*1.12,.46),(ax,sg*1.165,.46),.115,M['bogie'],20)
            for d in (-.27,.27):
                s.cyl((ax+d,sg*1.01,.36),(ax+d,sg*1.01,.66),.055,M['bogie'],14)
                for q in range(6): s.torus((ax+d,sg*1.01,.375+q*.05),.078,.017,M['steel'],'Z',18,6)
            s.box(ax-.40,ax+.40,*y(.90,1.12),.30,.365,M['bogie'],.012)
    for sg in (-1,1):
        y=(min(sg*.90,sg*1.10),max(sg*.90,sg*1.10))
        s.poly([(cx-1.42,.66),(cx-1.42,.80),(cx-.5,.86),(cx+.5,.86),(cx+1.42,.80),(cx+1.42,.66),(cx+.62,.66),(cx+.42,.50),(cx-.42,.50),(cx-.62,.66)],*y,M['bogie'])
    s.box(cx-.22,cx+.22,-1.0,1.0,.55,.88,M['bogie'],.02); s.cyl((cx,0,.86),(cx,0,1.0),.22,M['steel'],24)
    for e in (-1.42,1.36): s.box(cx+e,cx+e+.07,-1.05,1.05,.66,.78,M['bogie'],.008)
def wagon(M,name='vagon',opened=0,letters=True,cargo=False,sigiliu=None):
    sigiliu=sigiliu or ('rupt' if opened else 'intact')
    root=D.objects.new(name,None); bpy.context.scene.collection.objects.link(root)
    s=Mesh()
    for c in (-PIV,PIV): bogie(s,M,c)
    # sasiu: lonjeroane cu burta intre boghiuri
    for sg in (-1,1):
        y=(min(sg*1.27,sg*1.31),max(sg*1.27,sg*1.31))
        pts=[(-BL,1.08),(-BL,.86),(-7.35,.84),(-6.1,.40),(6.1,.40),(7.35,.84),(BL,.86),(BL,1.08)]
        s.poly(pts,*y,M['frame'])
        f=(min(sg*1.20,sg*1.37),max(sg*1.20,sg*1.37))
        s.box(-6.1,6.1,*f,.375,.405,M['frame'],.004); s.box(-BL,BL,*f,1.06,1.095,M['frame'],.004)
        for q in (-1,1): 
            L=math.hypot(1.25,.44); a=math.atan2(.44,1.25)
            s.box(q*6.725-L/2,q*6.725+L/2,*f,.61,.64,M['frame'],rot=Matrix.Rotation(-q*a,4,'Y') if 1 else None,piv=(q*6.725,0,.62))
        for i in range(-5,6): s.box(i*1.12-.008,i*1.12+.008,min(sg*1.31,sg*1.36),max(sg*1.31,sg*1.36),.405,1.06,M['frame'])
        # sina de culisare
        s.cyl((-BL+.1,sg*1.455,.965),(BL-.1,sg*1.455,.965),.021,M['steel'],12)
        for i in range(-9,10): s.box(i*1.2-.025,i*1.2+.025,min(sg*1.30,sg*1.46),max(sg*1.30,sg*1.46),.93,.955,M['steel'],.004)
        # volanul franei, ventil, conducte
        s.torus((-1.9,sg*1.42,.70),.185,.014,M['yel'],'Y')
        for a in range(4): s.cyl((-1.9,sg*1.42,.70),(-1.9+.18*math.cos(a*1.571+.4),sg*1.42,.70+.18*math.sin(a*1.571+.4)),.009,M['yel'],8)
        s.cyl((-1.9,sg*1.30,.70),(-1.9,sg*1.43,.70),.02,M['steel'],10)
        s.box(2.1,2.75,min(sg*1.31,sg*1.33),max(sg*1.31,sg*1.33),.58,.86,M['white'])
        for qx in (-10.6,10.6):
            s.tube([(qx,sg*1.30,.95),(qx,sg*1.36,.60),(qx,sg*1.36,.42)],.013,M['steel'],8); s.box(qx-.19,qx+.19,min(sg*1.22,sg*1.44),max(sg*1.22,sg*1.44),.40,.42,M['steel'],.004)
    s.box(-7.2,7.2,-.17,.17,.62,1.06,M['frame'],.01)
    for i in range(-10,11): s.box(i*1.05-.04,i*1.05+.04,-1.27,1.27,.90,1.06,M['frame'])
    s.cyl((-3.8,.5,.74),(-2.5,.5,.74),.19,M['bogie'],24); s.cyl((1.2,-.35,.70),(1.85,-.35,.70),.17,M['bogie'],20); s.tube([(-11.3,.32,.93),(-8,.32,.93),(-6,.32,.80),(6,.32,.80),(8,.32,.93),(11.3,.32,.93)],.022,M['steel'],10)
    # podea
    s.box(-BL+.05,BL-.05,-1.33,1.33,1.10,FL-.01,M['wood'],0)
    rp=random.Random(4)
    for i in range(-80,81):
        h=rp.uniform(0,.005); s.box(i*.137-.065,i*.137+.065,-1.328,1.328,FL-.02,FL+.001+h,M['wood'],.003)
        for yy in (-1.1,-.4,.4,1.1): s.cyl((i*.137,yy,FL),(i*.137,yy,FL+.002+h),.006,M['steel'],8)
    # capete, coama, stalp central
    for q in (-1,1):
        x=q*BL; xa,xb=sorted((x,x-q*.05)); P=[(yy,zz) for yy,zz in prof(1.38)]; full=[(-a,b) for a,b in P]+[(a,b) for a,b in P[::-1]]
        A=[s.bm.verts.new((xa,a,b)) for a,b in full];B=[s.bm.verts.new((xb,a,b)) for a,b in full]; i0=s.mi(M['end'])
        for f in [s.bm.faces.new(A),s.bm.faces.new(B[::-1])]+[s.bm.faces.new((A[i],A[(i+1)%len(A)],B[(i+1)%len(A)],B[i])) for i in range(len(A))]: f.material_index=i0
        o=(x,x+q*.09); xs=sorted(o)
        for yy in (-1.30,-.45,.45,1.30): s.box(*xs,yy-.05,yy+.05,1.05,3.95 if abs(yy)<1 else 3.1,M['end'],.01)
        for zz in (1.25,2.15,3.0): s.box(min(x,x+q*.072),max(x,x+q*.072),-1.322,1.322,zz-.047,zz+.047,M['end'],.008)
        # traversa frontala, tampoane, cupla cu surub, scara
        s.box(min(x,x+q*.10),max(x,x+q*.10),-1.32,1.32,.88,1.20,M['frame'],.012)
        for yy in (-.875,.875):
            s.box(min(x+q*.09,x+q*.13),max(x+q*.09,x+q*.13),yy-.2,yy+.2,.87,1.24,M['steel'],.01)
            s.cyl((x+q*.10,yy,1.06),(x+q*.36,yy,1.06),.115,M['bogie'],24); s.cyl((x+q*.30,yy,1.06),(x+q*.50,yy,1.06),.085,M['tread'],20); s.cyl((x+q*.50,yy,1.06),(x+q*.545,yy,1.06),.225,M['steel'],36)
        s.box(min(x,x+q*.36),max(x,x+q*.36),-.05,.05,.97,1.09,M['bogie'],.02); s.torus((x+q*.38,0,.98),.07,.026,M['bogie'],'Y',20,8)
        s.cyl((x+q*.36,0,.93),(x+q*.38,0,.55),.028,M['steel'],10); s.torus((x+q*.38,0,.48),.075,.02,M['bogie'],'X',18,6)
        for yy in (-.33,.33): s.tube([(x+q*.1,yy,.93),(x+q*.24,yy,.80),(x+q*.32,yy*.9,.62),(x+q*.40,yy*.8,.66)],.024,M['bogie'],10)
        for yy in (-1.22,1.22): s.tube([(x+q*.09,yy,1.3),(x+q*.15,yy,1.32),(x+q*.15,yy,2.35),(x+q*.09,yy,2.38)],.014,M['yel'],8)
    s.box(-BL-.06,BL+.06,-.43,.43,4.15,4.205,M['roof'],.012); s.box(-BL-.06,BL+.06,-.60,.60,4.203,4.235,M['roof'],.008); s.box(-BL-.06,BL+.06,-.10,.10,4.232,4.27,M['roof'],.01)
    for sg in (-1,1): s.strip([(sg*a,b) for a,b in prof(1.36)],-.05,.05,M['post'],thick=-.06 if sg<0 else .06)
    s.box(-BL+.06,BL-.06,-.16,.16,4.02,4.15,M['inner'],.01)
    for sg in (-1,1): s.box(-BL+.06,BL-.06,sg*.30-.02,sg*.30+.02,4.08,4.15,M['inner'])
    body=s.obj(name+'_corp',root)
    T=[('C',1),('F',2),('R',3),('M',5),('A',6),('R',7),('F',8),('A',9)]; L={(-1,1):T,(-1,-1):[],(1,-1):[(a,9-b) for a,b in T],(1,1):[]}
    W={}
    for sd in (-1,1):
        for h in (-1,1): w=wall(M,sd,h,L[(sd,h)] if letters else [],sigiliu if h>0 or opened else 'intact'); w.parent=root; W[(sd,h)]=w
    if opened: W[(-1,1)].location=(-opened*(BL-.05),-.115*min(1,opened*8),.0)
    if cargo: crates(M,root)
    return root,W
def crate(M,seed=0):
    """lada de lemn cu 20 de focoase: ~58x48x22 cm"""
    r=random.Random(seed); s=Mesh(); w=M['lada']; L,B,H=.58,.48,.22
    for z in (0,.075,.15):
        for sg in (-1,1): s.box(-L/2,L/2,sg*B/2-.009,sg*B/2+.009,z+.003,z+.070,w,.002); s.box(sg*L/2-.009,sg*L/2+.009,-B/2,B/2,z+.003,z+.070,w,.002)
    for i in range(5): s.box(-L/2-.005,L/2+.005,-B/2+i*B/5+.002,-B/2+(i+1)*B/5-.002,H,H+.016,w,.002)
    s.box(-L/2,L/2,-B/2,B/2,-.01,.004,w)
    for x in (-.2,.2):
        for sg in (-1,1): s.box(x-.03,x+.03,sg*(B/2+.010)-.010,sg*(B/2+.010)+.010,0,H,w,.002)
        s.box(x-.03,x+.03,-B/2,B/2,H+.016,H+.034,w,.002)
    for sg in (-1,1): s.tube([(sg*(L/2+.01),-.09,.13),(sg*(L/2+.045),-.07,.10),(sg*(L/2+.045),.07,.10),(sg*(L/2+.01),.09,.13)],.007,M['franghie'],8)
    return s.obj('lada')
def pallet(M,root,x,y):
    s=Mesh();w=M['palet']
    for i in range(7): s.box(x-.6+i*.183,x-.6+i*.183+.10,y-.4,y+.4,FL+.122,FL+.144,w,.002)
    for yy in (-.35,0,.35):
        for xx in (-.53,0,.53): s.box(x+xx-.07,x+xx+.07,y+yy-.05,y+yy+.05,FL+.022,FL+.10,w,.003)
        s.box(x-.6,x+.6,y+yy-.05,y+yy+.05,FL+.10,FL+.122,w); s.box(x-.6,x+.6,y+yy-.05,y+yy+.05,FL,FL+.022,w)
    s.obj('palet',root)
def crates(M,root):
    c=crate(M); c.hide_render=True; r=random.Random(3); top=FL+.15
    def put(x,y,z,a):
        o=D.objects.new('lada_i',c.data); bpy.context.scene.collection.objects.link(o); o.parent=root; o.location=(x,y,z); o.rotation_euler=(0,0,a)
    # doua paleti plini, unul la marginea usii din care lipsesc patru lazi
    for px,py,lay in ((6.0,.25,4),(7.6,.15,3),(9.1,-.72,2)):
        pallet(M,root,px,py)
        for l in range(lay):
            for i in (-1,1):
                for j in (-1,1):
                    if (px==9.1 and (l==1)): continue
                    put(px+i*.30,py+j*.245 if 1 else 0,top+l*.262,r.uniform(-.03,.03))

# ---------------- celelalte vagoane ale trenului (cote uzuale UIC, aproximative) ----------------
def alte_materiale(M):
    M['maro']=paint('maro',(.125,.040,.026),rust=.6,dust=.12,off=410); M['maro_ac']=paint('maro_ac',(.16,.075,.05),rust=.6,dust=.6,off=420,low=(-9,-8)); M['cist_n']=paint('cist_n',(.030,.028,.026),dirt=(.07,.055,.04),rust=.45,dust=.3,off=430,low=(1.3,2.2)); M['cist_g']=paint('cist_g',(.22,.22,.205),rust=.55,dust=.4,off=440,low=(1.3,2.2)); M['eaos']=paint('eaos',(.12,.042,.028),rust=.9,dust=.2,off=450)
def capete(s,M,X,z=1.06,mat='frame'):
    """traversa frontala, tampoane, cupla, la x=±X; tampoanele ies 0,62 m"""
    for q in (-1,1):
        x=q*X; s.box(min(x,x-q*.12),max(x,x-q*.12),-1.3,1.3,.88,1.22,M[mat],.012)
        for yy in (-.875,.875): s.cyl((x,yy,z),(x+q*.34,yy,z),.115,M['bogie'],22); s.cyl((x+q*.3,yy,z),(x+q*.58,yy,z),.085,M['tread'],18); s.cyl((x+q*.58,yy,z),(x+q*.62,yy,z),.225,M['steel'],32)
        s.box(min(x,x+q*.4),max(x,x+q*.4),-.05,.05,.97,1.09,M['bogie'],.02); s.torus((x+q*.42,0,.98),.07,.026,M['bogie'],'Y',18,6); s.cyl((x+q*.40,0,.93),(x+q*.42,0,.55),.028,M['steel'],8)
        for yy in (-.33,.33): s.tube([(x,yy,.93),(x+q*.14,yy,.80),(x+q*.24,yy*.9,.62),(x+q*.32,yy*.8,.66)],.024,M['bogie'],8)
def Y(sg,a,b): return (min(sg*a,sg*b),max(sg*a,sg*b))
def cisterna(M,name,mat='cist_n'):
    """4 osii, 14,0 m peste tampoane"""
    root=D.objects.new(name,None); bpy.context.scene.collection.objects.link(root); s=Mesh(); X=6.38; T=M[mat]
    for c in (-4.0,4.0): bogie(s,M,c)
    for sg in (-1,1): s.box(-X,X,*Y(sg,.95,1.20),.90,1.20,M['frame'],.01); s.box(-X,X,*Y(sg,1.18,1.30),1.17,1.21,M['frame'],.004)
    R=1.42; zc=2.72; prof_=[(5.55,R),(5.75,R*.985),(5.95,R*.90),(6.07,R*.70),(6.13,R*.40),(6.15,0.001)]
    s.cyl((-5.55,0,zc),(5.55,0,zc),R,T,72,caps=False)
    for q in (-1,1):
        for (a,r0),(b,r1) in zip(prof_,prof_[1:]): s.cyl((q*a,0,zc),(q*b,0,zc),r0,T,72,r2=r1,caps=False)
    for x in (-5.5,-3.3,-1.1,1.1,3.3,5.5): s.torus((x,0,zc),R+.004,.012,T,'X',72,6)
    for x in (-4.6,-1.6,1.6,4.6): s.box(x-.10,x+.10,-1.15,1.15,1.18,1.62,M['frame'],.02)
    s.cyl((0,0,zc+R-.05),(0,0,zc+R+.22),.38,T,36); s.cyl((0,0,zc+R+.22),(0,0,zc+R+.27),.42,T,36); s.box(-1.9,1.9,-.55,.55,zc+R+.02,zc+R+.05,M['steel'],.004)
    for sg in (-1,1):
        s.tube([(-1.9,sg*.55,zc+R+.03),(-1.9,sg*.55,zc+R+.55),(1.9,sg*.55,zc+R+.55),(1.9,sg*.55,zc+R+.03)],.016,M['steel'],8)
        for d in (-.22,.22): s.tube([(d,sg*1.38,.62),(d,sg*1.56,1.7),(d,sg*1.56,zc+.35),(d,sg*1.05,zc+1.12),(d,sg*.56,zc+R+.04)],.017,M['steel'],8)
        for k in range(7): z=.85+k*.33; yq=1.42+min(1,(z-.62)/1.1)*.14; s.cyl((-.22,sg*yq,z),(.22,sg*yq,z),.012,M['steel'],6)
        s.box(-4.35,-3.55,*Y(sg,R+.006,R+.010),zc-.28,zc+.28,M['white']); s.box(3.6,4.2,*Y(sg,R+.006,R+.010),zc-.10,zc+.20,M['ty'])
        s.torus((2.4,sg*1.33,.78),.18,.014,M['yel'],'Y')
    s.cyl((0,-1.25,.72),(0,1.25,.72),.07,M['steel'],14); capete(s,M,X); s.obj(name+'_corp',root); return root,14.0
def gondola(M,name):
    """descoperit cu 4 osii (tip Eaos), 14,04 m peste tampoane"""
    root=D.objects.new(name,None); bpy.context.scene.collection.objects.link(root); s=Mesh(); X=6.40; T=M['eaos']
    for c in (-4.5,4.5): bogie(s,M,c)
    s.box(-X,X,-1.35,1.35,1.12,1.22,M['frame'])
    for sg in (-1,1):
        s.poly([(-X,1.20),(-X,.95),(-3.2,.92),(-2.4,.62),(2.4,.62),(3.2,.92),(X,.95),(X,1.20)],*Y(sg,1.26,1.32),M['frame']); s.box(-X,X,*Y(sg,1.36,1.40),1.2,3.05,T); s.box(-X,X,*Y(sg,1.34,1.48),3.02,3.14,T,.012); s.box(-X,X,*Y(sg,1.36,1.47),1.18,1.30,T,.01)
        for i in range(12):
            x=-X+.06+i*(2*X-.12)/11; s.box(x-.05,x+.05,*Y(sg,1.38,1.50),1.2,3.05,T,.012)
        for x in (-2.9,2.9): s.box(x-.85,x+.85,*Y(sg,1.395,1.425),1.32,2.95,T,.01); s.cyl((x,sg*1.47,1.3),(x,sg*1.47,3.0),.018,M['steel'],8)
        s.torus((.6,sg*1.38,.8),.18,.014,M['yel'],'Y'); s.box(-5.7,-4.9,*Y(sg,1.401,1.403),1.6,2.2,M['white'])
    for q in (-1,1):
        x=q*X; s.box(min(x,x-q*.05),max(x,x-q*.05),-1.38,1.38,1.2,3.1,T)
        for yy in (-1.3,-.45,.45,1.3): s.box(min(x,x+q*.08),max(x,x+q*.08),yy-.05,yy+.05,1.2,3.08,T,.01)
    # pietris pana la jumatate
    s.box(-X+.06,X-.06,-1.34,1.34,1.22,2.2,M['wood']); capete(s,M,X); s.obj(name+'_corp',root); return root,14.04
def acoperit(M,name,usa=0,lumina=False):
    """vagon acoperit clasic pe 2 osii (tip Gbs): 14,02 m peste tampoane, sasiu 12,78 m, ampatament 8 m, usa 2,15x2,5 m"""
    root=D.objects.new(name,None); bpy.context.scene.collection.objects.link(root); s=Mesh(); X=6.39; T=M['maro']; zs,zt=1.24,3.45
    for ax in (-4,4):
        s.cyl((ax,-1.05,.5),(ax,1.05,.5),.08,M['steel'],14)
        for sg in (-1,1):
            s.cyl((ax,sg*.685,.5),(ax,sg*.82,.5),.5,M['tread'],48); s.cyl((ax,sg*.675,.5),(ax,sg*.69,.5),.53,M['steel'],48); s.cyl((ax,sg*.815,.5),(ax,sg*.832,.5),.45,M['bogie'],40)
            s.box(ax-.15,ax+.15,*Y(sg,.96,1.18),.36,.66,M['bogie'],.03); s.cyl((ax,sg*1.17,.5),(ax,sg*1.21,.5),.11,M['bogie'],18)
            for k in range(6): s.box(ax-.62+k*.07,ax+.62-k*.07,*Y(sg,1.0,1.13),.70+k*.022,.717+k*.022,M['steel'])
            for d in (-.24,.24): s.box(ax+d-.02,ax+d+.02,*Y(sg,.98,1.14),.32,1.0,M['bogie'],.005)
    for sg in (-1,1): s.box(-X,X,*Y(sg,1.05,1.13),.93,1.22,M['frame'],.01)
    s.box(-X,X,-1.3,1.3,1.14,zs,M['wood']); W2=1.30; dr=1.10
    for sg in (-1,1):
        s.box(-X,-dr,*Y(sg,W2-.03,W2),zs-.04,zt,T); s.box(dr,X,*Y(sg,W2-.03,W2),zs-.04,zt,T); s.box(-dr,dr,*Y(sg,W2-.03,W2),zt-.16,zt,T); s.box(-X,X,*Y(sg,W2,W2+.05),zs-.06,zs+.04,T,.008); s.box(-X,X,*Y(sg,W2,W2+.05),zt-.06,zt+.02,T,.008)
        for x in (-6.33,-5.05,-3.75,-2.45,-1.18,1.18,2.45,3.75,5.05,6.33): s.box(x-.04,x+.04,*Y(sg,W2,W2+.06),zs,zt,T,.008)
        for z in (1.75,2.3,2.85):
            for a,b in ((-6.3,-1.2),(1.2,6.3)): s.box(a,b,*Y(sg,W2,W2+.018),z-.02,z+.02,T,.004)
        for a in (-5.7,-3.1,1.8,4.4): s.box(a,a+.95,*Y(sg,W2,W2+.02),2.95,3.25,T,.01); [s.box(a+.05,a+.90,*Y(sg,W2+.02,W2+.035),2.98+k*.055,3.0+k*.055,M['steel']) for k in range(5)]
        o=usa if sg<0 else 0
        s.box(-dr-.05+o,dr+.05+o,*Y(sg,W2+.07,W2+.11),zs-.02,zt-.05,T,.01)
        for x in (-dr,-.37,.37,dr): s.box(x-.03+o,x+.03+o,*Y(sg,W2+.11,W2+.145),zs,zt-.07,T,.006)
        for z in (1.8,2.6): s.box(-dr+o,dr+o,*Y(sg,W2+.11,W2+.135),z-.03,z+.03,T,.006)
        s.cyl((-3.4,sg*(W2+.09),zt+.02),(3.4,sg*(W2+.09),zt+.02),.022,M['steel'],8); s.cyl((-3.4,sg*(W2+.09),zs-.06),(3.4,sg*(W2+.09),zs-.06),.022,M['steel'],8); s.box(-5.6,-4.9,*Y(sg,W2+.001,W2+.003),1.85,2.2,M['white'])
    for q in (-1,1):
        x=q*X; s.box(min(x,x-q*.04),max(x,x-q*.04),-W2,W2,zs-.04,zt,T)
        for yy in (-1.25,-.45,.45,1.25): s.box(min(x,x+q*.07),max(x,x+q*.07),yy-.05,yy+.05,zs-.1,zt+(.35 if abs(yy)<1 else 0),T,.01)
        P=[(W2*math.cos(a),zt+.62*math.sin(a)) for a in [k*math.pi/16 for k in range(17)]]; A=[s.bm.verts.new((x,a,b)) for a,b in P]; f=s.bm.faces.new(A); f.material_index=s.mi(T)
    s.strip([((W2+.06)*math.cos(a),zt-.0+.64*math.sin(a)) for a in [k*math.pi/20 for k in range(21)]],-X-.06,X+.06,M['maro_ac'],thick=-.03)
    for i in range(11): x=-X+i*2*X/10; s.strip([((W2+.075)*math.cos(a),zt+.655*math.sin(a)) for a in [k*math.pi/20 for k in range(21)]],x-.02,x+.02,M['maro_ac'],thick=-.03)
    s.torus((2.2,-1.2,.8),.18,.014,M['yel'],'Y'); capete(s,M,X)
    if usa:   # interiorul jandarmilor: banci, rucsacuri, termos
        for a,b in ((-5.6,-1.5),(1.5,5.6)): s.box(a,b,.75,1.15,1.66,1.71,M['wood'],.006); [s.box(x-.03,x+.03,.8,1.1,zs,1.66,M['wood']) for x in (a+.2,(a+b)/2,b-.2)]
        for x in (-2.0,-2.6,1.9,2.5,3.1): s.box(x-.2,x+.2,.78,1.08,1.71,2.12,M['rucsac'],.07)
        s.box(-.45,.45,.55,1.05,zs,1.62,M['wood'],.01); s.cyl((.1,.8,1.62),(.1,.8,1.9),.05,M['steel'],16); s.cyl((-.2,.75,1.62),(-.2,.75,1.70),.04,M['white'],14)
    s.obj(name+'_corp',root)
    if lumina:
        l=D.lights.new('bec','POINT'); l.energy=lumina; l.color=(1,.72,.42); l.shadow_soft_size=.05; o=D.objects.new('bec',l); bpy.context.scene.collection.objects.link(o); o.parent=root; o.location=(0,.3,3.2)
    return root,14.02
def copie(root,name):
    """acelasi model, alte pete: geometria se imparte, fiecare obiect are zgomotul lui"""
    r=D.objects.new(name,None); bpy.context.scene.collection.objects.link(r)
    def c(o,p):
        n=o.copy(); bpy.context.scene.collection.objects.link(n); n.parent=p; n.matrix_parent_inverse=o.matrix_parent_inverse.copy()
        for k in o.children: c(k,n)
    for k in root.children: c(k,r)
    return r
