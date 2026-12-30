"""Locomotivele trenului din iulie 2011: electrica 060-EA (clasa 40, până la Rădulești) și diesel 060-DA (clasa 60, până la Giurgiu).
Cote: 060-EA din desenul de fabrică (osii 2,25/2,10/6,10/2,10/2,25 m; 19,8 m peste tampoane; roată 1,25 m); 060-DA: 17,0 m, boghiu 4,10 m, roată 1,10 m.
x = lungul locomotivei; z=0 pe șină. Fără numere reale."""
import math,random,bpy
from kit import *
class Shell:
    """caroserie din niveluri orizontale: (z, Xf centru, Xe muchie, we, Xc, W)"""
    def __init__(s,lv,r=.16): s.lv=lv; s.r=r
    def par(s,z):
        L=s.lv
        for a,b in zip(L,L[1:]):
            if z<=b[0]: t=(z-a[0])/(b[0]-a[0]); return [p+(q-p)*t for p,q in zip(a,b)]
        return list(L[-1])
    def plan(s,l):
        _,xf,xe,we,xc,W=l; K=[Vector((xc-1.2,W)),Vector((xc,W)),Vector((xe,we)),Vector((xf,0)),Vector((xe,-we)),Vector((xc,-W)),Vector((xc-1.2,-W))]; P=[K[0]]
        for i in range(1,6):
            a,b,c=K[i-1],K[i],K[i+1]; r=s.r*(1.2 if i==3 else 1.); d1=(a-b).normalized()*min(r,(a-b).length*.45); d2=(c-b).normalized()*min(r,(c-b).length*.45)
            for k in range(7): t=k/6; P.append((b+d1)*(1-t)**2+b*2*t*(1-t)+(b+d2)*t*t)
        P.append(K[-1]); return [(p.x,p.y) for p in P]+[(-p.x,-p.y) for p in P]
    def build(s,m,mats):
        R=[[m.bm.verts.new((x,y,l[0])) for x,y in s.plan(l)] for l in s.lv]; n=len(R[0])
        for a,b,mt in zip(R,R[1:],mats):
            for i in range(n): j=(i+1)%n; f=m.bm.faces.new((a[i],a[j],b[j],b[i])); f.material_index=m.mi(mt); f.smooth=True
        f=m.bm.faces.new(R[0][::-1]); f.material_index=m.mi(mats[0]); f=m.bm.faces.new(R[-1]); f.material_index=m.mi(mats[-1])
    def P(s,fac,u,z,off=0):
        """punct pe fateta: F±  u=distanta de la axa; C± u de la muchie spre lateral; S± u=x. e=capatul (+1/-1)"""
        k,sg,e=fac
        def q(z):
            _,xf,xe,we,xc,W=s.par(z)
            if k=='S': return Vector((u,sg*W,z))
            A,B=(Vector((xf,0,z)),Vector((xe,sg*we,z))) if k=='F' else (Vector((xe,sg*we,z)),Vector((xc,sg*W,z)))
            p=A+(B-A).normalized()*u; return p
        p=q(z); 
        if k=='S': du=Vector((1,0,0)); 
        else:
            u0=u; h=.01; a=p; u=u0+h; b=q(z); u=u0; du=(b-a).normalized()
        dv=(q(z+.02)-p).normalized(); n=du.cross(dv).normalized()
        c=Vector((p.x,0,0)) if k=='S' else Vector((0,0,z))
        if n.dot(p-c)<0: n=-n
        p=p+n*off
        return Vector((p.x*e,p.y*e,p.z)) if k!='S' and e<0 else p
def rr(u0,u1,v0,v1,r,n=6):
    o=[]
    for cu,cv,a in ((u1-r,v1-r,0),(u0+r,v1-r,90),(u0+r,v0+r,180),(u1-r,v0+r,270)):
        for k in range(n+1): t=math.radians(a+90*k/n); o.append((cu+r*math.cos(t),cv+r*math.sin(t)))
    return o
def ov(cu,cv,ru,rv,n=32): return [(cu+ru*math.cos(2*math.pi*k/n),cv+rv*math.sin(2*math.pi*k/n)) for k in range(n)]
def plate(m,sh,fac,pts,mat,off=.004,frame=None,fr=.02,back=0):
    V=[sh.P(fac,u,v,off) for u,v in pts]; c=sum(V,Vector())/len(V); vs=[m.bm.verts.new(p) for p in V]; cv=m.bm.verts.new(c)
    for i in range(len(vs)): f=m.bm.faces.new((vs[i],vs[(i+1)%len(vs)],cv)); f.material_index=m.mi(mat); f.smooth=True
    if frame:
        W=[sh.P(fac,u,v,max(off,0)) for u,v in pts]; m.tube(W+[W[0]],fr,frame,8)
