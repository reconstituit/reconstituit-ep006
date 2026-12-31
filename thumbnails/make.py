import sys; sys.path.insert(0,"../reconstituit-core/montaj")
from miniatura import *
R=sys.argv[1]; O="thumbnails/ep006_"
go(O+"1_dacia.jpg",low(base(f"{R}/img/t_dacia.jpg",.5,.4,.965,.60,1.3),360,.55),[("PE ȘINE?!",640,640,205,RD,"c")])
go(O+"2_noapte.jpg",low(base(f"{R}/img/f05_graniceri.jpg",.5,.2,.98,.55,1.3),330,.6),[("CU DACIA",36,695,240,RD,"l")])
go(O+"3_nui_tren.jpg",low(base(f"{R}/img/t_dacia.jpg",.5,.4,.965,.60,1.3),360,.55),[("NU-I TREN!",640,668,218,RD,"c")])
