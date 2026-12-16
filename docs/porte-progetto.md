# Il menu nuovo e le due porte — progetto P-107, rifatto da P-111

**Data:** 20 novembre 2026; la prima stesura, di P-107, è del 18 novembre.
**Base:** `main` a `980af65`, sito pubblicato v0.35.1.
**Nasce da:** la scheda I-32 di `docs/idee-dopo-gli-account.md` e il passo B-3
di `docs/piano-2026-11.md`. Le decisioni dell'autore sono due giri:
- **18 novembre:** le due porte, un pulsante solo per accedere e creare
  l'account (C-6), le quindici decisioni del §10.
- **20 novembre** (§2.2 del piano, «Decise di nuovo»): il menu è **Home · Esame
  · Allenati · Carteggio · Statistiche**, con l'accesso e il Profilo sotto
  l'avatar. Esame ha un selettore solo, «aggiungi le 5 domande di vela», e il
  suo stato di partenza è la preselezione che C-5 chiedeva (P-109, ritirato).
  La prova di carteggio sta nel Carteggio, e la Home resta quella a pannelli.
- **20 novembre, dopo P-111:** le nove decisioni del §10.2. Sette come
  proposte; la prova di carteggio diventa la «Simulazione d'esame», prima porta
  del Carteggio con il pulsante pieno (decisione 8), e la riga in Esame la
  nomina (decisione 20).

Queste decisioni sostituiscono il menu di C-0 (Simulazione · Quiz · Carteggio ·
Statistiche), su cui P-107 aveva scritto la prima stesura.
**Che cos'è:** il contratto da cui B-4 scrive i controlli e B-5 la pagina. Niente
codice. Neutro; penna della regia alla merge.
**Che cosa non è:** non decide i concetti (B-6), non tocca la Home a pannelli
oltre ai suoi testi (A-1, A-2), non riscrive la specifica: i requisiti che
cambiano o nascono stanno nel §7.5, e li porta B-4a, che ha la penna.

**Che cosa è cambiato rispetto alla stesura di P-107.** Restano le due porte dei
quiz e della carta (§4, §5), il pulsante unico (§3) e le decisioni del §10 che
non toccano il menu. Cambiano:
- il menu (§2);
- Esame, che è la preparazione della simulazione con il selettore della vela
  (§6.1);
- il Carteggio, che ha anche la simulazione d'esame del carteggio, come prima porta (§5);
- i testi della Home (§2.5);
- i nomi delle due porte che il sito sceglie, perché dentro una sezione che si
  chiama Allenati una porta «Allenati» non si distingue più (§4.2, decisione 16);
- il contratto (§7).

**Come sono state verificate le affermazioni su che cosa c'è oggi.** Il sito di
`main` servito in locale con `python3 strumenti/serve.py 8787` (la voce «sito»
di `.claude/launch.json`) e guidato nel browser della sessione, il 20 novembre,
a 375×812 e a 1280×800:
- Esame, la preparazione della simulazione, Allenati → Carteggio;
- le parole della barra, misurate a 375 e a 320 px;
- il testo della Home.

Dove una riga dice «guardato», è così; dove dice «dal codice» o «dal progetto»,
è letta e non vista, e lo dice. Le righe del §1 di P-107 guardate il 18 novembre
e non riguardate oggi lo dicono.

---

## 1. Da dove si parte: che cosa c'è oggi

- **La barra** (guardato): quattro link, Home `/`, Allenati
  `/?sezione=allenati`, Esame `/?sezione=esame`, Progressi
  `/?sezione=progressi`, ognuno con l'icona sopra la parola, in una griglia di
  quattro colonne uguali da 87,75 px a 375 px, con 8 px fra l'una e l'altra.
  Il marchio porta a `/`. A destra un pulsante solo, «Accedi» (con l'account
  «Account»). Le viste sono quattro: `v-home`, `v-allenati`, `v-esame`,
  `v-progressi`.
- **Allenati** ha tre segmenti, Quiz · Carteggio · Segnali, con gli indirizzi
  `&segmento=quiz|carteggio|segnali`, e il sottotitolo «Quiz, lavoro sulla carta,
  riconoscimento dei segnali.» (guardato).
  - *Quiz* (P-107, 18 novembre): «Allenamento consigliato», «Scegli un
    argomento», «Ripassa gli errori», un pulsante «Simula la prova» che manda a
    Esame, «Altri modi di esercitarti» con «Un giro tra gli argomenti», «Gli
    argomenti» (gli otto temi, ognuno una scorciatoia), «Segnalibri», «Cerca un
    quesito per numero».
  - *Carteggio* (guardato): il testo di R-UX-03 con «Sei tu a giudicare», tre
    porte — «Prova di carteggio» («Quattro esercizi a tempo, poi confronto e
    giudizio tuo»), «Esercizi su carta» (giro delle tecniche o a tappeto), «Che
    tecnica serve?» —, poi (P-107) «Prima di cominciare», «Come funziona», «Vedi
    un esempio», «Ho carta e strumenti», «Sono senza strumenti».
  - *Segnali* (P-107): quattro modalità e «Inizia — fanali notturni».
- **Esame** (guardato), con le porte una riga per titolo dopo Q-1 (fusa il 19
  novembre). Dall'alto:
  - «Le prove sono nell'ordine in cui si sostengono. Qui puoi prepararle in
    parallelo, senza sblocchi.»;
  - «Le prove», quattro porte — Prova di carteggio, Simula il quiz base, Simula
    il quiz vela («Se prepari anche la vela»), Quiz base e vela («Prima i quiz
    base, poi i quiz vela. Due prove, con timer ed esito separati. Il carteggio
    non è incluso.»);
  - «Che cosa stai preparando?» e la data in un `details` chiuso, il cui
    sommario dice «Che cosa stai preparando? Non l'hai detto», o la scelta;
  - «Com'è fatto l'esame», poi «Prove di questa pagina».

  A 1280 px le porte stanno su due colonne.
- **La preparazione della simulazione** (guardato a 375 px). Dall'alto:
  - «Cambia attività», il titolo «Simula la prova», il testo «Le domande sono
    estratte con le regole della prova scelta, senza tener conto delle tue
    risposte precedenti. La correzione arriva alla fine. Il risultato riguarda
    questa simulazione: non garantisce l'esito dell'esame.»;
  - «Quiz base: 20 domande»;
  - l'avviso senza account, poi «Inizia la prova», poi «Torna a Esame»;
  - «Quale prova», con tre radio: Quiz base, Quiz vela, Base e vela.

  Parte sempre su «Quiz base»: nel codice la configurazione di partenza è
  `prova: 'base'`, e le scelte di «che cosa stai preparando?» non la toccano
  (dal codice: la C-5 non si è mai fatta).
- **Da dove Esame sa che cosa prepari** (dal codice). Legge
  `scelteConfermate()`:
  - con l'account e un server che dichiara i due campi in `campi_profilo`, i
    valori dell'account;
  - altrimenti le scelte della pagina aperta (`NAV_UI.scelte`).

  Da lì vengono il sommario del `details` e la riga «Accesso libero, facoltativo»
  sotto il quiz base, che compare solo con l'estensione dalla entro 12.
  La frase «Se prepari anche la vela» sotto il quiz vela è fissa.
- **Progressi** (P-107): senza account «Le attività di questa pagina», «Vai ad
  Allenati», «Perché qui manca lo storico». Con l'account, dal progetto e non
  visto, perché serve un account: la mappa dei cinque stati con «Rifai» e
  «Allena», le prove, l'andamento, le sessioni.
- **Il pannello «Accedi»** (P-107, guardato il 18 novembre): il modulo
  d'accesso, «Crea un account» che lo sostituisce con un altro modulo senza un
  ritorno all'accesso e che si chiude con «Torna al riepilogo» anche dalla Home;
  sotto, le voci del Profilo.
- **La Home** pubblicata (guardato, il testo) è ancora quella del volto, giro
  A, con le undici tappe. I link che nominano una sezione sono «Apri
  Carteggio», «Apri Segnali», «Apri Esame», «Vedi i Progressi». La tappa
  «L'esame, in ordine» dice «Carteggio, quiz base, quiz vela: con le condizioni
  del decreto. Le prepari quando vuoi, senza sblocchi.».
  La Home a sei pannelli (riga 42, A-1 e A-2, testi in
  `docs/prototipi/stitch-2026-10/argomenti-pannelli.md`) arriva prima di B-5a,
  e questo progetto riscrive quella.

**Il motore.** P-105 e P-110 sono fusi, e le firme sono lette in
`site/engine.js` a `980af65`:
- `allenati(items, progress, oggi, opt)` → `{ lista: [{ it, perche, fase }],
  fase, fasi, voci: { totale, sottoSoglia }, mancano }`, con
  `ALLENATI_MIN_PER_VOCE = 2`;
- `coda()` prende `statiQuesito`;
- `giroTecnicheDaRivedere(esercizi, progress)` → `[{ e, tecniche, daRivedere }]`;
- `sceltaCarteggio(esercizi, progress, { tecnica, argomento, carta, cosa: 'tutti'
  | 'mai' | 'rivedere', n = 4 })` → la lista con `quanti`, `disponibili`,
  `conteggi`, `vuota`, `motivo`, `modo`.

Il motore non ha niente da aggiungere per il menu nuovo: il selettore di Esame
compone selezioni che ci sono già.

---

## 2. Il menu nuovo

### 2.1 Che cosa è deciso

**Home · Esame · Allenati · Carteggio · Statistiche**, in quest'ordine, cinque
link nella barra — in basso sul telefono, in alto sul computer, come oggi. Il
**marchio** porta alla Home anche lui, come oggi. L'**avatar** («Accedi», con
l'account «Account») apre il Profilo, sopra ogni superficie, anche il runner,
come oggi. La **prova di carteggio** sta nel Carteggio. I **Segnali** sono un
extra dentro Allenati.

| Voce | id della vista | Indirizzo canonico | Titolo del documento | Icona |
|---|---|---|---|---|
| Home | `v-home` | `/` | Rotta Giusta — quiz e carteggio per la patente nautica | la bussola, com'è |
| Esame | `v-esame` | `/?sezione=esame` | Esame · Rotta Giusta | l'orologio, com'è |
| Allenati | `v-allenati` | `/?sezione=allenati` | Allenati · Rotta Giusta | il libro, com'è |
| Carteggio | `v-carteggio` | `/?sezione=carteggio` | Carteggio · Rotta Giusta | una nuova: compasso o squadretta, dall'insieme di icone del volto |
| Statistiche | `v-statistiche` | `/?sezione=statistiche` | Statistiche · Rotta Giusta | la mappa di Progressi |

Tre voci su cinque restano con il loro indirizzo e la loro icona: Home, Esame e
Allenati. Statistiche è Progressi con un altro nome, e Carteggio è una voce
nuova.

**Le parole entrano a 375 px, non a 320 con le colonne di oggi: misurato.**
Il carattere della barra è Manrope 700 a 12 px. Le larghezze delle parole:

| Parola | px |
|---|---|
| Home | 34 |
| Esame | 38,3 |
| Allenati | 44,8 |
| Carteggio | 58,2 |
| Statistiche | 65,3 |
| Progressi (oggi la più larga) | 55,4 |

Con cinque colonne uguali e gli 8 px fra le voci di oggi (R-RIF-28), una
colonna è larga 68,6 px a 375 px e 57,6 a 320. La prova è stata fatta mettendo
una quinta voce nella barra della pagina servita, senza toccare `site/`.
- **A 375 px** entra: «Statistiche» va da 308,1 a 373,3 px dentro la colonna
  306,4–375, cioè senza i 4 px di margine interno che le voci hanno oggi.
- **A 320 px** non entra. «Statistiche» va da 258,6 a 323,8 px ed esce dallo
  schermo di 3,8 px, tagliata. «Carteggio» tocca le colonne accanto, e fra le
  due parole restano 3,9 px.

Con le colonne larghe quanto la parola (`grid-template-columns: repeat(5,
auto)`, `justify-content: space-between`), a 320 px le cinque parole stanno fra
0 e 320 con 19,7 px fra l'una e l'altra (misurato allo stesso modo).
Il conto con i bersagli da 44 px (R-RIF-12): Home e Esame larghe 44, le altre
la loro parola. Fanno 256,3 px, più 32 di spazi fra le voci: 288,3 su 320, e
restano 31,7 px per i margini laterali.

**Deciso, decisione 17 del §10:** le colonne della barra sul telefono larghe
quanto la parola, con un minimo di 44 px, al posto di cinque colonne uguali.
T-07 e T-13:distanze lo misurano già a 320 px, e B-4a deve pretenderlo con le
cinque parole vere. L'alternativa scartata: sotto i 360 px la Home esce dalla
barra e resta nel marchio, con una barra che cambia secondo lo schermo.

**Il marchio e la voce Home portano allo stesso posto**, come oggi: due porte
della stessa stanza, con lo stesso titolo e lo stesso ritorno (§6.3 della
specifica). `aria-current="page"` sta sulla voce Home quando la Home è aperta.

### 2.2 Dove va ogni cosa di oggi, nessuna esclusa

Come «Dove sono finite le sette viste di prima» nel §5.2 della specifica:
nessuna cosa sparisce in silenzio. I nomi delle porte in corsivo sono quelli
proposti nel §4 e nel §5 (decisione 16).

| Oggi | Dove sta domani |
|---|---|
| Home (sezione e voce della barra) | Home, invariata: voce della barra e marchio |
| Allenati → segmenti Quiz · Carteggio · Segnali | escono: Allenati non ha più segmenti, il Carteggio ha la sua sezione e i Segnali sono un riquadro di Allenati |
| Allenati → Quiz, «Allenamento consigliato» | Allenati → ***Allenamento consigliato***, che da domani esplora anche (§4.2) |
| Allenati → Quiz, «Scegli un argomento» | Allenati → ***Scegli tu*** |
| Allenati → Quiz, «Ripassa gli errori» | Allenati → Scegli tu, «Da rifare» (e la scorciatoia «Da rifare», §4.1) |
| Allenati → Quiz, «Simula la prova» | esce: Esame è nella barra |
| Allenati → Quiz, «Altri modi» → «Un giro tra gli argomenti» | esce come porta: è il modo in cui l'Allenamento consigliato comincia quando sa poco (§4.2) |
| Allenati → Quiz, «Gli argomenti» (otto temi) | Allenati, sotto Scegli tu: ognuno apre Scegli tu con «Dove» già scelto (A-1 resta: tre tocchi dalla Home alla domanda) |
| Allenati → Quiz, «Segnalibri» | Allenati → Scegli tu, «Segnate» (e la scorciatoia «Segnate», §4.1) |
| Allenati → Quiz, «Cerca un quesito per numero» | Allenati, uno strumento sotto le porte, com'è |
| Allenati → Quiz, filtri «solo mai fatte», «solo con figura» | Scegli tu: «Mai viste» diventa una scelta di «Che cosa»; «Solo con figura» resta un filtro |
| Allenati → Carteggio, il testo con «Sei tu a giudicare» | Carteggio, com'è |
| Allenati → Carteggio, «Prova di carteggio» | Carteggio → **Simulazione d'esame**, la prima porta e la sola piena (§5.4) |
| Allenati → Carteggio, «Esercizi su carta» → giro delle tecniche | Carteggio → ***Esercizi consigliati***, con la precedenza alle tecniche andate male |
| Allenati → Carteggio, «Esercizi su carta» → a tappeto | Carteggio → ***Scegli tu***, «Mai fatti, nell'ordine del foglio» |
| Allenati → Carteggio, «Che tecnica serve?» | Carteggio, a parte, com'è |
| Allenati → Carteggio, «Prima di cominciare», «Come funziona», «Vedi un esempio» | Carteggio, com'è |
| Allenati → Carteggio, «Ho carta e strumenti», «Sono senza strumenti» | escono: dicevano le due porte che ora ci sono (Esercizi consigliati, Che tecnica serve?) |
| Allenati → Segnali, le quattro modalità e la partita | Allenati → riquadro **Segnali**, extra banca → la preparazione dei Segnali, com'è |
| Esame → «Le prove»: Prova di carteggio | esce da Esame: Carteggio → Simulazione d'esame; in Esame una riga che rimanda lì con quel nome (§6.1, decisione 20) |
| Esame → «Le prove»: Simula il quiz base | Esame, con il selettore della vela spento (§6.1) |
| Esame → «Le prove»: Quiz base e vela | Esame, con il selettore della vela acceso (§6.1) |
| Esame → «Le prove»: Simula il quiz vela, da sola | **esce come porta**: la vela si simula solo dopo il quiz base (§6.1, decisione 19) |
| Esame → la preparazione «Simula la prova», con «Quale prova» | esce come superficie a parte: Esame è la preparazione (§6.1, decisione 18) |
| Esame → la preselezione delle prove (C-5, P-109) | non c'è mai stata: diventa lo stato di partenza del selettore (§2.4) |
| Esame → «Che cosa stai preparando?», data d'esame | Esame, nello stesso `details` chiuso; e nel Profilo, com'è |
| Esame → «Com'è fatto l'esame» | Esame, com'è: descrive anche la prova di carteggio, e dice che si simula nel Carteggio, in «Simulazione d'esame» |
| Esame → «Prove di questa pagina» / le prove fatte | le simulazioni dei quiz in Esame, le simulazioni di carteggio nel Carteggio, tutte in Statistiche (decisione 14) |
| Progressi, senza account: «Le attività di questa pagina», «Vai ad Allenati», «Perché qui manca lo storico» | Statistiche, com'è; «Vai ad Allenati» resta, perché Allenati c'è ancora |
| Progressi, con l'account: mappa dei cinque stati, legenda, «Dove pesa di più adesso» | Statistiche, com'è |
| Progressi → «Rifai N errori» | Statistiche → **Scegli tu già compilato**: Dove = la riga, Che cosa = Da rifare, Quante = Tutte (§4.4) |
| Progressi → «Allena» | Statistiche → **Scegli tu già compilato**: Dove = la riga, Che cosa = Tutte, Quante = 20 (§4.4) |
| Progressi → Prove sostenute, Andamento, Sessioni | Statistiche, com'è |
| Profilo (avatar) e i suoi pannelli | invariati, tranne il modulo d'accesso (§3) |
| Runner, risultato, revisione, riprova | invariati; cambia il nome del ritorno dove la sezione cambia nome o non ha più segmenti («Torna ad Allenati», «Torna al Carteggio», «Torna alle Statistiche») |
| Privacy, condizioni, avvertenza | invariate, sopra il lavoro |