def handrail(m,a,b,mat,r=.014,out=(0,0,0)):
    a,b,o=Vector(a),Vector(b),Vector(out); m.tube([a,a+o,b+o,b],r,mat,8)
    for p in (a+o,b+o): pass
def coil(m,c,R,z0,z1,turns,r,mat,n=12):
    k=int(turns*n); P=[(c[0]+R*math.cos(2*math.pi*i/n),c[1]+R*math.sin(2*math.pi*i/n),z0+(z1-z0)*i/k) for i in range(k+1)]; m.tube(P,r,mat,6)
def wheels(m,M,ax,R,out=1.0,hub=True):
    m.cyl((ax,-out,R),(ax,out,R),.09,M['steel'],16)
    for sg in (-1,1):
        m.cyl((ax,sg*.685,R),(ax,sg*.82,R),R,M['tread'],56); m.cyl((ax,sg*.675,R),(ax,sg*.69,R),R+.03,M['steel'],56); m.cyl((ax,sg*.815,R),(ax,sg*.832,R),R-.065,M['roata'],48); m.cyl((ax,sg*.82,R),(ax,sg*.88,R),.16,M['roata'],24)
def yy(sg,a,b): return (min(sg*a,sg*b),max(sg*a,sg*b))
def tampon(m,M,e,x,z=1.05,rect=True,rim=None):
    for sy in (-1,1):
        y=sy*.875; m.box(*sorted((e*(x-.62),e*(x-.57))),y-.2,y+.2,z-.18,z+.18,M['tampon'],.01); m.cyl((e*(x-.60),y,z),(e*(x-.28),y,z),.12,M['tampon'],24); m.cyl((e*(x-.30),y,z),(e*(x-.05),y,z),.085,M['tread'],20)
        if rect:
            m.box(*sorted((e*(x-.055),e*x)),y-.31,y+.31,z-.175,z+.175,M['tampon'],.02)
            if rim:
                P=[(e*(x+.002),y+a,z+b) for a,b in rr(-.295,.295,-.16,.16,.03,3)]; m.tube(P+[P[0]],.014,rim,6)
        else: m.cyl((e*(x-.05),y,z),(e*x,y,z),.235,M['steel'],40)
def cupla(m,M,e,x,z=1.05):
    m.box(*sorted((e*(x-.6),e*(x-.22))),-.05,.05,z-.07,z+.07,M['bogie'],.02); m.torus((e*(x-.19),0,z-.10),.075,.028,M['bogie'],'Y',20,8); m.cyl((e*(x-.2),0,z-.14),(e*(x-.2),0,z-.52),.028,M['steel'],10); m.torus((e*(x-.2),0,z-.6),.08,.022,M['bogie'],'X',18,6)
    for sy in (-1,1):
        for q,l in ((.32,.45),(.46,.38)): m.tube([(e*(x-.62),sy*q,z-.02),(e*(x-.44),sy*q,z-.05),(e*(x-.34),sy*q,z-.2),(e*(x-.36),sy*q*.95,z-l),(e*(x-.46),sy*q*.9,z-l-.03)],.024,M['cauciuc'],10); m.cyl((e*(x-.62),sy*q,z-.02),(e*(x-.54),sy*q,z-.035),.032,M['galben_c'],10)
def far(m,M,p,d,r,rim):
    p,d=Vector(p),Vector(d).normalized(); m.cyl(p-d*.10,p+d*.05,r*1.12,rim,28); m.cyl(p+d*.05,p+d*.062,r*.98,M['crom'],28); 
    for q,rr_,k in ((.066,.88,'sticla_far'),(.070,.62,'far_int'),(.074,.26,'crom')): m.cyl(p+d*.05,p+d*q,r*rr_,M[k],28)
