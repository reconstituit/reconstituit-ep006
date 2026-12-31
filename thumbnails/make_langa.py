"""python3 thumbnails/make_langa.py <renders>: miniatura din scena 3D aleasă de proprietar (31 dec 2026, 16:22)"""
import sys; sys.path.insert(0,"../reconstituit-core/montaj")
from miniatura import *
c=cv2.VideoCapture(f"{sys.argv[1]}/clips/d_langa.mp4"); c.set(1,66); cv2.imwrite("/tmp/langa.png",c.read()[1])
im=base("/tmp/langa.png",.50,.97,.70,.66,1.4).astype(np.float32)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
if len(sys.argv)>2: cv2.imwrite("/tmp/langa_b.jpg",im); sys.exit()
def glow(x,y,r,k):
    global im; d=np.hypot(xx-x,yy-y); im+=(k*np.exp(-(d/r)**1.1))[...,None]*np.array([150,215,255],np.float32)
L=[(966,280),(1083,254)]
for x,y in L: glow(x,y,20,1.1); glow(x,y,95,.55)
a=np.arctan2(yy-268,xx-1085); d=np.hypot(xx-1085,yy-268); im+=(np.exp(-((a-.16)/.20)**2)*np.clip(1-d/520,0,1)*(xx>1088)*.42)[...,None]*np.array([140,205,255],np.float32)
im=low(im.clip(0,255).astype(np.uint8),400,.90)
go("thumbnails/ep006_4_cu_dacia.jpg",im,[("CU DACIA",34,584,172,RD,"l"),("PE CALEA FERATĂ",34,704,112,I,"l")])
