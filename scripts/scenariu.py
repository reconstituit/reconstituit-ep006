"""Sursa unică a scenariului ep. 006 (Dacia pe șine, 15 iulie 1988): capitol | vorbitor | text | ce se mișcă. N narator; T ofițerul de serviciu; S șeful (dialog inventat).
python3 scripts/scenariu.py -> voice/lines.json, plans/scenariu.md, ../reconstituit-core/voices/ep006/lines.json"""
import json,pathlib
C={"a":"După trenul 313","b":"Omul fără nume","c":"Doisprezece centimetri","d":"Patruzeci și opt de zile","e":"Trecerea de nivel","f":"Cinci kilometri","g":"Raportul","h":"Aceeași șină"}
S="""
a|N|Noaptea de cincisprezece iulie, o mie nouă sute optzeci și opt. Un tren internațional pleacă spre Ungaria.|3D: trenul trece pe lângă cameră
a|N|După el, pe aceleași șine, vine altceva.|3D: două faruri mici, departe
a|N|O Dacie.|3D: farurile devin o mașină
a|N|Fără locomotivă. Fără bilet. Cu o familie înăuntru.|3D: mașina pe șine, din lateral; trei siluete din spate
a|N|În față sunt cinci kilometri de șină și o graniță păzită. Grănicerii au ordin să tragă.|3D: văzut din mașină; foișorul
a|N|Mașina asta n-ar fi trebuit să existe. Hai să vedem cum a fost făcută.|3D: Dacia se desface în piese; TITLU
b|N|Povestea o știm dintr-un raport al Securității. Sus, pe prima pagină, scrie: strict secret.|foaia iese din dosar
b01b|N|A fost publicat abia în iulie, două mii douăzeci și șase, după treizeci și opt de ani în arhivă.|imagine: b01_sala
b|N|Numele omului e acoperit cu negru. Așa că nu-l știm nici noi.|o bandă neagră acoperă un rând
b|N|Știm că are patruzeci și patru de ani. E din Oradea și muncește la cooperativa din Borș, un sat lipit de graniță.|harta: Oradea, Borș, linia frontierei
b|N|În fiecare dimineață merge spre Ungaria. În fiecare seară se întoarce.|un muncitor din spate, pe drumul de câmp
b|N|Din o mie nouă sute optzeci și patru e în vizorul lor. Se vede cu oameni care vor să fugă. Îl cheamă și îl avertizează.|un scaun gol, o lampă întoarsă spre el
b|N|În mai optzeci și opt, îl dau jos din funcția de șef de echipă. Întârzie prea des.|un nume tăiat de pe o listă
b|N|El îi întreabă pe colegi, ca din întâmplare, cum ar putea cineva să iasă din țară.|muncitori la masă; unul lasă lingura jos
b|N|Nimeni nu dă de veste. Sau nimeni nu ascultă.|un receptor în furcă
b|N|Pe douăzeci și opt mai, își ia concediu. Și nu pleacă nicăieri.|calendarul, foaia 28
c|N|Granița e păzită pe drum. E păzită pe câmp.|bariera; fâșia arată
c|N|În anul acela, peste opt mii cinci sute de oameni încearcă să ajungă în Ungaria. Doi din trei sunt prinși.|grafic: siluete, două din trei se sting
c|N|Pe calea ferată însă trec doar trenuri. Deci mașina trebuie să devină tren.|3D: șina goală, lună
c|N|Sora lui are o curte, în Oradea. Acolo ridică un garaj, din ce găsește. Ei nu-i spune la ce lucrează.|scânduri bătute; o lumină sub ușă
c|N|Prima piedică e lățimea. Între șine e un metru și patruzeci și trei și jumătate. Între roțile unei Dacii, un metru și treizeci și unu.|3D: osia pe șine, cotele
c|N|Lipsesc doisprezece centimetri.|cota roșie: 12 cm
c06b|N|Iar roata de tren are o margine pe interior. Ea ține trenul pe linie. Dacia n-are așa ceva.|imagine: c06_margine
c|N|Cu roțile ei, mașina ar cădea de pe șină.|3D: osia alunecă, o roată cade
c|N|Face rost de patru jenți. Le taie și le modifică, până calcă exact pe șină.|scântei; 3D: roata de drum lângă cea de șină
c08b|N|N-am găsit nicio fotografie cu ele. Le-am refăcut noi, după măsurile mașinii și ale șinei.|imagine: c08_masuri
c|N|A doua piedică e zgomotul. Noaptea, metalul pe metal se aude de departe.|3D: roata pe șină, aproape
c|N|Pune pe fiecare jantă o bandă de cauciuc. Mașina prinde mai bine. Și tace.|banda se strânge pe jantă; efectele sonore se opresc
c|N|A treia: orice piatră lăsată pe linie. Montează un grilaj sub bara din față.|3D: grilajul vine la locul lui
c|N|Mai rămâne una. Gloanțele.|liniște; un reflector
c|N|Lipește pe laterale foi de cauciuc. Până la jumătatea geamurilor.|3D: foile vin pe rând
c|N|Înăuntru, urma să fie și fata lui.|bancheta goală, o jumătate de geam luminată
d|N|Lucrează patruzeci și opt de zile.|calendarul; lumina de sub ușă, zi, noapte
d|N|Din stradă, putea fi orice om care își repară Dacia. Pe atunci, toți și-o reparau.|curți cu Dacii pe butuci
d|N|Securitatea nu vede nimic. O recunoaște chiar ea, mai târziu, în raport.|dosarul închis pe raft
d|N|Mai trebuie aflat pe unde. La doi kilometri și jumătate după gara de frontieră Episcopia Bihor, un drum uitat trece peste calea ferată.|harta: gara, trecerea, granița
d|N|După gară. După control. De acolo mai sunt cinci kilometri.|harta: 5 km
d05b|N|Dacă greșește locul, ajunge în gară. Dacă greșește ora, ajunge sub tren.|imagine: d05_gara
d|N|Și mai trebuie aflat când. Noaptea, imediat după un tren.|ceasul; 3D: luminile din spate ale trenului
d|N|Fiindcă nimeni nu așteaptă două.|șina goală
e|N|Pe cincisprezece iulie, Dacia iese din curte ca orice mașină. Pe roțile ei.|poarta se deschide
e|N|Înăuntru sunt el, soția și fata. Și patru jenți ciudate.|siluete; jenți învelite într-o pătură
e02b|N|Nu știm ce le-a spus. Nu știm nici dacă fata înțelegea unde merg.|imagine: e02_fata
e|N|Ajung la trecere. El stinge farurile.|3D: mașina vine pe drumul de țară; farurile se sting
e|N|Patru roți de schimbat. Pe întuneric. Fără să scape o cheie.|mâini, cheia pe piuliță
e|N|Una. Două.|cricul; piulița în palmă
e|N|Apoi șina începe să cânte.|picături care tremură pe șină
e|N|Trenul trei sute treisprezece. Trece la câțiva metri de ei.|3D: trenul, Dacia în prim-plan
e|N|Îl lasă să se ducă.|3D: trenul se depărtează; greieri
e08b|N|Acum, aproape o tonă de mașină trebuie așezată pe două fâșii de oțel mai înguste decât o palmă.|imagine: e08_sina
e|N|Raportul spune scurt: prin câteva manevre, a așezat mașina pe șine.|3D: Dacia ajunge pe linie
e09b|N|Cum anume, pe întuneric, cu familia lângă el, n-am aflat.|imagine: e09_pietre
e|N|Din clipa asta nu mai poate întoarce. Nu mai poate vira.|volanul, mâini care îi dau drumul
e|N|Un tren n-are nevoie de volan. Nici Dacia asta.|3D: mașina pornește singură pe linie
f|N|Cinci kilometri.|3D: văzut din mașină
f|N|Nu știm cu ce viteză a mers. Cu patruzeci la oră, ar fi șapte minute și jumătate.|cronometru
f02b|N|Cât două cântece la radio.|imagine: f02_radio
f|N|Șapte minute și jumătate în care nu te poți ascunde nicăieri.|3D: de sus, o lumină mică în câmp
f|N|Pe laterale, cauciuc. În față, doar parbrizul.|3D: roata; parbrizul
f04b|N|Iar dacă se oprește motorul, rămân acolo. Pe linie, la vederea tuturor.|imagine: f04_contact
f|N|Pentru grăniceri, trenul a trecut deja. Până la următorul, linia ar trebui să tacă.|grăniceri din spate, foișorul
f|N|Poate că au auzit ceva. Nu era tren. Nu era căruță.|capul se întoarce, din spate
f|N|Ordinul era întâi somația, apoi focul.|reflectorul se aprinde
f|N|Directorul de la arhivă spune că au fost luați prin surprindere. Nu l-au putut opri.|3D: Dacia trece pe lângă foișor
f|N|O Dacie a ieșit din România pe calea ferată.|3D: trece de borna de frontieră
g|T|A fugit, tovarășe colonel.|telefonul de noapte, mâna pe receptor
g|S|Cu ce?|un al doilea receptor, umbră
g|T|Cu Dacia.|firul telefonului
g|S|Pe unde? Drumul era închis.|harta de pe perete
g|T|Pe calea ferată.|scrumiera; fumul se oprește
g05b|S|A, cu trenul.|imagine: g05_sef
g05c|T|Nu, să trăiți. Cu Dacia.|imagine: g05_ofiter
g|N|Douăsprezece zile mai târziu, raportul ajunge la București.|servieta, trenul de zi
g|N|Colonelul care îl semnează are o explicație. Omul ar fi avut un comportament aventurier. Și era supărat că pierduse funcția.|stiloul semnează
g|N|În anul dinainte, reușiseră să fugă în Ungaria două sute nouăsprezece oameni. În anul acela, aproape două mii nouă sute.|grafic: 219, 2.898
g|N|Raportul nu întreabă de ce.|foaia se întoarce, e goală
g09b|N|Răspunsul stătea la coadă, în fiecare dimineață, la orice alimentară.|imagine: g09_coada
g|N|Vin însă pedepsele. Patru oameni de la Securitate și Miliție primesc câte cinci zile de arest.|patru chipiuri pe o masă
g|N|Arest, dar cu îndeplinirea serviciului. Adică pedepsiți, și tot la muncă.|un chipiu ridicat de pe masă
g|N|În cincisprezece zile, lângă calea ferată trebuia să apară un post permanent. Iar grănicerii primesc o temă: cum oprești o mașină care vine pe șine, la orice ieșire din țară.|bariera; un creion pe o schiță
g12b|N|Te aperi așa doar de o idee bună.|imagine: g12_cale
g|N|Toate astea, pentru o singură Dacie.|3D: Dacia întreagă
h|N|La arhivă, nimeni n-a mai găsit un caz la fel.|rafturi de dosare
h|N|Nici de partea cealaltă nu erai încă scăpat. Presa vremii scria că unii fugari erau trimiși înapoi.|lumini străine la orizont
h|N|Despre el, n-am găsit nimic. Nici că s-a întors, nici că a rămas.|dosarul se închide
h|N|Raportul nu mai e secret. Numele lui, da.|banda neagră
h|N|Poate fata de pe bancheta din spate se uită la filmul ăsta.|geamul pe jumătate acoperit, o mână mică
h|N|Azi, pe lângă Borș se trece granița fără oprire.|drum deschis, mașini
h|N|El a avut nevoie de patruzeci și opt de zile, patru jenți și cauciuc pe geamuri.|cele patru jenți
h|N|Și, pentru o singură noapte, o Dacie a fost cel mai liber tren din România.|3D: stopurile se pierd în noapte
"""
def rows():
    n={}
    for r in S.strip().split("\n"):
        c,v,t,m=r.split("|"); n[c[0]]=n.get(c[0],0)+(len(c)==1); yield dict(id=f"e6{c[0]}{n[c]:02d}" if len(c)==1 else "e6"+c,cap=C[c[0]],cine=v,text=t,misca=m)
V=dict(T="5asM3ZxsegvXfXI5vqKQ",S="jZnpFkNYb90WJdOz4bBb")
if __name__=="__main__":
    L=list(rows()); r=pathlib.Path(__file__).resolve().parents[1]; (r/"voice").mkdir(exist_ok=True); (r/"plans").mkdir(exist_ok=True); (r/"voice/lines.json").write_text(json.dumps(L,ensure_ascii=False,indent=1)); o=["# Dacia pe șine: scenariul (generat din scripts/scenariu.py)"]; p=None
    for l in L:
        if l["cap"]!=p: p=l["cap"]; o.append(f"\n## {p}")
        o.append(f"- `{l['id']}` {l['text']}\n  _{l['misca']}_")
    (r/"plans/scenariu.md").write_text("\n".join(o)+"\n"); q=r.parent/"reconstituit-core/voices/ep006"; q.mkdir(exist_ok=True); (q/"lines.json").write_text(json.dumps([dict(id=l["id"],text=l["text"],**({"voice":V[l["cine"]]} if l["cine"] in V else {})) for l in L],ensure_ascii=False,indent=1))
    print(len(L),"replici",sum(len(l["text"].split()) for l in L),"cuvinte",sum(len(l["text"]) for l in L),"caractere")
