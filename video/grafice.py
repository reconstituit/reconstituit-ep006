"""Graficele ep. 006. Harta: Natural Earth 1:10m; schema gării nu e la scară (se spune pe ecran). Ecartamente: Dacia 1310 = 1,312 m, calea ferată = 1,435 m."""
import math
from gfx import *
ORA=(21.92,47.05); BOR=(21.81,47.11); COL={"ROU":(.95,.62,.30),"HUN":(.42,.36,.38)}
def _bg(c,t):
    for i in range(9): y=(i*140+t*9)%(H+140)-70; line(c,0,y,W,y,(.5,.6,.7),.05,1)
def nota(c,s,t,a0=.6): text(c,s,W/2,H-60,40,GREY,eo(pr(t,a0,.4)),MD,"c",1)
def negru(c,t,d,T):
    rect(c,360,60,1200,1080,(.86,.80,.68),1); rect(c,360,60,1200,1080,(.3,.2,.1),.08); text(c,"STRICT SECRET",1480,170,64,(.62,.12,.10),.9,B,"r",4)
    import random; r=random.Random(9)
    for i in range(15):
        x=440
        while x<1440: w_=r.uniform(40,150); w_=min(w_,1460-x); rect(c,x,250+i*54,w_,15,(.20,.17,.15),.55); x+=w_+18
    k=eo(pr(t,.5,.5)); rect(c,440,250+5*54-16,720*k,50,(.03,.03,.04),1); rect(c,620,250+9*54-16,520*eo(pr(t,.9,.5)),50,(.03,.03,.04),1)
def oradea(c,t,d,T): _bg(c,t); P=cam((21.75+.05*t/d,47.09),2300+160*t/d,.5,.5); harta(c,P,"ro",COL,1.); x,y=P(21.60,47.17); text(c,"UNGARIA",x,y,90,INK,.5,B,"c",12,False); x,y=P(21.98,46.99); text(c,"ROMÂNIA",x,y,90,INK,.6,B,"c",12,False); loc(c,P,ORA,"Oradea",t-.6); loc(c,P,BOR,"Borș",t-(at(T,"e6b03","borș,",4.)-.2),22,-22,64,"l",ORG)
def loc(c,P,q,s,t,dx=26,dy=-16,z=64,al="l",col=INK): x,y=P(*q); pin(c,x,y,t,ORG,11); text(c,s,x+dx,y+dy,z,col,eo(t*2.5),SB,al)
def an84(c,t,d,T): text(c,"1984",W/2,600,400,INK,eo(t/.2),B,"c",10); text(c,"AVERTIZAT",W/2,750,130,RED,eo(pr(t,.35,.25)),B,"c",10)
def om(c,x,y,s,col,a=1.): circ(c,x,y-34*s,13*s,col,a); c.new_path(); c.arc(x,y,20*s,math.pi,0); c.line_to(x+20*s,y+26*s); c.line_to(x-20*s,y+26*s); c.close_path(); c.set_source_rgba(*col,a); c.fill()
def doi_din_trei(c,t,d,T):
    q=at(T,"e6c02","doi",3.6)
    for i in range(3): p=eo(pr(t,q+i*.2,.25)) if i<2 else 0; col=tuple(INK[j]*(1-p)+RED[j]*p for j in range(3)); om(c,W/2+(i-1)*340,560,4.2,col if i<2 else ORG,eo((t-.2-i*.15)/.3)*(1 if i==2 else 1-.35*p))
    text(c,"8.505",W/2,250,170,INK,eo(pr(t,.8,.3))*(1-eo(pr(t,q-.2,.25))),B,"c",4); text(c,"PRINȘI: 5.607 · AJUNȘI: 2.898",W/2,860,88,INK,eo(pr(t,q+.2,.3)),SB,"c",2); nota(c,"spre Ungaria, 1988 · tabelele Securității, publicate de CNSAS",t,1.)
def _sine(c,x0,x1,y): 
    for x in(x0,x1): rect(c,x-22,y,44,26,(.72,.74,.76),1); rect(c,x-6,y+26,12,60,(.50,.40,.34),1); rect(c,x-40,y+86,80,14,(.50,.40,.34),1)
    rect(c,x0-190,y+100,x1-x0+380,50,(.34,.25,.18),1)
