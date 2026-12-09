# Šta je disertacija, u kom je stanju i šta se šalje profesorima

Armin Kajevic, 9. decembar 2026.

## 1. Da, to je cela disertacija

Fajl build/DISSERTATION.pdf ima 230 strana i 152.320 reči. To nije nacrt niti zbornik radova, nego kompletna disertacija sa dvadeset poglavlja i pet aneksa.

Naslov je Forecasting the German Automotive Industry and the Volkswagen Group to 2040, sa podnaslovom A statistical, econometric and machine learning protocol, with a strategy assessment.

Struktura:

1. Uvod, problem, pitanje, tri hipoteze i uslovi njihovog opovrgavanja.
2. Literatura, od M takmičenja i pre-registracije do industrijske ekonomije, vlasništva, regulacije i procene životnog ciklusa.
3. Nemački i kineski automobilski sistem od 1920 do 2026.
4. Arhitektura podataka, registar, izvori, heširanje i reproducibilnost.
5. Statističke osnove, funkcija gubitka, stacionarnost i zašto nivoi padaju.
6. Trinaest prognozera, svaki napisan do kraja.
7. Protokol evaluacije, rolling origin, selekcija i empirijski intervali.
8. Sloj mašinskog učenja.
9. Lean sloj, devet teorema o podeli informacija.
10. Nemačke registracije, serija, rangiranje i projekcija do 2040.
11. Kineske isporuke od 1987 do 2040 i tri uslovna puta.
12. Vlasništvo i kontrola, pet slojeva i četiri tipa držalaca.
13. Kapitalni ciklus i zapis padova od 1870 do 2020.
14. Rizik, scenariji i predstavljanje neizvesnosti.
15. Robusnost, falsifikacija i šta pada.
16. Šta brojevi znače za Volkswagen, licencirani nivo, finansijska pozicija i izvodljivi skup.
17. Industrija izvan firme, dobavljači, rad, država i evropski okvir.
18. Ograničenja, etika i baza intervjua.
19. Zaključak, nivo, granica i izvodljivi skup.
20. Pogled napred, dashboard, prekidači i rad koji ostaje.

Aneksi: A glosar, B propisi i pravni instrumenti, C dvanaest radova, D registar modela i reprodukcija, E protokol intervjua i anonimizacija.

## 2. Šta je u disertaciji dobro

Tvrdnja je jasna i merljiva. Metod je pre-registrovan, podela informacija je proverena u Lean-u, kod i podaci su javni, svaki broj ima izvor. Dvanaest radova u Aneksu C pokrivaju slojeve koje disertacija tvrdi da povezuje. Ograničenja su napisana otvoreno, uključujući i to šta analiza ne može da tvrdi.

## 3. Šta nije usklađeno, po važnosti

1. Aneks C nosi stare verzije radova. P01 je tamo pod naslovom Fixing the model before the backtest, a predat je pod naslovom The benchmark is hard to beat on this panel. P05 je pod naslovom Pricing the Sale of Engineering Subsidiaries, a objavljen je kao Pricing the sale of engineering businesses. P10 je u verziji 3.0, sa 38 događaja.
2. Poglavlja 12 i 13 opisuju registar sa 38 događaja. Verzija 3.2 ima 40 događaja i ispravljene istorijske činjenice, uključujući Volkswagen 1937, trustove 1945 i 1949, podelu 1960, Porsche 2008 i 2009, i Geely.
3. P02 u disertaciji je starija verzija od one predate Journal of Cleaner Production.
4. Nijedan rad u Aneksu C nema DOI verzije koja je zaista objavljena, jer su DOI brojevi dodati kasnije.
5. Naslovna strana i izjava o alatima postoje, ali nema mesta za mentora, instituciju i datum odbrane, jer oni još nisu poznati.
6. Reference nisu ujednačene između poglavlja i aneksa, jer su pisane u različitim prolazima.

Ovo nije katastrofa, ali je posao od nekoliko dana. Nijedan profesor neće tražiti 230 strana u prvom mejlu, pa se to radi posle prvog odgovora, ne pre.

## 4. Šta se šalje profesorima i u kom obliku

Prvi mejl nikad ne nosi disertaciju. Nosi tri stvari i dva linka.

Prilozi, tri PDF-a:

1. CV, jedna strana.
2. Research statement, dve strane, koji objašnjava pitanje, metod, doprinos i šta tražite. To je dokument koji otvara vrata.
3. Jedan rad, P01, jer pokazuje metodološku ozbiljnost.

Linkovi, dva:

1. ORCID, https://orcid.org/0009-0004-1241-8313, gde se vide svi radovi.
2. Zenodo koncept DOI za P10, https://doi.org/10.5281/zenodo.24937832, i SSRN za P05, https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7769139.

GitHub se ne šalje u prvom mejlu. Repozitorijum je javan, ali profesor koji dobije tri priloga i dva linka ima dovoljno. GitHub ide u drugom mejlu, kad neko pita kako je sve napravljeno.

Disertacija se šalje tek kad profesor kaže da ga zanima, i tada se kaže istina: rad je kompletan u strukturi, ali se aneksi usklađuju sa objavljenim verzijama radova.

## 5. Rad iz 2012

U mejlu se pominje jednom rečenicom, u pasusu o iskustvu, ne kao glavni dokaz. Formulacija je: my first publication dates from 2012, in the proceedings of the Center for Multidisciplinary Studies at the University of Belgrade, and the present programme is the continuation of that line of work. Link ide u CV, ne u mejl.

## 6. Gotov tekst za drugi AI

Ako želiš da neko drugi proveri disertaciju, nemoj slati 230 strana bez pitanja, jer će dobiti površan odgovor. Pošalji prvih 40 strana, sadržaj i Aneks C, uz ovaj tekst:

You are reviewing a doctoral dissertation in applied economics and forecasting, titled Forecasting the German Automotive Industry and the Volkswagen Group to 2040. Do not edit the text and do not comment on style. Answer five questions, each in no more than 150 words. First, is the central claim falsifiable as stated in Chapter 1, and does Chapter 15 actually test it. Second, does the evidence in Chapters 6 to 11 support the claim, or does it support a weaker claim, and if weaker, state it precisely. Third, which single result is most vulnerable to a reviewer objection, and what would answer that objection. Fourth, is the link between the twelve papers in Annex C and the main argument explicit enough for an examiner, or does it read as a collection. Fifth, name the three changes that would most raise the chance of passing a viva, in order of importance. End with a one line verdict: ready for submission, ready after minor revision, or not ready.

Taj tekst traži ocenu argumenta, ne lekturu, i zato daje korisne odgovore.

## 7. Šta ja radim dalje

1. Usklađujem Aneks C sa objavljenim verzijama P01, P02, P05 i P10.
2. Usklađujem poglavlja 12 i 13 sa registrom verzije 3.2, 40 događaja i ispravljenim činjenicama.
3. Dodajem DOI brojeve objavljenih verzija u Aneks C i u listu referenci.
4. Pišem research statement od dve strane za profesore.
5. Posle prvih odgovora, pripremam verziju disertacije za mentora, sa naslovnom stranom koja ostavlja mesto za instituciju.