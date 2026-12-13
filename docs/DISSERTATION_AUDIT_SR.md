# Revizija disertacije po nalazu spoljnog pregleda, 9. decembar 2026

Pregledao sam svaku tvrdnju iz spoljnog nalaza i proverio je u zakonu, u repozitorijumu i u samom rukopisu. Neke su tačne i ozbiljne, neke su već rešene u tekstu, a neke su preterane. Redosled je po težini.

## 1. VW-Gesetz, potvrđeno, najteža greška

Zvanični tekst, verzija iz 2008. koja je na snazi:

Paragraf 4 stav 2: osnivanje i premeštanje proizvodnih pogona zahteva saglasnost nadzornog odbora, odlukom dvotrećinske većine njegovih članova.

Paragraf 4 stav 3: odluke glavne skupštine za koje Aktiengesetz zahteva najmanje tri četvrtine zastupljenog kapitala zahtevaju više od četiri petine zastupljenog kapitala.

Izvor: buzer.de, VWG paragraf 4, poslednja izmena 30. jula 2009, pristupljeno 9. decembra 2026.

Naš tekst na dva mesta, u poglavlju 12 i u poglavlju 16, pripisuje pravilo od četiri petine paragrafu 4 stav 2 i vezuje ga za premeštanje pogona. To su dva različita mehanizma spojena u jedan. Premeštanje pogona nije odluka skupštine, nego odluka nadzornog odbora. Pravilo od četiri petine važi za kvalifikovane odluke skupštine, kao što su mere kapitala i strukturne odluke.

Nadzorni odbor ima dvadeset članova, deset predstavnika akcionara i deset predstavnika radnika. Donja Saksonija imenuje dva od deset akcionarskih mesta. Dvotrećinska većina je četrnaest glasova, pa dva mesta ne mogu sama da blokiraju odluku. Za blokadu je potrebno sedam glasova protiv.

Šta iz toga sledi. Tvrdnja da država sa 20 odsto blokira premeštanje pogona nije izvedena iz prava. Ono što stoji je da država sa 20 odsto, uz pravilo od četiri petine, blokira kvalifikovane odluke skupštine pri svakom prisustvu, i da time kontroliše mere kapitala kojima bi se restrukturiranje finansiralo. Prava poluga premeštanja je u nadzornom odboru i u pregovorima sa radničkim savetom, ne u skupštini.

Šta se menja. Hipoteza H3 se deli na četiri tvrdnje, kako je predložio pregled: ograničenja na odlukama skupštine, prava odbora kod osnivanja i premeštanja pogona, imenovanje članova odbora, i praktična mogućnost prodaje i zatvaranja. Računica glasova ostaje. Zaključak da je izvodljivi skup manji od skupa sa pozitivnom neto sadašnjom vrednošću ostaje. Menja se mehanizam, a time i osnova za cenu blokade, koja se mora ponovo izračunati ili preimenovati u cenu ograničenja na finansiranje.

Pogođena mesta: poglavlje 12, poglavlje 16, poglavlje 19, sažetak, i tabela osetljivosti u poglavlju 20.

## 2. Provenijencija podataka, potvrđeno

Fajl data/manifest.csv, koji poglavlje 4 naziva revizorskim tragom sa 41 redom za 28 izvora, ne postoji u radnom stablu. Verzija iz istorije git-a, iz commita 8a43037, ima 14 redova. Brojevi u poglavlju 4 se iz repozitorijuma ne mogu reprodukovati.

Registar izvora config/sources.yaml ima 28 izvora. Dve zavisne promenljive glavne analize, destatis_pkw_neuzulassungen_jahre.csv i vw_group_china_deliveries.csv, nisu u registru. To su upravo serije na kojima počiva glavni rezultat.

Ispravka: dodati obe serije u registar sa izvorom, datumom preuzimanja, licencom i hešom, regenerisati manifest, uskladiti brojeve u poglavlju 4 sa onim što fajl zaista sadrži, i komitovati manifest.

## 3. Interval za 2040, delimično potvrđeno

ADF statistika minus 2.914 protiv kritične vrednosti oko minus 2.95 je u tekstu već priznata, i poglavlje 15 i 16 već nose alternativni nivo od 2.857.591. Ono što nije dobro je predstavljanje: interval od 95 odsto se u sažetku čita kao da je validiran za petnaest godina, a validiran je za jedan do pet godina. Ispravka je predstavljanje, ne ponovni izračun: dva scenarija, istorijski nivo i nivo posle prekida iz 2020, i jasna oznaka da interval važi u testiranom horizontu.

