# Eccezioni dichiarate dell'interfaccia

**Un file a parte, e non per comodità.** I controlli stanno in
`tests/test_interfaccia.py`; le **eccezioni** stanno qui, perché a toglierle è
chi corregge il difetto, nello stesso commit della pagina. La separazione è nata
quando chi correggeva l'interfaccia lavorava su `ui/*`, dove `tests/` gli era
precluso (fino al 28 ottobre 2026, ADR-007): senza, una correzione avrebbe
lasciato la suite rossa e nessuno avrebbe potuto chiuderla. Resta perché tiene
il contratto (i test) distinto dallo stato della pagina (le eccezioni).

**Come si usa.** Correggi il difetto → togli la sua riga da qui, nello stesso
commit. Se lasci la riga, il controllo te lo dice: **un'eccezione che non serve
più nasconde la prossima.** Se aggiungi una riga, scrivi il perché e l'area che
la chiuderà: una dichiarazione senza motivo non è una decisione, è un rinvio.

Le tabelle sono lette da `tests/test_interfaccia.py`. Non cambiare le
intestazioni né l'ordine delle colonne.

## Testi sotto gli 11 px

Sotto quella soglia un testo non è piccolo: è illeggibile per una parte delle
persone, e il contesto d'uso primario dichiarato di questo prodotto è il
telefono. I difetti qui sotto vengono dall'audit del 12 settembre 2026.

| file | px | selettore | perché è ancora qui |
|---|---|---|---|

*Nessuno, al momento: le sette eccezioni di `app.html` le ha chiuse l'area 1, quella di `index.html` la vetrina (12 settembre 2026).*

## Testi alternativi generici

`alt=""` è corretto per un'immagine decorativa affiancata da un testo
equivalente. Un alt **generico** è peggio di nessuno: dichiara che c'è
un'immagine e non dice quale.

| file | alt | perché è ancora qui |
|---|---|---|

*Nessuno, al momento: l'alt `figura` di `app.html` l'ha chiuso l'area 3 (26 settembre 2026) — runner e revisione dei quiz prendono il testo alternativo dal quesito. Era l'unica inserzione delle figure del decreto nella pagina; il Carteggio non ne ha una sua.*

## Funzioni del motore che nessuno chiama

Una funzione esportata e testata che nessuno chiama è codice che sembra vivo. A
volte è voluto — sta lì in attesa dell'area che la consumerà — e allora si
dichiara qui, **con l'area che la chiuderà**.

Quando la pagina comincia a chiamarla: togli la riga da qui e aggiungi il nome
alla tabella sotto, nello stesso commit. Il controllo lo pretende in tutti e due
i versi, perché una funzione dichiarata orfana *mentre* la pagina la usa è una
dichiarazione che mente.

| funzione | perché è ancora qui |
|---|---|
| `estrai` | La prova di carteggio la chiama nel motore tramite `provaCarteggio()`; la pagina non la passa più come valore. Resta esportata per il motore e i suoi test, senza chiamanti diretti nella pagina |
| `rimescola` | La composizione della prova è nel motore; la pagina non rimescola più la lista |
| `fondi` | Fusione di due specchi: serviva alla sincronia col server, tolta nella 0.19.0. Resta esportata e testata perché descrive la semantica della fusione, ma nessuno la chiama. Non ha un'area: è storia |
| `rigaAvvio` | La riga d'avvio di una simulazione, con le previsioni registrate (P-72, A-1 del §10.1 di `docs/esito-esame-progetto.md`). La scrive la pagina a Inizia, con l'account e solo se il server dichiara `'a'` fra i `tipi_riga`: B-2, su `ui/main`. `previsioniProva()` non è qui perché la chiama `rigaAvvio()` |
| `allenati` | La selezione della porta «Allenati» (P-105, B-1 di `docs/piano-2026-11.md`): `screening()` finché una voce è sotto `ALLENATI_MIN_PER_VOCE`, poi `mirata()`, con il perché e la fase di ogni quesito. Li consuma B-5 |
| `giroTecnicheDaRivedere` | Il giro delle tecniche della porta «Allenati» del carteggio, con la precedenza alle tecniche degli esercizi andati male (P-105). `giroTecniche()` resta protetta e com'è. Li consuma B-5 |
| `sceltaCarteggio` | «Scegli tu» sulla carta (P-110, decisione 12 di `docs/porte-progetto.md`): tecnica, argomento e carta che si compongono, e tutti, mai fatti o da rivedere, con la lista e i tre conteggi dalla stessa chiamata. Con «mai fatti» e nessun filtro è `tappeto()`, che resta protetta e com'è. La consuma B-5b |
| `rigaDiRisposta` | Il predicato con cui la pagina conta le «risposte» senza le righe d'avvio e i tag (§4.3 e §7 di `docs/esito-esame-progetto.md`; i chiamanti sono elencati nel §10.1, A-1): B-2, su `ui/main` |