### 2.3 Gli indirizzi di oggi continuano a portare al posto giusto

Le query su `/` restano la scelta del ridisegno (P-79): un indirizzo vero,
copiabile, che una ricarica non paga con un 404. `navigazioneSito()` accetta gli
indirizzi di oggi come alias e restituisce l'indirizzo canonico, che la pagina
scrive con `replaceState`, come fa oggi con `/app`. Un segnalibro del browser di
ieri porta al posto di oggi.

Nella tabella ci sono anche gli indirizzi che la stesura di P-107 aveva previsto
per il menu di C-0 (`sezione=simulazione`, `sezione=quiz` come sezione,
`attivita=prova-carteggio`…). Non sono mai stati pubblicati, ma sono scritti in
un documento fuso e potrebbero finire in un banco o in un link: portano anche
loro al posto giusto, invece di diventare «parametro sconosciuto».

| Arriva | Va | Indirizzo canonico scritto |
|---|---|---|
| `/?sezione=allenati` | Allenati | invariato |
| `/?sezione=allenati&segmento=quiz` | Allenati | `/?sezione=allenati` |
| `/?sezione=allenati&segmento=carteggio` | Carteggio | `/?sezione=carteggio` |
| `/?sezione=allenati&segmento=segnali` | Allenati, preparazione dei Segnali | `/?sezione=allenati&attivita=segnali` |
| `/?sezione=esame` | Esame | invariato |
| `/?sezione=progressi` | Statistiche | `/?sezione=statistiche` |
| `sezione=quiz` (alias di oggi, e sezione nella stesura di P-107) | Allenati | `/?sezione=allenati` |
| `sezione=simulazione` (stesura di P-107) | Esame | `/?sezione=esame` |
| `sezione=simulazione&attivita=prova-carteggio` (stesura di P-107) | Carteggio, preparazione della prova | `/?sezione=carteggio&attivita=prova` |
| `sezione=simulazione&attivita=quiz-base`, `quiz-vela`, `base-e-vela` (stesura di P-107) | Esame, con il selettore nel suo stato di partenza: l'indirizzo non lo accende né lo spegne | `/?sezione=esame` |
| `sezione=cart` | Carteggio | `/?sezione=carteggio` |
| `sezione=seg` | Allenati, preparazione dei Segnali | `/?sezione=allenati&attivita=segnali` |
| `sezione=tec` | Carteggio, preparazione di «Che tecnica serve?» | `/?sezione=carteggio&attivita=tecniche` |
| `sezione=diag` | Statistiche | `/?sezione=statistiche` |
| `sezione=oggi` | Home | `/` |
| `sezione=info` | Home, pannello Info | `/` |
| `/app`, con o senza query o frammento | Allenati | `/?sezione=allenati` |
| `#profilo` | il pannello Profilo sopra la sezione chiesta | invariato |
| `/allenati`, `/esame`, ogni percorso non servito, se arriva a `navigazioneSito()` (un link dentro il documento, la cronologia) | Home, «Questa destinazione non è disponibile…» | `/` |

**La tabella descrive `navigazioneSito()`, non l'host** (P-125, P-121 n. 20). Un
indirizzo come `/allenati` aperto da fuori — un segnalibro, un link di prima, una
ricarica — non arriva mai alla pagina: l'host risponde 404 prima, e da P-125 con
la pagina d'errore del sito, `site/404.html`, con il marchio e «Vai alla Home»
(R-ARCH-21, R-NAV-08 della specifica). La riga di `/allenati` dice soltanto che
cosa fa la funzione se quell'indirizzo le arriva da dentro il documento.

**Il selettore della vela non sta nell'indirizzo.** Viene dalle scelte di chi
studia (§2.4), e l'indirizzo non porta niente di chi studia (§3 del progetto del
ridisegno). Per lo stesso motivo un link di P-107 a `quiz-vela` non accende la
vela: apre Esame com'è per chi lo apre.

**La porta `/app`** (`site/app.html`) oggi fa `location.replace()` verso
`/?sezione=allenati&segmento=quiz`, con il link «Apri Allenati» e il titolo
«Apri Allenati · Rotta Giusta». **Deciso, decisione 1 del §10, rivista:** la
porta va a `/?sezione=allenati`, senza segmento; link e titolo restano «Apri
Allenati» e «Apri Allenati · Rotta Giusta». La stesura di P-107 la mandava a
`/?sezione=quiz` con «Apri i quiz», che col menu nuovo è una sezione che non
c'è. Così cambia soltanto la destinazione, e la regola sul frammento del
gettone non cambia.

### 2.4 La preselezione di C-5: lo stato di partenza del selettore

Il prompt di P-109, ritirato, chiedeva che la simulazione partisse sulla prova
che serve. Con il menu nuovo la scelta è una sola, «aggiungi le 5 domande di
vela», quindi la regola è questa.

**La regola.**
- **Da dove legge.** Lo stato di partenza del selettore viene da
  `scelteConfermate().abilitazione`: è la stessa fonte da cui oggi Esame dice
  che cosa prepari, e non una seconda tabella:
  - `'vela'` («Anche vela») → **acceso**;
  - `'motore'` («Solo motore») → **spento**;
  - `null`, cioè nessuna scelta → **spento**.

  Una funzione sola, pura, al primo livello della pagina:
  `velaDiPartenza(scelte) → boolean` (§7.2).
- **Sempre cambiabile.** Chi studia lo tocca e cambia la prova che fa. Toccarlo
  non scrive le scelte di «che cosa stai preparando?»: è la prova di adesso,
  non quello che prepari.
- **Quanto dura un tocco.** Il valore toccato resta per la pagina aperta, nel
  contesto di navigazione in memoria, mai in uno storage né nell'indirizzo
  (R-ACC-09). Tornando a Esame lo si ritrova com'era. **Se le scelte cambiano**
  — dal modulo qui sotto, dal Profilo, dall'onboarding, o arrivano dall'account
  a pagina aperta —, il selettore riparte dal nuovo stato di partenza. Chi ha
  appena detto che cosa prepara si aspetta di vederlo applicato.
- **Mentre l'account si carica** il selettore mostra lo stato di partenza delle
  scelte della pagina. Se le scelte dell'account arrivano diverse e chi studia
  non l'ha toccato, il selettore le segue; se l'ha toccato, resta com'è.
  Non scatta mai da solo dopo un tocco.
- **Senza account** le scelte valgono per la pagina aperta (`NAV_UI.scelte`),
  come oggi.
- **Con l'account** valgono le scelte dell'account soltanto se il server
  dichiara i due campi in `campi_profilo`. È R-ACC-55: «salvate» solo con i
  valori riletti dal server, e con un server che non li dichiara le scelte
  restano della pagina. `scelteConfermate()` fa già così, e il selettore non
  aggiunge una lettura sua.
- **Detto, non indovinato.** Sotto il selettore una riga dice perché parte così
  (§6.1): «Acceso perché hai detto che prepari anche la vela.», «Spento perché
  hai detto solo motore.», e niente quando non c'è una scelta.
  È un fatto, non un consiglio: il selettore resta a chi studia.

**Il caso che il progetto non decide.** Chi prepara l'estensione dalla entro 12
oggi vede il quiz base con «Accesso libero, facoltativo». L'autore ha messo da
parte questo caso il 20 novembre, e il progetto lo lascia com'è:
- la riga «Accesso libero, facoltativo» resta sotto le condizioni del quiz base
  in Esame, dalla stessa `scelteConfermate().conseguimento`;
- lo stato di partenza del selettore guarda solo l'abilitazione, non il
  conseguimento.

Non è una domanda aperta di questo progetto: è fuori.

**Gli appunti dell'autore** (I-32, punto 3) dicevano anche «se includere il
carteggio»: una simulazione intera, carteggio e quiz di seguito. Il 20 novembre
l'autore ha messo il carteggio nella sua sezione, e la decisione 4 del §10 (non
in questo giro) resta.

### 2.5 La Home, i testi riscritti per il menu nuovo

La Home di riferimento è quella a sei pannelli di A-2. I pannelli che nominano
una sezione o una porta che cambia sono l'1, il 2, il 3, il 5, e lo 0 in HA.
I testi nuovi sono nella forma di `argomenti-pannelli.md` §3, con le parole
contate come lì: sul testo che si legge, senza i link e senza le lineette.

**Pannello 0 — Inizio.** Il titolo, il sottotitolo e la scheda con 20 · 30 · 4
non cambiano. **«Simula il quiz base»** apre Esame (non più una preparazione a
parte), con il selettore della vela nel suo stato di partenza: con «Anche vela»
detto, la scheda della Home dice il quiz base e Esame si apre con la vela
accesa. Il nome del pulsante resta: il quiz base c'è sempre, e la vela si
aggiunge. **In HA** la proposta consigliata apre Allenati → Allenamento
consigliato, e «Vedi i Progressi» diventa **«Vedi le Statistiche»**.

**Pannello 1 — Da dove si comincia.**
- **Titolo:** Da dove si comincia
- **Testo:** All'esame le prove sono tre: il quiz base, il quiz vela se prendi
  la vela, e il carteggio. Per cominciare non serve registrarsi. *(Corretto da
  P-127, 16 dicembre 2026: diceva «il carteggio, il quiz base e, se prendi la
  vela, il quiz vela»; l'ordine è quello della nota della decisione 6 di P-120,
  §7.15.)*
- **La mappa, quattro righe:**
  - **Esame** — fai il quiz come all'esame, anche con la vela.
  - **Allenati** — ti eserciti sui quiz: decide il sito, o scegli tu.
  - **Carteggio** — fai gli esercizi e la simulazione d'esame.
  - **Statistiche** — vedi che cosa hai fatto e dove sbagli.
- **Azione (link):** Allenamento consigliato · 10 domande → apre Allenati →
  Allenamento consigliato con Quante = 10 (§4.2). Fino a P-126 si chiamava
  «Allenati con 10 domande»: la porta ha un nome solo (decisione 1 di P-120, §7.14).
- **Le parole.** 61 senza il titolo, contate come in `argomenti-pannelli.md`:
  sotto il tetto dei pannelli, 62, che è anche il conto del testo di oggi. La frase più lunga ne ha 19.
- **Perché cambia.**
  - **La mappa ha quattro righe e non tre.** Le sezioni sono quattro oltre alla
    Home, che è il pannello stesso.
  - **Ogni riga ha ancora il suo verbo**, la regola del testo di oggi: in Esame
    *fai il quiz*, in Allenati *ti eserciti*, nel Carteggio *fai gli esercizi*,
    in Statistiche *vedi*.
  - **«Anche con la vela»** è il selettore detto in quattro parole.
    **«La simulazione d'esame»** nomina la prima porta del Carteggio: la prova
    d'esame del carteggio si simula lì, e non in Esame, e la riga lo dice senza
    un pannello in più.
  - **I Segnali escono dalla mappa**: sono un extra di Allenati e restano nel
    suo riquadro. Il pannello li nominava solo come terzo segmento di Allenati.
  - **«Bastano dieci domande» esce dal testo** per fare posto alla quarta riga:
    lo dice il link, «Allenati con 10 domande», subito sotto.
- **In HA** la frase «Per cominciare non serve registrarsi.» non c'è (H-10), e
  il pannello ha 56 parole.

**Pannello 2 — Come funziona una domanda.** Due frasi cambiano:
- «Nella simulazione, invece, la correzione arriva alla fine.» diventa **«In
  Esame, invece, la correzione arriva alla fine.»**: la simulazione si trova
  sotto quel nome.
- «Poi lo riapri da «Ripassa gli errori».» diventa **«Poi lo ritrovi in
  Allenati, fra quelle da rifare.»**: «Ripassa gli errori» non c'è più, e «da
  rifare» è la parola di Q-STATI che chi studia legge in Scegli tu.

Il pannello passa da 62 a 64 parole, due sopra il tetto. Per restarci, «Se
studi sul libro, la ritrovi dal suo numero.» diventa **«Sul libro, la ritrovi
dal suo numero.»**, e il pannello torna a 62.

**Pannello 3 — Il carteggio, al tavolo.** Il link «Apri il Carteggio» resta, e
ora porta a una voce della barra la cui prima porta è la «Simulazione
d'esame». Il testo non cambia: la prima frase dice già com'è la prova
all'esame, e il link porta dove la si simula. La frase «La prova a tempo la
trovi in Simulazione.» della stesura di P-107 (decisione 9) cade. La riga facoltativa su
«Che tecnica serve?» di H-8 resta com'è.

**Pannello 4 — Quello che non torna.** Non nomina sezioni: invariato.

**Pannello 5 — Con l'account, le risposte restano.** «In Progressi vedi,
argomento per argomento, …» diventa **«In Statistiche vedi, argomento per
argomento, …»**. Le parole non cambiano.

**Se A-2 non è fusa quando parte B-5a**, cambiano le tappe della Home di oggi:
- «Apri Esame» resta, e apre Esame con il selettore nel suo stato di partenza;
- la tappa «L'esame, in ordine» diventa **«Quiz base e, se prendi la vela, le
  sue 5 domande: con le condizioni del decreto. Il carteggio, la prima prova,
  ha la sua «Simulazione d'esame» nel Carteggio.»**. Il «5» viene da `meta.prove.vela.n`;
- «Apri Segnali» apre Allenati, preparazione dei Segnali;
- «Vedi i Progressi» diventa «Vedi le Statistiche», anche nella tappa «Con
  l'account, le risposte restano»;
- «Allenati con dieci domande» e «Prova con dieci domande» aprono Allenati →
  Allenamento consigliato, Quante = 10;
- «Apri l'allenamento consigliato» apre la stessa porta, Quante = 25;
- «Scegli un argomento» apre Allenati → Scegli tu;
- «Ripassa gli errori» (nella tappa «Gli errori tornano») apre Scegli tu, «Da
  rifare», e il testo della tappa dice «fra quelle da rifare».

**Gli altri testi della pagina che nominano le sezioni** (guardati o dal
codice, `ritornoSezione()` e il titolo del documento):
- «Torna ad Allenati · Quiz» e «Torna ad Allenati · Segnali» → «Torna ad
  Allenati»;
- «Torna ad Allenati · Carteggio» → «Torna al Carteggio»;
- «Torna a Esame» resta, ma il ritorno dalla simulazione arriva a Esame, che è
  la preparazione stessa;
- «Progressi» → «Statistiche», nel titolo del documento, nei ritorni e nei
  testi;
- il sottotitolo di Allenati, «Quiz, lavoro sulla carta, riconoscimento dei
  segnali.», diventa **«I quiz del Ministero, e i Segnali come extra.»**.

B-5a cerca nella pagina ogni occorrenza di «Progressi» e di «Allenati ·».
B-5b cerca «Allenati» usato come nome di una porta: dentro la sezione
Allenati la porta che sceglie il sito si chiama «Allenamento consigliato»
(decisione 16).

---

## 3. Il pulsante unico per accedere e creare l'account (C-6)

Invariato dalla stesura di P-107, salvo i nomi delle sezioni nei ritorni.

### 3.1 Il problema, guardato

Oggi nell'intestazione il pulsante è già uno, «Accedi». Ma dentro ce ne sono
due: il modulo d'accesso, con «Crea un account» come pulsante secondario che lo
sostituisce con un altro modulo; e quel modulo non torna all'accesso, e si
chiude con «Torna al riepilogo» anche dalla Home (§1). Chi ha già un account e
apre l'invito «Conserva le risposte» arriva nel modulo di creazione, e lo
scopre solo con il `409` di «Questa email è già registrata.» (R-ACC-41). Chi
studia deve sapere prima di scrivere se ha un account o no, e scegliere la
strada giusta.

### 3.2 La proposta: un modulo, un pulsante, e la strada la trova il sito

**Dove sta.** Nell'intestazione, a destra, dove sta oggi: «Accedi» senza
account, «Account» con (decisione 6 del §10: la parola resta «Accedi», uno dei
nomi chiusi il 14 ottobre). Il pulsante apre il pannello comune dell'account,
`aria-modal`, com'è.

**Che cosa apre.** Un modulo solo:

- **Titolo:** «Accedi o crea un account» dall'intestazione; «Conserva le
  risposte» dai tre posti dell'invito (§3.4).
- **Campi:** Email, Password, «Mostra password».
- **Sotto i campi, sempre visibili:** «Se non hai ancora un account, lo crei con
  questa email e questa password. Almeno 15 caratteri: puoi usare una frase di
  tre o quattro parole.»; la frase sulle email e i dati con «Come trattiamo i
  dati»; la frase di R-ACC-75: «Creando l'account accetti le condizioni per
  l'account; l'account è per chi ha compiuto 18 anni.». Prima del pulsante che
  può creare l'account, come R-ACC-75 e R-ACC-76 vogliono.
- **Un pulsante pieno:** **«Continua»**.
- **Secondari:** «Ho dimenticato la password»; il ritorno, con il nome
  dell'origine vera — «Torna alla Home», «Torna al risultato», «Torna
  all'attività» — e non più «Torna al riepilogo» dovunque.

**Che cosa fa «Continua».** Senza un server nuovo: le rotte di oggi, in un
ordine che dipende da dove si è entrati.

- **Dall'intestazione** (chi studia vuole entrare): `POST /v1/accesso`.
  - `200`: dentro, come oggi (con la scelta sulle risposte della pagina di
    R-ACC-44 e R-ACC-48).
  - `401`: «Non troviamo un account con questa email e questa password.» Due
    azioni: **«Crea l'account con questi dati»** (pieno) e «Ho dimenticato la
    password». Il primo fa `POST /v1/registrazione` con gli stessi campi:
    `201` dentro, con l'onboarding; `409` «Questa email è già registrata: la
    password non è quella giusta.» con «Reimposta la password»; `422` il motivo
    della password accanto al campo, com'è (R-ACC-48).
  - `429`, `403`: come oggi (R-ACC-48).
- **Dai tre posti dell'invito** (chi studia vuole conservare):
  `POST /v1/registrazione`.
  - `201`: dentro, le righe della pagina salgono (R-ACC-43), l'onboarding.
  - `409`: «Questa email è già registrata.» con **«Accedi con questa password»**
    (pieno) — che fa `POST /v1/accesso` con gli stessi campi, senza chiederli
    di nuovo — e «Reimposta la password». È R-ACC-41 com'è oggi, con un tocco
    in meno: la password non si riscrive.

