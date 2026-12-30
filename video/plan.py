"""Planul de cadre al ep. 006 (Dacia pe șine). Sintaxa: core/montaj/dsl.py, tl.py. d_* = 3D (blender/planuri6.py)."""
import dsl,re
T="""
a01 | d05_gara~in*2.2; d_tren@Un*0.4
a02 | d_apare*0.2
a03 | d_apare*2.6
a04 | d_langa*0.4; a04_trei@cu~in
a05 | d_sofer*0.3; d_foisor@grănicerii*0.2
a06 | d_intreg*0.5; d_piese@hai*0.8
T | d_langa*1.5
b01 | b01_raport; b01_raport@sus~in*2.4
b01b | b01_sala; g:ani38@după
b02 | g:negru; b02_negru@așa~in
b03 | b04_drum~left*2.2; g:oradea@Oradea
b04 | b04_drum~right*1.4; b04_drum@în#2~in*2.4
b05 | g:an84; b05_scaun@se; b05_scaun@îl~in*2.6
b06 | b06_lista; d06_ceas@Întârzi~in*2.2
b07 | b07_masa; b07_masa@cum~in*2.4
b08 | b08_furca
b09 | b09_calendar; b09_calendar@și~in*2.4
c01 | c01_bariera; c01_fasie@pe#2!fog
c02 | c01_fasie~left*2.2!fog; g:doi_din_trei@8500; f05_graniceri@sunt~in*2.2!fog
c03 | d_final*3.0; d_piese@deci*0.05
c04 | c04_scandura; c04_garaj@din~in; c04_garaj+5.2~left*2.4
c05 | d_potriv*0.2; g:latime@Între; d_ecart@între#2*0.2
c06 | g:doispe
c06b | c06_margine; d_piese@Dacia*1.0
c07 | d_ecart*1.8
c08 | c08_scantei; d_jante@până*0.3
c08b | d03_raft~right*2.4; c08_masuri@Le
c09 | e06_sina~left*2.2; d_roata@metalul*0.3
c10 | c10_banda; d_roata@prinde*2.0
c11 | c12_noapte~in!fog; d_grilaj@montează*0.1
c12 | g:gloante
c13 | c13_foaie; d_foi@până*0.4
c14 | c14_bancheta~in!dust
d01 | g:zile48; d01_lumina@de
d02 | d02_strada; d02_strada@pe~right*2.4
d03 | d03_raft~in*1.5!dust; g:slaba@o
d04 | g04_harta~in*2.2; g:schema1@La; g:schema2@un
d05 | g:schema3
d05b | d05_gara~out*1.5; d_tren@Dacă#2*2.0
d06 | d06_ceas~in*1.5; d_tren@imediat*3.0
d07 | e08_liniste~in!fog
e01 | e01_poarta; e01_poarta@pe#2~in*2.4
e02 | e02_patura; e02_patura@ciudate~in*2.6
e02b | e02_fata
e03 | d_drum*0.2
e04 | e04_cheie; e05_cric@fără
e05 | e05_piulita
e06 | e06_sina~in*1.5
e07 | d_astept*0.4; d_tren@câțiva*0.5
e08 | d_astept*3.4; e08_liniste+1.4~right*2.6!fog
e08b | e08_sina; d_ecart@așezată*0.5
e09 | d_pe_linie*0.1
e09b | e09_pietre; e02_fata@cu~in*2.4
e10 | d_pe_linie*3.2; e10_volan@nu#2
e11 | d_langa*0.05; d_langa@dacia*3.0
f01 | d_sofer*1.6
f02 | d_roata*0.4; g:viteza@Cu#2
f02b | f02_radio
f03 | d_sus*0.3
f04 | d_roata*0.6; f04_parbriz@în
f04b | f04_contact; h02_lumini@pe~left*2.4!fog
f05 | f05_graniceri~right*1.5!fog; e06_sina@linia~right*2.4
f06 | f06_cap; f06_cap@nu#2~in*2.6
f07 | f07_reflector
f08 | d_foisor*1.2; d_foisor@nu*3.4
f09 | d_granita*0.4
g01 | g01_receptor
g02 | g02_umbra
g03 | g01_receptor~in*2.8
g04 | g04_harta~left*1.5
g05 | g05_scrumiera~in
g05b | g05_sef
g05c | g05_ofiter
g06 | g06_servieta
g07 | g07_stilou; g:aventurier@omul; g07_stilou@și~in*2.6
g08 | c12_noapte~in*2.2!fog; g:fugari@reușiseră; g:fugari2@aproape
g09 | g09_gol~in!dust
g09b | g09_coada; g09_coada@la#2~in*2.6
g10 | g10_chipiuri; g:arest@câte
g11 | g11_chipiu; g11_chipiu@adică~in*2.6
g12 | g:cincispe; g12_schita@iar; c01_bariera@la~in*2.6
g12b | g12_cale
g13 | d_intreg*2.0
h01 | h01_arhiva
h02 | h02_lumini~in*1.5!fog; h02_lumini@presa~right*2.4
h03 | h03_inchis; h03_inchis@nici#2~in*2.6
h04 | h03_inchis~right*2.6; h04_nume@numele
h05 | h05_geam~in
h06 | h06_liber; h06_liber@se~in*2.6
h07 | h07_jenti~in; d_potriv@4*0.4
h08 | d_final*0.2; d_final+4.2*4.2
Z | g:end2
"""
T=re.sub(r"(?m)^([a-j]\d\d[a-z]?) \|",r"e6\1 |",T)
S,ORDINE=dsl.citeste(T); ORDINE=[k for k in ORDINE if k not in("T","Z")]
S["T"][0][3]["title"]=("DACIA PE ȘINE","15 iulie 1988")
TITLU_DUPA="e6a06"; P="e6"; CAPITOLE=[P+x for x in("b01","c01","d01","e01","f01","g01","h01")]; GAP=.55; LEAD=1.0
PAUSE={P+k:round(v*1.06,2) for k,v in dict(c06b=.9,c08b=1.0,d05b=1.1,e02b=1.0,e08b=.8,e09b=1.4,f02b=1.0,f04b=1.0,g05b=.5,g05c=2.0,g09b=1.4,g12b=1.2,a01=.8,a02=.7,a03=1.2,a04=.8,a05=1.0,a06=1.0,b02=.8,b04=.9,b07=.9,b08=1.1,b09=1.6,c02=.9,c03=.9,c05=.8,c06=1.1,c07=1.0,c09=.9,c10=1.3,c12=1.2,c13=.8,c14=1.8,d01=.8,d03=1.0,d05=.9,d06=.8,d07=1.8,e03=1.0,e05=1.2,e06=1.6,e07=3.2,e08=2.2,e10=1.0,e11=1.6,f01=1.2,f03=1.0,f05=.8,f06=1.0,f07=1.2,f08=1.1,f09=2.0,g01=.5,g02=.6,g03=.7,g04=.5,g05=.6,g08=.9,g09=1.4,g11=1.2,g13=1.8,h02=.9,h03=1.2,h04=1.0,h05=1.6,h06=.9,h07=1.0,h08=3.4).items()}
DIALOG={"e6g01","e6g02","e6g03","e6g04","e6g05","e6g05b","e6g05c"}
def lab(k,kind,id_): return {} if k in("T","Z") or kind=="g" else {"lab":"DIALOG RECONSTITUIT" if k in DIALOG else "RECONSTITUIRE"}
def D(k,i,**o): S[P+k][i][3].update(o)
D("a01",0,date="15 IULIE 1988 · SPRE UNGARIA"); D("b09",0,date="28 MAI 1988"); D("e01",0,date="15 IULIE 1988"); D("g06",0,date="27 IULIE 1988"); D("h06",0,date="2026")
BG=dict(negru="",oradea="",an84="b05_scaun",doi_din_trei="c01_fasie",latime="",doispe="",gloante="c12_noapte",zile48="d01_lumina",slaba="d03_raft",schema1="",schema2="",schema3="",viteza="",aventurier="g07_stilou",fugari="",fugari2="",arest="g10_chipiuri",cincispe="",ani38="b01_sala",end2="h07_jenti")
A=lambda k:P+k
MUZICA=[("heist",A("a01"),-.2,"T",4.4,.05,3.,1),("vault_run",A("c03"),-.2,A("c08"),3.0,1.5,2.5,0),("memory_piano",A("c13"),0,A("c14"),2.6,2.,3.,-1),("heist",A("d04"),-.2,A("d07"),1.6,1.,2.,0),("vault_run",A("e02"),-.2,A("e05"),1.0,1.,.8,0),("heist",A("e09"),-.2,A("f05"),1.4,.8,2.,1),("vault_run",A("f07"),-.1,A("f09"),2.4,.3,2.6,1),("memory_piano",A("h03"),0,"END",0,2.5,4.5,0)]
LOVITURI=[((A("a03"),.1),.30),(("T",.45),.34),((A("c06"),.1),.28),((A("c12"),.8),.28),((A("e10"),.1),.26),((A("f09"),.2),.32),((A("g05c"),.3),.26)]
AMBIANTE=[]
AMB_ID={}
EFECTE=[("pe_sina","d_langa",0,-22),("pe_sina","d_sofer",0,-24),("bicicleta","b04_drum",0,-28),("cric","e05_cric",.2,-27),("motor_vechi","e01_poarta",0,-26),("pe_sina","d_sus",0,-23),("pe_sina","f04_parbriz",0,-24),("pe_sina","d_granita",0,-23),("motor_vechi","d_drum",0,-25),("train_pass","d_tren",0,-18),("train_pass","d_astept",.6,-17),("paper","b01_raport",.2,-31),("paper","b09_calendar",.4,-31),("hammer_crate","c04_scandura",.2,-33),("polizor","c08_scantei",0,-24),("coupling","d_jante",.8,-30),("coupling","d_grilaj",1.4,-28),("night_crickets","d01_lumina",0,-33),("night_crickets","e08_liniste",0,-31),("night_crickets","d_drum",0,-33),("coupling","e04_cheie",.3,-31),("coupling","e05_piulita",.2,-32),("reflector","f07_reflector",.1,-24),("phone_line","g02_umbra",0,-33),("cell_door","g01_receptor",.1,-32),("tick","d06_ceas",.1,-30),("night_crickets","h02_lumini",0,-32),("paper","g09_gol",.2,-31),("cabinet","h01_arhiva",.2,-33),("car_leave","h06_liber",0,-34)]