def mats(M):
    A=lambda n,c,**k: M.__setitem__(n,paint(n,c,**k))
    A('ea_sus',(.36,.36,.315),rust=.5,dust=.4,off=210); A('ea_jos',(.06,.17,.33),rust=.4,dust=.5,off=230,low=(.7,1.5)); A('ea_dunga',(.025,.06,.17),rust=.25,off=250); A('alb',(.62,.62,.57),rust=.15,off=255); A('ea_acop',(.30,.295,.265),rust=.6,dust=.6,off=260,low=(-9,-8))
    A('da_gri',(.125,.148,.152),rust=.45,dust=.35,off=310); A('da_acop',(.225,.225,.215),rust=.5,dust=.6,off=330,low=(-9,-8)); A('rosu',(.30,.022,.018),rust=.35,off=340); A('da_boghiu',(.075,.085,.086),rust=.55,dust=.5,off=350,low=(.3,1.0))
    M['negru']=simple('negru',(.012,.012,.012),(.03,.028,.025),20,.7); M['cauciuc']=simple('cauciuc',(.012,.012,.012),(.025,.024,.022),20,.65); M['grila']=simple('grila',(.045,.044,.04),(.09,.08,.065),14,.8); M['roata']=simple('roata',(.09,.05,.035),(.05,.035,.028),12,.9); M['galben_c']=simple('galben_c',(.5,.32,.02),(.3,.2,.02),20,.6); M['arc']=simple('arc',(.13,.28,.47),(.07,.12,.18),16,.6)
    t=NT('sticla'); f=t.ramp(t.noise(2.2,6),.35,.75); t.set((.010,.014,.017),t.math('ADD',.035,t.math('MULTIPLY',f,.13)),0); t.b.inputs['Specular IOR Level'].default_value=.8; M['sticla']=t.m
    t=NT('sticla_far'); t.set((.13,.135,.13),.12,.6); M['sticla_far']=t.m; t=NT('far_int'); t.set((.24,.245,.23),.2,.5); M['far_int']=t.m; t=NT('crom'); t.set((.7,.7,.68),.18,1); M['crom']=t.m
    M['tampon']=simple('tampon',(.028,.027,.026),(.055,.048,.04),16,.7); M['scris']=simple('scris',(.52,.52,.48),(.40,.40,.37),30,.7); M['plug']=paint('plug',(.055,.052,.048),rust=.7,off=360,low=(.2,.7))
    M['tb']=worn('sb',(.02,.09,.30),.68);M['ty']=worn('sg',(.55,.33,.01),.68);M['tr']=worn('sr',(.34,.02,.015),.68)
    M['izo']=simple('izo',(.16,.06,.035),(.10,.035,.02),30,.25); M['pant']=simple('pant',(.20,.035,.03),(.10,.03,.025),14,.75)
    return M
def louvre(m,M,sh,fac,u0,u1,v0,v1,n,vert=False,rim='negru'):
    plate(m,sh,fac,rr(u0,u1,v0,v1,.05 if not vert else .015),M['negru'],.003,M[rim],.017)
    for i in range(n):
        if vert: u=u0+.03+(u1-u0-.06)*(i+.5)/n; a,b=sh.P(fac,u,v0+.02,.012),sh.P(fac,u,v1-.02,.012); d=Vector(((u1-u0)/n*.28,0,0))
        else: v=v0+.03+(v1-v0-.06)*(i+.5)/n; a,b=sh.P(fac,u0+.03,v,.010),sh.P(fac,u1-.03,v,.010); d=Vector((0,0,(v1-v0)/n*.30))
        o=(sh.P(fac,(u0+u1)/2,(v0+v1)/2,.03)-sh.P(fac,(u0+u1)/2,(v0+v1)/2,0))*.6
        vs=[m.bm.verts.new(p) for p in (a-d+o*.6,b-d+o*.6,b+d-o*.35,a+d-o*.35)]; f=m.bm.faces.new(vs); f.material_index=m.mi(M['grila'])
def usa(m,M,sh,fac,u0,u1,v0,v1,rail):
    P=[sh.P(fac,u,v,.002) for u,v in rr(u0,u1,v0,v1,.05,4)]; m.tube(P+[P[0]],.009,M['negru'],6)
    for u in (u0-.075,u1+.075):
        n=sh.P(fac,u,2,.05)-sh.P(fac,u,2,0); m.tube([sh.P(fac,u,v0-.25),sh.P(fac,u,v0-.25)+n,sh.P(fac,u,v1-.12)+n,sh.P(fac,u,v1-.12)],.016,rail,8)
    k=sh.P(fac,u1-.10,v0+.85,.02); m.box(k.x-.05,k.x+.05,k.y-.012,k.y+.012,k.z-.02,k.z+.02,M['steel'],.005)
def stergator(m,M,sh,fac,u,v,a,L):
    p=sh.P(fac,u,v,.03); q=sh.P(fac,u+L*math.sin(a),v-L*math.cos(a),.03); m.cyl(p,q,.009,M['negru'],6); m.cyl(sh.P(fac,u+L*.45*math.sin(a),v-L*.45*math.cos(a),.018),sh.P(fac,u+L*1.05*math.sin(a),v-L*1.05*math.cos(a),.018),.011,M['negru'],6)
def steag(m,M,sh,fac,u,v,w,h):
    for j,k in enumerate(('tb','ty','tr')):
        P=[(u+.10-.06*j,v+h*(1-j/3)),(u+w+.10-.06*j,v+h*(1-j/3)),(u+w+.04-.06*j,v+h*(1-(j+1)/3)),(u+.04-.06*j,v+h*(1-(j+1)/3))]; plate(m,sh,fac,P,M[k],.0035)
