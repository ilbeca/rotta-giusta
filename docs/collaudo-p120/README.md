# P-120 — l'analisi di tutte le superfici con impeccable e poi taste

**Data:** 13 dicembre 2026. **Sessione:** P-120, Claude, worktree
`claude/p120-analisi-impeccable-taste-880840`. **Forma:** il §7 di
`docs/procedure-disegno.md`, procedura A. **Sola lettura:** nessun file di
`site/`, `tests/`, del motore, di `server/` o dei dati è cambiato; nemmeno
`PRODUCT.md`, `DESIGN.md` (che non c'è) o la procedura.

Questo documento dice che cosa le due skill trovano sul sito della v0.37.0 e
che cosa ne penso io dopo averlo guardato. Non decide niente: le decisioni sono
in fondo, per l'autore.

## 1. Bersaglio, stati, misure

- **Bersaglio:** `site/` al commit `8d2220b` (main, cioè il contenuto della
  **v0.37.0** più la coda), servito con `strumenti/serve.py` sulla porta 8795.
  Mai aperto da file.
- **Gli stati che un indirizzo non raggiunge** (preparazioni, runner,
  riepiloghi, modulo, Profilo) li ha preparati una **copia** di `site/` fuori
  dal repo, servita sulla 8796, con uno script in più (`_p120.js`) che legge
  `#p120=<stato>` e fa i clic: 64 stati. Il `site/` vero non è stato toccato.
- **Gli stati con l'account** (`ha-*`): il server degli account del repo
  avviato in locale sulla 8620 su un database temporaneo, con un account finto
  (`studio@esempio.it`), 480 risposte sintetiche e una data d'esame. Nessun
  servizio remoto, nessun account vero. A metà il limite di 30 accessi l'ora
  si è esaurito, e il server è stato riavviato su un database nuovo: gli stati
  `ha-*` sono fotografati solo a 375×812 e 1280×800.
- **Modalità** (impeccable): *Operate* per preparazioni, runner, Statistiche e
  Profilo; *Read* per le pagine legali; *Persuade* soltanto per la parte di
  presentazione della Home H0.
- **Misure dello schermo che decidono il primo schermo:** le nostre,
  375×812, 375×667 e 1280×800 (178 fotografie). Quelle di taste (1280, 768,
  375) servono alle sue regole.

## 2. Versioni e modo del giudizio

| Skill | Versione | Che cosa ha fatto |
|---|---|---|
| impeccable | 4.7.1 | `context` una volta; critique; audit; detect |
| taste | 2.1.5 | `lint.mjs --app`; `inspect.mjs --app`; le sette domande del §2.7 |
| UI UX Pro Max | 2.15.0 | `search.py --domain ux`, una ricerca per esito; mai `--persist` né `--design-system` |

**Il giudizio è a due agenti, quindi niente riga `⚠️ DEGRADED`.**

- **Sette Assessment A** (giudizio, senza rilevatore), uno per sezione:
  Home; Esame; Allenati, con i Segnali; Carteggio; Statistiche; il runner dei
  quiz con riepilogo e revisione; account, Profilo e pagine legali. Sette e non
  cinque come le voci della barra, perché il runner e l'account attraversano
  tutte le sezioni e da soli sono le superfici con più stati. Ogni A ha avuto
  le fotografie della sua sezione con i suoi stati, `PRODUCT.md`, le note
  dell'autore e il permesso di guardare la pagina nel browser senza accedere.
- **Un solo Assessment B** (rilevatore e browser), comune alle sette sezioni:
  `detect` su 74 scansioni (37 superfici o stati per 2 misure) e l'overlay su
  4 pagine. **Scostamento dalla skill**, dichiarato: critique.md vuole un B per
  ogni critique; con sette critique sulla stessa pagina, sette B avrebbero
  fatto sette volte lo stesso lavoro.
- **Scostamento**: critique.md chiede di fare domande all'utente prima del
  piano. Questa è una sessione laterale e l'autore non c'è: le domande sono
  diventate le decisioni del §9.

## 3. I punteggi

### Nielsen, per sezione (su 40)

| Sezione | Punti | Banda | Il punto più debole |
|---|---|---|---|
| Home | 29 | Buono | H1 al computer ha due pulsanti pieni; al telefono manca il carteggio |
| Esame | 28 | Buono, al limite | con la vela accesa «Inizia la prova» esce dal primo schermo a 375×667 |
| Runner, riepilogo, revisione | 28 | Buono, al limite | dopo un errore le risposte escono dallo schermo del telefono |
| Allenati e Segnali | 25 | Accettabile | le scelte delle preparazioni dopo una striscia bianca |
| Carteggio | 24 | Accettabile | la tastiera si apre da sola nel runner; la fine della prova non ha un esito |
| Statistiche | 24 | Accettabile | i cinque stati di ogni tema sono quelli di tutta la banca (§6, n. 1) |
| Account, Profilo, legali | 22 | Accettabile | il Profilo è un muro di 11 pulsanti uguali |

Carico cognitivo: **alto** in tutte le sezioni tranne la Home e il runner
(4–6 voci su 8 della lista di impeccable che falliscono). Il motivo è quasi
sempre lo stesso: tanti pulsanti dello stesso peso, ripetizioni, e la
rivelazione progressiva che manca.

### Audit di impeccable (su 20)

| # | Dimensione | Punti | Che cosa pesa |
|---|---|---|---|
| 1 | Accessibilità | 3 | ARIA, regioni vive e fuoco curati; ma chiudendo Info o un legale aperti dal Profilo il fuoco va sul `body`; pillole «Quante» da 34 px e interruttore «Avanti da solo» alto 27 px; il fuoco sui titoli è l'anello del browser, non il nostro |
| 2 | Prestazioni | 2 | all'avvio arrivano `index.html` da 506 KB e `quiz.json` da 740 KB; nessun caricamento pigro delle figure fuori dal runner |
| 3 | Temi | 2 | un `:root` solo e 1.644 `var(--`, ma le pagine legali aperte da sole sono ancora nel tema scuro di prima, e restano regole morte (`nav{grid-template-columns:repeat(7,1fr)}` riga 385, `.app-nav{repeat(4,1fr)}` riga 651, con cinque voci) |
| 4 | Larghezze | 2 | a 768 px l'intestazione sborda di 49 px su ogni superficie; il riquadro dei Segnali non va a capo a 375; le preparazioni della carta incollate a sinistra a 1280 |
| 5 | Integrità | 3 | pochi segni di slop (due emoji, un `.eyebrow`, schede dentro schede nelle tecniche), ma un numero falso nelle Statistiche, un codice interno in schermata («Q-CART4:») e un titolo vuoto in Allenati |
| | **Totale** | **12/20** | **Accettabile** (banda 10–13) |

### taste: `lint --app`

Sorgenti: `site/index.html`, `site/privacy.html`, `site/avvertenza.html`.
**3 FAIL, 26 WARN.**

- FAIL: il gradiente del velo della Home (`#velo`, riga 1052), che è
  un'eccezione già nel registro; l'emoji ⚠ nelle note dei quesiti (riga 2936,
  `nb()`); il segno ✓ nella miniatura della Home (riga 6690).
- WARN: 18 ombre (fra cui le righe 171, 432, 537, 547, 576, 577, 588, 919,
  920, 931, 955, 956, 1086), 3 `backdrop-filter` (386, 651, 1071), 2
  `.eyebrow` (582, 590), 2 `padStart` (3841, 5227: sono i timer, falso
  positivo) e 41 lineette lunghe.

### taste: `inspect --app`, FAIL e WARN per larghezza

Diciotto superfici raggiungibili da un indirizzo o da uno stato preparato.

| Superficie | 1280 | 768 | 375 |
|---|---|---|---|
| Home H0 | F5 W4 | F1 | W2 |
| Home H1 | F1 W2 | F1 | — |
| Esame | F3 | F2 | W2 |
| Allenati | F3 W1 | F1 | W1 |
| Allenamento consigliato | F2 | F1 | W1 |
| Scegli tu | F2 | F1 | W1 |
| Segnali, preparazione | F2 | F2 | W2 |
| Runner, prima domanda | F1 W2 | — | — |
| Simulazione dei quiz | F1 W3 | — | — |
| Carteggio | F2 W1 | F2 | W1 |
| Simulazione d'esame, Esercizi consigliati, Scegli tu sulla carta, Che tecnica serve? | F3 W1 ciascuna | F1 | W1 |
| Statistiche H0 | F1 W1 | F1 | W1 |
| Modulo dall'avatar | F6 W4 | F1 | W1 |
| Privacy, Avvertenza | F1 ciascuna | — | — |

**Per regola**, con il mio giudizio dopo aver guardato le fotografie:

- `no-title` 14 FAIL — **falso positivo**: l'h1 c'è e si vede in tutte le
  fotografie; taste lo cerca prima che la pagina lo abbia scritto.
- `overflow` 13 FAIL — **vero**: a 768 la barra sborda di 49 px,
  `span#conto-etichetta` va 36 px oltre il bordo e «Accedi» è tagliato.
- `button-fx` 13 e `heavy-shadow` 10 — le ombre: sono la riga «da decidere»
  del registro.
- `covered-text` 2 — Esame, «Che cosa stai preparando?» sotto la testata
  sticky a pagina scorsa: è lo scorrimento della misura, non un difetto
  dell'apertura.
- `emoji` 2, `gradient` 2 — come nel lint.
- `headline-lines` 2 — l'h1 della Home su tre righe a 56 px: la regola
  adottata in parte (D-36) lo ammette.
- `micro-label` 2 FAIL e 3 WARN — i titoli di sezione dei legali in maiuscolo
  spaziato a 13 px (vero); il numero del quesito nel runner (`n. 1.2.2-15`,
  voluto).
- WARN: `edge-text` 13 («Statistiche» a 12 px dal bordo nella barra del
  telefono), `heavy-borders` 10, `hero-void` 4 (le preparazioni della carta e
  Statistiche H0 a 1280), `app-title-size` 2, `below-fold` 2, `rainbow-chart`
  2 (i cinque colori della barra degli stati), `colour-sprawl` 1, `panel-void`
  1.

**Limite della misura**: `inspect` fotografa circa due secondi dopo il
caricamento. Gli stati che ci mettono di più (H1, il modulo) sono stati misurati
prima di essere pronti; per quelli valgono le mie fotografie.

### impeccable: `detect`

74 scansioni, 47 avvisi primari e il resto consultivi.

- `line-length` 19, privacy e avvertenza a 1280: 89–101 caratteri per riga
  (`main` a 720 px, 16 px, carattere di sistema). **Vero.**
- `nested-cards` 18: in «Che tecnica serve?» (375 e 1280) tre `.card.tile`,
  `#t-prep` e `#t-diag` dentro `#prep-tecniche`, tutti con bordo e raggio.
  **Vero.** Le occorrenze su `#mini-schermi` sotto i dialoghi sono **rumore**:
  è la miniatura della Home sotto il dialogo, e sulla Home da sola non compare.
- `heading-rhythm` 6, Info (375 e 1280): i tre `h2` attaccati alla scheda di
  sopra (0 px). **Vero.**
- `cramped-padding` 4, il confronto della simulazione d'esame a 375: «Il
  risultato coincide» con padding `1px 6px`, l'etichetta su due righe. **Vero.**
- Consultivi: `straggler` 60 (una parola sola sull'ultima riga di un
  paragrafo, 26 superfici), `shape-assembled-illustration` 15 (la carta della
  Home: falso positivo fuori dalla Home, dove è larga 0×0, e probabile falso
  positivo sulla Home, che è un disegno di contenuto), `unbalanced-heading` 5.
- Senza nessun avviso a nessuna misura: Allenati, Statistiche H0, la ricerca
  di un oscurato, il runner con figura, i Segnali, la simulazione dei quiz, il
  runner della simulazione d'esame.

### Andamento

Non c'è un'analisi precedente di tutto il sito. L'ultima con le stesse skill è
`docs/prototipi/stitch-2026-10/analisi-taste-2026-10-29.md`, sulla sola Home a
pannelli quando era un mock (taste 7,1 senza i tetti): non è confrontabile.

## 4. Le fotografie

Le fotografie sono qui accanto. Il nome dice lo stato e la misura.

| Fotografia | Che cosa mostra |
|---|---|
| `home-h0-375x812.png` | la Home al telefono senza risposte: «Simula il quiz base» e «Allenati con 10 domande»; il carteggio non c'è |
| `home-h0-1280x800.png` | la Home a pannelli al computer: la carta, il percorso, una sola azione piena |
| `h1-1280x800.png` | la Home con risposte senza account: «Simula il quiz base» e «Conserva le risposte», tutti e due pieni |
| `ha-home-375x812.png` | la Home con l'account: la proposta e la sua scheda separate dalla riga di stato |
| `esame-1280x800.png` | Esame: il selettore della vela, che sembra un'etichetta e non un interruttore |
| `esame-vela-375x667.png` | Esame con la vela accesa: «Inizia la prova» sotto il primo schermo |
| `allenati-1280x800.png` | Allenati: otto temi su due colonne da circa 520 px, quasi vuoti; la ricerca e i Segnali sotto la piega |
| `allenati-375x812.png` | Allenati al telefono: le due porte e i primi temi |
| `allenati-segnali-375x812.png` | il riquadro dei Segnali a 375: tre colonne strette, il pulsante su tre righe |
| `scegli-tutte-375x812.png` | Scegli tu: sotto l'avvio una striscia bianca, e nessuna scelta nel primo schermo (nota 1) |
| `scegli-mai-375x812.png` | le pillole di «Che cosa» e «Quante» con larghezze diverse (nota 2) |
| `scegli-tutte-1280x800.png` | Scegli tu al computer, con il contorno del browser intorno al titolo (nota 4) |
| `ricerca-trovato-1280x800.png` | la ricerca per numero: il quesito trovato |
| `ha-prova-375x812.png` | Scegli tu aperto dalle Statistiche: non dice che cosa ha compilato |
| `carteggio-375x812.png` | il Carteggio al telefono: lungo, le condizioni ripetute (nota 3) |
| `sim-prep-1280x800.png` | la preparazione della simulazione d'esame: le condizioni tre volte e «Q-CART4:» in schermata |
| `sim-runner-375x812.png` | il runner della carta: la tastiera chiamata dal campo, il testo del problema tagliato in alto |
| `sim-confronto-375x812.png` | il confronto: «Il risultato coincide» stretto su due righe, la risposta ministeriale verde prima del giudizio |
| `sim-riepilogo-375x812.png` | la fine della prova eliminatoria senza un esito chiaro, e «1 risultati scritti» |
| `carta-tutti-1280x800.png` | Scegli tu sulla carta, incollato al bordo sinistro a 1280, mentre quella dei quiz è centrata |
| `carta-mai-375x812.png` | le pillole della carta: «Da rivedere · 0» va a capo da sola, «Quante» a 34 px |
| `tecnica-prep-1280x800.png` | «Che tecnica serve?»: schede dentro una scheda, l'introduzione ripetuta |
| `esercizi-prep-1280x800.png` | Esercizi consigliati: l'avviso senza account detto tre volte |
| `stat-h0-1280x800.png` | Statistiche senza risposte: il blocco a sinistra e il vuoto a destra |
| `stat-h1-375x812.png` | Statistiche con risposte senza account: «Le attività di questa pagina» |
| `ha-stat-1280x800.png` | Statistiche con l'account: i temi chiusi non mostrano niente da confrontare |
| `stat-tema-aperto-375x812.jpg` | un tema aperto: «mai visti 1052» sopra «Visti 82 su 322», «da rifare 139» sopra «Rifai 33 errori» (§6, n. 1) |
| `runner-prima-1280x800.png` | il runner al computer: un modulo stirato, risposte larghe 1200 px |
| `runner-sbagliata-375x812.png` | dopo una risposta sbagliata: verdetto e tag spingono le risposte e «Avanti» fuori dallo schermo |
| `runner-figura-375x812.png` | un quesito con figura al telefono |
| `sim-quiz-375x812.png` | la simulazione dei quiz: il tempo già nel colore d'avviso a 29:59 |
| `sim-quiz-consegna-375x812.png` | la conferma della consegna: non dice che con risposte mancanti la prova non è superata |
| `riepilogo-errori-375x812.png` | il riepilogo con un errore: nove azioni, titolo «Attività interrotta» |
| `revisione-375x812.png` | la revisione di un tentativo |
| `modulo-testa-375x667.png` | il modulo dall'avatar a 375×667: «Continua» fuori dallo schermo, sotto due paragrafi |
| `modulo-401-375x812.png` | dopo un accesso sbagliato: il modulo sparisce, l'azione piena è creare l'account con quei dati |
| `modulo-riepilogo-375x667.png` | il modulo aperto dal riepilogo: «Torna al risultato» non si vede |
| `ha-profilo-375x812.png` | il Profilo: 11 pulsanti uguali, «Cancella l'account» come «Cambia email», il menu vero in fondo |
| `ha-info-375x812.png` | Info e diagnostica: gergo («IndexedDB»), «0,2 MB su 10240,2», titoli tutti a 24 px |
| `privacy-1280x800.png` | la privacy aperta da sola: tema scuro di prima, righe da 90–100 caratteri |
| `privacy-375x812.png` | la privacy al telefono: titoli di sezione a 13 px in maiuscolo, nessun indice |
| `taste-allenati-768.jpg` | la fotografia di taste a 768: la barra sborda, «Accedi» tagliato a destra |

**Tre fotografie non dicono quello che il nome promette, e non è lo script:**
la porta «Dati» del Profilo apre Info dall'alto; «Data d'esame» e «Che cosa
stai preparando?» aprono lo stesso pannello (riga 6842). Sono il problema 15
della tabella.

## 5. Le sette domande di taste, in sintesi

Le ho fatte su ogni superficie fotografata. Qui solo le risposte che non sono
«sì».

1. **La cosa più grande risponde alla domanda dello schermo?** No in tre
   posti. Nel Carteggio la cosa più grande sono le condizioni ripetute, non
   la porta. Nel riepilogo della prova di carteggio l'esito non c'è come
   numero grande. Nelle Statistiche a temi chiusi non si vede niente da
   confrontare.
2. **Ogni blocco condivide i bordi dello schermo?** No: le preparazioni della
   carta a 1280 sono incollate a sinistra; Statistiche H0 ha un vuoto a
   destra; i temi di Allenati sono tessere quasi vuote; al telefono le
   preparazioni hanno una striscia bianca sotto l'avvio.
3. **Il colore sta solo sui dati, sullo stato e sull'azione principale?**
   Quasi. Eccezioni: le righe delle sessioni nelle Statistiche colorate di
   verde, ambra e rosso, che dà un voto a un allenamento; il tempo della
   simulazione nel colore d'avviso da 29:59; la risposta ministeriale già
   verde nel confronto del carteggio, prima che chi studia giudichi; due
   azioni piene nella Home H1 al computer.
4. **I numeri tornano?** **No, ed è il difetto più grave**: i cinque stati di
   ogni tema e di ogni voce sono quelli di tutta la banca (§6, n. 1). Poi
   «1 domande nella prova» (riga 4468), «1 risultati scritti», la data
   «2026-12-06T08:50» non formattata nell'elenco delle prove, «0,2 MB su
   10240,2» senza unità.
5. **Ogni zero sembra uno zero?** Quasi: in Scegli tu si possono scegliere
   opzioni a zero («Da confermare · 0»); «Numeri che lo completano» compare
   come titolo anche senza niente sotto; «Riprova l'invio» compare con niente da
   inviare.
6. **Ogni legenda corrisponde al suo segno?** Sì, la barra dei cinque stati
   ha la legenda in parole. taste la segnala come `rainbow-chart` per i
   cinque colori: sono cinque stati, non cinque serie, e restano.
7. **Al telefono la navigazione è piegata e ogni blocco risponde?** Sì per la
   barra in basso. No per il riquadro dei Segnali (tre colonne strette) e per
   il runner dopo un errore (le risposte fuori dallo schermo).

## 6. La tabella

«Chi»: **I** = impeccable (A giudizio, B detect), **T** = taste (lint,
inspect, domande), **M** = misurato da me. Gravità come impeccable: P0 blocca un
compito o tradisce un valore del progetto, P1 è serio o una violazione WCAG AA,
P2 è un fastidio con una via d'uscita, P3 una rifinitura.

| # | Difetto | Chi | Regola nostra che lo copre già | Standard (UI UX Pro Max) | Contraddice una nostra regola? | Gravità | Che cosa farne |
|---|---|---|---|---|---|---|---|
| 1 | **Statistiche: i cinque stati di ogni tema e di ogni voce sono quelli di tutta la banca.** `mappaProgressi()` (riga 4413) chiama `E.contaStati(banca, progress, r.filtro)`; il filtro di `quadro()` è `{kind, tema}` o `{kind, tema, voce}` al singolare, e `contaStati()` legge solo gli array `temi` e `voci`. Misurato con il motore vero: per la Navigazione, n 322, `contaStati(r.filtro)` dà totale 1472. In schermata «mai visti 1052» sopra «Visti 82 su 322». R-MAPPA-18 non lo vede perché `tests/mappa_progressi.mjs` (righe 306–315) confronta con la stessa chiamata sbagliata | I (A Statistiche), M | R-MAPPA-18 (verde a vuoto); «un numero promesso e la lista che si apre vengono dalla stessa fonte» | nessuna corrispondenza in due ricerche | no: la viola | **P0** | correggere, e **diventa una regola**: il banco pretende `stati.totale === riga.n` e `stati.debole === riga.daRifare` su ogni riga, rosso prima della correzione |
| 2 | A 768 px l'intestazione sborda di 49 px su ogni superficie: `#conto-etichetta` 36 px oltre il bordo, «Accedi» tagliato | T (`overflow`, 13), M | R-RIF-09 misura 1280, 640, 375 e 320, non 768 | Horizontal Scroll (High); Text Reflow and Spacing (Critical) | no | P1 | correggere, e **diventa una regola**: 768 fra le larghezze di T-07 |
| 3 | Runner dei quiz: dopo una risposta sbagliata, a 375×812, verdetto e richiesta del tag spingono le risposte a 891–1101 px e «Avanti» a 1113 px | I (A runner), M | R-RIF-17 (passa: si raggiunge scorrendo) | nessuna corrispondenza in due ricerche | no | P1 | correggere (verdetto e tag compatti, o sotto le risposte); da decidere se R-RIF-17 debba chiedere anche la risposta scelta in vista (decisione 3) |
| 4 | Esame con la vela accesa: a 375×667 «Inizia la prova» sotto il primo schermo | I (A Esame), M | R-RIF-20 (misura con la vela spenta) | Sticky Navigation (Medium) per la barra che copre | no | P1 | correggere; R-RIF-20 nei due stati del selettore |
| 5 | Le preparazioni al telefono: sotto l'avvio una striscia bianca, e le scelte fuori dal primo schermo. È `#prep-testa{min-height:calc(100svh - …)}` (riga 721), messo per stare nei quattro bersagli di R-RIF-22 (nota 1) | I (A Allenati, A Carteggio), T (`panel-void`), M | R-RIF-22 la provoca | nessuna corrispondenza | **sì**: R-RIF-22 contro D-01 (le scelte sono il contenuto della preparazione) | P1 | da decidere (decisione 1) |
| 6 | Il runner della carta apre la tastiera da solo: il campo prende il fuoco, la pagina scorre a metà del testo del problema | I (A Carteggio) | — | Mobile Keyboards (Medium) | no | P1 | correggere: il fuoco sul titolo dell'esercizio, non sul campo |
| 7 | La fine della prova di carteggio non ha un esito chiaro, e dice «1 risultati scritti» | I (A Carteggio) | R-FLU-24 (i numeri, non la gerarchia) | nessuna corrispondenza | no | P1 | correggere: l'esito («Superata · 3 su 4») come cosa più grande, il plurale giusto |
| 8 | Il modulo dall'avatar a 375×667: «Continua» fuori dallo schermo sotto due paragrafi di informativa; dal riepilogo «Torna al risultato» non si vede nemmeno a 1280; da anonimi il modulo si porta dietro le porte del Profilo (15 controlli) | I (A account), T (modulo F6 W4) | R-ACC-75/76 (la frase e la visibilità, non la posizione) | nessuna corrispondenza | no | P1 | correggere: campi, frase delle condizioni, «Continua», poi l'informativa in un `<details>`; niente porte del Profilo nel modulo da anonimi |
| 9 | Dopo un accesso sbagliato il modulo sparisce: l'email non si corregge, e l'azione piena è «Crea l'account con questi dati» anche con un'email scritta male; chi è nuovo arriva alla registrazione da un messaggio d'errore (`role="alert"`) | I (A account) | R-ACC-87 (il contratto, non la forma) | Error Recovery (Medium) | no | P1 | da decidere (decisione 5) |
| 10 | Il Profilo è un muro di 11 pulsanti uguali; «Azzera i progressi» e «Cancella l'account» hanno l'aspetto di «Cambia email»; «Riprova l'invio» c'è anche con tutto confermato; il menu vero (data, preparazione, dati, Info, legali) sta in fondo | I (A account) | — | Confirmation Dialogs (High): la conferma c'è, manca l'aspetto del pericolo | no | P1 | correggere: un Profilo a gruppi, le due azioni distruttive in fondo con bordo e testo `--ko` |
| 11 | Il contorno del browser sui titoli che ricevono il fuoco da script (`tabindex="-1"`): a gradino, largo tutta la riga, non il nostro (nota 4) | I (tutti gli A), M | R-RIF-06/07 (il fuoco dei controlli; i titoli nessuna) | Focus States (High) riguarda i controlli | no | P2 | correggere: `[tabindex="-1"]:focus{outline:none}` sui titoli, il fuoco resta per il lettore di schermo |
| 12 | Chiudendo Info o un legale aperti dal Profilo, il fuoco va sul `body` e il Profilo non torna | I (A account), M | R-RIF-06 (provato sulla finestra «Accedi») | Back Button (High); Focus States (High) | no | P1 | correggere: tornare all'origine vera, con il fuoco sulla porta |
| 13 | Le preparazioni della carta a 1280 incollate al bordo sinistro (`#c-preparazione{margin:var(--s-24) 0}`), quelle dei quiz centrate | I (A Carteggio), T (`hero-void`), M | — | Container Width (Medium) | no | P2 | correggere |
| 14 | Le pillole delle scelte hanno larghezze diverse; «Quante» è a 34 px, sotto i 44; le opzioni a zero si scelgono (nota 2) | I (A Allenati, A Carteggio), M | R-RIF-12 (44 px come obiettivo) | Touch Target Size (High); Touch Spacing (Medium) | no | P2 | correggere: stessa larghezza dentro ogni gruppo, «Quante» segmentata |
| 15 | Porte che non portano dove dicono: «Dati» apre Info; «Data d'esame» e «Che cosa stai preparando?» aprono lo stesso pannello, «Modifica la data d'esame» un altro; Info offre «Accedi o apri Account» a chi è dentro; il Profilo dalla Home dice «Torna all'attività» | I (A account), M | R-ACC-88 (il ritorno del modulo, non del Profilo) | nessuna corrispondenza | no | P2 | correggere |
| 16 | Il Carteggio è discorsivo: le condizioni tre volte nella preparazione della simulazione, l'avviso senza account tre volte negli Esercizi consigliati, l'introduzione ripetuta in «Che tecnica serve?»; e in schermata «Q-CART4:», un codice interno (engine.js riga 556) (nota 3) | I (A Carteggio), M | R-RIF-21 (l'avviso una volta) | nessuna corrispondenza | no | P2 | correggere (`distill`); «Q-CART4» diventa «La composizione della prova è un'assunzione: chiedi alla tua scuola» |
| 17 | Allenati al computer: otto temi su due colonne da circa 520 px, quasi vuoti, che mandano sotto la piega la ricerca e i Segnali (nota 5) | I (A Allenati), M | — | Container Width (Medium) | no | P2 | correggere: quattro colonne sopra i 1000 px, o righe compatte |
| 18 | Il riquadro dei Segnali a 375 non va a capo: tre colonne strette, il pulsante su tre righe | I (A Allenati), M | R-RIF-09 (non lo vede: niente sborda) | Text Reflow and Spacing (Critical) | no | P2 | correggere |
| 19 | La ricerca per numero di Allenati scrive il titolo «Numeri che lo completano» anche quando la lista è vuota (riga 6942) | M | — | nessuna corrispondenza | no | P2 | correggere: il titolo solo con una lista non vuota |
| 20 | Home H1 al computer: «Simula il quiz base» e «Conserva le risposte» tutti e due pieni, stesso colore | I (A Home), M | D-12, R-RIF-19 (misurato a 375 e sulla sola H0 al computer) | nessuna corrispondenza | no | P2 | correggere; R-RIF-19 anche su H1 a 1280 |
| 21 | Al telefono la Home non dice com'è fatto l'esame né che il carteggio è la prima prova, eliminatoria | I (A Home, A Esame) | — | nessuna corrispondenza | no | P2 | da decidere (decisione 6) |
| 22 | Statistiche a temi chiusi: niente da confrontare, bisogna aprire e ricordare; la nota «Conta soltanto la prima risposta» ripetuta fino a 53 volte | I (A Statistiche) | — | nessuna corrispondenza | no | P2 | correggere: la barra dei cinque stati già sul tema chiuso, la nota una volta in testa |
| 23 | Statistiche: le righe delle sessioni colorate di verde, ambra e rosso (`rigaSessione`, circa riga 4674) danno un voto a un allenamento | I (A Statistiche) | §7.4 della specifica («copertura e risultati non come padronanza») | nessuna corrispondenza | no | P2 | correggere |
| 24 | I nomi dei temi in maiuscolo come arrivano dai dati; «1 domande nella prova» (riga 4468) accanto a «1 domanda» (riga 3205) | I (A Statistiche), M | — | nessuna corrispondenza | no | P2 | correggere |
| 25 | Il runner al computer è un modulo stirato: risposte su tre colonne, «Avanti» largo 1200 px | I (A runner), T | D-19 (righe da 75 caratteri, per il testo) | Container Width (Medium) | no | P2 | correggere |
| 26 | Il riepilogo dei quiz ha nove azioni e il titolo «Attività interrotta» anche quando si è finito di proposito | I (A runner) | R-UX-06 (le frasi ammesse, non il titolo) | nessuna corrispondenza | no | P2 | correggere: «Attività conclusa» quando si è finito; le uscite a tre |
| 27 | La simulazione dei quiz mette il tempo nel colore d'avviso da 29:59; la conferma della consegna non dice che con risposte mancanti la prova non è superata | I (A runner) | §7.5 (rosso sotto i cinque minuti) | nessuna corrispondenza | **sì**: il §7.5 dice rosso solo sotto i cinque minuti | P2 | correggere |
| 28 | Esame: il selettore della vela non si legge come un interruttore; con l'account l'avviso accanto a «Inizia» sparisce con il suo contenitore (riga 2278, dedotto dal codice e non provato); «propedeutico», «le prove pertinenti qui sotto» | I (A Esame) | R-ESAME-01 (`role="switch"`, non l'aspetto) | nessuna corrispondenza | no | P2 | correggere; l'avviso con l'account va guardato prima |
| 29 | Le pagine legali aperte da sole: il tema scuro di prima, il carattere di sistema, righe da 89–101 caratteri, titoli di sezione a 13 px in maiuscolo, nessun indice; sopra il lavoro si aprono già scorse e «Chiudi» non si vede | I (A account, B `line-length`), T (`micro-label`) | D-19 (75 caratteri) | Line Length (Medium); Heading Hierarchy (Medium) | no | P2 | correggere (`typeset`): i token della Regata, 65ch, `h2` a 20 px, un indice |
| 30 | «Che tecnica serve?»: schede dentro una scheda | I (B `nested-cards`) | — | nessuna corrispondenza | no | P2 | correggere |
| 31 | Info: gergo («copia di questo account in IndexedDB»), «0,2 MB su 10240,2 disponibili», i tre `h2` attaccati alla scheda di sopra, titoli tutti a 24 px | I (A account, B `heading-rhythm`) | R-RIF-24 (i titoli, non il ritmo) | Heading Hierarchy (Medium) | no | P2 | correggere |
| 32 | Il confronto della carta: «Il risultato coincide» stretto (padding `1px 6px`) su due righe; la risposta ministeriale già verde prima del giudizio | I (B `cramped-padding`, A Carteggio) | — | Touch Target Size (High) | no | P2 | correggere: neutra prima del giudizio |
| 33 | «Riconosc/iuti» e parole spezzate a metà da `overflow-wrap:anywhere` | I (A Carteggio) | — | Long Token Wrapping (High) | no | P3 | correggere: `break-word` |
| 34 | Etichette rimaste di prima: «Torna ad Allenati · Carteggio» (riga 1367); in Esame «Non hai concluso simulazioni in questa pagina» anche con l'account (riga 3189) | I (A Carteggio, A Esame) | — | nessuna corrispondenza | no | P3 | correggere |
| 35 | Due emoji in schermata (⚠ nelle note, ✓ nella miniatura della Home) | T (lint `emoji`) | — | nessuna corrispondenza | no | P3 | correggere: segni disegnati o parole |
| 36 | Regole CSS morte con sette e quattro colonne per una barra di cinque voci (righe 385 e 651) | M (lint) | — | nessuna corrispondenza | no | P3 | correggere: togliere |
| 37 | `PRODUCT.md` descrive ancora il menu di ottobre («Home · Allenati (Quiz, Carteggio, Segnali) · Esame · Progressi») | M | — | — | no | P3 | correggere nella sessione che ha la penna su `PRODUCT.md` (non questa) |
| 38 | Una parola sola sull'ultima riga di un paragrafo, 60 volte in 26 superfici | I (B `straggler`) | D-36 vale per i titoli, non per i paragrafi | nessuna corrispondenza | no | P3 | scartato per ora: riga nel registro (§7) |
| 39 | Le ombre e i pulsanti con effetto (`button-fx` 13, `heavy-shadow` 10, 18 ombre nel lint, 3 sfocature) | T | — | nessuna corrispondenza | no | P3 | da decidere: è la riga «da decidere» del registro (decisione 8) |

**Dark pattern: nessuno.** Il controllo, con il catalogo di Intent e la
filosofia accanto, sulle sei scelte:

- **L'invito a registrarsi.** Nel riepilogo «Crea un account e salva» e
  «Continua senza account» hanno lo stesso peso (tutti e due `.btn`, riga
  2721). Nella Home H1 «Conserva le risposte» è pieno e «Continua senza
  account» secondario: è la regola di un'azione principale per superficie, e il
  rifiuto non è vergognoso. Il testo dice la perdita senza drammi. **Attrito**:
  dall'invito, il pulsante che crea l'account e fa accettare le condizioni si
  chiama solo «Continua»; il gesto che vincola dovrebbe dire che cosa vincola.
- **«Continua senza account»** chiude senza chiedere altro.
- **L'uscita** è trattenuta solo da fatti veri (risposte non inviate, bozze
  del carteggio). **Attrito**: con le bozze il pulsante pieno è «Scarta il
  lavoro ed esci» (riga 2651), cioè l'azione che perde un'ora di carteggio.
- **Azzeramento e cancellazione dell'account** chiedono password e spunta e
  consigliano di scaricare prima: proporzionati, non ostruzione. Stanno però
  fra i pulsanti innocui con lo stesso aspetto (n. 10).
- **La consegna della prova**: «Consegna» pieno, «Continua la prova»
  secondario, conferma in pagina. Corretto; manca solo il prezzo (n. 27).
- **Il banner dell'email da confermare** dice una data vera: non è falsa
  urgenza.

## 7. Le note dell'autore di `docs/collaudo-b5b/README.md`

| Nota | Verdetto | Che cosa dicono le due skill |
|---|---|---|
| 1 — le scelte delle preparazioni nel vuoto, dopo una striscia bianca | **confermata** | A Allenati e A Carteggio la confermano con la causa (`#prep-testa{min-height}`, riga 721, per R-RIF-22); taste la vede come `panel-void`. Fotografia `scegli-tutte-375x812.png`. Va decisa contro R-RIF-22 (decisione 1) |
| 2 — i pulsanti delle scelte hanno larghezze diverse | **confermata** | A Allenati e A Carteggio: larghe quanto il testo, bordo destro frastagliato al telefono, «Quante» a 34 px. Stessa larghezza dentro un gruppo, non fra gruppi diversi. Fotografie `scegli-mai-375x812.png`, `carta-mai-375x812.png` |
| 3 — il Carteggio rimane troppo discorsivo | **confermata** | A Carteggio: sezione alta 1.586 px al telefono, condizioni tre volte, «Q-CART4» in schermata, introduzioni ripetute. A Home aggiunge lo stesso difetto nel pannello del carteggio della Home al computer. Fotografie `carteggio-375x812.png`, `sim-prep-1280x800.png` |
| 4 — il contorno blu sul titolo «non ha senso» | **confermata come difetto visivo, smentita nel «compare sempre»** | Con un tocco o un clic veri in Chrome non compare (`:focus-visible` falso, misurato da tre A); compare con la tastiera, ed è l'anello del browser, non il nostro. Nelle fotografie c'è perché i clic dello script sono sintetici. Safari non è verificato, e lì potrebbe comparire anche al tocco. Correzione proposta nel n. 11 |
| 5 — i temi in Allenati al computer prendono spazio inutile | **confermata in parte** | Lo spazio sì (due colonne quasi vuote, `allenati-1280x800.png`); la funzione no: sono la strada dei due tocchi, e «4 domande nella prova» è vero. Quattro colonne, non toglierli |
| «Le Statistiche sembrano totalmente uguali» (dalla revisione dell'autore) | **spiegata** | Non era un'impressione: barre e legende di ogni tema e voce mostrano i conteggi di tutta la banca (n. 1). È l'unico difetto di dati trovato, e il più grave |

## 8. Righe proposte per il registro del §3

Non le ho scritte nella procedura: sono per l'autore e per la regia.

| Regola della skill | Proposta | Perché |
|---|---|---|
| taste `no-title` (inspect) | **non si applica** | l'h1 la pagina lo scrive dopo il caricamento; taste lo cerca prima. Le fotografie lo mostrano sempre |
| taste `covered-text` sulla testata sticky | **non si applica** | lo produce lo scorrimento della misura, non l'apertura |
| taste lint `padStart` | **non si applica** | sono i timer della simulazione |
| taste `rainbow-chart` sulla barra dei cinque stati | **non si applica** | cinque stati con la loro legenda in parole, non cinque serie |
| taste `micro-label` sul numero del quesito nel runner | **non si applica** | `n. 1.2.2-15` è il riferimento del decreto, piccolo di proposito |
| taste `micro-label` sui titoli di sezione dei legali | **adottata** | vera: titoli a 13 px in maiuscolo spaziato su una pagina da leggere |
| taste `emoji` | **adottata** | due emoji in schermata, da sostituire |
| impeccable `shape-assembled-illustration` fuori dalla Home | **non si applica** | l'elemento è la carta della Home, larga 0×0 dove è nascosta |
| impeccable `nested-cards` su `#mini-schermi` sotto un dialogo | **non si applica** | è la miniatura della Home sotto il dialogo; sulla Home da sola non compare |
| impeccable `straggler` nei paragrafi | **da decidere** | D-36 vale per i titoli; per i paragrafi costerebbe `text-wrap:pretty` dappertutto, e le parole sole sono 60 |
| UI UX Pro Max, le ricerche senza risultato | nota per la procedura | su dark pattern, linguaggio semplice, gerarchia, scelte uguali in un gruppo e rivelazione progressiva l'archivio non ha voci: due ricerche ciascuna, nessuna corrispondenza |

E tre **note per la procedura**, che non tocco:

- critique.md vuole un Assessment B per ogni critique: con più critique sulla
  stessa pagina basta un B comune.
- `inspect` di taste non raggiunge gli stati che chiedono un clic, e fotografa
  circa due secondi dopo il caricamento: per gli stati servono una copia
  preparata e le nostre fotografie.
- `impeccable detect` con `--window-size=375,812` in Chrome 156 headless dà
  `innerWidth` 500: l'Assessment B ha dovuto emulare le misure via CDP.

## 9. Le decisioni per l'autore

Ognuna con una domanda chiusa; la mia risposta per prima.

1. **Le scelte delle preparazioni al telefono: prima i quattro bersagli o
   prima le scelte in vista?** (n. 5, nota 1)
   - **(a) le scelte in vista**: tolta la striscia bianca, R-RIF-22 conta solo
     l'avvio e il ritorno, non le scelte sotto;
   - (b) le scelte chiuse in un «Cambia» sotto l'avvio, che tiene i quattro
     bersagli;
   - (c) com'è.
2. **La correzione delle Statistiche va prima di tutto il resto, da sola?**
   (n. 1)
   - **(a) sì**: un prompt piccolo su `main`, prima il controllo rosso poi la
     pagina, e un rilascio di correzione;
   - (b) dentro il prossimo giro di disegno.
3. **Dopo una risposta sbagliata, al telefono, che cosa deve stare nel primo
   schermo?** (n. 3)
   - **(a) la risposta scelta e la corretta**, con verdetto e tag sotto;
   - (b) com'è, perché R-RIF-17 basta.
4. **La larghezza da tablet entra nei controlli?** (n. 2)
   - **(a) sì, 768 in T-07**;
   - (b) no, il sito è per telefono e computer.
5. **Dopo un accesso sbagliato dall'avatar, che cosa si offre?** (n. 9)
   - **(a) il modulo resta compilato**, con «Riprova» e «Crea l'account con
     *nome@…*» di pari peso, senza `role="alert"`;
   - (b) com'è, con l'email non modificabile e l'azione piena di creazione.
6. **La Home al telefono deve nominare il carteggio come prima prova?** (n. 21)
   - **(a) sì, una riga** («L'esame comincia dal carteggio: si prepara nel
     Carteggio»);
   - (b) no, la Home al telefono resta corta.
7. **Le pagine legali da sole prendono il tema della Regata?** (n. 29)
   - **(a) sì**, con 65ch, `h2` veri e un indice;
   - (b) solo la misura delle righe;
   - (c) com'è.
8. **Le ombre e le sfocature, oggi «da decidere» nel registro?** (n. 39)
   - **(a) un'ombra sola**, per i dialoghi, e nessuna sfocatura sotto la barra;
   - (b) com'è, con la riga del registro che diventa «eccezione».
9. **I colori sulle righe delle sessioni nelle Statistiche?** (n. 23)
   - **(a) via**: le righe dicono i numeri, non un voto;
   - (b) com'è.

## 10. Che cosa non ho controllato

- **Nessuna persona.** Le tre persone del §1 e quelle di impeccable sono
  immaginate dagli Assessment A.
- **Safari e un telefono vero**: nessuno dei due. Il contorno sul titolo (nota 4)
  va guardato lì, perché Safari potrebbe mostrarlo anche al tocco.
- **Il gesto vero**: i clic degli stati preparati sono sintetici; alcuni A
  hanno usato il clic vero del browser integrato, senza account.
- **Gli stati con l'account a 375×667**: non fotografati (il limite degli
  accessi del server). E gli stati con l'account con un guasto (offline, `401`
  durante il lavoro, conflitto, azzeramento altrove) non sono stati preparati.
- **L'avviso accanto a «Inizia» in Esame con l'account** (n. 28): dedotto dal
  codice, non visto.
- **Un lettore di schermo, lo zoom al 200 %, il testo ingrandito**: non fatti
  (R-RIF-10, R-RIF-15 restano dell'autore).
- **Le prestazioni**: solo i pesi dei file, nessuna misura di caricamento.
- **La Home a pannelli in movimento**: le fotografie sono ferme; il movimento
  l'ha guardato solo l'overlay di B.
- **Le suite**: non lanciate, perché `site/` e `tests/` non sono cambiati.

## 11. File

Entrano nel repo questo README e le 42 fotografie citate (40 PNG delle nostre
misure, la fotografia di un tema aperto presa dall'Assessment A delle
Statistiche, quella di taste a 768). I file di lavoro — le 178 fotografie, i
rapporti degli agenti, i JSON di detect e di inspect, la copia del sito con
gli stati, il server degli account temporaneo — sono rimasti nella cartella
temporanea della sessione, fuori dal commit.

## Le decisioni dell'autore (13 dicembre 2026)

Prese dall'autore su una pagina di revisione preparata dalla regia, con la
proposta di P-120 e, dove c'era, il parere dell'advisor
(`docs/collaudo-p121/parere-advisor-2026-12-13.md`). Tutte e nove come
proposto; una ha una nota che cambia più della domanda.

| # | Che cosa | Decisione |
|---|---|---|
| 1 | Le scelte nelle preparazioni, al telefono | Le scelte in vista subito sotto l'avvio, e la regola dei quattro bersagli (R-RIF-22) conta soltanto avvio e ritorno |
| 2 | La correzione delle Statistiche (il P0) | Prima di tutto e da sola: un controllo rosso che non usi lo stesso oracolo del raccordo, la correzione, e un rilascio PATCH |
| 3 | Dopo una risposta sbagliata, al telefono | Nel primo schermo la risposta scelta e quella corretta, con verdetto e tag sotto |
| 4 | 768 px | I controlli misurano anche 768 px |
| 5 | Dopo un `401` dall'avatar | Il modulo resta compilato, «Riprova» e «Crea l'account con questi dati» con lo stesso peso, nessun avviso rosso |
| 6 | Il carteggio nella Home al telefono | Sì, anche al telefono: una riga sul carteggio o la piccola mappa delle sezioni. **Con una nota, qui sotto** |
| 7 | Privacy e condizioni | Prendono l'aspetto del sito: righe più corte, titoli veri, un indice |
| 8 | Ombre e sfocature | Un'ombra sola, per le finestre sopra la pagina; nessuna sfocatura |
| 9 | I colori sulle sessioni delle Statistiche | Via: le righe dicono i numeri, non un voto |

**La nota della decisione 6, con le parole dell'autore:** «nonostante durante
l'esame il carteggio sia la prima prova, l'app non deve essere basata su
questo, anche nell'ottica di servire, e non confondere, gli utenti che fanno
l'esame entro le 12 miglia. quindi propongo questo ordine: quiz, vela,
carteggio».

Che cosa ne legge la regia, da confermare nel prompt che la realizza: dove il
sito elenca le parti dell'esame o le sezioni — la Home al telefono e i pannelli
al computer, «Com'è fatto l'esame», le righe di Esame — l'ordine è quiz base,
vela, carteggio, e il carteggio non è presentato come la prova che decide il
resto. Il menu (Home · Esame · Allenati · Carteggio · Statistiche) è già in
quest'ordine. Restano da guardare: le frasi che oggi dicono «la prima prova»
o «eliminatoria» (Esame, la riga del Carteggio, il §6.1 di
`docs/porte-progetto.md`, i pannelli della Home), la decisione 3 di P-121 — la
riga del carteggio sopra «Inizia la prova» —, che va tenuta senza dire che il
carteggio viene prima, e il fatto che chi fa l'esame entro le 12 miglia ha un
carteggio suo (`carteggio_e12.json`, Q-AMBITO, ancora fuori dalla pagina).