**Perché l'ordine dipende dall'origine, e non uno solo per tutti.** Tentare
sempre prima la registrazione farebbe consumare a chi entra
dall'intestazione le cinque registrazioni l'ora per indirizzo (R-ACC-30), e
calcolerebbe un hash inutile. Tentare sempre prima l'accesso farebbe vedere a
chi arriva da un invito — il caso più comune lì è chi non ha l'account — un
«Non troviamo un account» prima di poterlo creare.

**Perché non «prima l'email, poi il sito ti dice se esiste».** Vorrebbe una
rotta nuova che dice se un indirizzo è iscritto: l'accesso non lo dice per
scelta (R-ACC-17), la password dimenticata nemmeno (R-ACC-28). La
registrazione lo dice dal 26 settembre, ma solo a chi prova a registrarsi e con
il limite delle cinque l'ora: è lì che la proposta lo usa.

**Che cosa non cambia.** Nessun account nasce senza un tocco esplicito su un
pulsante che dice di crearlo («Continua» da un invito, «Crea l'account con
questi dati» dall'intestazione), con le condizioni e i 18 anni visibili prima.
Il server non cambia. Un indirizzo scritto male crea un account che non si
conferma e si cancella al settimo giorno (R-ACC-11), come oggi.

**L'onboarding** chiede ancora «che cosa stai preparando?» (R-ACC-55). Da
domani quella risposta ha un effetto che si vede subito: lo stato di partenza
del selettore di Esame (§2.4). Il testo dell'onboarding lo può dire, senza
promettere niente in più: «Le scelte decidono come parte Esame. Non limitano le
attività.» — al posto di «Non limitano le attività.» da solo.

### 3.3 Il modulo nei due stati, e il conto dei tocchi

- **Senza account:** il modulo, com'è descritto; il Profilo sotto (Che cosa stai
  preparando?, Data d'esame, Dati, Info e diagnostica, legali), com'è.
- **Con l'account:** «Account» apre il Profilo dell'account, com'è oggi: email,
  verifica, stato dell'invio, uscita, azzeramento, cancellazione.
- **AC** (il ciclo del §9 del ridisegno, dal modulo aperto): focus Email, focus
  Password, «Continua», «Salta per ora», Chiudi: 5, come oggi; dall'intestazione
  con un account nuovo, 6, con «Crea l'account con questi dati». P-82 ha misurato
  4 invece di 5 perché il modulo si chiude alla creazione; vale ancora.

### 3.4 I posti dell'invito (R-ACC-03) non cambiano

Tre posti e nessun altro: la Home a chi ha risposto senza account, il risultato
di una simulazione («Conserva questa prova e ritrovala quando torni»), i
riepiloghi delle attività. «Continua senza account» li chiude come oggi. Il
pulsante dell'intestazione non è un invito, e non lo diventa: non porta
vantaggi né frasi da vendere. Cambia soltanto che cosa aprono i loro pulsanti:
lo stesso modulo, con il titolo «Conserva le risposte» e l'ordine dell'invito.
Le sezioni rinominate non spostano nessun invito: Statistiche senza account non
ne ha, come Progressi; Esame non ne ha prima della simulazione, e il risultato
tiene il suo.

---

## 4. Le due porte dei quiz, in Allenati

### 4.1 La sezione Allenati

Dall'alto, a 375 px:

- **Titolo:** Allenati
- **Sottotitolo:** «Le {N} domande del Ministero, base e vela. Puoi lasciar
  decidere al sito, o scegliere tu.» — {N} dalla banca caricata (1.722), mai
  scritto a mano.
- **Porta 1, riquadro «Allenamento consigliato»** — «Il sito sceglie le domande
  dalle tue risposte e ti dice perché ognuna è lì: prima esplora, poi ripara gli
  errori, poi conferma.» Pulsante pieno **«Prepara l’allenamento»**
  (`data-porta="allenati"`, `data-ruolo="principale"`): dice l'azione, non
  ripete il titolo (P-126, §7.14).
- **Porta 2, riquadro «Scegli tu»** — «Decidi tu dove, che cosa e quante: un
  argomento, solo gli errori, le domande che hai segnato.» Pulsante di contorno
  **«Scegli argomenti e quante»** (`data-porta="scegli"`; P-126, §7.14).
  - **Le scorciatoie, sotto:** «Gli argomenti», gli otto temi in ordine di peso
    d'esame, ognuno apre Scegli tu con «Dove» = quel tema (A-1: Home → Allenati
    → tema → Inizia, tre tocchi). E due pulsanti piccoli che compaiono **solo
    con un numero maggiore di zero**, dalla stessa chiamata che aprirebbe la
    lista: «Da rifare · {N}» e «Segnate · {N}» (decisione 3 del §10). Non sono
    porte: aprono la preparazione di Scegli tu, già compilata.
- **Strumento, «Cerca un quesito per numero»**, com'è (`ricercaNumero()`): la
  casella, la banca, «Cerca», i risultati con «Inizia» sul quesito trovato.
- **Riquadro «Segnali»**, extra banca — «Fanali, segnali diurni e suoni da
  riconoscere a colpo d'occhio. Non sono quesiti del Ministero e non entrano
  nelle Statistiche.» Pulsante di contorno **«Gioca ai Segnali»** → la
  preparazione dei Segnali di oggi, con le quattro modalità e i punteggi.

Gli attributi `data-porta="allenati"` e il `mode` delle righe (§7.4) tengono
il nome del codice: sono identificatori, non parole in schermata, come
`debole` sta per «da rifare».

Una sola azione piena nel primo schermo, «Allenamento consigliato» (R-RIF-19);
al più quattro bersagli nel primo schermo (R-RIF-22): le due porte, il primo
tema e il secondo. B-4b lo misura; se non entra, i temi scendono sotto il primo
schermo, non si toglie una porta.

### 4.2 «Allenamento consigliato» — decide il sito, e dice perché

**La parola.** I-32 e la stesura di P-107 chiamavano questa porta «Allenati»,
perché la sezione non si sarebbe più chiamata così. Il 20 novembre l'autore ha
tenuto la sezione Allenati, e una porta con lo stesso nome della sezione che la
contiene non si distingue: «Allenati → Allenati» in un ritorno, in un titolo,
in un tragitto. **Deciso, decisione 16 del §10:** la porta prende il nome che
oggi ha la sua metà più usata, «Allenamento consigliato», uno dei nomi chiusi
il 14 ottobre. Da domani esplora anche, e lo dice.

**La preparazione, per esteso:**

- **Titolo:** Allenamento consigliato
- **Testo:** «Il sito sceglie le domande dalle risposte che vede e ti dice,
  domanda per domanda, perché è lì. Tu scegli soltanto quante.»
- **Banca:** «Quiz base · Quiz vela», base di partenza (decisione 2).
- **Quante:** 10 · 25 · 50 (25 di partenza; 10 se si arriva da «Allenati con 10
  domande» della Home).
- **La fase**, una riga, da `allenati().fase`:
  - `esplora`: «Adesso il sito esplora: cerca prima di vedere ogni parte della
    banca.» E, se `mancano` è maggiore di zero: «Ti mancano {mancano} risposte
    per vedere almeno {ALLENATI_MIN_PER_VOCE} domande di ogni gruppo della banca
    ({voci.totale} in tutto).» (decisione 10 del §10). È un fatto contato dal
    motore, non una diagnosi: non dice «poi sapremo dove sei debole».
  - `ripara`: «Adesso il sito ripara: riprende le domande sbagliate.»
  - `conferma`: «Adesso il sito conferma: rivede le domande prese giuste una volta
    sola.»
- **Il conteggio:** «Ne aprirai {quanti}.», dalla stessa chiamata che apre la
  lista. I minuti stimati **solo** se `ritmo()` è affidabile, con la fonte
  `orologio` (R-TEMPO-01, 02), com'è oggi nell'allenamento consigliato.
- **Senza account**, una riga in più, prima dell'avviso: «Il sito vede solo le
  risposte date in questa pagina: per questo comincia quasi sempre esplorando.»
  Non contiene «senza account»: l'avviso del §4.1 del progetto del client resta
  uno solo, accanto a «Inizia» (R-RIF-21), e questa riga non deve contare come
  un secondo.
- **Con l'account:** «Il sito sceglie dalle risposte del tuo account, anche
  quelle date su un altro dispositivo.», poi la frase HA della conservazione e
  lo stato dell'invio, come oggi.
- **Pulsante pieno:** «Inizia l'allenamento». **Ritorno:** «← Allenati» in
  cima, sopra il titolo, con il nome accessibile «Torna ad Allenati»
  (`data-prep="chiudi"`), alla porta, con fuoco e scorrimento; Esc fa lo stesso
  (P-126, §7.14). Le scelte — Banca e Quante — stanno subito sotto Inizia, la
  fase e la riga su che cosa vede il sito sotto le scelte.
- **Nel runner** ogni domanda porta il suo perché, nella pillola dove oggi
  l'allenamento consigliato mette i motivi di `mirata()`. Avanzamento, tag,
  segnalibro e riepilogo come oggi; `mode` della riga `'allenati'` (§7.4).

**Gli stati:**

| Stato | Che cosa si vede |
|---|---|
| Caricamento dell'account | «Stiamo caricando le tue risposte…»; nessuna fase, nessun conteggio |
| Banca non raggiungibile | «Non riusciamo a caricare la banca. Riprova con la rete disponibile.» con «Riprova»; Inizia disabilitato |
| Lettura delle risposte incompleta | «Non riusciamo a caricare tutte le risposte. Riprova prima di usare questi dati per scegliere un'attività.» con «Riprova»; Inizia non avvia: l'Allenamento consigliato sceglie dalle risposte, e da un vuoto di ripiego sceglierebbe il falso. La riga offre Esame, che pesca senza guardare le risposte (le «prove cieche» del §4 del ridisegno) |
| Senza account, pagina vuota | la fase è `esplora`, `mancano` è il totale; testi come sopra |
| Lista vuota | non succede con una banca caricata: la porta conferma quando non c'è altro. Se succede, «Niente da fare con questa selezione.» con «Scegli tu» |
| Lista cambiata fra preparazione e Inizia | «La selezione è cambiata. Torna alla preparazione per vedere la lista aggiornata.» Nessun avvio diverso sotto lo stesso numero |

**Lo screening non è più una porta.** È il modo in cui l'Allenamento consigliato
comincia quando una voce è sotto la soglia: `allenati()` compone `screening()`
e `mirata()`, non le riscrive (P-105). «Un giro tra gli argomenti», con il suo
selettore 1/2/4/6 per voce, esce; chi lo vuole ottiene lo stesso con Scegli
tu → «Tutte» → «Mai viste». **Si perde** la possibilità di chiedere «sei
domande per ogni voce» con un tocco: dichiarato in I-32, accettato dall'autore
con l'ordine del piano.

### 4.3 «Scegli tu» — dove, che cosa, quante

**La preparazione, per esteso:**

- **Titolo:** la selezione, con «Scegli tu» piccolo sopra (decisione 4 di
  P-121, P-126): le forme sono nel §7.14.
- **Testo:** «Scegli dove, che cosa e quante. Vedi la risposta esatta dopo ogni
  domanda.»
- **Dove:**
  - Banca: «Quiz base · {n}», «Quiz vela · {n}», dalla banca caricata;
  - Argomenti: «Tutti gli argomenti» o «Scegli gli argomenti», com'è oggi (temi
    e voci; la vela per voce, R-SEL-09). Il «punto da studiare» arriva con B-6.
- **Che cosa**, cinque scelte, ognuna con il numero accanto:
  - «Tutte · {n}»
  - «Mai viste · {n}»
  - «Da rifare · {n}»
  - «Da confermare · {n}»
  - «Segnate · {n}»

  Sono le parole di Q-STATI usate come selettore: «da rifare» sono i deboli,
  «da confermare» gli incerti. «Recuperati» e «acquisiti» non si scelgono: non
  c'è niente da fare su un quesito confermato, e nessuna delle due l'autore l'ha
  chiesta (I-32). Ogni numero è il `quanti` della **stessa selezione** che
  aprirebbe quella scelta, senza tetto: il numero promesso e la lista vengono
  dalla stessa fonte.
- **Filtri:** «Solo quesiti con figura», com'è; si spegne da solo su una banca
  che non ne ha, col perché scritto.