def litere(root,sh,fac,txt,u,v,size,mat,sp=1.,bold=.01):
    a=sh.P(fac,u,v,.006); du=(sh.P(fac,u+.1,v,.006)-a).normalized(); dv=(sh.P(fac,u,v+.1,.006)-a).normalized(); n=sh.P(fac,u,v,.106)-a
    if du.cross(dv).dot(n)<0: du=-du
    for i,ch in enumerate(txt):
        t=D.curves.new('lit','FONT'); t.body=ch; t.size=size; t.align_x='CENTER'; t.offset=bold; t.extrude=.004; o=D.objects.new('lit',t); bpy.context.scene.collection.objects.link(o); t.materials.append(mat); o.parent=root
        p=a+du*((i-(len(txt)-1)/2)*size*sp); R=Matrix((du,dv,du.cross(dv))).transposed().to_4x4(); o.matrix_world=Matrix.Translation(p)@R
def oglinda(m,M,p,e,sy):
    x,y,z=p; m.tube([(x,y,z+.28),(x+e*.05,y+sy*.18,z+.24),(x+e*.05,y+sy*.18,z-.24),(x,y,z-.28)],.011,M['negru'],6); m.box(x+e*.05-.035,x+e*.05+.035,y+sy*.18-.10,y+sy*.18+.10,z-.2,z+.2,M['negru'],.02)
