"""Miniatura „DACIA PE CALEA FERATĂ” pe lat (proprietarul, 1 ian 2027, 11:05 și 11:13: trenul trebuie să stea vizibil pe șină)"""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,"../../reconstituit-core/montaj")
from miniatura import *
im=base("src/sina_lat3.jpg",.8,.75,.94,.66,1.12); H2=np.linspace(0,1,W)[None,:,None]; V2=np.linspace(0,1,H)[:,None,None]
im=(im*(1-.45*np.clip(1-H2/.45,0,1)*np.clip((V2-.6)/.1,0,1))).astype(np.uint8)
go("ep006_5_sina.jpg",im,[("DACIA",26,206,212,RD,"l"),("PE CALEA",28,570,118,I,"l"),("FERATĂ",28,700,106,I,"l")])
