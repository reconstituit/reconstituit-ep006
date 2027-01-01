"""Miniatura „DACIA PE CALEA FERATĂ” pe lat (proprietarul, 1 ian 2027, 11:05), refăcută după poza de Instagram, pentru telefon"""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,"../../reconstituit-core/montaj")
from miniatura import *
im=base("src/sina_lat2.jpg",0,0,1,.74,1.12); H2=np.linspace(0,1,W)[None,:,None]; im=(im*(1-.45*np.clip(1-H2/.42,0,1))).astype(np.uint8)
go("ep006_5_sina.jpg",im,[("DACIA",26,384,232,RD,"l"),("PE CALEA",28,538,132,I,"l"),("FERATĂ",28,699,132,I,"l")])