def radacina(name): r=D.objects.new(name,None); bpy.context.scene.collection.objects.link(r); return r
# ---------------- 060-DA ----------------
def da(M,name='060DA'):
    root=radacina(name); m=Mesh(); W=1.5
    lv=[(1.13,7.70,7.60,1.17,6.90,W),(1.55,7.74,7.64,1.17,6.90,W),(2.42,7.74,7.64,1.17,6.90,W),(2.445,7.739,7.639,1.17,6.90,W),(2.52,7.735,7.635,1.17,6.90,W),(2.545,7.733,7.633,1.17,6.90,W),(3.60,7.52,7.42,1.15,6.82,W),(3.70,7.49,7.39,1.13,6.80,1.485),(3.86,7.36,7.26,1.07,6.72,1.40),(3.98,7.10,7.0,.98,6.6,1.24),(4.06,6.70,6.6,.85,6.3,1.0),(4.10,6.2,6.1,.6,5.9,.55)]
    g,a=M['da_gri'],M['da_acop']; sh=Shell(lv); sh.build(m,[g,g,M['negru'],M['alb'],M['negru'],g,a,a,a,a,a]); G=M['sticla']; N=M['negru']
    for e in (1,-1):
        for sy in (1,-1):
            F=('F',sy,e);C=('C',sy,e)
            plate(m,sh,F,rr(.13,1.08,2.74,3.47,.09),G,.004,M['cauciuc'],.024); plate(m,sh,C,rr(.17,.62,2.74,3.47,.09),G,.018,M['cauciuc'],.022)
            stergator(m,M,sh,F,.62,3.52,.62*(-1 if sy>0 else 1),.62)
            p=sh.P(F,.86,1.92,0); far(m,M,p,(e,.08*sy*e,0),.115,M['da_gri'])
            handrail(m,sh.P(F,.18,2.63,.01),sh.P(F,.98,2.63,.01),N,.011,(e*.05,0,0)); y=sh.P(C,.70,1.8,.01); y2=sh.P(C,.70,2.95,.01); handrail(m,y,y2,M['da_gri'],.015,(e*.03,.06*sy*e,0))
            q=sh.P(C,.66,3.1,0); oglinda(m,M,(q.x,q.y,q.z),e,sy*e)
        for y in (-.115,.115): far(m,M,(e*7.40,y,3.80),(e,0,.02),.10,N)
        handrail(m,(e*7.65,0,2.72),(e*7.50,0,3.42),N,.010,(e*.05,0,0))
        # caseta de aer conditionat, goarne, girofar
        m.cyl((e*6.25,-.38,4.22),(e*6.25,.38,4.22),.19,M['da_acop'],28); m.box(*sorted((e*6.02,e*6.46)),-.38,.38,4.0,4.2,M['da_acop'],.02)
        for y in (-.62,.62): m.cyl((e*6.7,y,4.12),(e*6.98,y,4.12),.028,M['steel'],14,.075); m.cyl((e*6.75,y,3.98),(e*6.75,y,4.12),.02,M['steel'],8)
        # traversa rosie, tampoane, plug
        m.box(*sorted((e*7.56,e*7.78)),-1.16,1.16,.90,1.36,M['rosu'],.02); m.cyl((e*7.77,0,1.10),(e*7.82,0,1.10),.24,M['rosu'],32)
        for k in range(12): m.cyl((e*7.82,.19*math.cos(k*.5236),1.10+.19*math.sin(k*.5236)),(e*7.835,.19*math.cos(k*.5236),1.10+.19*math.sin(k*.5236)),.018,M['bogie'],6)
        tampon(m,M,e,8.5,1.06,True,M['alb']); cupla(m,M,e,8.5,1.08)
        pl=[(e*7.35,.92),(e*7.72,.92),(e*7.98,.24),(e*7.9,.20),(e*7.2,.55)]; m.poly(pl,-1.36,-1.33,M['da_acop']); m.poly(pl,1.33,1.36,M['da_acop'])
        m.box(*sorted((e*7.86,e*7.885)),-1.36,1.36,.20,.82,M['da_acop'],.006,Matrix.Rotation(e*-.30,4,'Y'),(e*7.87,0,.5)); m.box(*sorted((e*7.93,e*7.96)),-1.38,1.38,.13,.26,M['da_acop'],.006)
    X=lambda px:(px-594)*.015917
    for sg in (1,-1):
        S=('S',sg,1); q=lambda px: X(px)*(-1 if sg>0 else 1)   # aceeasi asezare vazuta din fiecare parte
        def I(a,b): a,b=q(a),q(b); return min(a,b),max(a,b)
        for a,b in ((336,415),(421,500),(712,791),(798,877)): u=I(a,b); louvre(m,M,sh,S,*u,2.70,3.48,13)
        for a,b in ((519,568),(645,694)): u=I(a,b); plate(m,sh,S,rr(*u,2.70,3.48,.07),G,.004,M['cauciuc'],.022)
        u=I(217,320); louvre(m,M,sh,S,*u,2.07,3.42,26,True,'da_gri')
        u=I(165,212); usa(m,M,sh,S,*u,1.62,3.52,M['da_gri']); u=I(175,203); plate(m,sh,S,rr(*u,2.68,3.42,.07),G,.004,M['cauciuc'],.020)
        u=I(975,1020); usa(m,M,sh,S,*u,1.62,3.52,M['da_gri']); u=I(983,1012); plate(m,sh,S,rr(*u,2.68,3.42,.07),G,.004,M['cauciuc'],.020)
        for a,b,z0,z1 in ((587,628,2.03,3.50),(893,931,1.75,3.45),(935,970,1.75,3.45)):
            u=I(a,b); P=[sh.P(S,x,z,.002) for x,z in rr(*u,z0,z1,.05,4)]; m.tube(P+[P[0]],.007,N,6)
        f0=q(704); steag(m,M,sh,S,min(f0,q(812)),1.66,1.55,.82)
        for px in range(372,690,62): u=I(px,px+56); P=[sh.P(S,x,z,.002) for x,z in rr(*u,1.22,1.52,.02,3)]; m.tube(P+[P[0]],.006,N,5); c=sh.P(S,sum(u)/2,1.37,.0); m.cyl(c,c+Vector((0,sg*.012,0)),.03,M['steel'],12)
        # rosu sub cutie, rezervor, instalatie
        for c in (-4.17,4.17): m.box(c-2.6,c+2.6,*yy(sg,1.24,1.34),.93,1.14,M['rosu'],.01)
        m.box(-1.05,1.05,*yy(sg,.75,1.38),.38,1.13,M['da_boghiu'],.03)
        for x in (-.4,.35): m.cyl((x,sg*1.38,.58),(x,sg*1.40,.58),.10,M['da_boghiu'],24)
        m.cyl((-.9,sg*1.38,.92),(-.9,sg*1.41,.92),.11,M['alb'],24)
        for e in (-1,1):
            x=e*6.62; 
            for z in (.45,.78,1.10): m.box(x-.22,x+.22,*yy(sg,1.33,1.5),z,z+.025,M['da_boghiu'],.004)
            for d in (-.22,.22): m.cyl((x+d,sg*1.47,.45),(x+d,sg*1.47,1.15),.012,M['da_boghiu'],8)
    a=M['da_acop']
    # acoperis: capac ridicat, ventilator, esapamente
    m.box(-2.75,3.05,-.80,.80,4.02,4.20,a,.04); m.box(-.6,.55,-.48,.48,4.19,4.27,a,.02); m.box(3.35,5.5,-.8,.8,4.0,4.17,a,.03)
    for i in range(14): m.box(-2.6+i*.41,-2.58+i*.41,-.83,.83,4.015,4.212,M['da_acop'],.003)
    m.cyl((-5.2,0,4.0),(-5.2,0,4.32),.74,a,48); m.cyl((-5.2,0,4.32),(-5.2,0,4.36),.80,a,48); m.cyl((-5.2,0,4.33),(-5.2,0,4.365),.70,N,48)
    for k in range(8): b=k*math.pi/8; m.cyl((-5.2-.7*math.cos(b),-.7*math.sin(b),4.37),(-5.2+.7*math.cos(b),.7*math.sin(b),4.37),.008,M['steel'],6)
    # boghiuri cu 3 osii, cadru exterior, arcuri
    for c,ax in ((-1,(-6.22,-4.22,-2.12)),(1,(2.12,4.22,6.22))):
        for x in ax:
            wheels(m,M,x,.55)
            for sg in (-1,1):
                m.box(x-.17,x+.17,*yy(sg,.98,1.22),.38,.72,M['da_boghiu'],.03); m.cyl((x,sg*1.21,.55),(x,sg*1.27,.55),.13,M['da_boghiu'],22)
                for d in (-.33,.33): coil(m,(x+d,sg*1.12),.085,.42,.80,5,.019,M['da_boghiu']); m.box(x+d-.11,x+d+.11,*yy(sg,1.0,1.24),.37,.41,M['da_boghiu'],.008)
                m.box(x-.45,x+.45,*yy(sg,1.04,1.18),.30,.375,M['da_boghiu'],.015)
                for d in (-.6,.6): m.box(x+d-.05,x+d+.05,-.82 if sg<0 else .69,-.69 if sg<0 else .82,.30,.78,M['bogie'],.02)
        a0,a1=min(ax)-.62,max(ax)+.62
        for sg in (-1,1): m.box(a0,a1,*yy(sg,1.02,1.20),.79,.93,M['da_boghiu'],.02); xm=ax[1]+.0; m.box(xm-.42,xm+.42,*yy(sg,1.18,1.40),.62,1.0,M['da_boghiu'],.03); m.cyl((xm+.9,sg*1.25,.62),(xm+1.25,sg*1.25,.62),.12,M['da_boghiu'],20); m.cyl((xm-1.25,sg*1.25,.62),(xm-.9,sg*1.25,.62),.12,M['da_boghiu'],20); m.tube([(a0+.1,sg*1.23,.97),(a1-.1,sg*1.23,.97)],.018,M['steel'],8)
        m.box(a0,a1,-.6,.6,.62,1.0,M['bogie'],.02)
    m.box(-7.5,7.5,-1.22,1.22,.98,1.16,M['bogie'])
    m.obj(name+'_corp',root)
    for e in (1,-1):
        t='CFR MARFA'; sh0=sh
        o=D.curves.new('txt','FONT'); o.body=t; o.size=.15; o.align_x='CENTER'; o.offset=.003; o.extrude=.002; o.materials.append(M['scris']); ob=D.objects.new('txt',o); bpy.context.scene.collection.objects.link(ob); ob.parent=root; ob.rotation_euler=(math.pi/2,0,e*math.pi/2); ob.location=(e*7.752,0,2.12)
    return root
