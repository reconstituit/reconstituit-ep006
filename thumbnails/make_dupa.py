"""Miniaturi „Dacia în spatele trenului” (proprietarul, 1 ian 2027, 16:33–16:39): text-strigăt ca la „N-AU PLĂTIT!”, grănicer murdar, jerpelit"""
import sys,os; os.chdir(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,"../../reconstituit-core/montaj")
from miniatura import *
go("ep006_6_nu_e_tren.jpg",base("src/sina_dupa2.jpg",1.,.72,.97,.62,1.15),[("NU E TREN!",1254,196,196,RD,"r")])
go("ep006_7_i_au_pacalit.jpg",base("src/sina_dupa3.jpg",1.,.0,.97,.62,1.15),[("I-AU PĂCĂLIT!",1130,694,160,RD,"r")])
go("ep006_8_i_au_pacalit_tren.jpg",base("src/sina_dupa1.jpg",.6,.9,.94,.62,1.15),[("I-AU PĂCĂLIT!",1130,698,172,RD,"r")])
# 16:59: text mult mai sec, fără legătură cu titlul
B=base("src/sina_dupa2.jpg",1.,.72,.97,.62,1.15)
go("ep006_9_prea_tarziu.jpg",B.copy(),[("PREA TÂRZIU.",1254,196,178,RD,"r")])
go("ep006_10_in_concediu.jpg",B.copy(),[("ERA ÎN CONCEDIU.",1254,176,136,RD,"r")])
go("ep006_11_12_centimetri.jpg",B.copy(),[("12 CENTIMETRI.",1254,186,154,RD,"r")])
