"""Planul de cadre al ep. 006 (Dacia pe șine). Sintaxa: core/montaj/dsl.py, tl.py. d_* = 3D (blender/planuri6.py)."""
import dsl,re
T="""
a01 | d05_gara~in*2.2; d_tren@Un*0.4
a02 | d_apare*0.2
a03 | d_apare2
a04 | d_langa*0.4; a04_trei@cu~in
a05 | d_sofer*0.3; d_foisor@grănicerii*0.2
a06 | d_intreg*0.5; d_piese@hai*0.8
T | d_titlu
b01 | b01_raport; r6_stampila@sus
b01b | b01_sala; g:ani38@după
b02 | g:negru; b02_negru@așa~in
b03 | b04_drum~left*2.2; g:oradea@Oradea
b04 | r6_navetisti; r6_apus@în#2
b05 | g:an84; b05_scaun@se; r6_avertisment@îl
b06 | b06_lista; d06_ceas@Întârzi~in*2.2
b07 | b07_masa; r6_soapte@cum
b08 | b08_furca
b09 | b09_calendar; r6_unelte@și
c01 | c01_bariera; c01_fasie@pe#2!fog
c02 | r6_sarma; g:doi_din_trei@8500; f05_graniceri@sunt+0.6~in*2.2!fog
c03 | d_final*3.0; d_sub@deci
c04 | c04_scandura; c04_garaj@din~in; r6_scanduri+5.2
c05 | d_potriv*0.2; g:latime@Între; d_ecart@între#2*0.9
c06 | g:doispe
c06b | c06_margine; d_cauciuc@Dacia
c07 | d_aluneca
c08 | c08_scantei; d_jante@până*0.3
c08b | d03_raft~right*2.4; c08_masuri@Le
c09 | e06_sina~left*2.2; d_roata@metalul*0.3
c10 | c10_banda; d_banda2@prinde
c11 | c12_noapte~in!fog; d_grilaj@montează*0.1
c12 | g:gloante
c13 | c13_foaie; d_foi@până*0.4
c14 | c14_bancheta~in!dust
d01 | g:zile48; d01_lumina@de
d02 | d02_strada; r6_capote@pe
d03 | r6_supraveghetor; g:slaba@o
d04 | g04_harta~in*2.2; g:schema1@La; g:schema2@un
d05 | g:schema3
d05b | r6_peron; d_tren2@Dacă#2
d06 | r6_ceas_gara; d_tren_spate@imediat
d07 | e08_liniste~in!fog
e01 | e01_poarta; r6_garaj_gol@pe#2
e02 | e02_patura; r6_patru_jenti@ciudate~in
e02b | e02_fata
e03 | d_drum*0.2
e04 | e04_cheie; e05_cric@fără
e05 | e05_piulita
e06 | r6_ureche
e07 | d_astept*0.4; d_tren3@câțiva
e08 | d_astept2; r6_terasament+1.4
e08b | e08_sina; d_aliniere@așezată
e09 | d_pe_linie*0.1
e09b | e09_pietre; r6_fata_geam@cu
e10 | d_pe_linie2; e10_volan@nu#2
e11 | d_fata; d_spate@dacia
f01 | d_sofer2
f02 | d_sina_fuge; g:viteza@Cu#2
f02b | f02_radio
f03 | d_sus*0.3
f04 | d_lateral; f04_parbriz@în
f04b | f04_contact; h02_lumini@pe~left*2.4!fog
f05 | r6_tigara; r6_sina_roua@linia
f06 | f06_cap; r6_lanterna@nu#2
f07 | f07_reflector
f08 | d_foisor2; d_foisor3@nu
f09 | d_granita*0.4
g01 | g01_receptor
g02 | g02_umbra
g03 | r6_soapta_tel
g04 | r6_deget_harta
g05 | g05_scrumiera~in
g05b | g05_sef
g05c | g05_ofiter
g06 | g06_servieta
g07 | g07_stilou; g:aventurier@omul; r6_colonel@și
g08 | r6_fug; g:fugari@reușiseră; g:fugari2@aproape
g09 | g09_gol~in!dust
g09b | g09_coada; r6_sticle@la#2
g10 | g10_chipiuri; g:arest@câte
g11 | g11_chipiu; r6_munca@adică
g12 | g:cincispe; g12_schita@iar; r6_bariera@la
g12b | g12_cale
g13 | d_intreg2
h01 | h01_arhiva
h02 | r6_politie_hu; r6_ziar@presa
h03 | h03_inchis; r6_casa@nici#2
h04 | r6_sertar; h04_nume@numele
h05 | h05_geam~in
h06 | h06_liber; g:liber@se
h07 | h07_jenti~in; d_potriv2@4
h08 | d_final2; d_final3+4.2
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
BG=dict(liber="h06_liber",negru="",oradea="",an84="b05_scaun",doi_din_trei="c01_fasie",latime="",doispe="",gloante="c12_noapte",zile48="d01_lumina",slaba="d03_raft",schema1="",schema2="",schema3="",viteza="",aventurier="g07_stilou",fugari="",fugari2="",arest="g10_chipiuri",cincispe="",ani38="b01_sala",end2="h07_jenti")
A=lambda k:P+k
MUZICA=[("heist",A("a01"),-.2,"T",4.4,.05,3.,1),("vault_run",A("c03"),-.2,A("c08"),3.0,1.5,2.5,0),("memory_piano",A("c13"),0,A("c14"),2.6,2.,3.,-1),("heist",A("d04"),-.2,A("d07"),1.6,1.,2.,0),("vault_run",A("e02"),-.2,A("e05"),1.0,1.,.8,0),("heist",A("e09"),-.2,A("f05"),1.4,.8,2.,1),("vault_run",A("f07"),-.1,A("f09"),2.4,.3,2.6,1),("memory_piano",A("h03"),0,"END",0,2.5,4.5,0)]
LOVITURI=[((A("a03"),.1),.30),(("T",.45),.34),((A("c06"),.1),.28),((A("c12"),.8),.28),((A("e10"),.1),.26),((A("f09"),.2),.32),((A("g05c"),.3),.26)]
AMBIANTE=[]
AMB_ID={}
EFECTE=[('train_pass', 'd_tren2', 0, -18),('train_pass', 'd_tren_spate', 0, -19),('train_pass', 'd_tren3', 0, -18),('train_pass', 'd_astept2', 0, -18),('pe_sina', 'd_titlu', 0, -22),('pe_sina', 'd_fata', 0, -22),('pe_sina', 'd_spate', 0, -22),('pe_sina', 'd_sofer2', 0, -24),('pe_sina', 'd_sina_fuge', 0, -21),('pe_sina', 'd_lateral', 0, -22),('motor_vechi', 'd_pe_linie2', 0, -27),('coupling', 'd_potriv2', 0.6, -30),('coupling', 'd_aluneca', 0.4, -30),('hammer_crate', 'r6_scanduri', 0.3, -31),('bicicleta', 'r6_navetisti', 0, -28),('night_crickets', 'r6_terasament', 0, -32),('night_crickets', 'r6_sarma', 0, -32),('night_crickets', 'r6_fug', 0, -31),('night_crickets', 'r6_sina_roua', 0, -32),('paper', 'r6_ziar', 0.2, -31),('paper', 'r6_stampila', 0.2, -31),('tick', 'r6_ceas_gara', 0.1, -30),('phone_line', 'r6_soapta_tel', 0, -32),("pe_sina","d_langa",0,-22),("pe_sina","d_sofer",0,-24),("bicicleta","b04_drum",0,-28),("cric","e05_cric",.2,-27),("motor_vechi","e01_poarta",0,-26),("pe_sina","d_sus",0,-23),("pe_sina","f04_parbriz",0,-24),("pe_sina","d_granita",0,-23),("motor_vechi","d_drum",0,-25),("train_pass","d_tren",0,-18),("train_pass","d_astept",.6,-17),("paper","b01_raport",.2,-31),("paper","b09_calendar",.4,-31),("hammer_crate","c04_scandura",.2,-33),("polizor","c08_scantei",0,-24),("coupling","d_jante",.8,-30),("coupling","d_grilaj",1.4,-28),("night_crickets","d01_lumina",0,-33),("night_crickets","e08_liniste",0,-31),("night_crickets","d_drum",0,-33),("coupling","e04_cheie",.3,-31),("coupling","e05_piulita",.2,-32),("reflector","f07_reflector",.1,-24),("phone_line","g02_umbra",0,-33),("cell_door","g01_receptor",.1,-32),("tick","d06_ceas",.1,-30),("night_crickets","h02_lumini",0,-32),("paper","g09_gol",.2,-31),("cabinet","h01_arhiva",.2,-33),("car_leave","h06_liber",0,-34)]