# ---------------- 060-EA ----------------
def pantograf(m,M,cx,up):
    p=M['pant']; b=3.98
    m.box(cx-.75,cx+.75,-.03,.03,b,b+.06,p,.008)
    for x in (-.62,.62): m.box(cx+x-.035,cx+x+.035,-.62,.62,b,b+.06,p,.008)
    for x in (-.62,.62):
        for y in (-.45,.45):
            for k in range(4): m.cyl((cx+x,y,3.74+k*.06),(cx+x,y,3.77+k*.06),.075,M['izo'],16)
            m.cyl((cx+x,y,3.7),(cx+x,y,b),.035,M['izo'],10)
    zt=5.46 if up else b+.33; zk=(b+zt)/2+.03; kx=.95 if up else 1.62
    for q in (-1,1):
        for y in (-.42,.42):
            m.cyl((cx+q*.35,y,b+.06),(cx+q*kx,y*.9,zk),.022,p,8); m.cyl((cx+q*kx,y*.9,zk),(cx+q*.05,y*.45,zt-.05),.015,p,8)
        m.cyl((cx+q*kx,-.42,zk),(cx+q*kx,.42,zk),.018,p,8); m.cyl((cx+q*.35,-.42,b+.07),(cx+q*kx,.38,zk),.009,p,6)
    for q in (-.14,.14):
        P=[(cx+q,-.92,zt-.20),(cx+q,-.78,zt-.05),(cx+q,-.60,zt)]+[(cx+q,.60,zt),(cx+q,.78,zt-.05),(cx+q,.92,zt-.20)]; m.tube(P,.021,M['tread'],8)
    m.cyl((cx-.14,-.3,zt-.03),(cx+.14,-.3,zt-.03),.012,p,6); m.cyl((cx-.14,.3,zt-.03),(cx+.14,.3,zt-.03),.012,p,6)