def cota(c,x0,y0,x1,y1,s,t,dy=-22,z=88,col=ORG):
    k=eo(pr(t,0,.6)); mx=(x0+x1)/2; line(c,mx-(mx-x0)*k,y0,mx+(x1-mx)*k,y0,col,1,6); [line(c,x,y0-18,x,y0+18,col,k,6) for x in(x0,x1)]; text(c,s,mx,y0+dy,z,INK,eo(pr(t,.3,.3)),B,"c",2)
S_=780        # px pe metru
def _roti(c,cx,y,e,a): 
    for q in(-1,1): x=cx+q*e/2*S_; rect(c,x-60,y-440,120,440,(.33,.35,.38),a); rect(c,x-60,y-440,120,440,(.5,.5,.5),a*.12)
    rect(c,cx-e/2*S_,y-240,e*S_,26,(.45,.47,.50),a)
def latime(c,t,d,T): _bg(c,t); e=1.435; y=760; _sine(c,W/2-e/2*S_,W/2+e/2*S_,y); cota(c,W/2-e/2*S_,560,W/2+e/2*S_,560,"1,435 m",t-.6,-30,130); text(c,"între șine",W/2,660,64,GREY,eo(pr(t,1.,.3)),MD,"c")
def doispe(c,t,d,T): _bg(c,t); y=800; _sine(c,W/2-1.435/2*S_,W/2+1.435/2*S_,y); _roti(c,W/2,y,1.312,eo(t/.3)); x1=W/2+1.312/2*S_; x2=W/2+1.435/2*S_; rect(c,x1,240,x2-x1,560,RED,.35*eo(pr(t,.2,.3))); rect(c,W-x2,240,x2-x1,560,RED,.35*eo(pr(t,.2,.3))); text(c,"LIPSESC 12 CM",W/2,200,170,RED,eo(pr(t,.25,.25)),B,"c",5); nota(c,"1,435 − 1,312 = 0,123 m, câte 6 pe fiecare parte",t,.5)
def gloante(c,t,d,T): text(c,"GLOANȚELE",W/2,620,320,RED,eo(pr(t,max(.2,at(T,"e6c12","gloanțele.",1.6)-.15),.15)),B,"c",10)
def zile48(c,t,d,T): n=int(48*eo(pr(t,0,min(1.6,d*.6)))); text(c,str(n),W/2,650,480,ORG,1,B,"c",8); text(c,"DE ZILE",W/2,790,120,INK,eo(pr(t,.2,.3)),SB,"c",10)
def slaba(c,t,d,T): text(c,"„SLABEI ACTIVITĂȚI",W/2,500,170,INK,eo(pr(t,.1,.3)),B,"c",4); text(c,"DE SECURITATE ȘI MILIȚIE”",W/2,680,170,ORG,eo(pr(t,.4,.3)),B,"c",4); nota(c,"raportul din 27 iulie 1988",t,.8)
def _schema(c,t,pas,T):
    _bg(c,t); y=600; X=(330,820,1640); [line(c,120,y+q*13,1860,y+q*13,(.62,.64,.68),1,6) for q in(-1,1)]; [line(c,140+i*44,y-28,140+i*44,y+28,(.42,.33,.26),.9,10) for i in range(40)]
    rect(c,X[2]-7,190,14,700,(.95,.62,.30),1); text(c,"GRANIȚA",X[2]-34,240,76,ORG,1,B,"r",4); text(c,"UNGARIA",X[2]+34,880,56,GREY,1,SB,"l",3)
    rect(c,X[0]-110,y-150,220,110,(.30,.34,.40),1); rect(c,X[0]-110,y-172,220,24,(.50,.28,.22),1); text(c,"GARA EPISCOPIA BIHOR",X[0],y-200,50,INK,1,SB,"c"); text(c,"controlul",X[0],y+120,52,GREY,1,MD,"c")
    if pas>=1: k=eo(pr(t,.15,.5)) if pas==1 else 1; line(c,X[1]-90,y+300,X[1]+90,y-300,(.60,.48,.34),k,52); text(c,"UN DRUM UITAT",X[1]+120,y-250,60,INK,k,SB,"l"); circ(c,X[1],y,34+(8*math.sin(t*5) if pas==1 else 0),RED,k,9)
    if pas<=1: cota(c,X[0],y+210,X[1],y+210,"2,5 km",t-(at(T,"e6d04","kilometri",1.8) if pas==0 else -9))
    nota(c,"schemă, nu e la scară",t if pas==0 else 9)