<!-- P-81: classifica esce dalle protette: l’unico chiamante diretto era il motivo
     rotta-rec-motivo nella vecchia Home, tolto dal ridisegno. Resta nel motore
     tramite quadro, dovePesa e traccia (§10.1 del progetto, decisione 18 ottobre). -->

## Chiamate al motore protette

Le funzioni che `app.html` consuma **oggi**. Il controllo pretende che ognuna
resti consumata: è il gemello del controllo sugli orfani visto dall'altro lato —
quello prende una funzione che nessuno chiama, questo prende una funzione che la
pagina chiamava e non chiama più. Nasce dal caso `peggiori()`, uscita dal
prodotto nella merge del 9 settembre 2026 senza che nessuno l'avesse deciso.

**Aggiungi una riga** quando la pagina comincia a chiamare qualcosa di nuovo: da
quel momento è protetta. **Togli una riga** solo insieme alla chiamata, e scrivi
nel commit perché: quello che non va bene non è che una chiamata sparisca, è che
sparisca in silenzio.

L'elenco comprende anche ciò che la pagina consuma **senza chiamarlo**:
`SEGNALI` è una costante. La prova di carteggio usa ora il raccordo con
`provaCarteggio()`; `estrai` ed `estraiNuoviPrima` restano nel motore, senza una
seconda composizione nella pagina.

| funzione |
|---|
| `contaStati` |
| `rigaScrivibile` |
| `codaSegnalibri` |
| `cercaNumero` |
| `estraiNuoviPrima` |
| `riepilogoPagina` |
| `accoda` |
| `attivitaCarteggio` |
| `addGiorni` |
| `applica` |
| `concludiBozza` |
| `coda` |
| `daAllenare` |
| `dettaglioCarteggio` |
| `domandeSegnali` |
| `dopoInvio` |
| `dopoRicezione` |
| `dovePesa` |
| `erroriSessione` |
| `esito` |
| `fondiArchivio` |
| `giorniTra` |
| `giroTecniche` |
| `isoLocale` |
| `lottoDaInviare` |
| `lunghezzaPartita` |
| `lunghezzaScreening` |
| `mirata` |
| `modificaBozza` |
| `nonInviabili` |
| `nuovaCoda` |
| `nuovaBozza` |
| `nuovoTrasferimento` |
| `ordinaRighe` |
| `poolSegnali` |
| `provaCarteggio` |
| `quadro` |
| `registraEsito` |
| `riepilogoTrasferimento` |
| `ripiega` |
| `riprendiBozza` |
| `risolviConflitto` |
| `ritmo` |
| `sbagliato` |
| `screening` |
| `SEGNALI` |
| `serieGruppi` |
| `sessioni` |
| `simulazione` |
| `simulazioneVela` |
| `stato` |
| `stimaImpegno` |
| `sostituisciBozza` |
| `tagPerTentativo` |
| `tappeto` |
| `tendenza` |
| `validaBozza` |
| `traccia` |