- **Quante:** 20 · 50 · 100 · Tutte.
- **Il conteggio:** «{disponibili} quesiti con questa selezione. Ne aprirai
  {quanti}.»; e l'ordine, una riga: con «Tutte» «Prima gli errori ancora da
  riprendere e i quesiti mai incontrati, poi gli altri.» (com'è oggi); con «Da
  rifare» «Dal più trascurato.»; con «Segnate» «Nell'ordine della banca.».
- **Con «Segnate»** il «Dove» si riduce alla banca: gli argomenti si
  disabilitano, con «I segnalibri si scelgono per banca.» Il motore non filtra i
  segnalibri per tema (`codaSegnalibri()`), e la pagina non lo fa da sé. I segni
  su quesiti che la banca non ha si nominano, come oggi (R-SEGNO-02).
- **Pulsante pieno:** «Inizia i quiz». **Ritorno:** l'origine vera, in cima —
  «← Allenati», «← Statistiche», «← Home», con il nome accessibile «Torna a …»
  (P-126, §7.14).
- **Senza account:** gli stati sono quelli delle risposte della pagina aperta; la
  pagina vuota ha «Mai viste» uguale a «Tutte» e le altre a zero, e le scelte a
  zero restano visibili, con il numero, ma non si avviano: «Niente da fare con
  questa selezione.» con «Scegli Tutte».

**Gli stati:**

| Stato | Che cosa si vede |
|---|---|
| Caricamento | «Stiamo caricando le tue risposte…»; i numeri non si scrivono |
| Banca non raggiungibile | come l'Allenamento consigliato; nessun numero inventato |
| Lettura incompleta | il messaggio del §4 del ridisegno, con «Riprova»; nessuna delle cinque si avvia, nemmeno «Tutte», che mette prima gli errori e quindi legge le risposte; si offre Esame |
| Selezione vuota | «Niente da fare con questa selezione.» con due uscite vere: «Togli i filtri» e «Scegli Tutte» |
| Lista cambiata a Inizia | come l'Allenamento consigliato |

### 4.4 Scegli tu già compilato: da Statistiche, dai segnalibri, dai temi

| Da dove | Dove | Che cosa | Quante | Ritorno | Contratto che resta |
|---|---|---|---|---|---|
| Statistiche → «Rifai N errori» (tema, voce, frase) | il `filtro` della riga di `quadro()` | Da rifare | Tutte | Torna alle Statistiche | R-MAPPA-15: N è `daRifare`, la lista è quella di `soloDaRifare` **senza tetto** |
| Statistiche → «Allena» | il `filtro` della riga | Mai viste | 20 | Torna alle Statistiche | R-MAPPA-18: una `coda()` con il filtro della riga e venti quesiti, che mette prima i mai visti; «Mai viste · 20» la dà uguale su 52 righe su 52 (P-114). Deciso il 7 dicembre 2026 (§10.3): fino ad allora qui c'era «Tutte», che cambiava la lista su 16 righe |
| Allenati → un tema | quel tema | Tutte | 20 | Torna ad Allenati | A-1 |
| Allenati → «Da rifare · N» | Tutto, la banca di base | Da rifare | Tutte | Torna ad Allenati | il «Ripasso degli errori» di oggi apre **tutti** gli errori di sempre (`soloSbagliate`); da domani «Da rifare» apre i deboli (§7.2) |
| Allenati → «Segnate · N» | la banca | Segnate | Tutte | Torna ad Allenati | R-SEGNO-02, senza tetto |
| Home → «Allenamento consigliato · 10 domande» | — | — | — | è l'Allenamento consigliato, Quante = 10 (§4.2) | `preparaBreve()` esce (§7.3) |

**Già compilato non vuol dire bloccato:** chi studia cambia ogni campo prima di
Inizia. Ma a ogni cambio il conteggio si rifà, e il titolo dell'origine sparisce
appena il filtro non è più quello della riga: «Scegli tu · da Statistiche»
diventa «Scegli tu».

**Che cosa si perde** (decisione 11 del §10, presa): oggi «Ripassa gli errori»
apre `soloSbagliate`, cioè anche gli errori già ripresi; «Da rifare» apre solo
quelli la cui ultima risposta è sbagliata. Chi vuole ripassare tutti gli errori
di sempre non ha più una porta, e `soloSbagliate` resta nel motore.

### 4.5 Dove finiscono le otto porte di oggi

La tabella di I-32, con il raccordo e la funzione del motore.

| Oggi | Domani | Raccordo di domani | Motore |
|---|---|---|---|
| Allenamento consigliato (`data-modo="mirata"`) | Allenamento consigliato | `preparaAllenati` | `allenati()`, che compone `mirata()` |
| Allenati con 10 domande (Home, `preparaBreve`) | Allenamento consigliato, Quante = 10 | `preparaAllenati` | `allenati({ n: 10 })` |
| Un giro tra gli argomenti (`screening`) | Allenamento consigliato nei primi giorni | `preparaAllenati` | `allenati()`, che compone `screening()` |
| Ripassa gli errori (`sbagliate`) | Scegli tu, «Da rifare» | `preparaScelta` | `coda({ soloDaRifare })` |
| Scegli un argomento (`argomento`) | Scegli tu, «Dove» | `preparaScelta` | `daAllenare()` con «Tutte» |
| Solo mai fatte, solo con figura | «Mai viste» di Scegli tu; il filtro «Solo con figura» | `preparaScelta` | `coda({ stati: ['nuovo'] })`; `soloFigura` |
| I miei segnalibri (`preparaSegnalibri`) | Scegli tu, «Segnate» | `preparaScelta` | `codaSegnalibri()` |
| Allena / Rifai da Progressi | Scegli tu, già compilato | `preparaScelta` con l'origine | `coda()` con il filtro della riga |
| Cerca un quesito per numero | uno strumento, non una modalità | `ricercaNumero`, invariato | `cercaNumero()` |
| (Simula la prova, `sim`) | Esame | `selezioneSimulazione`, il ramo `sim` di oggi con `vela` al posto di «Quale prova» | `simulazione()`, `simulazioneVela()` |

---

## 5. Il Carteggio, una sezione

### 5.1 La sezione Carteggio

- **Titolo:** Carteggio
- **Testo**, com'è (R-UX-03): «Tu svolgi gli esercizi sulla carta. Rotta Giusta
  ti propone una selezione e mostra la risposta ministeriale per confrontare il
  risultato. Sei tu a giudicare: il sito non corregge il carteggio.»
- **Porta 1, «Simulazione d'esame»** — «La prova di carteggio come all'esame:
  {esercizi} esercizi in {minuti} minuti, almeno {soglia} giusti. È la prima
  prova dell'esame, e va superata per andare avanti. Poi confronti con la
  risposta ministeriale e giudichi tu.» I numeri da `PROVA_CARTEGGIO`. Pulsante
  pieno **«Prepara la simulazione»** (`data-cporta="prova"`,
  `data-ruolo="principale"`), che apre la preparazione del §5.4 (decisione 8).
- **Porta 2, «Esercizi consigliati»** — «Il sito sceglie gli esercizi: un giro
  che tocca tutte le tecniche, prima quelle degli esercizi andati male.»
  Pulsante di contorno «Prepara gli esercizi» (P-126, §7.14).
- **Porta 3, «Scegli tu»** — «Scegli tecnica, argomento o carta, e se rifare gli
  esercizi da rivedere o proseguire con quelli mai fatti.» Pulsante di contorno
  «Scegli che cosa svolgere».
- **A parte, «Che tecnica serve?»** — «Senza carte: riconosci come impostare il
  problema. Non equivale a svolgerlo.», com'è: è l'unica attività del Carteggio
  che si fa senza carta (I-32). Pulsante di contorno «Riconosci le tecniche».
  Ogni porta è una scheda con il titolo e il pulsante (P-126).
- «Prima di cominciare», «Come funziona», «Vedi un esempio», com'è. «Ho carta e
  strumenti» e «Sono senza strumenti» escono (§2.2).
- **Le simulazioni di carteggio fatte**, in fondo, con l'esito autovalutato e la
  data, dal motore (oggi in Esame, «Esiti autovalutati»): decisione 14.

**Perché la simulazione è la prima porta, e piena.** Deciso dall'autore il 20
novembre (decisione 8): «nella sezione esame non c'è più il carteggio. A questo
punto, nella sezione carteggio, la prova a tempo possiamo chiamarla simulazione
di esame, che sarà il pulsante pieno». Il carteggio è la prima prova
dell'esame, e quella eliminatoria; da quando Esame non lo nomina più fra le sue
prove, il Carteggio è l'unico posto dove si simula, e lo dice per primo.
- Una sola azione è piena per superficie (R-RIF-19): la simulazione. «Esercizi
  consigliati» e «Scegli tu» sono di contorno, anche se l'Allenamento
  consigliato nei quiz è pieno: le due sezioni hanno due azioni principali
  diverse, ognuna la sua.
- **Il nome.** Esame è la simulazione dei quiz, e qui c'è la simulazione del
  carteggio: due simulazioni, in due sezioni, ognuna con il nome della sua.
  «Simulazione d'esame» dentro la sezione Carteggio si legge come la
  simulazione del carteggio; la preparazione lo ripete nel suo testo (§5.4).
- **Il pulsante.** «Prepara la simulazione», coerente con «Prepara la prova» di
  oggi: il tocco non avvia un'ora di prova, apre la preparazione con le
  condizioni, i materiali e «Sei tu a giudicare», e solo lì c'è Inizia.

**I bersagli.** R-RIF-22 conta i bersagli solo nella Home e nelle preparazioni,
non nelle sezioni. R-RIF-20 vuole l'azione principale nel primo schermo: è
«Prepara la simulazione», e B-4a la misura a 375×667 sotto il testo di R-UX-03.
Se non entra, il testo di R-UX-03 non si accorcia — è un vincolo, e deve stare
prima di Inizia, cioè nella preparazione e qui —: si accorcia la descrizione
della porta.

### 5.2 «Esercizi consigliati»

- **Titolo:** Esercizi consigliati
- **Testo:** «Un giro che tocca tutte le tecniche degli esercizi di questa banca.
  Prima vengono le tecniche degli esercizi che hai giudicato da rivedere. Svolgi
  gli esercizi sulla carta, senza limite di tempo; poi confronti e giudichi tu.»
- **Il conteggio:** «{n} esercizi · Carte richieste: {carte}», dalla preparazione
  (R-SEL-17).
- **Per ogni esercizio**, nel runner, «porta al giro: …» com'è oggi, e in più le
  tecniche `daRivedere` con «da rivedere: …».
- **Senza account:** «Il sito vede solo i giudizi dati in questa pagina: senza
  esercizi da rivedere, il giro è quello di sempre.», poi l'avviso della carta del
  §4 del ridisegno, accanto a Inizia.
- **Pulsante pieno:** «Inizia gli esercizi». **Ritorno:** «Torna al Carteggio».
- **Stati:**
  - banca del carteggio non raggiungibile: «Non riusciamo a caricare gli
    esercizi del carteggio. Riprova con la rete disponibile.» con «Riprova»;
  - lista cambiata a Inizia: come i quiz;
  - lettura incompleta: la porta non si avvia, come l'Allenamento consigliato.
- **Motore:** `giroTecnicheDaRivedere(esercizi, progress)` (P-105). Senza
  esercizi andati male è il `giroTecniche()` di oggi, e il test di P-105 lo
  pretende. Il `mode` della riga resta `'giro'`, così le attività di prima e
  di dopo si leggono allo stesso modo (§7.4).

**Il nome.** La stesura di P-107 la chiamava «Allenati sulla carta». Col menu
nuovo «Allenati» è la sezione dei quiz, e una porta del Carteggio con quel verbo
la richiamerebbe. «Esercizi consigliati» fa coppia con «Allenamento consigliato»
nei quiz: in tutte e due le sezioni la porta che decide il sito è la
«consigliata», l'altra è «Scegli tu». Decisione 16.

### 5.3 «Scegli tu» sulla carta

- **Titolo:** Scegli tu
- **Dove:** «Tutto il foglio», oppure una tecnica (le 12 di `tecniche.json`), un
  argomento (correnti, navigazione costiera, scarroccio, carburante), una carta
  (5/D, 42/D). Uno solo dei tre alla volta, per la prima versione.
- **Che cosa:** «Tutti · {n}», «Mai fatti · {n}», «Da rivedere · {n}». Da
  rivedere sono gli esercizi la cui ultima riga ha il giudizio «da rivedere».
- **Ordine:** con «Mai fatti» e «Tutto il foglio» **nell'ordine del foglio**: è
  «A tappeto» di oggi, che riprende da dove eri senza segnaposto (R-SEL-07).
- **Quante:** 1 · 2 · 4 · 8.
- **Pulsante pieno:** «Inizia gli esercizi». **Ritorno:** «Torna al Carteggio».
- **Senza account:** «Da rivedere» vede solo i giudizi della pagina aperta, e a
  pagina vuota è zero.
- **Foglio finito:** con «Mai fatti» e niente da fare, «Hai provato tutti gli
  esercizi di questa selezione.» con «Scegli Da rivedere» e «Scegli Tutti»: mai
  un pulsante spento in silenzio (§7.3 della specifica).
- **Motore:** `sceltaCarteggio()` (P-110, fusa): con «Mai fatti» e nessun filtro
  restituisce il tappeto, e i suoi `conteggi` sono i tre numeri accanto alle
  scelte. Una selezione vuota ha il suo `motivo`, che la pagina scrive.

### 5.4 Carteggio → Simulazione d'esame

È la porta che oggi sta in Esame («Prova di carteggio») e in Allenati →
Carteggio, ora con una casa sola e un nome nuovo:
- **titolo della preparazione:** «Simulazione d'esame», con il testo «La prova di
  carteggio come all'esame: {esercizi} esercizi, uno per argomento, in {minuti}
  minuti; servono {soglia} giusti.» e l'assunzione di Q-CART4 come oggi;
- la stessa preparazione e la stessa `provaCarteggio()`;
- la cieca o «prima i mai provati»;
- la frase «Sei tu a giudicare» prima di Inizia (R-UX-03);
- il ritorno «Torna al Carteggio»;
- la bozza con l'account regge una ricarica, com'è (§7.6 della specifica);
- il riepilogo dice «Simulazione d'esame» e l'esito con la soglia, com'è.

L'indirizzo `/?sezione=carteggio&attivita=prova` apre la sua preparazione, mai il
runner.

---

## 6. Esame e Statistiche

### 6.1 Esame: la simulazione del quiz base, con la vela da aggiungere

**Esame è la preparazione della simulazione** (decisione 18 del §10, presa).
Oggi la sezione ha quattro porte, e ognuna apre una preparazione con «Quale
prova». Con un selettore solo, una preparazione a parte sarebbe una seconda
schermata per una scelta che sta già nella prima. La sezione stessa porta il
selettore, l'avviso e «Inizia la prova». Il conto dei tocchi non cambia:
- dalla Home, «Simula il quiz base» → Esame → Inizia, due tocchi (§7.6);
- dalla barra, Esame → Inizia, due tocchi da qualunque sezione.

**Dall'alto, a 375 px:**

- **Titolo (h1):** Esame (decisione 15).
- **Testo:** «La prova dei quiz come all'esame: le domande sono estratte con le
  regole del decreto, senza guardare le tue risposte, e la correzione arriva alla
  fine. Il risultato riguarda questa simulazione: non garantisce l'esito
  dell'esame.»
- **La prova**, una scheda: «Quiz base · {n} domande · {minuti} minuti · al più
  {errori_max} errori», da `meta.prove.base`; sotto, solo con l'estensione dalla
  entro 12, «Accesso libero, facoltativo», com'è oggi (§2.4).
- **Il selettore:** un interruttore con il suo nome e il suo stato
  (`role="switch"`, `aria-checked`), come «Avanti da solo» (R-RIF-32):
  **«Aggiungi le {n} domande di vela»**, con {n} da `meta.prove.vela.n` (oggi
  5), mai scritto a mano.
  - **Acceso**, una riga sotto: «Dopo il quiz base, il quiz vela: {n} domande ·
    {minuti} minuti · al più {errori_max} errore. Due prove, con timer ed esito
    separati.», da `meta.prove.vela`. È il «Quiz base e vela» di oggi, con le
    sue due fasi e i suoi due riepiloghi.
  - **Spento:** nessuna riga in più.
  - **Perché parte così**, una riga piccola, solo se c'è una scelta: «Acceso
    perché hai detto che prepari anche la vela.» o «Spento perché hai detto solo
    motore.», con «Cambia» che apre il `details` qui sotto (§2.4).
- **Il conteggio**, dalla stessa selezione che Inizia apre: «Quiz base: {20}
  domande» o «Quiz base: {20} domande, poi quiz vela: {5}», com'è oggi «Quiz
  base: 20 domande».
- **L'avviso senza account**, uno, accanto a Inizia (R-RIF-21, R-ACC-02).
- **Pulsante pieno:** **«Inizia la prova»** (`data-ruolo="principale"`).
- **Un link, non una porta** (decisione 20): «Il carteggio, la prima prova
  dell'esame, ha la sua Simulazione d'esame nel Carteggio.» →
  `/?sezione=carteggio`, con il fuoco sulla porta «Simulazione d'esame». Chi
  cerca l'esame cerca anche il carteggio: qui trova, in una riga, che in Esame
  non si simula, e dove si simula.
- **«Che cosa stai preparando?»** e la data, nel `details` chiuso il cui sommario
  dice la scelta o «Che cosa stai preparando? Non l'hai detto», com'è. Il testo
  dentro passa da «Le scelte sono facoltative e non limitano le attività.» a
  «Le scelte sono facoltative: decidono come parte la vela qui sopra, e non
  limitano le attività.». Cambiarle qui fa ripartire il selettore (§2.4).
- **«Com'è fatto l'esame»**: le tre prove, la composizione del carteggio come
  assunzione (Q-CART4), le fonti datate, com'è; e una frase in più dopo la
  prova di carteggio: «La simuli nel Carteggio, in «Simulazione d'esame».».
  Così nessun testo di Esame lascia intendere che il carteggio si simuli qui.
- **Le simulazioni fatte**, con l'esito e la data; senza account «Prove di
  questa pagina» (decisione 14).
- **Il risultato** di una simulazione tiene il suo invito (R-ACC-03), e il suo
  ritorno è «Torna a Esame».

**Che cosa si perde, accettato dall'autore** (decisione 19 del §10): **la
simulazione della sola vela**. Oggi «Simula il quiz vela» apre le sue 5 domande
in 15 minuti, da sole. Col selettore la vela viene solo dopo il quiz base. Chi
ha già il quiz base, o vuole provare soltanto la vela, ha Allenati → Scegli tu
→ «Quiz vela»: le stesse domande, ma senza timer e con la correzione dopo ogni
risposta, quindi non una simulazione. **Deciso:** va bene così, come ha detto
l'autore («solo se aggiungere le 5 domande di vela»). `simulazioneVela()` resta
nel motore, e la seconda fase la usa. Le righe di prova `kind: 'vela'` di prima
restano e si leggono.

**La regola della preparazione che resta.** Una simulazione non si apre da un
indirizzo né da una ricarica: `fase=runner` porta a Esame, non al runner (R-NAV-10
com'è). Fra l'apertura di Esame e Inizia la lista si rilegge e si confronta: la
simulazione è cieca e deterministica col seme, quindi cambia soltanto se cambia
il selettore. Toccarlo rifà la selezione, come oggi cambiare «Quale prova».

### 6.2 Statistiche

Tutto quello che oggi è Progressi, con il nome nuovo nei testi:
- le azioni «Rifai» e «Allena» aprono Scegli tu già compilato (§4.4) invece di
  una preparazione a parte. Il conteggio e la lista restano quelli dei raccordi
  di oggi, e un controllo pretende che coincidano (§7.2);
- senza account «Le attività di questa pagina» e «Perché qui manca lo storico»,
  com'è; «Vai ad Allenati» resta;
- le prove sostenute: le simulazioni dei quiz e quelle di carteggio insieme, com'è oggi
  in Progressi (decisione 14);
- i Segnali non entrano (R-UX-04).

---

## 7. Il contratto per B-4 e B-5

### 7.1 La navigazione e il regime

**`VISTE_RIDISEGNO`**, con lo stesso nome, ora con cinque viste, nell'ordine
della barra:

```
const VISTE_RIDISEGNO = ['home', 'esame', 'allenati', 'carteggio', 'statistiche'];
```

Il nome resta perché dice «le viste della pagina ridisegnata», e cambiarlo
toccherebbe ogni banco senza aggiungere niente.

**La regola del regime**, in `tests/regime_pagina.py`, riconosce per un periodo
di transizione due liste esatte:
- quella di ottobre, `['home', 'allenati', 'esame', 'progressi']`: regime
  **«ridisegno»**;
- questa: regime **«porte»**.

Una lista diversa, una sola delle due dichiarazioni, o nessuna: rosso con il
motivo, com'è. Una lista con le stesse cinque viste in un altro ordine è
diversa, quindi rossa: l'ordine è quello della barra.

È il meccanismo di P-80. B-4a scrive i controlli del regime «porte» mentre la
pagina vera è ancora nel «ridisegno», che continua a passare i suoi; la pagina
di riferimento è nel nuovo. **Il regime «ridisegno» scade alla merge di B-5a**,
che porta il menu: da lì la regia toglie il suo ramo dai controlli, come P-89
ha fatto per quello di prima, e tiene pagine di riferimento, rotture e
controlli. (La stesura di P-107 lo faceva scadere a B-5b. Col menu nuovo è il
menu a cambiare le viste, e le porte di B-5b stanno dentro sezioni che non
cambiano più.)

**`navigazioneSito({ url, evento, contesto })`**, la stessa firma; cambia il
ritorno:

```
→ { sezione, attivita, fase, pannello, ritorno, effetto, motivo, url, gettone }
  sezione   'home' | 'esame' | 'allenati' | 'carteggio' | 'statistiche'
  attivita  null | 'allenati' | 'scegli' | 'segnali'            in allenati
            null | 'allenati' | 'scegli' | 'prova' | 'tecniche' in carteggio
            null                                                 in esame: Esame è la preparazione
  fase      'preparazione' o null, com'è
  pannello, ritorno, effetto, motivo, gettone   com'è
  url       l'indirizzo canonico del §2.3, mai un alias
```

`segmento` esce dal ritorno: le sezioni nuove non hanno segmenti. Come parametro
d'ingresso resta accettato, solo per tradurre gli indirizzi di oggi (§2.3); con
una sezione nuova è «parametro sconosciuto».

I parametri ammessi restano `sezione`, `segmento`, `attivita`, `fase`, `banca`,
`temi`, `voci`, `n`. Niente di chi studia va nell'indirizzo: né «Che cosa» di
Scegli tu, né il selettore della vela, che stanno nel contesto in memoria.

Le regole di oggi restano:
- un runner non si apre da un indirizzo;
- i legali stanno sopra la tappa;
- l'attività in corso chiede di uscire;
- l'attività conclusa mostra il risultato.

**Le tabelle in maiuscolo** che il banco del ridisegno estrae: `ALIAS` diventa
la tabella del §2.3, compresi gli alias della stesura di P-107; `PARAMETRI`
com'è.

**La barra** (R-NAV-03): cinque link, nell'ordine di `VISTE_RIDISEGNO`, ognuno
con il suo `href` canonico e la parola intera. Il marchio è un link a `/` con
nome accessibile, e non è una voce della barra. Sul telefono le colonne sono
larghe quanto la parola, con un minimo di 44 px (decisione 17). Gli `data-v`
della pagina: le cinque sezioni e gli alias del §2.3, nessun altro.

**La porta `/app`** (R-NAV-12): la regola com'è, con la destinazione della
decisione 1, `/?sezione=allenati`; link e titolo invariati.

### 7.2 I raccordi, che sostituiscono `selezioneQuiz()` e `MODI`

Puri, al primo livello, fuori da ogni elenco di modalità; `fonte` è quella di
`selezioneQuiz()` oggi (banca, specchio, righe, oggi, stato della lettura,
accesso). Ogni raccordo chiama **una** selezione del motore per la lista che
apre, e i numeri che la pagina scrive vengono da lì.

```
const PORTE = ['allenati', 'scegli'];                       sostituisce MODI
const COSE  = ['tutte', 'mai', 'rifare', 'confermare', 'segnate'];

preparaAllenati(conf, fonte)
  conf  { kind: 'base' | 'vela', n: 10 | 25 | 50, seme }
  una E.allenati(items, prog, oggi, { n, kind, seme })
  → { stato: 'pronta' | 'vuota' | 'bloccata', motivo,
      lista: [it], perche: [stringa], fase, fasi, mancano, voci, quanti }
  'bloccata' con la lettura incompleta o la banca assente, senza chiamare il motore

avviaAllenati(preparazione, fonte, avvia)
  rifà la stessa E.allenati e confronta id e ordine;
  uguali → avvia(preparazione.lista, 'allenati', { origine, perche }) una volta
  diversi → { avviata: false, stato: 'cambiata' }

preparaScelta(conf, fonte)
  conf  { kind, temi, voci, cosa, soloFigura, n, origine }
  la lista da una sola selezione, secondo «cosa»:
    tutte       E.daAllenare(items, prog, oggi, kind, { temi, voci, soloFigura })
    mai         E.coda(items, prog, oggi, { kind, temi, voci, soloFigura, stati: ['nuovo'], n })
    rifare      E.coda(items, prog, oggi, { kind, temi, voci, soloFigura, soloDaRifare: true, n })
    confermare  E.coda(items, prog, oggi, { kind, temi, voci, soloFigura, statiQuesito: ['incerto'], n })
    segnate     E.codaSegnalibri(banca, righe, { kind })      temi e voci ignorati, e la pagina lo dice
  → { stato, lista, disponibili, quanti, conteggi: { tutte, mai, rifare, confermare, segnate }, fuori, origine }
  ogni voce di `conteggi` è il `disponibili` della sua selezione, senza tetto

avviaScelta(preparazione, fonte, avvia)
  come avviaAllenati; avvia(lista, 'scegli', { origine })

velaDiPartenza(scelte)                                      nuova, sostituisce la C-5 di P-109
  scelte  il risultato di scelteConfermate()
  → scelte?.abilitazione === 'vela'
  pura; nessuna lettura di S, dello storage o del conseguimento

selezioneSimulazione(conf, fonte)
  conf  { vela: boolean, seme }
  il ramo 'sim' di selezioneQuiz() di oggi, con prova = vela ? 'entrambe' : 'base';
  le due fasi, i due timer e i due esiti di «Base e vela» com'è.
  'vela' da sola non è più una prova che la pagina apre (§6.1)

preparaCarteggio(scelta, fonte)          firma di oggi; scelta.attivita:
  'prova'     E.provaCarteggio(), com'è
  'allenati'  E.giroTecnicheDaRivedere(esercizi, prog)                         P-105
  'scegli'    E.sceltaCarteggio(esercizi, prog, { tecnica | argomento | carta, cosa, n })   P-110
  'tecniche'  com'è
avviaCarteggio, concludiCarteggio, rispostaTecnica, riepilogoCarteggio   invariati

ricercaNumero, permessoGesto, mappaProgressi, anteprimaProgressi, avviaProgressi   invariati
anteprimaAllenaProgressi, avviaAllenaProgressi   restano; l'anteprima apre Scegli tu
  già compilato, e un controllo pretende che la sua lista sia quella di preparaScelta
  con { temi/voci della riga, cosa: 'tutte', n: 20 }
```

**Il selettore nel contesto.** Lo stato del selettore sta nel contesto di
navigazione in memoria come `{ vela, toccato }`:
- `toccato: false` → `vela` è sempre `velaDiPartenza(scelteConfermate())`,
  ricalcolato quando le scelte cambiano;
- `toccato: true` → `vela` è il valore toccato, finché le scelte non cambiano.
  Quando cambiano, `toccato` torna `false` (§2.4).

La pagina non scrive questo stato in uno storage, in `history.state` né
nell'indirizzo.

**Il motore non ha niente da scrivere prima di B-5.** P-105 e P-110 sono fusi.
`velaDiPartenza` è della pagina e non del motore: legge un campo del profilo,
non lo storico.

**Due conti da verificare in B-4b, non da supporre:**
- `preparaScelta` con «mai», «rifare», «confermare» deve dare gli stessi numeri
  di `contaStati()` sullo stesso filtro (mai_visto, debole, incerto): R-STATI-03
  lo prova per «rifare», gli altri due no. Se divergono, ha ragione il motore e
  si scrive perché.
- `preparaScelta` da «Rifai» deve dare esattamente `rifai` di `quadro()` per
  quella riga, su ogni tema e ogni voce della banca vera: è R-MAPPA-15 spostato.

### 7.3 Che cosa esce dalla pagina, e dalle eccezioni

- Escono `MODI`, `selezioneQuiz()`, `preparaBreve()`, `preparaSegnalibri()`,
  `avviaSegnalibri()`, la preparazione «Simula la prova» con «Quale prova», i
  segmenti di Allenati. Entrano `selezioneSimulazione()`, `velaDiPartenza()` e
  i raccordi del §7.2.
- In `docs/eccezioni-interfaccia.md`, fra le chiamate protette: `mirata`,
  `screening`, `lunghezzaScreening` ed `estraiNuoviPrima` non sono più chiamati
  dalla pagina — li chiama `allenati()` nel motore, o nessuno — e passano agli
  orfani dichiarati con il motivo, nello stesso commit di B-5b (R-PRES-01 e
  R-NAV-02 lo pretendono).
- `giroTecniche` e `tappeto` restano chiamati solo se `giroTecnicheDaRivedere()`
  e `sceltaCarteggio()` non li compongono nel motore: B-5b elenca i chiamanti
  prima.
- `allenati`, `giroTecnicheDaRivedere`, `sceltaCarteggio` passano da orfani a
  protette.
- `simulazioneVela` resta chiamata, dalla seconda fase.

### 7.4 Le righe: i `mode`

Le righe nuove portano:
- `mode: 'allenati'`: l'Allenamento consigliato (il nome del codice resta);
- `mode: 'scegli'`: Scegli tu, qualunque «cosa»;
- `mode: 'giro-tecniche'`: Esercizi consigliati, com'è oggi, ed è il nome che la
  bozza del motore conosce (`BOZZA_CARTEGGIO.modi`); fino al 7 dicembre 2026 qui
  c'era `'giro'`, che `nuovaBozza()` rifiuta;
- `mode: 'tappeto'`: Scegli tu sulla carta con «Mai fatti, tutto il foglio»;
- `mode: 'scelta'`: le altre configurazioni di Scegli tu sulla carta. È un modo
  nuovo della bozza: deciso il 7 dicembre 2026 (§10.3), è in
  `BOZZA_CARTEGGIO.modi` da P-115 (8 dicembre), un allenamento come il tappeto,
  senza variante, scadenza né riga di prova. Registrare
  tutto come `'tappeto'` mentirebbe quando chi studia sceglie un argomento, una
  carta o «Da rivedere».

La simulazione non cambia `mode`: le due fasi scrivono le righe di oggi, con il
loro `sim_uid` e la riga `_t: 's'` per prova.

Le righe di prima restano com'erano e si leggono: `sessioni()` e
`attivitaCarteggio()` spezzano per modalità, quindi una modalità nuova è
un'attività nuova e mai un legame ambiguo. In Statistiche, nell'elenco delle
sessioni, i nomi delle modalità nuove sono «Allenamento consigliato», «Scegli
tu», «Esercizi consigliati», «Mai fatti, in ordine», «Scegli tu sulla carta»;
quelli di prima restano i loro.

### 7.5 I requisiti che cambiano e quelli che nascono

| Requisito | Che cosa cambia |
|---|---|
| R-NAV-01 | ogni sezione delle cinque ha un ingresso; ogni `data-v` è una sezione o un alias del §2.3; e la parte nuova del §7.7 |
| R-NAV-03 | la barra: Home · Esame · Allenati · Carteggio · Statistiche, cinque link con l'`href` del §2.1; nessun segmento; il marchio a `/` fuori dalla barra, con nome accessibile |
| R-NAV-04 | in Allenati due porte, l'Allenamento consigliato e Scegli tu, ognuna con la sua selezione del §7.2, eseguita contro il motore con una spia; nessun `MODI` a cinque intenzioni; la simulazione sta in Esame, con `selezioneSimulazione({ vela })` |
| R-NAV-05 | «Che cosa» (cinque valori) e «Solo con figura» esistono solo in Scegli tu, e arrivano al motore come la tabella del §7.2; l'Allenamento consigliato non ne riceve nessuno |
| R-NAV-06 | cinque `.view`, esattamente con gli id del §2.1 |
| R-NAV-07 | il banco dei quiz riscritto sulle due porte (proposta: `tests/quiz_porte.mjs`, con la sua pagina di riferimento) provato contro sé stesso |
| R-NAV-08 | i tragitti del §7.6 |
| R-NAV-09 | il regime da `navigazioneSito()` e `VISTE_RIDISEGNO` con la lista del §7.1; due liste in transizione, fino alla merge di B-5a |
| R-NAV-10 | `navigazioneSito()` sui casi del §2.3 e del §7.1, compresi gli alias della stesura di P-107 e l'indirizzo che non accende la vela |
| R-NAV-11 | i raccordi: escono `preparaBreve`, `preparaSegnalibri`, `avviaSegnalibri`; entrano `preparaAllenati`, `avviaAllenati`, `preparaScelta`, `avviaScelta`, `velaDiPartenza`; `ricercaNumero` e `permessoGesto` restano |
| R-NAV-12 | la porta `/app` con la destinazione della decisione 1, `/?sezione=allenati`; link e titolo come oggi |
| R-NAV-13, R-NAV-14 | le rotture del banco del ridisegno e dei tragitti, riscritte |
| R-SEL-17 | la preparazione della carta da `preparaCarteggio()` con le quattro attività del §7.2, tutte nel Carteggio |
| R-ACC-02 | «prima di cominciare» si cerca in Esame (che è la preparazione della simulazione) e nella preparazione dei Segnali |
| R-ACC-03 | i tre posti invariati; i loro pulsanti aprono il modulo unico con il titolo «Conserva le risposte» |
| R-ACC-41 | il `409` da un invito offre «Accedi con questa password» senza riscriverla |
| R-ACC-55 | le scelte di «che cosa stai preparando?» decidono anche lo stato di partenza del selettore di Esame, con le stesse regole: senza account per la pagina aperta, con l'account solo se il server dichiara i due campi |
| R-ACC-75, R-ACC-76 | la frase delle condizioni nel modulo unico, prima di «Continua» e di «Crea l'account con questi dati» |
| R-UX-01 | il Carteggio è una voce della barra |
| R-UX-03 | «Sei tu a giudicare» prima di Inizia nella preparazione della Simulazione d'esame e in quelle della carta, tutte nel Carteggio |
| R-UX-04 | i Segnali in Allenati, fuori dalle porte e dalle Statistiche, con «extra banca» scritto |
| R-MAPPA-15, R-MAPPA-18 | «Rifai» e «Allena» aprono Scegli tu già compilato; numero e lista come oggi |
| R-RIF-19…22 (T-12) | le superfici: Home, Esame, Allenati, Carteggio e le sette preparazioni (Allenamento consigliato, Scegli tu, la Simulazione d'esame del Carteggio, Esercizi consigliati, Scegli tu sulla carta, Che tecnica serve?, Segnali); Esame conta fra le superfici con «Inizia»: l'avviso una volta accanto a Inizia, in Esame come in ogni preparazione. R-RIF-21 non lo cerca più nelle sezioni Allenati, Carteggio e Statistiche. R-RIF-19 nella sezione Carteggio: l'azione principale, e la sola piena, è «Prepara la simulazione»; «Esercizi consigliati» e «Scegli tu» hanno il fondo di contorno |
| R-RIF-20 | in Esame «Inizia la prova» nel primo schermo a 375×667, prima di «Che cosa stai preparando?» nell'ordine del documento; il `details` resta chiuso, e il suo sommario dice la scelta o «Non l'hai detto». Nel Carteggio «Prepara la simulazione» nel primo schermo a 375×667, dopo il testo di R-UX-03 e prima delle altre porte |
| R-RIF-07, R-RIF-09, R-RIF-28 (T-07, T-13:distanze) | la barra a cinque voci a 320 e 375 px: nessun testo tagliato o fuori dallo schermo, 8 px fra le voci, bersagli da 44 px |

La specifica §7.9 (Esame) si riscrive con B-4a: lo scopo diventa «la prova dei
quiz come all'esame»; le prove nell'ordine in cui si sostengono restano dette
in «Com'è fatto l'esame», con la simulazione del carteggio nel Carteggio. Il
§7.3 della specifica (Carteggio) prende la Simulazione d'esame come prima porta.

| Nasce | Che cosa dice | Controllo proposto |
|---|---|---|
| R-ESAME-01 | Esame ha un selettore solo, «Aggiungi le {n} domande di vela», con {n} da `meta.prove.vela.n`. Il suo stato di partenza è `velaDiPartenza(scelteConfermate())`: acceso con «Anche vela», spento con «Solo motore» e senza scelte. Chi studia lo cambia sempre; toccarlo non scrive le scelte; il valore toccato resta per la pagina aperta, in memoria, e riparte quando le scelte cambiano. Acceso apre «Base e vela», spento il quiz base. Senza account le scelte sono della pagina, con l'account quelle del server solo se dichiara i due campi | banco del client, N-01:scelte esteso: per ogni combinazione delle due scelte e senza scelte, Esame dalla barra e dalla Home, lo stato letto da `aria-checked`, la lista che Inizia apre; un tocco che resta tornando a Esame; un cambio di scelte che lo fa ripartire; nessuno storage. Rotture: il selettore che ignora le scelte; quello che guarda il conseguimento; il tocco che scrive le scelte; lo stato nell'indirizzo; il «5» scritto a mano |
| R-PORTE-01 | l'Allenamento consigliato dice la fase e, per ogni domanda, il perché, da una sola `allenati()`; senza account dice che vede solo la pagina aperta, senza un secondo avviso «senza account» | banco dei quiz, e N-01 per il testo |
| R-PORTE-02 | in Scegli tu il numero accanto a ogni «cosa» è quello della lista che apre, senza tetto; i tre stati coincidono con `contaStati()` | banco dei quiz |
| R-PORTE-03 | Scegli tu già compilato da Statistiche apre la stessa lista di «Rifai» e «Allena» di oggi, su ogni riga della banca vera | banco della mappa |
| R-PORTE-04 | Esercizi consigliati è `giroTecnicheDaRivedere()`; Scegli tu sulla carta è `sceltaCarteggio()`, e con «Mai fatti, tutto il foglio» è il tappeto | banco del Carteggio |
| R-PORTE-05 | le porte di prima hanno un posto: §7.7 | `test_interfaccia.py::test_porte_di_prima` |
| R-ACC-87 | un pulsante nell'intestazione, un modulo, «Continua» nell'ordine dell'origine; dopo un `401` si offre di creare l'account e non lo si crea da solo; nessun account senza un tocco su un pulsante che lo dice, con le condizioni visibili | banco del client, un gruppo nuovo |
| R-ACC-88 | il ritorno del modulo nomina l'origine vera: mai «Torna al riepilogo» senza un riepilogo | banco del client |

### 7.6 I 108 tragitti di N-01

Le persone Z, F e R condividono le porte: un compito ha lo stesso percorso per
le tre, e cambia per stato solo dove lo dice la tabella. Quindi i 108 ID
cambiano in dodici righe. «=» vuol dire «come oggi».

| Compito | Domani, dalla Home | Tocchi alla prima domanda (oggi → domani) | Ritorno domani |
|---|---|---|---|
| 01 Simulare il quiz base | Home → Simula il quiz base → (Esame, il selettore nel suo stato di partenza) → Inizia la prova | 2 → 2 | Home; da Esame → Esame |
| 02 Quiz su un argomento | Home → Allenati → Meteorologia → (Scegli tu, Dove = Meteorologia) → Inizia | 3 → 3 (la via A di oggi, 4, esce: «Scegli un argomento» non è più un passaggio) | Allenati, con tema, scorrimento e fuoco |
| 03 Giro delle tecniche | Home → Carteggio → Esercizi consigliati → Inizia | 4 → **3** | Carteggio, porta Esercizi consigliati |
| 04 A tappeto | Home → Carteggio → Scegli tu → «Mai fatti» → Inizia | 5 → **4** | Carteggio, porta Scegli tu |
| 05 Prova di carteggio | Home → Carteggio → Prepara la simulazione → Inizia | 3 → 3 (oggi da Esame → Prova di carteggio) | Carteggio, porta Simulazione d'esame |
| 06 Segnali | Home → Allenati → Gioca ai Segnali → Inizia | 3 → 3 (oggi dal segmento Segnali) | Allenati, riquadro Segnali |
| 07 Registrarsi dal risultato | H0, H1: … → Risultato → «Crea un account e salva» → modulo unico (Conserva le risposte) → AC; HA: = | H0, H1: 44 al modulo, =; successo = | = |
| 08 Registrarsi dalla Home | H0: Accedi → modulo unico → «Continua» → `401` → «Crea l'account con questi dati»; H1: «Conserva le risposte» → modulo unico → «Continua»; HA: = | H0: 2 → **1** al modulo, totale 7 → 7; H1: =; HA: = | = |
| 09 Privacy | = | = | = |
| 10 Condizioni | = | = | = |
| 11 Tornare indietro | Home → Allenati con 10 domande → (Allenamento consigliato, Quante = 10) → Inizia → una risposta → Termina → risultato parziale → ritorno | 2 → 2 | la porta effettiva: Home, Allenati, Carteggio, Esame |
| 12 Trovare i progressi | Home → Statistiche → … → Home | 1 → 1 | Home |

**Che cosa cambia per tutti:**
- i nomi d'arrivo: Statistiche al posto di Progressi, Carteggio al posto di
  Allenati · Carteggio, Esame come preparazione invece che come elenco;
- gli agganci che il banco clicca: `data-porta`, i cinque link della barra, il
  selettore di Esame;
- le porte di ritorno.

**Che cosa cambia nei conti:**
- 03 e 04 un tocco in meno: il Carteggio è nella barra, e le preparazioni della
  carta non passano più da «Esercizi su carta»;
- 05 uguale, da un'altra sezione;
- 08 in H0 un tocco in meno al modulo e uno in più dopo, perché l'accesso viene
  prima.

**Le porte secondarie** del §9 del ridisegno:
- Progressi → tema → Rifai diventa Statistiche → tema → Rifai → (Scegli tu) →
  Inizia, gli stessi tocchi;
- i segnalibri: Home → Allenati → «Segnate · N» → Inizia, tre invece di quattro;
- la ricerca: Home → Allenati → Cerca → risultato → Inizia, quattro invece di
  cinque;
- la simulazione dalla barra: Esame → Inizia, due da qualunque sezione, invece
  di Esame → Simula il quiz base → Inizia, tre.

**H0, il compito 11.** Oggi «Allenati con 10 domande» apre `preparaBreve()`, una
`estraiNuoviPrima()` a dieci; domani apre `allenati({ n: 10 })`, che in H0
esplora con `screening()` su più voci. Le dieci domande non sono le stesse, e il
banco non deve pretendere quelle di prima: pretende che siano quelle di
`allenati()`.

**Il compito 01 con «Anche vela».** N-01 oggi fa il compito senza scelte; con le
scelte dette il selettore parte acceso e Inizia apre «Base e vela». Il tragitto
non cambia nei tocchi; R-ESAME-01 lo prova a parte, così N-01 resta un conto di
tocchi e non diventa una seconda prova del selettore.

### 7.7 R-NAV-01 si estende prima che le porte di prima escano

Il 9 settembre «Che tecnica serve?» ha perso l'ingresso senza che niente se ne
accorgesse. Qui escono otto porte dei quiz, tre segmenti e quattro porte di
Esame: il rischio è lo stesso, moltiplicato.

**Il controllo, `test_porte_di_prima` (R-PORTE-05)**, nel banco del client, in
Chrome, sulla pagina del regime «porte». Una tabella **del test** — non della
pagina, che la riscriverebbe insieme alle porte — dice, per ognuna delle porte
di prima, dove deve arrivare e con che cosa:
- le otto porte del §4.5;
- «Simula la prova»;
- i tre segmenti;
- le quattro prove di Esame;
- Progressi, con i suoi «Rifai» e «Allena».

| Porta di prima | Arrivo atteso, guardato |
|---|---|
| Allenamento consigliato | preparazione Allenamento consigliato, Quante = 25, una fase scritta |
| Allenati con 10 domande | preparazione Allenamento consigliato, Quante = 10 |
| Un giro tra gli argomenti | preparazione Allenamento consigliato, fase «esplora» a pagina vuota |
| Ripassa gli errori | preparazione Scegli tu, «Da rifare» |
| Scegli un argomento (Meteorologia) | preparazione Scegli tu, Dove = Meteorologia |
| Solo mai fatte | preparazione Scegli tu, «Mai viste» |
| Solo con figura | preparazione Scegli tu, il filtro acceso, il conteggio dei quesiti con figura |
| I miei segnalibri | preparazione Scegli tu, «Segnate» |
| Rifai, Allena | preparazione Scegli tu, già compilata con la riga |
| Cerca per numero | la casella in Allenati, e il risultato con «Inizia» |
| Giro delle tecniche, A tappeto, Che tecnica serve? | le preparazioni del §5 |
| Prova di carteggio (da Esame e da Allenati → Carteggio) | Carteggio, preparazione «Simulazione d'esame» |
| Simula il quiz base, Simula la prova | Esame, selettore spento a pagina vuota |
| Quiz base e vela | Esame, con il selettore che si accende e il conteggio «poi quiz vela: 5» |
| Simula il quiz vela | Esame, con la riga del §6.1 che dice dove si allena la sola vela (Allenati → Scegli tu, Quiz vela) |
| Segnali, le quattro modalità | la preparazione dei Segnali, da Allenati |
| Allenati · Quiz, Allenati · Carteggio, Allenati · Segnali, Esame, Progressi (indirizzi) | Allenati, Carteggio, Allenati con i Segnali, Esame, Statistiche, con l'indirizzo canonico |

Ogni riga è un tragitto: dalla Home, con i tocchi veri, fino alla preparazione,
dove il banco legge il titolo e la configurazione nel testo che si vede.
Provato al contrario sulla pagina di riferimento, con quattro rotture rosse
ognuna per il suo motivo:
- una toglie la scorciatoia «Segnate»;
- una porta a Scegli tu con «Tutte» invece di «Da rifare»;
- una toglie «Che tecnica serve?» dal Carteggio;
- una lascia la prova di carteggio soltanto in Esame.

**Perché prima.** Il controllo nasce con B-4a per le righe del menu (segmenti,
prove di Esame, indirizzi) e con B-4b per quelle delle porte, e gira sulla pagina
di riferimento. Sulla pagina vera, ancora nel regime «ridisegno», le stesse righe
lette con le porte di oggi sono verdi, e B-4 lo misura: la tabella è giusta anche
per la pagina che c'è. Solo dopo B-5a e B-5b tolgono le porte, e il controllo
pretende i posti nuovi.

### 7.8 B-4 e B-5 in due sessioni ciascuno: dove passa il taglio

Il taglio passa fra **il menu** e **le porte**, come nella stesura di P-107. Col
menu nuovo Esame e il Carteggio stanno dalla parte del menu, perché la loro forma
cambia con le sezioni e non con le porte.

- **B-4a, il menu, Esame e l'account.**
  - `tests/regime_pagina.py` con le due liste.
  - `tests/ridisegno.mjs` (navigazione, alias compresi quelli della stesura di
    P-107, barra a cinque voci, porta `/app`, `velaDiPartenza`) e la sua pagina
    di riferimento.
  - Nel banco del client, la pagina di riferimento con:
    - le cinque viste;
    - Esame come preparazione con il selettore;
    - la Simulazione d'esame come prima porta del Carteggio, con il pulsante
      pieno;
    - il modulo unico.
  - N-01 per i compiti 01, 05, 07, 08, 09, 10 e 12.
  - R-ESAME-01, con N-01:scelte esteso.
  - Il gruppo nuovo di R-ACC-87/88, e C-04, C-05, C-08 e C-20, che oggi
    cliccano «Crea un account».
  - T-12 sulle superfici nuove, con «Prepara la simulazione» come azione
    principale del Carteggio; T-07 e T-13:distanze sulla barra a cinque voci.
  - Le righe del menu di `test_porte_di_prima`.
  - La specifica: §5, §6, §7.9, e le righe R-NAV-01, 03, 06, 09, 10, 12,
    R-ACC-02, 03, 41, 55, 75, 76, R-UX-01, R-UX-03 (per la prova), R-RIF-19…22.

  Le porte dei quiz e della carta, nella pagina di riferimento, restano quelle
  di oggi, spostate sotto Allenati e sotto il Carteggio.
- **B-4b, le porte.**
  - `tests/quiz_porte.mjs` al posto di `tests/quiz_intenzioni.mjs`.
  - `tests/ciclo_carteggio.mjs` con Esercizi consigliati e Scegli tu.
  - `tests/mappa_progressi.mjs` per R-PORTE-03.
  - N-01 per i compiti 02, 03, 04, 06 e 11.
  - Le righe delle porte di `test_porte_di_prima`.
  - Le righe R-NAV-04, 05, 07, 11, R-SEL-17, R-MAPPA-15, 18 e le R-PORTE.

  Il motore non manca più: `sceltaCarteggio()` è fusa (P-110).

**B-5 in due sessioni anche lui** (decisione 13, presa): B-5a il menu, Esame e
l'account; B-5b le porte; il rilascio v0.37.0 solo dopo B-5b. Fra le due la
pagina è nel regime «porte» con le porte di oggi, e i controlli di B-4b sono
rossi e dichiarati in `docs/eccezioni-interfaccia.md`, «Lo chiude B-5b».

**Che cosa vede chi studia fra B-5a e B-5b**, se la regia non rilascia in mezzo
(e non deve: un rilascio solo, dopo B-5b):
- il menu nuovo ed Esame col selettore;
- in Allenati le cinque intenzioni di oggi senza segmenti, con i Segnali in un
  riquadro;
- nel Carteggio le tre porte di oggi.

È uno stato di `main`, non del sito pubblicato.

### 7.9 Nota di P-113 (B-4a), 7 dicembre 2026: che cosa ha retto alla misura

**I punti del contratto misurati, e reggono.**
- **La barra a 320 px (decisione 17).** Nella pagina di riferimento del client
  le cinque parole, in Manrope a 12 px e peso 700, colonne larghe quanto la
  parola con un minimo di 44 px: a 320 px vanno da 12 a 308 px, con 9,9 px fra
  l'una e l'altra («Statistiche» 242,7–308,0); a 375 px 23,7 px. Con cinque
  colonne uguali gli spazi scendono a 0, e T-13:distanze è rosso; con le voci a
  80 px la pagina sborda a 320 e T-07 è rosso. La barra della pagina di
  riferimento imita quella vera del telefono (fissa in basso); la pagina vera
  la misurerà con B-5a.
- **I tocchi del §7.6.** I compiti 01, 05, 07, 08, 09, 10 e 12, nei tre stati,
  arrivano con i tocchi del contratto: 42 verifiche verdi.
- **Gli alias del §2.3**, compresi quelli della stesura di P-107: 18 righe nel
  banco del ridisegno, verdi sulla pagina `tests/pagina-porte.html`.
- **Le righe del menu del §7.7 sulla pagina vera**, con le porte di oggi: 11
  verdi su 11. La tabella è giusta anche per la pagina che c'è.

**Un punto del contratto che non c'è, da decidere.** La riga «Simula il quiz
vela» del §7.7 vuole Esame «con la riga del §6.1 che dice dove si allena la sola
vela», ma il §6.1 quella riga non la elenca. La pagina di riferimento ha una
frase provvisoria — «La sola vela, senza il quiz base, si allena in Allenati,
con i quiz vela.» —, e M-01 la cerca per significato (un paragrafo visibile di
Esame che dice «sola vela» e «Allenati»), non parola per parola. Il testo, e il
suo posto nel §6.1, sono dell'autore.

**Gli agganci che il banco legge, oltre a quelli del §7.1.** Il selettore è il
solo `role="switch"` di `#v-esame`, letto da `aria-checked`; Inizia è
`#esame-start`; la riga verso il Carteggio è un link di `#v-esame` con
`href="/?sezione=carteggio"`; la Simulazione d'esame è `#v-carteggio
[data-cporta="prova"]`, con `#c-start` nella sua preparazione; «Simula il quiz
base» della Home si trova per testo in `#v-home`, e per T-12 è `[data-sim-home]`;
la fase vela dopo il quiz base è `[data-fase]`, come oggi. B-5a li tiene, o li
cambia insieme ai controlli.

**I gruppi del client che sulla pagina «porte» non passano ancora**, misurato
facendoli girare tutti (665 verifiche, 27 rosse): C-01 e C-02 (entrano nella
simulazione da Quiz → «Simula la prova»), P-01 e T-16 (la stessa strada),
N-01:documento, cronologia, indirizzi, invito, registrazione, stati, gesti e
ricerca (i segmenti, Progressi e le porte del ridisegno), T-13:home (la Home
della pagina di riferimento ha 111 parole nel primo schermo con la barra in
basso; la pagina vera ne ha 62) e T-15:fuoco. Sono lavoro di B-4b e B-5a, e B-4a
non li fa girare sulla pagina «porte».

### 7.10 Nota di P-114 (B-4b), 7 dicembre 2026: le due porte, misurate

**I due conti del §7.2 reggono.** Sulla banca vera, con uno storico sintetico
che mette in ogni tema e ogni voce tutti e cinque gli stati:
- «Mai viste», «Da rifare» e «Da confermare» di Scegli tu, cioè la lunghezza delle
  tre selezioni senza tetto, coincidono con `contaStati()` — mai visti, deboli,
  incerti — su 55 aggregati su 55: gli otto temi, le 44 voci della base e le tre
  della vela;
- Scegli tu da «Rifai», con il `filtro` della riga, apre la lista e il numero di
  `rifai` di `quadro()` su 55 righe su 55.

Il motore ha ragione per costruzione, e qui non ha dovuto: le due fonti dicono
la stessa cosa. Il conto non copre «Solo con figura»: `contaStati()` non accetta
`soloFigura`, quindi con il filtro acceso i tre numeri vengono soltanto dalle
selezioni, senza un secondo conto del motore con cui confrontarli. Se l'autore lo
vuole, serve un'opzione di `contaStati()`, nel motore.

**Due punti del contratto che non reggono, per l'autore.**
- **Il `mode` della carta (§7.4).** Il §7.4 scrive per le righe della carta
  `'giro'`, `'tappeto'` e `'scelta'`. La bozza del motore conosce solo
  `BOZZA_CARTEGGIO.modi` = `['simulazione', 'giro-tecniche', 'tappeto']`:
  `nuovaBozza()` con `'giro'` o `'scelta'` lancia «modalità sconosciuta». Il banco
  del Carteggio pretende `'giro-tecniche'` per le Esercizi consigliati — il
  §5.2 dice «com'è» — e `'tappeto'` per «Mai fatti» su tutto il foglio; per
  Scegli tu con un filtro pretende il `modo` `'scelta'` nella preparazione, e
  diceva che l'avvio si fermava su `nuovaBozza` invece di tacerlo. Le strade
  erano `'scelta'` fra i modi della bozza, oppure il `mode` di Scegli tu sempre
  `'tappeto'`, che pero' mente quando c'è un filtro o «Da rivedere».
  **Deciso il 7 dicembre (decisione 21), e nel motore da P-115 (8 dicembre):**
  `BOZZA_CARTEGGIO.modi` = `['simulazione', 'giro-tecniche', 'tappeto',
  'scelta']`. La verifica del banco è diventata rossa apposta ed è stata girata:
  ora il banco pretende che l'avvio di Scegli tu con un filtro parta con la lista
  della preparazione, il modo `'scelta'` e un'identità nuova, come il tappeto, e
  ne fa la conclusione — le righe di `concludiBozza()` con `mode: 'scelta'`,
  senza riga di prova — e il riepilogo, un'attività sola, registrata, senza
  esito.
- **«Allena» dalle Statistiche (§4.4).** La tabella scrive «Tutte» e 20. Oggi
  «Allena» (R-MAPPA-18) è una `coda()` con il filtro della riga e venti quesiti,
  che mette prima i mai visti: è «Mai viste · 20» su 52 righe su 52, mentre
  «Tutte · 20» — `daAllenare()`, che mette prima gli errori aperti — cambia la
  lista su 16 righe. La pagina di riferimento compila «Mai viste», perché il
  contratto che resta è R-MAPPA-18, «numero e lista come oggi»; se l'autore
  vuole «Tutte», cambia R-MAPPA-18 e lo si dice.

**Un raccordo in più.** «Rifai» e «Allena» compilano Scegli tu con
`sceltaDaRiga(riga, azione)`, che il §7.2 non nomina: dal `filtro` della riga
alla configurazione, con l'origine «da Statistiche». È la sola cosa nuova che la
pagina dichiara; B-5b la tiene o la sostituisce con il banco della mappa.

**Il primo schermo (R-RIF-22), misurato sulla pagina di riferimento del client a
375×812.** Allenati con le due porte e i temi aveva 5 bersagli (tre temi nel
primo schermo), Scegli tu 8 (Inizia, banca, cinque «Che cosa»), l'Allenamento
consigliato 5 (Inizia, banca, Quante). Nessuna porta e nessuna scelta è stata
tolta: i temi sono righe con le domande che portano nella prova, e nel primo
schermo ne stanno due; nelle due preparazioni l'avvio — titolo, testo, conteggio,
avviso, Inizia — occupa il primo schermo, e le scelte scorrono sotto. È una
proposta di disegno per B-5a e B-5b, non un vincolo nuovo.

**Il banco del client sulla pagina «porte».** I dodici compiti di N-01 nei tre
stati, con i tocchi del §7.6: 72 verifiche verdi; 03 e 04 un tocco in meno,
e in H0 il compito 11 trova nel runner la prima domanda e il suo perché di
`allenati({ n: 10 })` per un seme della pagina. Le tredici righe delle porte di
M-01 arrivano al posto nuovo, e sulla pagina vera, lette con le porte di oggi,
sono verdi. T-12 sulle quattro preparazioni nuove e su Allenati, verde. Dei
gruppi che il §7.9 dava rossi, diventano verdi quelli che passano dalle porte:
C-01 (l'argomento da Scegli tu, la simulazione da Esame), C-02, T-16, il secondo
posto dell'invito e la ricerca di N-01, e P-01:avvio, senza, visto e conti.
Restano rossi, e sono di B-5a:
- N-01:documento e N-01:indirizzi, che cercano Progressi e i segmenti di
  Allenati del ridisegno;
- N-01:cronologia, in una parte: Indietro durante la simulazione, aperta dalla
  strada del ridisegno;
- N-01:registrazione, che dalla Home arriva al modulo unico e non a «salvate»
  con il flusso che il banco conosce;
- N-01:stati e N-01:gesti, che leggono i cinque stati e i tag di prima in
  Progressi con l'account;
- T-13:home (111 parole nel primo schermo della Home della pagina di
  riferimento, tetto 78) e T-15:fuoco (il primo fuoco dopo la testata), che sono
  della Home;
- P-01:prima, che nel giro fatto da solo si ferma sul limite delle registrazioni
  del server (un `429`), cioè sul banco e non sulla pagina.

**Le difese tolte a mano, una alla volta.** Sotto Node: senza il controllo
«solo dentro i raccordi» la rottura di `E.allenati()` chiesta fuori passa verde;
senza il confronto della lista con il motore, il tappeto fuori dall'ordine del
foglio passa verde; confrontato sul solo numero, «Allena» con «Tutte · 20» passa
verde. Si coprono a vicenda, e toglierne una sola non fa passare niente: il
tetto (il controllo dei parametri e quello dei cinque numeri), Inizia che non
rilegge (la risposta altrove, la lettura incompleta a Inizia, il conto delle
chiamate), le Esercizi consigliati con `giroTecniche()` (la spia, i campi dal
motore, lo storico da rivedere), «Segnate» filtrata per tema (il caso con un tema
e i cinque numeri degli altri casi). In Chrome: senza il controllo di
`allenati({ n: 10 })` nel compito 11, «Allenati con 10 domande» che apre ancora il
breve passa verde; senza «Da rifare» letto come scelto nella riga «Ripassa gli
errori» di M-01, la rottura che apre «Tutte» resta rossa soltanto per la riga dei
segnalibri, e non nomina la sua.

**Una misura del banco, corretta prima del commit.** Il primo giro intero
dell'interfaccia è stato rosso sul compito 11 in H0, e i giri da soli no: nel
giro intero il compito 11 viene dopo gli altri dieci nella stessa pagina, che ha
già le loro risposte, mentre il banco ricalcola `allenati({ n: 10 })` a storico
vuoto. Nel regime «porte» il compito 11 parte ora da una pagina sua.

### 7.11 Nota di P-116 (B-5a), 10 dicembre 2026: la pagina c'è, e la tabella non sa dichiarare i rossi

**La pagina, nel worktree di P-116 e non committata.** `site/index.html` è nel
regime «porte»:
- `VISTE_RIDISEGNO` con le cinque viste, `navigazioneSito()` e la tabella degli
  alias presi dalla pagina di riferimento, `velaDiPartenza()`;
- la barra a cinque link, larghe quanto la parola: a 320 px da 12 a 308 px, 10 px
  fra le voci;
- Esame col selettore, Inizia, l'avviso, la riga sulla sola vela e il link al
  Carteggio; il Carteggio come sezione, con la Simulazione d'esame per prima;
- Allenati senza segmenti, con i Segnali in un riquadro;
- il modulo unico, Statistiche al posto di Progressi, la Home del §2.5;
- `site/app.html` verso `/?sezione=allenati`.

Le porte dei quiz e della carta sono quelle di oggi. In Chrome nessun errore
JavaScript su `/`, sulle cinque sezioni, sugli alias di ieri e su `/app`. Il
banco sotto Node del regime «porte» (`tests/ridisegno.mjs`) è verde sulla pagina
vera, 219 verifiche su 219. Le schermate prima e dopo sono in
`docs/collaudo-b5a/`.

**La misura.** Interfaccia **231 rossi su 6.653**, con la 8620 guardata libera
per 90 s. Motore 239/243, server 89/89, specifica 1.206 verdi; dati 267 su 268.
Nessuno dei rossi è della pagina. Il primo giro ne aveva 236: tre della struttura
statica di Esame, perché il banco ritaglia una sezione fino a un `</section>` a
inizio riga, e due di F-01, una frase cambiata. Corretti nella pagina.

**Perché la sessione si è fermata.** Il §7.8 dice «fra le due la pagina è nel
regime «porte» con le porte di oggi, e i controlli di B-4b sono rossi e
dichiarati in `docs/eccezioni-interfaccia.md`, «Lo chiude B-5b»». La tabella
«Difetti aperti dichiarati» però si legge solo per `scala-css`, `C-19:*`,
`C-20`, `C-21`, `C-22` e `T-*` (`difetti_dichiarati()` e i suoi lettori in
`tests/test_interfaccia.py`). Nessun altro gruppo la guarda. I rossi sono di tre
famiglie.

1. **Le porte di B-5b: 204 rossi, attesi e non dichiarabili.**
   - Il banco delle due porte: 13. La pagina non dichiara `PORTE`, `COSE` e i
     quattro raccordi del §7.2.
   - Il banco della carta nel regime «porte»: 41.
   - Le Statistiche «porte»: 3, `preparaScelta()` e `sceltaDaRiga()`.
   - Le dieci righe delle porte di M-01.
   - I compiti 02, 03 e 04 di N-01 nei tre stati, e l'11 in H0: 20.
   - C-01 «Quiz per argomento», che cerca `[data-porta="scegli"]`: 3.

   T-12 (14) e T-13 (11) hanno il prefisso `T-` e si potrebbero dichiarare per
   nome, ma non una verifica alla volta. Il banco cerca le preparazioni nuove,
   si ferma su «la preparazione dell'Allenamento consigliato non si apre…» e fa
   rosse *tutte* le verifiche di T-12 e T-13. Fra queste ci sono quelle della
   Home, di Esame e del Carteggio, che sono di B-5a. A queste si aggiunge la
   verifica di gruppo «T-13 misura le superfici richieste senza intoppi», 89
   rossi, una per prova del banco, che è del gruppo `banco` e non si dichiara.
   Dichiarare T-12 e T-13 per intero spegnerebbe la misura delle superfici che
   B-5a cambia.

   Misurate a mano, al posto di T-12 e T-13:
   - la Home H0 a 375 × 812 ha 60 parole nel primo schermo, prima e dopo;
   - in Esame, a 375 × 667, «Inizia la prova» finisce a 593 px, sopra la barra
     (597), e nel primo schermo ci sono due bersagli;
   - al computer il primo fuoco dopo la testata è «Simula il quiz base».
2. **Controlli statici rimasti al ridisegno: 10 rossi, più 1 dei dati.** B-4a
   non li ha portati, e girano solo sulla pagina vera:
   - `test_viste_dichiarate` (`VISTE_NUOVE`, quattro viste con `v-progressi`);
   - `test_ogni_vista_ha_una_porta` (`#v-progressi`, `ALIAS_VISTE`);
   - `test_voci_barra`: `INDIRIZZI_SEZIONI` con quattro voci, «la barra ha le
     quattro voci», i tre segmenti.

   In `tests/test_dati.py`, `test_indirizzi` chiama `regime_pagina.e_porta()`
   senza il regime del canonico. Pretende quindi `/?sezione=allenati&segmento=quiz`,
   mentre `test_porta_app` e il §2.3 vogliono `/?sezione=allenati`. Basta passare
   `canonico['regime']`.
3. **Parti del banco del client rimaste al ridisegno: 17 rossi.** Il §7.10 le
   dava «di B-5a», ma il rosso è nel banco, non nella pagina:
   - N-01:documento cerca `#barra [data-v="progressi"]`.
   - N-01:indirizzi, 7 rossi. Pretende che `/?sezione=allenati&segmento=carteggio`
     e `/?sezione=progressi` restino nell'indirizzo, e che `/app` porti a
     `segmento=quiz`; il §2.3 vuole l'indirizzo canonico. Cerca anche
     «Questa attività non è disponibile qui.» su un indirizzo del ridisegno.
   - N-01:cronologia apre la simulazione dalla strada del ridisegno.
   - N-01:registrazione arriva al modulo unico con il flusso di prima.
   - N-01:stati e N-01:gesti leggono Progressi con l'account.
   - T-15:fuoco riconosce l'azione principale della Home da
     `#v-home [data-modo="sim"][data-prova="base"]`, il selettore del ridisegno.
     Il contratto e la pagina di riferimento usano `[data-sim-home]`, e il primo
     fuoco dopo la testata è proprio «Simula il quiz base».

**Un punto del contratto contro la misura.** In Esame, con la vela accesa, la
riga del §6.1 («Dopo il quiz base, il quiz vela: …», due righe) e, con una
scelta, «Acceso perché…» spingono «Inizia la prova» a 666 px a 375 × 667, sotto
la barra (597). A 375 × 812 sta a 666, sopra la barra (742). I testi sono quelli
del §6.1. Per farlo stare servirebbe accorciare la riga, o togliere il conteggio
quando la riga c'è: è una scelta per l'autore. T-12:esame misura solo lo stato di
partenza senza scelte, che sta nel primo schermo.
[Schermata a 375 × 812](collaudo-b5a/dopo-esame-vela-acceso-375x812.png).

**E una parola.** La frase dell'invito senza account dice ancora «vedere i
Progressi». F-01 ammette quella frase solo così, e così la scrive la pagina di
riferimento. Ovunque altrove la pagina dice Statistiche.

**Le strade, per la regia.**
- **(a)** Una sessione di test porta le famiglie 2 e 3 al regime «porte». Poi
  rende dichiarabili le porte di B-5b: una riga per verifica, «Lo chiude B-5b»,
  per quiz_porte, la carta, le Statistiche, M-01, N-01 e C-01. T-12 e T-13
  saltano la sola superficie che non si apre, invece di fermarsi. Dopo, B-5a si
  chiude con questa pagina.
- **(b)** B-5a e B-5b in un commit solo, così le porte ci sono e la famiglia 1
  non è più rossa. Restano le famiglie 2 e 3, che sono comunque di una sessione
  di test.
- **(c)** Committare ora la pagina sul ramo, con i rossi detti, e fonderla dopo
  (a).

---

### 7.12 Nota di P-117, 10 dicembre 2026: i controlli portati al menu nuovo, e le porte di B-5b dichiarabili

*Segue il §7.11, la nota di P-116 sul suo ramo (`claude/p116-menu-pagina-625404`).*

**La misura di partenza**, sulla copia di `site/` presa dal ramo di P-116 (`git
archive`, mai il suo worktree), con il banco di `main`: **231 rossi su 6.653**,
gli stessi di P-116. Le tre famiglie del §7.11 tornano: 204 delle porte di B-5b
(13 del banco delle due porte, 3 delle Statistiche, 41 della carta, 10 di M-01,
20 dei tragitti, 3 di C-01, 14 di T-12, 11 di T-13 e 89 della verifica di gruppo
«T-13 misura le superfici richieste senza intoppi», una per prova), 10 statici
rimasti al ridisegno, e 17 parti del banco del client (16 di N-01 e T-15:fuoco).
In più il rosso di `test_indirizzi` nei dati.

**Che cosa e' cambiato.**
- *Famiglia 2.* `test_viste_dichiarate`, `test_ogni_vista_ha_una_porta` e
  `test_voci_barra` leggono il regime della pagina: nel regime «porte» le cinque
  sezioni, gli alias del §2.3 (`ALIAS_PORTE`) e nessuna vista di ieri, `#v-progressi`
  compresa; la barra a cinque link con gli `href` del §2.1, senza segmenti. Nel
  ridisegno restano come sono. `test_indirizzi` passa il regime del canonico a
  `e_porta()`. Provati sulle due pagine di riferimento «porte» e su otto rotture.
- *Famiglia 3.* N-01:documento, indirizzi, cronologia, registrazione, stati e gesti
  hanno il ramo «porte» — la barra a cinque voci, l'indirizzo canonico per gli
  indirizzi di ieri, `/app` → `/?sezione=allenati`, la simulazione da Esame, il
  modulo unico, le Statistiche —, e T-15:fuoco riconosce la principale della Home
  da `[data-sim-home]`. Girano anche sulla pagina di riferimento «porte»
  (`test_porte_tragitti_del_ridisegno`) e su sette rotture. Verdi sulla copia di
  P-116: 85 verifiche su 85.
- *T-12 e T-13 per superficie.* Ogni superficie ha la sua verifica in
  `T-12:superfici` e `T-13:superfici` («T-12 apre e misura …»), con il suo taglio;
  una preparazione che non si apre e' rossa da sola, e la Home, Esame e il Carteggio
  restano misurati. La verifica di gruppo di T-13 non c'e' piu'.
- *La tabella.* «Difetti aperti dichiarati» si legge anche per `quiz-porte:<gruppo>`,
  `carteggio-porte:<gruppo>`, `statistiche-porte`, `M-01`, `N-01:tragitti-H0/H1/HA`,
  `C-01`, e per le superfici di B-5b di T-12 e T-13, con la regola di sempre e il
  **taglio**: una riga sul menu, su Esame o sull'account non spegne niente, e una
  «Lo chiude B-5b» su una verifica che B-5b non tocca nemmeno (`esame_dichiarati()`,
  R-DICH-01 e 02). I nomi delle verifiche dei tragitti non cambiano piu' con l'esito.
  Una riga «Lo chiude B-5b» su `T-12:superfici` o `T-13:superfici` si prova sulla
  pagina di riferimento «porte», dove la superficie si apre ed e' verde, e su due
  rotture sue: «le preparazioni delle due porte non si aprono» e «Allenati senza la
  porta dell'Allenamento consigliato».

**Dopo, sulla copia di P-116: 102 rossi su 6.861**, cioe' le 77 verifiche qui
sotto (alcune contate due volte, perche' la carta si registra in piu' controlli) e
tre difetti della pagina.

**Tre difetti della pagina di P-116, che l'intoppo di T-12 e T-13 nascondeva.**
Prima ogni verifica di T-12 e T-13 era rossa per «la preparazione … non si apre»,
e queste misure non si vedevano. Sono di B-5a, e non si dichiarano: li corregge
P-116 prima della merge.
- *T-13:spazi*, in Allenati a 375×812 e a 1280×800: fra `#seg-quiz` e
  `#segnali-riquadro` 0 px, mentre dentro una sezione ce ne sono 32. Il riquadro dei
  Segnali, nuovo con B-5a, non ha lo spazio di una sezione.
- *T-13:pesi*, in Esame alle due misure: `a.link-freccia` «Il carteggio, la prima
  prova…» e' in grassetto per 13 parole, il tetto e' 5.
- *T-12:primo-schermo*, a 375×667: nella preparazione della Simulazione d'esame
  `#c-start` «Inizia la prova» sta a 623–675 px su 667, sotto la piega.

**Le righe che P-116 mette in `docs/eccezioni-interfaccia.md`** («Difetti aperti
dichiarati»), una per verifica, prima della merge. Provate cosi' su una tabella
temporanea: con queste 77 righe la suite sulla copia di P-116 resta rossa soltanto
per i tre difetti qui sopra (vedi sotto, «La prova»). Il perche' si puo' riscrivere,
ma deve contenere «B-5b».

| parte | verifica | perché è ancora qui |
|---|---|---|
| quiz-porte:porte | la pagina dichiara PORTE = ['allenati', 'scegli'] | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la pagina dichiara COSE, le cinque scelte di «Che cosa» | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la porta «allenati» ha un ingresso nella pagina | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la porta «scegli» ha un ingresso nella pagina | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la pagina dichiara preparaAllenati() | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la pagina dichiara avviaAllenati() | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la pagina dichiara preparaScelta() | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la pagina dichiara avviaScelta() | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:allenati | il gruppo «allenati» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:scelta | il gruppo «scelta» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:filtri | il gruppo «filtri» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:conti | il gruppo «conti» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:raccordo | il gruppo «raccordo» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | La prova cieca: carte, motivi, condizioni, assunzione, variante, argomenti, mancanti, completamento e riprese dal motore | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | La prova «prima i mai provati»: carte, motivi, condizioni, assunzione, variante, argomenti, mancanti, completamento e riprese dal motore | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | La prova su una banca di tre esercizi: carte, motivi, condizioni, assunzione, variante, argomenti, mancanti, completamento e riprese dal motore | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | La prova su una banca senza carburante: carte, motivi, condizioni, assunzione, variante, argomenti, mancanti, completamento e riprese dal motore | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | La prova cieca con la lettura fallita: carte, motivi, condizioni, assunzione, variante, argomenti, mancanti, completamento e riprese dal motore | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Esercizi consigliati: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Esercizi consigliati con esercizi da rivedere: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Esercizi consigliati su una banca senza tecniche: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Scegli tu sulla carta, Mai fatti, tutto il foglio: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Scegli tu sulla carta, Mai fatti, a foglio finito: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Scegli tu sulla carta, le correnti, Da rivedere: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Scegli tu sulla carta, niente da rivedere: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Scegli tu sulla carta, la carta 42/D, Tutti, 8: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Scegli tu sulla carta, la tecnica «PN per rilevamenti successivi sulla stessa mira», Mai fatti, 2: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Il riconoscimento delle tecniche: carte, motivi, condizioni, assunzione, variante, argomenti, mancanti, completamento e riprese dal motore | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | il gruppo «preparazione» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:avvio | il gruppo «avvio» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:righe | il gruppo «righe» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:riepilogo | il banco: la prova ha un esito, il tappeto no, e tutti e due hanno «da rivedere» | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:riepilogo | il gruppo «riepilogo» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:riprova | il gruppo «riprova» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| statistiche-porte | la pagina dichiara preparaScelta() | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| statistiche-porte | la pagina dichiara sceltaDaRiga() | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| statistiche-porte | il gruppo ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Allenamento consigliato → la preparazione Allenamento consigliato, Quante = 25, una fase scritta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Allenati con 10 domande, dalla Home → la preparazione Allenamento consigliato, Quante = 10 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Un giro tra gli argomenti → la preparazione Allenamento consigliato, fase «esplora» a pagina vuota | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Ripassa gli errori → la preparazione Scegli tu, «Da rifare» | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Scegli un argomento (METEOROLOGIA) → la preparazione Scegli tu, Dove = METEOROLOGIA | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Solo domande mai fatte → la preparazione Scegli tu, «Mai viste» con il suo numero | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Solo quesiti con figura → la preparazione Scegli tu, il filtro acceso, 117 quesiti con figura | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | I miei segnalibri → la preparazione Scegli tu, «Segnate» | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Giro delle tecniche → la preparazione Esercizi consigliati | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | A tappeto → la preparazione Scegli tu sulla carta, con «Mai fatti» | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| C-01 | Quiz per argomento: la porta dei Quiz apre la configurazione con Inizia | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-02 · F-H0-02 · R-H0-02 (Quiz su un argomento): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-02 · F-H0-02 · R-H0-02 (Quiz su un argomento): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-03 · F-H0-03 · R-H0-03 (Giro delle tecniche): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-03 · F-H0-03 · R-H0-03 (Giro delle tecniche): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-04 · F-H0-04 · R-H0-04 (A tappeto): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-04 · F-H0-04 · R-H0-04 (A tappeto): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-11 · F-H0-11 · R-H0-11 (Tornare indietro): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-11 · F-H0-11 · R-H0-11 (Tornare indietro): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H1 | Z-H1-02 · F-H1-02 · R-H1-02 (Quiz su un argomento): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H1 | Z-H1-02 · F-H1-02 · R-H1-02 (Quiz su un argomento): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H1 | Z-H1-03 · F-H1-03 · R-H1-03 (Giro delle tecniche): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H1 | Z-H1-03 · F-H1-03 · R-H1-03 (Giro delle tecniche): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H1 | Z-H1-04 · F-H1-04 · R-H1-04 (A tappeto): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H1 | Z-H1-04 · F-H1-04 · R-H1-04 (A tappeto): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-HA | Z-HA-02 · F-HA-02 · R-HA-02 (Quiz su un argomento): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-HA | Z-HA-02 · F-HA-02 · R-HA-02 (Quiz su un argomento): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-HA | Z-HA-03 · F-HA-03 · R-HA-03 (Giro delle tecniche): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-HA | Z-HA-03 · F-HA-03 · R-HA-03 (Giro delle tecniche): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-HA | Z-HA-04 · F-HA-04 · R-HA-04 (A tappeto): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-HA | Z-HA-04 · F-HA-04 · R-HA-04 (A tappeto): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-13:superfici | T-13 apre e misura la preparazione dell'Allenamento consigliato | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-13:superfici | T-13 apre e misura la preparazione di Scegli tu | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-13:superfici | T-13 apre e misura la preparazione delle Esercizi consigliati | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-13:superfici | T-13 apre e misura la preparazione di Scegli tu sulla carta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-12:superfici | T-12 apre e misura Allenati | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-12:superfici | T-12 apre e misura la preparazione dell'Allenamento consigliato | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-12:superfici | T-12 apre e misura la preparazione di Scegli tu | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-12:superfici | T-12 apre e misura la preparazione delle Esercizi consigliati | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-12:superfici | T-12 apre e misura la preparazione di Scegli tu sulla carta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |

**La prova.** Con le 77 righe in una copia temporanea di
`docs/eccezioni-interfaccia.md`, rimessa com'era subito dopo, la suite
dell'interfaccia sulla copia di P-116 fa **3 rossi su 7.100**: i tre difetti della
pagina qui sopra, e nient'altro. Il file in questo ramo non e' stato toccato.

**Per la regia, alla merge di B-5a.** La pagina vera nel regime «porte» esegue
ancora i gruppi del client di sempre, con M-01, ma non C-24, N-01:esame,
N-01:scelte esteso e T-12 del regime «porte» come prova a se': quelli girano solo
sulla pagina di riferimento «porte» (`registra_porte`). Quando il regime
«ridisegno» esce dai controlli, come P-89, i controlli di B-4a (R-ACC-87, 88,
R-ESAME-01) vanno registrati anche sulla pagina vera. Qui non e' stato fatto:
P-117 porta al menu nuovo le famiglie 2 e 3 del §7.11, non il resto.

### 7.13 Nota di P-119 (B-5b), 12 dicembre 2026: le due porte nella pagina

**Misurato prima di togliere.** Su `main` com'era (`41dcadf`), in un worktree
staccato, l'interfaccia faceva 7.297 verifiche verdi nel regime «porte», con le
77 righe «Lo chiude B-5b» rosse e dichiarate. Le schermate «prima» sono in
`docs/collaudo-b5b/`.

**I chiamanti di quello che esce** (§7.3), misurati con `grep` sulla pagina e
sul motore: `MODI`, `selezioneQuiz()`, `preparaBreve()`, `preparaSegnalibri()`
e `avviaSegnalibri()` avevano chiamanti solo nella pagina; `E.giroTecniche` la
chiamava solo il ramo `'giro-tecniche'` di `preparaCarteggio()`, e nel motore la
compone `giroTecnicheDaRivedere()`; `E.tappeto` solo il ramo `'tappeto'`, e nel
motore la compone `sceltaCarteggio()`. `E.mirata` e `E.screening` li chiamava
solo `selezioneQuiz()` (nel motore li compone `allenati()`), `E.lunghezzaScreening`
solo il giro, `E.estraiNuoviPrima` solo `preparaBreve()` (nel motore la usano
`screening()` e `provaCarteggio()`). Le sei passano fra gli orfani dichiarati con
il motivo; `allenati`, `giroTecnicheDaRivedere` e `sceltaCarteggio` fra le
chiamate protette.

**Tre controlli che non sono delle due porte, e che ho adattato.** Nessun
controllo delle due porte, del menu, di Esame o dell'account è cambiato, e
nessuna soglia è scesa.

1. `tests/mappa_progressi.mjs`, R-MAPPA-15 e 18: le due verifiche «la pagina
   chiama avviaProgressi() / avviaAllenaProgressi() e le passa apri» pretendevano
   il cablaggio di ieri, «Rifai» e «Allena» con l'anteprima delle Statistiche.
   Con il §4.4 «Rifai» e «Allena» aprono Scegli tu già compilato, e sulla pagina
   vera erano rosse. Ora accettano, nel regime «porte», anche
   `sceltaDaRiga(riga, 'rifai' | 'allena')` con Inizia da `avviaScelta()` e
   `apri`: la stessa garanzia — nessun pulsante apre una lista che nessuno ha
   verificato — sulla porta nuova. La pagina di riferimento della mappa, che
   passa ancora da `avviaProgressi()`, resta verde; la rottura «Inizia apre il
   runner senza il raccordo» resta rossa.
2. `tests/ridisegno.mjs`, struttura: «le porte della carta di oggi restano nel
   Carteggio: esercizi su carta e Che tecnica serve?» era di B-4a, e diceva
   «B-4b le cambia». Ora pretende le porte del §5.1 — Esercizi consigliati,
   Scegli tu e «Che tecnica serve?» —, e `tests/pagina-porte.html` le ha; una
   rottura nuova, «nel Carteggio manca Scegli tu».
3. `tests/ridisegno.mjs`, raccordi: escono i gruppi del breve e dei segnalibri,
   con le loro sette rotture; entra `selezioneSimulazione()`, la selezione della
   simulazione da Esame, che fino a oggi teneva soltanto il banco delle cinque
   intenzioni (il ramo `'sim'` di `selezioneQuiz()`): una `simulazione()` con i
   pesi e il seme, e con la vela una `simulazioneVela()` con le domande di
   `meta.prove.vela.n`, servite a 7. Le due rotture della simulazione di quel
   banco — `estrai()` al posto di `simulazione()`, il «5» scritto a mano — passano
   qui, su `tests/pagina-porte.html`, che ha ora la funzione.

**Che cosa ho scelto, dove il contratto lasciava spazio.** «Prova N mai visti»,
il pulsante della frase «Dove pesa di più» quando il motivo sono i mai visti,
apre Scegli tu con «Mai viste» e Tutte, senza l'origine «da Statistiche» (il
§4.4 nomina solo «Rifai» e «Allena»). La durata della preparazione si calcola
ancora con `ritmo()` e `stimaImpegno()` e non si scrive, com'era nella
preparazione di ieri (R-TEMPO-01): le due chiamate restano protette.

### 7.14 Nota di P-126 (C-4), 14 dicembre 2026: Allenati e le preparazioni, come sono ora

Dopo i collaudi di P-120 e P-121 (n. 5, 13, 14, 17, 18, 19, note 1, 2, 5,
decisione 1; n. 3, 6, 7, 13, 14, decisioni 4, 5, 7, 8). I controlli sono il
gruppo C-28 del banco del client (R-RIF-40…44, R-NAV-16, 17, R-PORTE-06…09,
R-NUM-03); la selezione, i numeri e i `mode` non cambiano.

**I titoli di Scegli tu** (`titoloScelta()`): «Scegli tu» piccolo sopra, il
titolo è la selezione.

| Selezione | Titolo |
|---|---|
| Tutte, nessun argomento | «Tutti gli argomenti · {quanti} domande» |
| Tutte, un argomento | «Meteorologia · 20 domande» |
| Mai viste, Da rifare, Da confermare | «Mai viste · Manovra e condotta», «Da rifare · tutti gli argomenti», «Da confermare · Navigazione cartografica ed elettronica» |
| Segnate | «Domande segnate» |
| Due argomenti | «Meteorologia e Motori · 20 domande» |
| Tre argomenti o più | «3 argomenti · 20 domande», «Da rifare · 3 argomenti» |
| Solo con figura | in coda, « · con figura» |

Lo stesso titolo si legge nel runner, nel riepilogo (una riga sotto il nome
dell'attività) e nella revisione. Dalle Statistiche sopra c'è «Scegli tu · da
Statistiche», che sparisce appena il filtro cambia. Sono proposte di parole:
l'autore le approva.

**I pulsanti delle porte** dicono l'azione: «Prepara l’allenamento», «Scegli
argomenti e quante» in Allenati; «Prepara la simulazione», «Prepara gli
esercizi», «Scegli che cosa svolgere», «Riconosci le tecniche» nel Carteggio.

**Le uscite, una regola sola.** In ogni preparazione — quiz, carta, «Che
tecnica serve?», Segnali — il ritorno è «← nome della sezione» della porta,
primo controllo, sopra il titolo, con il nome accessibile «Torna a …», ed Esc fa
lo stesso. Nei runner l'uscita dice «Termina» (quiz, carta, Segnali); nella
simulazione dei quiz resta «Consegna la prova». «Cambia attività» della carta
esce: il ritorno fa lo stesso. Le destinazioni non cambiano.

**Allenati al computer:** i temi su quattro colonne sopra i 1000 px (la
decisione 7 di P-121, scelta fra quattro colonne e righe compatte). **I Segnali**
hanno il loro titolo, «Riconosci fanali e segnali», e sopra il titolo di
Allenati non c'è. **«Prova N mai visti»** della frase delle Statistiche è
«Allena i N mai visti», e apre Scegli tu con l'origine «da Statistiche» come
Rifai e Allena (corregge la scelta della nota di P-119 qui sopra).

### 7.15 Nota di P-127 (C-5), 16 dicembre 2026: la Home e le Statistiche, come sono ora

- **Le parti dell'esame, nella Home.** Dove la Home le elenca l'ordine è quiz
  base, vela, carteggio, e il carteggio non è «la prima prova»: il sito serve anche
  chi fa l'esame entro le 12 miglia (nota della decisione 6 di P-120). Al
  telefono «Che cosa trovi qui» ha una frase che nomina le tre parti e una riga
  per il Carteggio accanto a quella di Esame; al computer il pannello 1 ha il
  testo del §2.5 corretto, la miniatura «Le prove dell'esame» va nello stesso
  ordine, e il pannello 3 dice «La prova di carteggio: 4 esercizi sulla carta
  nautica in 60 minuti, almeno 3 giusti» invece di «All'esame si comincia da
  qui, e va superato per andare avanti». Che all'esame il carteggio venga per
  primo lo dice soltanto l'approfondimento di «Com'è fatto l'esame» (R-ESAME-02,
  R-HOME-01).
- **Un'azione piena sola, al computer.** In H1 «Conserva le risposte» è di
  contorno; «Simula il quiz base», che sul mare scuro era navy a 1,08:1 e quindi
  non pieno, ha il fondo chiaro della carta. Con l'account non confermato i due
  pulsanti della striscia della conferma sono di contorno sul mare (R-RIF-45):
  è il minimo che la misura chiede, e la striscia è di C-6.
- **Le Statistiche** hanno in testa la riga di che cosa manca prima
  dell'esame e, con l'account, «Le ultime attività» (R-STAT-01, R-STAT-02); le
  sessioni senza colori e con che cosa hanno toccato (R-STAT-03); la barra dei
  cinque stati sul tema chiuso (R-MAPPA-19); i temi come in Allenati, i plurali
  da `plurale()` e «Rifai i N errori di {tema o voce}» (R-STAT-04). Le selezioni
  non cambiano: «Rifai» e «Allena» aprono Scegli tu con `sceltaDaRiga()` come da
  B-5b.

## 8. Che cosa questo progetto non vede, e non decide

- **Le persone.** Nessun nome nuovo è stato provato con chi studia, come per la
  barra di ottobre (decisione 33 di P-59). «Allenamento consigliato» ed
  «Esercizi consigliati» li ha proposti questo progetto e scelti l'autore
  (decisione 16), come «Simulazione d'esame» nel Carteggio (decisione 8);
  «Scegli tu» è la parola degli appunti dell'autore.
- **L'estensione dalla entro 12.** Messa da parte dall'autore il 20 novembre:
  la riga «Accesso libero, facoltativo» resta com'è, e il selettore non guarda
  il conseguimento (§2.4). Non è fra le decisioni.
- **Statistiche con l'account.** Progressi con l'account, «Rifai» e «Allena» non
  sono stati guardati: servono un account e righe. Sono descritti dal progetto
  del ridisegno e dalla specifica.
- **La geometria delle sezioni nuove.** Misurate solo le parole della barra a 375
  e 320 px, mettendo una quinta voce nella pagina servita, senza toccare `site/`.
  Il primo schermo di Esame, di Allenati e del Carteggio lo misura B-4a con
  T-12; in Esame il selettore, la riga del perché, il conteggio e l'avviso
  devono stare con «Inizia la prova» nel primo schermo a 375×667.
- **Il selettore mentre l'account si carica.** La regola del §2.4 dice che cosa
  succede, ma il caso di un account lento con scelte diverse dalla pagina non
  è stato visto: B-4a lo prova con il banco, trattenendo `GET /v1/io`.
- **Safari e il gesto vero**, come per tutto il resto.

---

## 9. Trovato guardando, fuori da questo progetto

- **A 320 px una barra a cinque colonne uguali taglia «Statistiche»** (§2.1).
  Non è un difetto della pagina di oggi, che ha quattro voci, ma lo sarebbe
  della pagina di domani se B-5a copiasse la griglia com'è.
- **Il modulo «Crea un account» aperto dalla Home** si chiude con «Torna al
  riepilogo», e non ha un ritorno all'accesso (§3.1, P-107, 18 novembre).
  Il modulo unico lo risolve.
- **La preparazione della simulazione oggi ignora «che cosa stai preparando?»**:
  con «Anche vela» detto parte comunque su «Quiz base» (dal codice). Col menu
  nuovo lo risolve il selettore, quindi nessuna correzione a parte prima di
  B-5a.

---

## 10. Le decisioni dell'autore

### 10.1 Prese il 18 novembre 2026

**Tutte e quindici come proposto** nella stesura di P-107. Il 20 novembre
l'autore ha cambiato il menu, e alcune si rivedono: sono nel §10.2. Le altre
restano.

| # | Domanda | Decisa | Col menu nuovo |
|---|---|---|---|
| 1 | La porta `/app`: dove va e come si chiama | a `/?sezione=quiz`, «Apri i quiz» | **rivista**, §10.2 |
| 2 | L'Allenamento consigliato anche sulla vela | sì, «Banca: base · vela», base di partenza | resta |
| 3 | Le scorciatoie «Da rifare · N» e «Segnate · N» accanto ai temi | sì, solo quando N è maggiore di zero | resta, in Allenati |
| 4 | La simulazione intera degli appunti (carteggio e quiz di seguito) | non in questo giro | resta: il carteggio ha la sua sezione |
| 5 | Il modulo unico o i due moduli con il passaggio nei due versi | il modulo unico, con l'ordine che dipende dall'origine | resta |
| 6 | La parola dell'intestazione | resta «Accedi»; il titolo del modulo «Accedi o crea un account» | resta |
| 7 | L'aiuto in un posto fisso (WCAG 3.2.6) | rimandato; quando ci sarà, una voce del Profilo | resta |
| 8 | Nel Carteggio, la prova a tempo | un link alla Simulazione, non una seconda porta | **rivista**, §10.2: la prova sta nel Carteggio |
| 9 | Nel pannello 3 della Home, «La prova a tempo la trovi in Simulazione.» | sì | **cade**: la prova è nel Carteggio, dove porta già il link del pannello |
| 10 | La frase «Ti mancano N risposte per vedere almeno due domande di ogni gruppo della banca» | sì | resta |
| 11 | «Ripassa gli errori» apre anche gli errori già ripresi; «Da rifare» no | va bene | resta |
| 12 | Chi scrive `sceltaCarteggio()` | una sessione piccola prima di B-4b | **fatta**: P-110, fusa il 19 novembre |
| 13 | B-5 in due sessioni, con un solo rilascio dopo la seconda | sì | resta; il taglio passa fra menu ed Esame da una parte e porte dall'altra (§7.8) |
| 14 | Le prove fatte in Simulazione e in Statistiche | tutte e due | **rivista**, §10.2 |
| 15 | Il titolo della sezione | «Simulazione», «Simulazione d'esame» | **rivista**, §10.2 |

### 10.2 Prese il 20 novembre 2026, col menu nuovo

Proposte da P-111; **prese dall'autore lo stesso giorno**. Sette come proposte
(1, 14, 15, 16, 17, 18, 19); due diverse, la 8 e la 20 che la segue. Il resto
del progetto è già scritto su queste.

| # | Domanda | Decisa |
|---|---|---|
| 1 | La porta `/app`: dove va e come si chiama | a `/?sezione=allenati`, senza segmento; link «Apri Allenati» e titolo «Apri Allenati · Rotta Giusta», come oggi |
| 8 | Nel Carteggio, dove sta la prova di carteggio | **diversa dalla proposta**, nelle parole dell'autore: «nella sezione esame non c'è più il carteggio. A questo punto, nella sezione carteggio, la prova a tempo possiamo chiamarla simulazione di esame, che sarà il pulsante pieno». La prima porta del Carteggio, «Simulazione d'esame», con il pulsante pieno «Prepara la simulazione»; «Esercizi consigliati» e «Scegli tu» di contorno (§5.1, §5.4). P-111 proponeva la terza porta, di contorno, «La prova a tempo» |
| 14 | Dove si vedono le prove fatte | le simulazioni dei quiz in Esame, le simulazioni di carteggio nel Carteggio, tutte in Statistiche |
| 15 | Il titolo della sezione Esame | «Esame» nella barra e in testa, come oggi; titolo del documento «Esame · Rotta Giusta» |
| 16 | Il nome della porta in cui decide il sito, dentro una sezione che si chiama Allenati | «Allenamento consigliato» nei quiz ed «Esercizi consigliati» nel Carteggio, accanto a «Scegli tu» |
| 17 | La barra a cinque voci sul telefono, che a 320 px non entra in colonne uguali | colonne larghe quanto la parola, minimo 44 px, 8 px fra le voci |
| 18 | Esame è la preparazione della simulazione, o un elenco che apre una preparazione | è la preparazione: il selettore, l'avviso e «Inizia la prova» stanno nella sezione; due tocchi dalla barra alla prima domanda |
| 19 | La simulazione della sola vela, che col selettore non c'è più | va bene così: la vela si simula dopo il quiz base, e da sola si allena in Allenati → Scegli tu, Quiz vela |
| 20 | In Esame, una riga sul carteggio | **segue la 8**: «Il carteggio, la prima prova dell'esame, ha la sua Simulazione d'esame nel Carteggio.», che rimanda alla porta con il suo nome (§6.1). P-111 proponeva «lo provi a tempo nel Carteggio» |

**Nessuna decisione resta aperta in questo progetto.** B-4a può partire quando
la riga 42 (A-2) è fusa, come dice la coda.

### 10.3 Prese il 7 dicembre 2026, dopo i controlli di B-4b

P-114 ha trovato due punti del contratto che non reggevano alla misura (§7.10).
**Presi dall'autore come proposti.**

| # | Domanda | Decisa |
|---|---|---|
| 21 | Con quale `mode` si scrivono le righe di Scegli tu sulla carta che non sono «Mai fatti, tutto il foglio» | `'scelta'`, un modo nuovo della bozza: una riga in `BOZZA_CARTEGGIO.modi`, con i suoi test, in una sessione del motore dopo la merge di P-114 e prima di B-5b. Quel giorno la verifica del banco del Carteggio che oggi pretende l'avvio fermo su `nuovaBozza` diventa rossa apposta, e la stessa sessione la gira. Esercizi consigliati resta `'giro-tecniche'` (§7.4). Scartato: tutto `'tappeto'`, che mente con un filtro o con «Da rivedere» |
| 22 | Che cosa apre «Allena» dalle Statistiche | «Mai viste · 20», come oggi: R-MAPPA-18 non cambia, e si corregge il §4.4, che scriveva «Tutte». Scartato: «Tutte · 20», che metteva prima gli errori aperti e cambiava la lista su 16 righe su 52 |