## 4. Kina 2039 i 2040, potvrđeno kao nedoslednost

Tekst koristi obe godine, a tabele se završavaju na 2039. Treba jedna konvencija: putanje se računaju do 2040, a 2039 ostaje samo kao međutačka ako je potrebna.

## 5. Aneks D protiv poglavlja 7, potvrđeno

Aneks D kaže da registar jeste revizorski trag. Poglavlje 7 dokazuje da ne ispunjava pet od šest uslova. Ispravka je jedna rečenica u Aneksu D: registar je dnevnik sa dobrim vremenskom oznakom, a revizorski trag je ono što predlaže odeljak 7.6.

## 6. Tabela 1.4, potvrđeno

Planirani obim od 86, 96, 120 i 76 stranica plus 95 stranica aneksa daje 491 stranicu, a rukopis ima 230. Tabela treba da nosi oznaku da je to bio plan pre pisanja, a ne ostvareni obim.

## 7. Kapitalni ciklus u tabeli stanja, delimično

Tekst već kaže da je red zelen i zastareo i da kvalifikacija važi više od boje. Pregled traži da se oznaka promeni u zastarelo, nije za odluku. To je bolje i menja se.

## 8. Šta je pregled preterao ili već rešeno

Lean sloj je u tekstu već opisan kao verifikacija razdvajanja podataka, a ne celog sistema, i diferencijalni test prema Pythonu je priznat kao neurađen. Poglavlje 15 već priznaje da rezultat za Nemačku ne preživljava sve korekcije. Kapitalni ciklus je već predstavljen kao negativan rezultat. Struktura od dvanaest radova je stvarni problem, ali ne zato što su radovi slabi, nego zato što im nije dodeljena uloga.

## 9. Šta se usvaja iz predloga strukture

Tri nivoa, i to ide u uvod kao tabela: centralni radovi P01, P02, P03, P04, P07, P10, podržavajući P05, P06, P09, P11, i širi kontekst P08, P12. Time se na prvo pitanje komisije, šta ove radove drži zajedno, odgovara pre nego što ga postavi.

Predloženi naslov, Forecastability and Strategic Control in the German Automotive Industry, je precizniji od sadašnjeg i usvaja se.

## 10. Redosled ispravki

Prvo pravna osnova i H3, jer od nje visi strategija. Zatim manifest i registar, jer je reproduktivnost obećanje rada. Zatim interval i Kina. Zatim Aneks D i tabela 1.4. Zatim uloga radova i naslov. Sve ostalo je poliranje.

## 11. Šta radimo sa ostalih osam radova

Model koji predlažemo univerzitetima je kumulativna disertacija, koja je u Holandiji, Belgiji, Danskoj i Švedskoj standard, a ne izuzetak. Četiri do šest objavljenih radova plus okvirni tekst. Zato se radovi objavljuju, ali po redu koji prati argument, a ne po numeraciji.

Prvi sledeći, P03 polovna vozila. Podaci su najzreliji, tema je nova, a časopis je Transportation Research Part D.

Drugi, P11 robotaxi regulativa. Pravna analiza sa jasnim okvirom, cilj Transport Policy ili Computer Law and Security Review.

Treći, P04 sertifikacija kineskih vozila. Cilj Regulation and Governance ili World Trade Review.

Četvrti, P07 penzije i osiguravajući kapital. Cilj Journal of Pension Economics and Finance ili Geneva Papers on Risk and Insurance.

Peti, P06 otpremnine i otkazni rokovi. Cilj Economic and Industrial Democracy ili Industrielle Beziehungen.

P08, P09 i P12 ostaju poglavlja konteksta i ne šalju se časopisima u prvom krugu, jer je veza sa tezom najslabija i recenzent bi to prvo napao.

Svaki rad pre slanja mora da ima isto: 6.000 do 9.000 reči, 30 do 50 referenci, formulu u radu, podatkovni dodatak, robustnost, GitHub link, izjavu o dostupnosti podataka, izjavu o AI alatima i nijednu dugu crticu.

Pravilo koje se ne krši: nijedan rad ne izlazi dok se njegovi brojevi ne reprodukuju iz repozitorijuma, jer je repozitorijum sada deo tvrdnje.