## Letture che possono mascherare un guasto

Una lettura che ripiega su un valore di comodo quando fallisce trasforma un
errore in un dato plausibile: è la forma esatta del guasto muto. Qui stanno
quelle che esistono ancora, con l'area che le chiude.

| file | espressione | perché è ancora qui |
|---|---|---|

## Difetti aperti dichiarati

Un controllo che dimostra un difetto del prodotto, e che resta rosso finché il
difetto c'è. Dichiararlo qui tiene `main` verde senza spegnere il controllo:
la suite pretende che la verifica nominata **giri sulla pagina vera e sia
rossa**, con i passi prima di lei verdi — cioè che il difetto sia ancora vero e
misurato per il motivo giusto. Il giorno che la verifica diventa verde, la riga
è una dichiarazione che mente, e la suite lo dice: chi corregge il difetto
toglie la riga nello stesso commit, e il banco esegue il gruppo per intero
sulla pagina vera.

| parte | verifica | perché è ancora qui |
|---|---|---|
| T-15:costa | a ogni dimensione del contratto i sei triangoli stanno sulla terra, e il faro e la boa dentro lo schermo e fuori dalla colonna del testo | P-104, la Home a 6 pannelli (`docs/volto-progetto.md` §14, decisione dell'autore del 29 ottobre 2026). Misurato il 20 novembre 2026 su `site/index.html`: alle cinque dimensioni il percorso della U ha 11 tappe, non 6. Lo chiude A-2 |
| T-15:percorso | il percorso e' una navigazione: sei link con un nome, aria-current sul pannello in vista, un tocco porta al pannello e al suo titolo senza cambiare l'indirizzo ne' la cronologia, bersagli di 44 px a 8 px, triangoli a 3:1 sulla terra | P-104: il percorso della U ha 11 link, non 6. Lo chiude A-2 |
| T-15:scatti | nessun pannello piu' alto dello schermo, e con la rotella, con i tasti e con un tocco sul percorso lo scorrimento non si ferma mai a meta' fra due pannelli | P-101, la Home a pannelli. Misurato il 29 ottobre 2026 e di nuovo il 20 novembre su `site/index.html`: la U ha lo scatto di prossimità e un primo pannello di 766 px a 1200×700; la rotella di 150 px si ferma a 150 px, a metà fra due pannelli. Lo chiude A-2 |
| T-15:movimento | senza il movimento ridotto le luci lampeggiano, e «Ferma il movimento», nella testata, le ferma | P-104, H-1: nella testata della U non c'è «Ferma il movimento»; la U ha «Ferma le luci» nella scheda del faro, che si apre toccandolo. Lo chiude A-2 |
| T-15:movimento | senza il movimento ridotto il vento si muove, e «Ferma il movimento» ferma anche il vento | P-101: nella carta della U non c'è un vento, nessun canvas; e nella testata non c'è il comando (P-104, H-1). Lo chiude A-2 |
| T-15:movimento | con il movimento ridotto la costruzione e' gia' intera alla prima vista: il carteggio con i suoi numeri, la rotta, la barca, e nessuna particella del vento che si muove | P-101: la U non ha il carteggio del 2° problema delle correnti, né la barca `[data-barca]`, né il vento. Lo chiude A-2 |
| T-15:numeri | i numeri della Home al computer vengono dalla banca e dal motore | P-104: il testo della U non dice i numeri dei sei pannelli — «1.722 domande», «1.472 del quiz base», «250 della vela», «37» tolte dall'esame, le carte 5/D e 42/D, la prova di carteggio (4 esercizi, 60 minuti, almeno 3) — perché dice «quesiti» e i numeri degli 11 pannelli. Lo chiude A-2 |
| T-15:carteggio | i numeri del triangolo delle velocita' e dello scarroccio, nel testo che si vede sulla carta, sono quelli del calcolo del 2° problema delle correnti | P-101: alle cinque dimensioni la carta della U non dice né «Rv 165°» né «Rs 184°» né «Pv … 189°», né le altre cinque scritte. Lo chiude A-2 |
| T-15:carteggio | i numeri del carteggio si leggono anche in parole, fuori dal disegno, e sono quelli del calcolo; e la Home dice che e' un esempio, non un esercizio della banca | P-104, H-3 e H-7: nessun testo della U dice in parole 165°, 075°, 184° e 189°, e nessuno dice «un esempio, non un esercizio della banca». Lo chiude A-2 |
| T-15:velo | a 1280×1024, a meta' dello scorrimento della costa fra un pannello e il successivo, ogni testo ha il contrasto minimo contro il pixel peggiore dietro di lui | P-101: la carta della U è ferma, la costa non scorre fra un pannello e l'altro (nessuna animazione da fermare a metà). Il contrasto a riposo regge. Lo chiude A-2 |
| T-15:titoli | nessun titolo della Home finisce con una parola sola sulla sua ultima riga, e l'h1 sta in tre righe al piu', a 375×812 e a 1280×800 | P-104, D-36. Misurato il 20 novembre 2026 sulle righe vere: l'h1 «Preparati alla patente nautica, un passo alla volta.» finisce con «volta.» da sola a 375×812 e a 1280×800; a 1280×800 anche «Dieci domande, con la correzione» finisce con «correzione» e «Con l'account, le risposte restano» con «restano». Lo chiude A-2 |

*P-101 (29 ottobre 2026) ha scritto i controlli della Home a pannelli prima della pagina, a 11 pannelli; P-104 (20 novembre 2026) li ha portati a 6, con H-1, H-3, H-7, H-10 e D-36. Le righe qui sopra le toglie A-2 (era P-102), nello stesso commit della pagina.*

*P-98 chiude i difetti del volto dichiarati da P-97: misure e schermate in [collaudo-p98/README.md](collaudo-p98/README.md).*

*P-95 ha chiuso le dieci verifiche T-13 e le quattro della scala CSS.
I gruppi girano per intero sulla pagina vera; confronto visivo e limiti
in [collaudo-p95/README.md](collaudo-p95/README.md).*

*P-91 ha chiuso T-10 e T-11: proseguimento raggiungibile scorrendo il runner
e figura in vista prima della risposta. I gruppi girano per intero sulla
pagina vera; misure e limiti in [runner-quiz-ux.md](runner-quiz-ux.md).*

*P-25 ha chiuso i cinque difetti di fuoco, reflow, contrasto e bersagli: i gruppi T-* girano per intero sulla pagina vera.*

*P-58 ha chiuso C-20: il pannello comune dell'account sta sopra runner,
revisione e riepiloghi. R-ACC-76 gira verde sulla pagina vera, senza eccezione.*

*P-61 ha chiuso C-21 e C-22: la pagina non legge né cancella l'archivio di
prima, non registra un service worker e non apre cache. I due gruppi girano
per intero sulla pagina vera, senza difetti dichiarati.*

## Valori fuori scala

Eccezioni geometriche della decisione C, non nuovi spazi della scala.
Lo statico ammette solo le coppie esatte qui elencate; T-13 limita l'eccezione
calcolata al selettore e alla proprietà descritti.

| proprietà | valore | perché |
|---|---|---|
| `padding-top` | `calc(var(--altezza-testata) + 12px)` | Il runner e la revisione lasciano libera la testata fissa: 70 o 88 px più 12, cioè 82 o 100 px; misura geometrica, non spaziatura editoriale |
| `padding-bottom` | `90px` | main sul telefono lascia libero il posto della barra fissa e il respiro del contenuto sotto di essa; decisione C |
| `padding` | `0 16px calc(90px + var(--safe-b))` | La stessa riserva sotto la barra con l'area sicura del dispositivo; decisione C |