def schema1(c,t,d,T): _schema(c,t,0,T)
def schema2(c,t,d,T): _schema(c,t,1,T)
def schema3(c,t,d,T): _schema(c,t,2,T); cota(c,820,810,1640,810,"5 KM",t-.9,-26,150)
def viteza(c,t,d,T):
    _bg(c,t); q=at(T,"e6f02","40",2.4); s=450*eo(pr(t,q,d-q-.3)); m=int(s//60); text(c,f"{m:02d}:{int(s%60):02d}",W/2,600,430,INK,eo(t/.2),B,"c",10); text(c,"la 40 km/h",W/2,740,100,ORG,eo(pr(t,q-.2,.3)),SB,"c",3); rect(c,260,850,1400,18,(.2,.24,.3),1); rect(c,260,850,1400*s/450,18,ORG,1); nota(c,"calcul: 5 km la 40 km/h; viteza reală nu e cunoscută",t,.4)
def aventurier(c,t,d,T): text(c,"„COMPORTAMENT",W/2,500,200,INK,eo(pr(t,.6,.3)),B,"c",4); text(c,"AVENTURIER”",W/2,710,240,ORG,eo(pr(t,.9,.3)),B,"c",5)
def fugari(c,t,d,T):
    _bg(c,t); q=at(T,"e6g08","aproape",5.); 
    for v,s,x,t0,col in((219,"1987",660,.6,INK),(2898,"1988",1260,q-.2,ORG)): k=eo(pr(t,t0,.8)); h_=v/2898*620*k; rect(c,x-130,860-h_,260,h_,col,1); text(c,s,x,940,84,GREY,1,SB,"c"); text(c,f"{int(v*k):,}".replace(",","."),x,830-h_,110,col,eo(pr(t,t0,.2)),B,"c")
    line(c,400,860,1520,860,INK,.6,4); nota(c,"ajunși în Ungaria, pe toată țara · tabelele Securității, publicate de CNSAS",t,1.)
def fugari2(c,t,d,T):
    _bg(c,t); q=.25; 
    for v,s,x,t0,col in((219,"1987",660,-3,INK),(2898,"1988",1260,q-.2,ORG)): k=eo(pr(t,t0,.8)); h_=v/2898*620*k; rect(c,x-130,860-h_,260,h_,col,1); text(c,s,x,940,84,GREY,1,SB,"c"); text(c,f"{int(v*k):,}".replace(",","."),x,830-h_,110,col,eo(pr(t,t0,.2)),B,"c")
    line(c,400,860,1520,860,INK,.6,4); nota(c,"ajunși în Ungaria, pe toată țara · tabelele Securității, publicate de CNSAS",t,-3)
def arest(c,t,d,T): text(c,"5 ZILE",W/2,600,400,INK,eo(t/.2),B,"c",8); text(c,"DE AREST",W/2,760,140,ORG,eo(pr(t,.3,.25)),B,"c",10)
def cincispe(c,t,d,T): _bg(c,t); text(c,"15 ZILE",W/2,560,380,INK,eo(t/.2),B,"c",8); text(c,"termen pentru un post permanent",W/2,700,84,ORG,eo(pr(t,.6,.3)),SB,"c",1)
def ani38(c,t,d,T): text(c,"38",W/2,640,480,INK,eo(t/.2),B,"c",6); text(c,"DE ANI",W/2,780,110,GREY,eo(pr(t,.2,.3)),SB,"c",10)

def liber(c,t,d,T):
    k=eo(pr(t,.15,.5)); x=W/2; line(c,260,640,W-260,640,(.55,.57,.6),k,10)
    for i in range(6): y=330+i*70; o=eo(pr(t,.75,.6)); line(c,x,y,x,y+40,ORG,k*(1-.75*o),8)
    text(c,"ROMÂNIA",560,540,96,INK,k*.8,B,"c",8); text(c,"UNGARIA",W-560,540,96,INK,k*.8,B,"c",8)
    u=pr(t,.3,max(1.6,d-.5)); u=u*u*(3-2*u); px=300+(W-600)*u; line(c,300,640,px,640,ORG,1,10); circ(c,px,640,24,ORG,1)
    text(c,"FĂRĂ OPRIRE",x,860,150,INK,eo(pr(t,.9,.35)),B,"c",6)