def ea(M,name='060EA'):
    root=radacina(name); m=Mesh(); W=1.5; s_,j_,d_,al,ac=M['ea_sus'],M['ea_jos'],M['ea_dunga'],M['alb'],M['ea_acop']
    lv=[(1.53,9.52,9.36,1.16,8.62,W),(1.57,9.525,9.365,1.16,8.62,W),(2.28,9.52,9.36,1.16,8.62,W),(2.315,9.515,9.355,1.16,8.62,W),(2.45,9.49,9.33,1.16,8.62,W),(2.485,9.48,9.32,1.16,8.62,W),(3.46,9.24,9.08,1.14,8.52,W),(3.50,9.23,9.07,1.13,8.5,1.49),(3.62,9.17,9.01,1.10,8.45,1.45),(3.74,9.02,8.86,1.02,8.32,1.33),(3.83,8.7,8.55,.9,8.05,1.10),(3.88,8.1,8.0,.6,7.6,.7)]
    sh=Shell(lv,.2); sh.build(m,[al,s_,al,d_,al,s_,d_,ac,ac,ac,ac]); G=M['sticla']; N=M['negru']
    # fusta albastra a sasiului, cu decupaje la arcuri
    prof=[(-8.75,1.53),(8.75,1.53),(8.75,.98),(7.95,.92),(6.05,.92),(5.85,1.38),(4.45,1.38),(4.25,.92),(-4.25,.92),(-4.45,1.38),(-5.85,1.38),(-6.05,.92),(-7.95,.92),(-8.75,.98)]
    X=lambda px:(px-571)*.01976
    for sg in (1,-1):
        S=('S',sg,1); q=lambda px: X(px)*(-1 if sg>0 else 1)
        def I(a,b): a,b=q(a),q(b); return min(a,b),max(a,b)
        m.poly(prof,*yy(sg,1.44,1.50),j_)
        for px in (255,400,573,743): plate(m,sh,S,ov(q(px),2.97,.27,.27),G,.004,M['cauciuc'],.022); 
        u=I(868,909); usa(m,M,sh,S,*u,1.66,3.40,M['pant']); plate(m,sh,S,ov(sum(u)/2,2.97,.25,.27),G,.004,M['cauciuc'],.020)
        u=I(152,188); usa(m,M,sh,S,*u,1.66,3.40,M['pant']); u=I(159,181); plate(m,sh,S,rr(*u,2.70,3.28,.06),G,.004,M['cauciuc'],.020)
        for a,b in ((107,146),(966,1009)): 
            u=I(a,b); 
            if abs(sum(u)/2)<8.45: plate(m,sh,S,rr(*u,2.70,3.30,.07),G,.004,M['cauciuc'],.022)
        # grile inclinate pe streasina
        for i in range(30):
            x=-7.42+i*.495
            if abs(x+.23)<.12: continue
            A=[Vector((x+.02,sg*1.462,3.60)),Vector((x+.455,sg*1.462,3.60)),Vector((x+.455,sg*1.30,3.80)),Vector((x+.02,sg*1.30,3.80))]; n=Vector((0,sg*.78,.62))
            vs=[m.bm.verts.new(p+n*.018) for p in A]; f=m.bm.faces.new(vs); f.material_index=m.mi(N); m.tube([p+n*.02 for p in A+[A[0]]],.014,ac,5)
            for k in range(4): t=(k+.5)/4; a0=A[0].lerp(A[3],t)+n*.03; b0=A[1].lerp(A[2],t)+n*.03; m.cyl(a0,b0,.011,M['grila'],5)
        # cutii albastre sub sasiu, scari, placute
        m.box(-1.5,1.5,*yy(sg,1.0,1.42),.42,1.0,j_,.03)
        for i in range(6): m.box(-1.45+i*.5,-1.02+i*.5,*yy(sg,1.42,1.44),.48,.94,j_,.012)
        for px in (455,): plate(m,sh,S,rr(*I(px-14,px+14),1.86,2.14,.01),d_,.006,al,.008)
        for px in (292,): plate(m,sh,S,rr(*I(px-9,px+9),1.93,2.08,.01),d_,.006,al,.008)
        for x in (q(889),q(170)):
            for z in (.50,.86): m.box(x-.22,x+.22,*yy(sg,1.34,1.52),z,z+.025,j_,.004)
            for d in (-.22,.22): m.cyl((x+d,sg*1.5,.50),(x+d,sg*1.5,1.1),.012,j_,8)
        # suspensia mare vizibila: 2 arcuri + brat + amortizor
        for c in (-5.15,5.15):
            for d in (-.21,.21): coil(m,(c+d,sg*1.33),.145,.60,1.34,6.5,.032,M['arc'],14)
            m.box(c-.52,c+.52,*yy(sg,1.15,1.50),.50,.59,j_,.02); m.box(c-.52,c+.52,*yy(sg,1.2,1.47),1.34,1.40,j_,.01); m.cyl((c-.95,sg*1.36,.55),(c-.45,sg*1.36,.55),.05,M['bogie'],12); m.cyl((c+.62,sg*1.40,.55),(c+.62,sg*1.40,1.25),.045,M['bogie'],12)
    for e in (1,-1):
        for sy in (1,-1):
            F=('F',sy,e);C=('C',sy,e)
            plate(m,sh,F,rr(.10,1.06,2.68,3.36,.09),G,.004,M['cauciuc'],.026); plate(m,sh,C,rr(.16,.64,2.68,3.36,.09),G,.018,M['cauciuc'],.022)
            stergator(m,M,sh,F,.55,3.42,.5*(-1 if sy>0 else 1),.58)
            p=sh.P(F,.88,1.95,0); far(m,M,p,(e,.06*sy*e,0),.15,M['rosu'])
            a=sh.P(C,.25,1.62,.02); b=sh.P(C,.25,2.56,.02); handrail(m,a,b,M['pant'],.014,(e*.05,0,0)); q=sh.P(C,.66,2.95,0); oglinda(m,M,(q.x,q.y,q.z),e,sy*e)
            handrail(m,sh.P(F,.10,2.40,.01),sh.P(F,1.0,2.40,.01),M['pant'],.012,(e*.05,0,0))
        far(m,M,(e*8.98,0,3.98),(e,0,0),.13,N); m.cyl((e*8.9,0,3.8),(e*8.9,0,3.92),.03,M['steel'],8)
        for y in (-.34,.34): m.cyl((e*8.72,y,3.96),(e*9.0,y,3.96),.03,M['steel'],14,.08); m.cyl((e*8.78,y,3.8),(e*8.78,y,3.96),.018,M['steel'],8)
        m.box(*sorted((e*8.9,e*9.62)),-1.30,1.30,1.45,1.55,M['bogie'],.02); m.box(*sorted((e*8.7,e*9.28)),-1.25,1.25,.82,1.46,M['rosu'],.03)
        tampon(m,M,e,9.9,1.06,True,None); cupla(m,M,e,9.9,1.08)
        pl=[(e*8.7,.85),(e*9.2,.85),(e*9.42,.22),(e*9.3,.18),(e*8.55,.5)]; m.poly(pl,-1.34,-1.31,M['plug']); m.poly(pl,1.31,1.34,M['plug']); m.box(*sorted((e*9.29,e*9.315)),-1.34,1.34,.2,.8,M['plug'],.006,Matrix.Rotation(e*-.3,4,'Y'),(e*9.3,0,.5)); m.box(*sorted((e*9.38,e*9.41)),-1.36,1.36,.12,.24,M['alb'],.006)
    # acoperis: capac, izolatoare, bara, intrerupator, pantografe
    m.box(-7.4,7.4,-1.22,1.22,3.70,3.84,ac,.03)
    for x in (-3.9,-3.2,0,2.1,3.3,4.0):
        for k in range(4): m.cyl((x,.0,3.86+k*.06),(x,0,3.895+k*.06),.075,M['izo'],16)
        m.cyl((x,0,3.8),(x,0,4.13),.035,M['izo'],10)
    m.tube([(-5.4,0,4.08),(-3.9,0,4.13),(4.0,0,4.13),(5.4,0,4.08)],.016,M['steel'],8)
    for x in (-2.55,-2.0): m.cyl((x,.35,3.84),(x,.35,4.24),.11,M['izo'],20); m.cyl((x,.35,4.24),(x,.35,4.32),.13,M['steel'],20)
    m.cyl((-2.55,.35,4.28),(-1.4,.35,4.28),.075,M['izo'],20); m.box(-1.5,-1.1,.15,.55,3.84,4.1,M['steel'],.02)
    pantograf(m,M,-6.2,True); pantograf(m,M,6.2,False)
    for ax in ((-7.40,-5.15,-3.05),(3.05,5.15,7.40)):
        for x in ax:
            wheels(m,M,x,.625)
            for sg in (-1,1):
                m.box(x-.19,x+.19,*yy(sg,.96,1.2),.44,.82,M['bogie'],.03); m.cyl((x,sg*1.2,.625),(x,sg*1.25,.625),.14,M['bogie'],22)
                for d in (-.62,.62): m.box(x+d-.05,x+d+.05,*yy(sg,.69,.83),.32,.86,M['bogie'],.02)
        a0,a1=min(ax)-.75,max(ax)+.75
        for sg in (-1,1): m.box(a0,a1,*yy(sg,1.0,1.18),.80,1.02,M['bogie'],.03)
        m.box(a0,a1,-.62,.62,.7,1.1,M['bogie'],.02)
    m.box(-8.9,8.9,-1.42,1.42,1.05,1.54,M['bogie'])
    m.obj(name+'_corp',root)
    for sg in (1,-1): litere(root,sh,('S',sg,1),'CFR',0,1.86,.34,M['negru'],1.45,.012)
    return root
