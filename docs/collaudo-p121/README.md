# P-121 — la struttura e la navigazione del sito, per compiti

**Data:** 13 dicembre 2026. **Sessione:** P-121, Claude, worktree
`claude/p121-analisi-navigazione-d1d41f`. **Forma:** il §7 di
`docs/procedure-disegno.md`, procedura A, con in più la tabella per compito che
il prompt chiede. **Sola lettura:** nessun file di `site/`, `tests/`, del motore,
di `server/` o dei dati è cambiato; nemmeno `PRODUCT.md`, `DESIGN.md` (che non
c'è), la procedura o `docs/porte-progetto.md`.

P-120 ha guardato una sezione alla volta. Questo documento guarda il sito intero
attraverso quello che chi studia ci viene a fare: venticinque compiti, nei tre
stati della Home, contando i tocchi veri e le scelte a ogni passo. Non decide
niente: le decisioni sono in fondo, per l'autore. Le decisioni che l'autore ha
già preso (§10 di `docs/porte-progetto.md`) si citano e non si ribaltano.

## 1. Bersaglio, stati, misure

- **Bersaglio:** `site/` al commit `15feabd` (main, la **v0.37.0** in linea più la
  coda), servito da `strumenti/serve.py` sulla porta **8797**. Mai aperto da file.
- **Il server degli account** del repo, avviato in locale sulla 8620 con un
  database temporaneo e una posta finta che scrive su file: un account finto
  (`studio@esempio.it`), confermato, con **389 righe sintetiche** (370 risposte
  base in nove giorni, 10 errori di ieri, 12 risposte vela, 3 segnalibri, 4
  esercizi di carteggio), data d'esame il 22 gennaio 2027 (fra 40 giorni),
  «Anche vela», «Prima patente». Quattro accessi in tutto. Nessun servizio
  remoto, nessun account vero.
- **Come si è percorso:** Chrome headless guidato con il suo protocollo (una
  copia di `tests/browser.mjs` fuori dal repo, con un tocco vero:
  `Input.dispatchMouseEvent`). Ogni tocco cerca l'elemento per il **testo che si
  vede**, come lo cerca una persona; se non è nello schermo, prima lo porta in
  vista e conta uno scorrimento. Dopo ogni tocco: indirizzo, titoli visibili, e
  le cose toccabili nel primo schermo fuori dalla barra. Il registro è
  `giri.jsonl`, nella cartella temporanea della sessione.
- **Stati:** **H0** (nessuna risposta), **H1** (dieci risposte senza account,
  date nella stessa pagina subito prima del compito), **HA** (con l'account).
- **Misure:** tutti i compiti a **375×812**; a **1280×800** i compiti 01, 02, 03,
  12 e il runner in H0, e le cinque sezioni nelle misure di B. 375×667 non
  rifatto: P-120 l'ha guardato superficie per superficie.
- **Modalità** (impeccable): *Operate*, salvo la presentazione della Home H0
  (*Persuade*) e le pagine legali (*Read*).
- **Cartella temporanea:** `/private/tmp/claude-501/s/171210553247/scratchpad/p121/`
  (registro, 140 fotografie, rapporti degli agenti, JSON del rilevatore). Nel
  repo entrano questo README e 35 fotografie.

## 2. Versioni e modo del giudizio

| Skill | Versione | Che cosa ha fatto |
|---|---|---|
| impeccable | 4.7.1 | critique, con il bersaglio «la navigazione del sito»; `detect` su 9 indirizzi × 2 misure; l'overlay nel browser su 6 schede |
| intent:organize | dal plugin Intent installato | l'analisi dell'organizzazione: lo schema delle sezioni, i nomi, le funzioni minori, gli alias (§6). La sua domanda iniziale («vuoi una visualizzazione?») non è stata fatta: l'autore non c'è, e uno schema in testo basta |
| intent:journey | 1.6.0 | le mappe dei percorsi principali, con stati d'errore e vicoli ciechi (§7) |
| taste | 2.1.5 | solo per come si vede il menu: la regola 6 di `references/app-screens.md` («Navigation recedes»), la domanda 7 del §2.7, il §3.2 (§5). `lint` e `inspect` non rifatti: niente è cambiato da P-120 |
| UI UX Pro Max | 2.15.0 | `search.py --domain ux`, una ricerca per esito; mai `--persist` né `--design-system` |

**Il giudizio è a due agenti, quindi niente riga `⚠️ DEGRADED`.**

- **Assessment A** (giudizio, senza rilevatore): un agente isolato con le
  fotografie e il registro dei percorsi, `PRODUCT.md`, la specifica, il progetto
  delle porte e il README di P-120, e il permesso di guardare il sito vivo senza
  accedere.
- **Assessment B** (rilevatore e browser): un agente isolato, sugli indirizzi
  dove passano i percorsi, più le misure della barra che il rilevatore non fa.
- **Scostamenti dichiarati:** critique.md vuole un bersaglio solo (un file o un
  indirizzo); qui il bersaglio è un insieme di percorsi, quindi B ha lavorato su
  nove indirizzi e A sul registro. B è finito prima di A, e il suo rapporto è
  arrivato nel contesto principale mentre A lavorava: A non l'ha visto (era
  isolato), ma la sintesi non ha aspettato A per leggerlo. critique.md chiede
  anche di fare domande all'utente prima del piano: l'autore non c'è, e le
  domande sono diventate le decisioni del §13. Nessuno snapshot in
  `.impeccable/critique/`: la persistenza scriverebbe nel repo.


## 3. I punteggi

### Nielsen, per la navigazione (su 40), dall'Assessment A

| # | Euristica | Punti | Il motivo, in una riga |
|---|---|---|---|
| 1 | Visibilità dello stato | 2 | la barra dice la sezione, ma non si vede che cosa si è scelto: toccato «Meteorologia», preparazione e runner dicono «Scegli tu»; la prova di carteggio interrotta si chiama «Valutazione in corso» |
| 2 | Corrispondenza col mondo reale | 2 | «Scegli tu» vuol dire due cose; la bozza ha quattro nomi (lavoro, bozza, valutazione, confronto); in schermata «raggruppamento da verificare», «IndexedDB» |
| 3 | Controllo e uscite | 2 | Esc e Indietro funzionano nel modulo, nelle preparazioni e nel runner; ma la preparazione dei Segnali non ha un ritorno e Esc non fa niente, e la bozza del carteggio è un vicolo cieco |
| 4 | Coerenza | 2 | sei forme di uscita («Torna ad Allenati», «Cambia attività», «Torna ad Allenati · Carteggio», «×», «Termina l'attività», «Scegli un'altra attività»); i temi in maiuscolo nelle Statistiche e no in Allenati |
| 5 | Prevenzione degli errori | 3 | gli alias, il runner che non si apre da un indirizzo, la conferma della consegna, l'uscita trattenuta da una bozza; ma «Inizia la prova» si offre e poi si rifiuta |
| 6 | Riconoscere invece di ricordare | 2 | le Sessioni sono righe uguali «Allenamento consigliato»; «Dati» apre Info; la data d'esame sta in tre posti con tre nomi |
| 7 | Flessibilità ed efficienza | 3 | molte strade (temi, «Da rifare · N», «Segnate · N», ricerca, tasti 1 2 3); ma gli errori di ieri chiedono quattro tocchi e due scorrimenti lunghi (Statistiche è alta 3.990 px) |
| 8 | Estetica e minimalismo | 2 | Allenati ha 14 decisioni in una pagina; il Profilo 8 pulsanti uguali nel primo schermo; il riepilogo 7 uscite |
| 9 | Riconoscere e correggere gli errori | 2 | l'errore della bozza nomina azioni che sullo schermo non ci sono; `/allenati` è un 404 in testo |
| 10 | Aiuto | 3 | aiuti nel contesto (la riga di Esame, «Perché qui manca lo storico», «Com'è fatto l'esame»); nessun posto fisso, rimandato dall'autore (decisione 7 del §10.1) |
| | **Totale** | **23/40** | **Accettabile** (banda 20–27) |

Per confronto, P-120 ha dato da 22 a 29 per sezione: la navigazione è sotto la
media delle sezioni, perché i suoi difetti stanno **fra** le pagine (nomi,
ritorni, stati che passano da una sezione all'altra), dove una critique per
sezione non guarda.

### Carico cognitivo

Quattro voci su otto falliscono: **carico alto**. Passano il fuoco unico, il
raggruppamento, la gerarchia (un pulsante pieno per superficie) e la rivelazione
progressiva (`details` di Esame, i temi che si aprono). Falliscono: i blocchi da
al più quattro; una cosa alla volta (in Scegli tu «Inizia» sta sopra e le scelte
sotto la piega: si agisce prima di decidere); le scelte minime; la memoria di
lavoro (la preparazione non ripete il tema toccato, le Sessioni non si
distinguono, la data si deve ricordare dove sta).

**Punti di decisione con più di quattro opzioni** (fotografie e sonda di A, non
il conteggio del mio registro, che sotto un dialogo conta anche la pagina):

| Dove | Opzioni | Fotografia |
|---|---|---|
| Allenati, la pagina intera | 14: 2 porte, 8 temi, «Da rifare · N», «Segnate · N», la ricerca (campo, banca, «Cerca»), «Gioca ai Segnali» | `c02-allenati-h0-375x812.png`, `c02-allenati-h0-1280x800.png` |
| Il riepilogo di un allenamento con errori | 7: «Riprova questi N», «Rivedi gli errori», «Rivedi le risposte», il ritorno, «Scegli un'altra attività», «Crea un account e salva», «Continua senza account» | `c07-riepilogo-h1-375x812.png` |
| Il Profilo con l'account | 8 nel primo schermo, 11 in tutto, tutti uguali | `c08-profilo-ha-375x812.png` |
| Il modulo dall'avatar senza account | 15, fra cui 4 porte del Profilo e 3 legali | `c07-modulo-h0-375x812.png` (P-120 n. 8) |
| Scegli tu sulla carta | 9 nella stessa vista | `c04-prep-h0-375x812.png` |
| La preparazione dei Segnali | 5 nel primo schermo | `c06-prep-h0-375x812.png` |

### Il rilevatore di impeccable (Assessment B)

`detect --json` su 9 indirizzi × 2 misure (le cinque sezioni, `/app`,
`/?sezione=progressi`, `/?sezione=allenati&segmento=carteggio`, `/allenati`).
B ha verificato che a 375 la misura è vera (`innerWidth` 375, ripetuta con
l'emulazione via CDP: conteggi identici). **Tutti gli avvisi sono consultivi:**
cinque `straggler` (una parola sola sull'ultima riga: Home, Esame, Carteggio) e
la carta della Home come `shape-assembled-illustration` (**falso positivo**: è un
disegno di contenuto). Nessun avviso su Allenati, Statistiche e gli alias.
`/allenati` esce con 1: «la pagina ha restituito un errore (HTTP 404)». L'overlay
iniettato nel browser su sei schede: «3 anti-patterns found» sulla Home a 375 (gli
stessi della riga di comando), «No anti-patterns found» altrove. **Il rilevatore
non vede la navigazione**: le sue regole sono di pagina, e i difetti di questa
analisi stanno fra le pagine.

**Le misure della barra**, che il rilevatore non fa (B):

| | 375×812 | 1280×800 |
|---|---|---|
| Voci | 5 link con `href` canonico | le stesse 5 |
| Posizione | fissa in basso, alta 70 px (8,6 % dello schermo) | nell'intestazione, alta 88 px |
| Bersagli | 44, 44, 45, 58, 65 × 69 px | da 72 a 108 × 87 px |
| Voce attiva | `aria-current="page"` e una barretta di 3 px; **colore dell'attiva e delle altre a 1,04:1 fra loro**, peso 700 per tutte | lo stesso, con la barretta sotto |
| Scorrendo | la barra resta; **l'intestazione se ne va, e con lei l'avatar** (−649 px sulla Home) | l'intestazione resta |
| Un `<title>` e un h1 visibile per sezione | sì, tutti e cinque | sì |
| Gli alias | arrivano all'indirizzo canonico con la voce giusta accesa | lo stesso |
| `/allenati` | «404 Not Found» in testo, senza meta viewport (a 375 `innerWidth` 981) | lo stesso |


## 4. I compiti, uno per riga

Misurati con tocchi veri, a 375×812, dalla Home. **Tocchi**: quelli che portano alla
prima domanda o alla meta (atteso dal §7.6 → misurato); **sc.** sono gli scorrimenti
che il percorso ha chiesto prima di un tocco, contati a parte (un tocco del §7.6 non
conta lo scorrimento). **Scelte**: quante cose si toccano nel primo schermo di ogni
passo, fuori dalla barra e dall'avatar; ■ è il pulsante pieno. Le tre persone della
specifica: **Z** chi comincia da zero, **F** chi è in formazione, **R** chi ripassa
sotto esame. Fra parentesi il compito di N-01 dove c'è.

| Compito | Stato | Persona | Tocchi atteso → misurato | Scelte per passo | Parole che il percorso chiede di capire | Dove si esita | Ritorno | Esito |
|---|---|---|---|---|---|---|---|---|
| 01 Simulare il quiz base | H0, H1, HA | Z, R | 2 → 2, 0 sc. | Home 2 (■1) · Esame 4 (■1) · runner 6 | «Aggiungi le 5 domande di vela» (sembra un'etichetta, P-120 n. 28); «Consegna la prova» | in Esame, l'interruttore della vela e il `details` «Che cosa stai preparando?» stanno fra il titolo e «Inizia» | il risultato offre «Torna alla Home» (origine vera) mentre la barra accende Esame | riuscito |
| 02 Quiz su un argomento | H0, H1, HA | F | 3 → 3, 1 sc. | Allenati 3 (■1) · temi sotto la piega · Scegli tu 2 (■1) · runner 7 | «Scegli tu già compilato con quell'argomento»; «Ne aprirai 20» | **la preparazione non dice quale argomento**: «120 quesiti con questa selezione», Meteorologia non è scritto nel primo schermo (`c02-scegli-h0-375x812.png`) | «Torna ad Allenati» torna al tema, con lo scorrimento (`c02-ritorno-h0-375x812.png`) | riuscito, con un'esitazione |
| 03 Esercizi consigliati (giro) | H0, H1 | F | 3 → 3, 0 sc. | Carteggio 4 (■1) · prep 2 (■1) | «Esercizi consigliati» accanto a «Allenamento consigliato» | la porta è una scheda intera senza un pulsante, mentre in Allenati la stessa porta ha un pulsante (`c03-carteggio-h0-375x812.png`) | — | riuscito |
| 04 A tappeto | H0, H1 | F | 4 → 4, 2 sc. | Carteggio 4 · Scegli tu 2 (■1): **nessuna scelta nel primo schermo** · «Mai fatti» sotto la piega | «Scegli tu» si chiama come la porta dei quiz, con altre scelte | si arriva a una pagina intitolata «Scegli tu» che nel primo schermo non fa scegliere niente (`c04-prep-h0-375x812.png`) | «Cambia attività», non «Torna al Carteggio» come dice il §5.3 | riuscito, con due scorrimenti |
| 05 Prova di carteggio | H0, H1, HA | Z, R | 3 → 3, 0 sc. | Carteggio 3–4 (■1) · prep 2 (■1) · runner 7–11 | «Simulazione d'esame» (nel Carteggio; «Esame» nella barra sono i quiz); «Q-CART4:» | — | dal runner «Torna al Carteggio» porta alla preparazione, non al Carteggio | riuscito |
| 06 Segnali | H0, H1 | F | 3 → 3, 1 sc. | Allenati 3 · riquadro in fondo · prep 5 | «extra banca» | il riquadro sta dopo otto temi e la ricerca | «Torna ad Allenati» | riuscito |
| 07 Registrarsi dal risultato | H0, H1 | Z | = → 4 dopo le risposte, 1 sc. | riepilogo **5** (■1) + invito sotto la piega · modulo 10 | «Crea un account e salva» → il modulo dice «Conserva le risposte» e «Continua» | l'invito sta sotto le cinque uscite del riepilogo (`c07-riepilogo-h1-375x812.png`) | «Scegli un'altra attività» nel modulo | riuscito (fino al modulo; nessun account creato) |
| 08 Registrarsi / accedere dalla Home | H0 · H1 · HA | Z · Z · R | H0 1 → 1 · H1 = → 1 + 1 sc. · HA 1 → 1 | modulo 7–10 · Profilo 11 pulsanti uguali | «Accedi» con l'icona di Info (ⓘ); «Continua» | in H1 l'invito sta sotto la piega della Home; in HA il Profilo è un elenco di 11 (`c08-profilo-ha-375x812.png`, P-120 n. 10) | Chiudi | riuscito |
| 09 Privacy | H0, H1 | Z | = → 1, 1 sc. (in fondo alla Home, 2.203 px) | piè di pagina | — | solo nel piè di pagina | si apre sopra il lavoro | riuscito |
| 10 Condizioni | H0, H1 | Z | = → 2 | modulo 7 | «condizioni per l'account» | — | scheda nuova (P-58) | riuscito |
| 11 Tornare indietro | H0, H1 | Z, F | 2 → 2 alla domanda, + 2 al ritorno | prep 2 · runner 4–6 · riepilogo 3–5 | «Termina l'attività» | — | «Torna alla Home», pieno quando non ci sono errori | riuscito |
| 12 Trovare i progressi | H0, H1, HA | R | 1 → 1 | Statistiche 4–7 | «Dove pesa di più adesso»; «Prova 295 mai visti» | in H0 e H1 la sezione è quasi vuota e dice «Vai ad Allenati» (`c12-stat-h0-375x812.png`) | barra | riuscito |
| Rifai da Statistiche | HA | R | 4 → 4, 2 sc. | Statistiche 4 · tema aperto 6 · Scegli tu 2 (■1) | «Rifai 10 errori» | Scegli tu dice «da Statistiche» ma non quale tema né «Da rifare» (`rifai-scegli-ha-375x812.png`) | «Torna alle Statistiche» | riuscito |
| Allena da Statistiche | HA | R | 4 → 4, 1 sc. | come sopra | «Allena» (apre «Mai viste · 20», decisione 22) | il nome non dice che apre i mai visti | «Torna alle Statistiche» | riuscito |
| Segnate | HA | F, R | 3 → 3, 1 sc. | Allenati 2 · «Segnate · 3» sotto i temi | «Segnate» | la scorciatoia sta in fondo ai temi | «Torna ad Allenati» | riuscito |
| Cerca per numero | H0, H1 | F | 4 → 4, 1 sc. + scrittura | Allenati 3 · risultati 8 | «Numero del decreto»; «Numeri che lo completano» | la casella sta sotto gli otto temi | «Torna ad Allenati» | riuscito |
| Rifare gli errori di ieri | HA | R | — → 4 + lo scorrimento fino a «Sessioni» in fondo alle Statistiche | Statistiche → Sessioni (10 righe colorate) → Revisione → «Riprova» → «Inizia la riprova» | «Revisione dell'attività», «raggruppamento da verificare» | la strada c'è ma sta in fondo a una pagina lunga; «Da rifare · 93» in Allenati apre tutti gli errori di sempre, non quelli di ieri (`ieri-sessioni-ha-375x812.png`, `ieri-riprova-ha-375x812.png`) | «Torna alla revisione» | riuscito, ma solo per chi sa dove guardare |
| Capire che cosa manca prima dell'esame | H0 · HA | Z · R | — → 1 (Statistiche) o 1 (Esame) | Statistiche 4 · Esame 4 | «Dove pesa di più adesso», «in ballo», «mai visti 1169» | **nessuna superficie risponde**: la data (22 gennaio, fra 40 giorni) compare solo nel sommario di Esame; le Statistiche parlano dei quiz base, la vela sta dietro un interruttore, il carteggio compare solo fra le prove consegnate in fondo (`manca-stat-ha-375x812.png`, `manca-esame-ha-375x812.png`) | — | **non riuscito** |
| Riprendere una prova di carteggio interrotta | HA | R | — → 1 dopo la ricarica, ma con due trappole | Carteggio, in fondo: «Valutazione in corso» · «Riapri il lavoro» ■ | «Valutazione in corso», «Riprendi il confronto» | **«/» non apre la Home**: porta al Carteggio, scorso fino alla scheda in fondo (`bozza-home-ha-375x812.png`); e da «Torna al Carteggio» del runner si arriva alla preparazione, dove «Inizia la prova» risponde con un errore rosso senza un'azione (`bozza-torna-ha-375x812.png`, `bozza-inizia-di-nuovo-ha-375x812.png`) | «Riapri il lavoro» riporta testo e scadenza | riuscito dalla ricarica; **vicolo cieco** dalla preparazione |
| Cambiare «che cosa stai preparando?» e la data | HA | R | — → 2 (Esame) o 2 (Profilo) | Esame: il sommario sotto «Inizia» · Profilo: 3 porte per 2 pannelli | «Abilitazione», «Conseguimento» | «Data d'esame» del Profilo apre «Che cosa stai preparando?» (`data-profilo-ha-375x812.png`, P-120 n. 15) | Chiudi | riuscito |
| Scaricare i progressi | HA | R | — → 3, 3 sc. | Profilo 11 · «Dati» apre «Info e diagnostica» · «Scarica» dopo «Versione» e l'archivio | «Info e diagnostica», «IndexedDB» | «Dati» non apre i dati (`dati-ha-375x812.png`) | Chiudi | riuscito (file scaricato) |
| Uscire dall'account | HA | — | — → 2, 1 sc. | Profilo: «Esci» è l'undicesimo pulsante | «Esci da tutti i dispositivi» accanto a «Esci» | con una bozza aperta: pieno «Scarta il lavoro ed esci» (`esci-ha-375x812.png`, P-120 dark pattern) | «Resta qui» | trattenuto, giustamente |
| Tornare alla Home da un runner a metà | H0, H1 | Z | — → 2 | runner: la barra non c'è; restano il marchio e «Termina l'attività» | «Termina l'attività» | il marchio chiede «Vuoi uscire dall'attività?»: corretto, ma nessuna voce lo dice | riepilogo → «Torna alla Home» | riuscito |
| Arrivare da un link vecchio | H0, H1 | tutti | 0 | — | — | `/app`, `/?sezione=progressi`, `/?sezione=allenati&segmento=carteggio` e `…segnali` arrivano all'indirizzo canonico, con la voce giusta accesa; **`/allenati` è «404 Not Found» in testo**, senza barra né link (`vecchio--allenati-h0-375x812.png`) | — | riuscito, salvo `/allenati` |

## 5. taste, solo per come si vede il menu

Nessun FAIL o WARN nuovo: `lint` e `inspect` non sono rifatti, perché da P-120
non è cambiato niente (lì: 3 FAIL e 26 WARN nel lint, `overflow` vero a 768 px
nell'intestazione, P-120 n. 2). Le tre domande del prompt, guardate sulle
fotografie:

- **Regola 6, «Navigation recedes»: sì.** Cinque parole con un'icona sottile,
  nessuna pillola colorata, nessuna barra laterale piena; al computer cinque
  link di testo. L'unica cosa che taste chiederebbe in più va nel senso opposto
  al nostro difetto: la voce attiva come «un cambio di colore del testo» (§3.2),
  mentre da noi il colore non cambia (1,04:1) e resta la sola barretta (n. 11 della
  tabella).
- **Domanda 7 del §2.7, «al telefono la navigazione è piegata?»: no, e non si
  applica.** taste ha studiato schermate da computer; al telefono la barra in
  basso a cinque voci è la convenzione delle app ed è la decisione 17 del §10.2.
  Riga proposta per il registro (§12).
- **§3.2, la barra:** il prodotto è nominato (il marchio), le voci hanno la
  parola (non solo l'icona), nessun numero sulle voci, nessuna voce che scorre
  dentro la pagina. «Accedi» porta l'icona di Info (ⓘ), che dice un'altra cosa
  (n. 17 della tabella).

## 6. L'organizzazione, con intent:organize

**La forma.** È un hub a cinque raggi (*hub-and-spoke*, nel lessico di organize):
cinque sezioni nella barra, ognuna con le sue porte, e un avatar che apre un
pannello comune. Per un'app da telefono con poche destinazioni è il modello
giusto, e i numeri lo confermano: cinque voci con la parola sotto, 44–65 px di
larghezza al telefono, la voce attiva con `aria-current="page"`, nessuna voce
che porta dentro la pagina corrente. **Lo scheletro regge; quello che non regge
sta nei nomi e nelle cose che non hanno una casa.**

```
Rotta Giusta
├── Home          (H0: presentazione · H1: + «Le attività di questa pagina», invito · HA: «Che cosa vuoi fare adesso?»)
├── Esame         la simulazione dei quiz (base, + vela); una riga che manda al Carteggio
├── Allenati      Allenamento consigliato · Scegli tu · 8 temi · Da rifare · Segnate · Cerca per numero · Segnali (extra)
├── Carteggio     Simulazione d'esame · Esercizi consigliati · Scegli tu · Che tecnica serve? · Come funziona · bozza in corso
├── Statistiche   Dove pesa di più · mappa a cinque stati · prove · andamento · sessioni (→ revisione → riprova)
└── avatar        Accedi/Account → Profilo: account, data, «che cosa stai preparando?», Dati, Info, legali
```

**Le parole che vogliono dire due cose.** È il difetto di organizzazione più
grande, e nessun controllo lo vede perché ogni etichetta, da sola, è giusta.

| Parola | Dove vuol dire una cosa | Dove ne vuol dire un'altra | Che cosa costa |
|---|---|---|---|
| **Esame** | la voce della barra: la simulazione dei **quiz** | «Simulazione d'esame» nel Carteggio: la simulazione del **carteggio**; «Com'è fatto l'esame»: le tre prove | chi comincia da zero cerca la prova eliminatoria sotto «Esame» e trova i quiz; la riga che lo manda al Carteggio (decisione 20) c'è, sotto «Inizia la prova» |
| **Scegli tu** | in Allenati: dove, che cosa, quante sui quiz | nel Carteggio: tecnica, argomento o carta | voluto (decisione 16, la coppia «consigliato / Scegli tu»), ed è coerente; ma il titolo della preparazione è solo «Scegli tu», e nel primo schermo non si sceglie niente |
| **Prova** | «la prova d'esame», «Inizia la prova», «Consegna la prova» | «Prova 295 mai visti» nelle Statistiche: *prova a fare* | nella stessa app il verbo e il nome si confondono; «Prova 295 mai visti» si legge come «295 prove» |
| **Allenamento consigliato** | una porta di Allenati (titolo **e** pulsante con le stesse parole) | in HA la Home dice «Apri l'allenamento consigliato»; in H0 la stessa cosa è «Allenati con 10 domande» | tre nomi per una porta; e «Allenati» è sia la sezione sia il verbo dell'invito |
| **Dati** | la voce del Profilo | apre «Info e diagnostica» | la porta non porta dove dice (P-120 n. 15) |
| **Torna al Carteggio** | dal runner della carta | arriva alla preparazione della simulazione, non al Carteggio | il ritorno nomina un posto e ne apre un altro |
| **Valutazione in corso** | la scheda della bozza nel Carteggio | il lavoro non è stato consegnato: non c'è niente da valutare | «Riprendi il confronto» nel messaggio d'errore, per una prova senza confronto |

**Le funzioni minori: dove stanno.**

| Funzione | Dove sta | Si trova? |
|---|---|---|
| Cerca per numero | Allenati, sotto gli otto temi | sì, con uno scorrimento; il nome «numero del decreto» è giusto per chi ha il libro |
| Segnalibri | Allenati, «Segnate · N», solo sopra zero, sotto i temi; e «Segnate» in Scegli tu | sì per chi ne ha messo uno; chi non ne ha non sa che esistono, ed è voluto (decisione 3) |
| Segnali | Allenati, riquadro in fondo | sì, ultimo della pagina |
| «Che tecnica serve?» | Carteggio, quarta porta | sì |
| Profilo, Dati, Info | avatar | «Accedi» porta l'icona di Info (ⓘ) senza account; con l'account diventa «Account», senza icona |
| Data d'esame | Esame (nel sommario) e Profilo (tre porte per due pannelli) | sì, due case: polygerarchia accettabile, nomi no |
| Sessioni e riprova | in fondo alle Statistiche | solo per chi sa che c'è |
| Privacy, condizioni | piè di pagina, modulo | sì |

**Gli alias degli indirizzi di ieri** funzionano tutti e scrivono l'indirizzo
canonico (misurato da B e da me): `/app` → Allenati, `/?sezione=progressi` →
Statistiche, `/?sezione=allenati&segmento=carteggio` → Carteggio, `…segnali` →
la preparazione dei Segnali. Chi arriva capisce dove è, perché la voce giusta
si accende. Resta `/allenati`, che non è un alias ma un percorso: l'host
risponde «404 Not Found» in testo semplice, senza meta viewport, e non c'è un
modo di tornare (§6.3 della specifica: il sito non lo produce, ma chi lo scrive
a mano o lo ha fra i preferiti dei tempi di `/app` ci finisce).

**Che cosa manca come casa.** «Quanto manca all'esame» non ha un posto: la data
sta in un sommario di Esame, la copertura nelle Statistiche (solo quiz base, la
vela dietro un interruttore), il carteggio solo fra le prove consegnate, autovalutate, in fondo.
Organize lo chiama un *orphan*: un bisogno senza una casa nell'albero. Per chi
ripassa sotto esame è la domanda principale (specifica §1).

**Le prove che organize chiederebbe.** Un tree test con le cinque voci e i compiti
di questa tabella, una prova dei cinque secondi sulla barra (che cosa trovi sotto
«Esame»?). Non fatte: nessuna persona (§12).

## 7. I percorsi, con intent:journey

Per i compiti più importanti, la mappa: dove si entra, i passi, gli stati
d'errore, i vicoli ciechi e le uscite. **→** è un tocco, **⇢** uno scorrimento.

**01 Simulare il quiz base.**
Home → «Simula il quiz base» → Esame (interruttore della vela, il sommario delle
scelte, l'avviso, «Inizia la prova») → runner (nessuna correzione) → «Consegna la
prova» → conferma in pagina («Consegna» / «Continua la prova») → risultato.
Uscite: il marchio (chiede di uscire), «Consegna la prova». Stati: senza
risposte la consegna dà «Prova non superata» con 20 senza risposta (giusto, ma la
conferma non lo dice prima, P-120 n. 27). Ritorno: «Torna alla Home»; la barra
intanto accende «Esame». Nessun vicolo cieco.

**02 Quiz su un argomento.**
Home → Allenati ⇢ tema → Scegli tu (già compilato, ma **non dice quale tema**;
le scelte sono sotto la piega) → «Inizia i quiz» → runner → «Termina l'attività»
→ riepilogo → «Torna ad Allenati», al tema. Stato d'errore: lettura incompleta e
selezione vuota hanno le loro frasi (§4.3 del progetto), non provate qui. Il
punto debole è l'orientamento nella preparazione: chi ha toccato «Meteorologia»
non ritrova la parola.

**05 Prova di carteggio.**
Home → Carteggio → «Prepara la simulazione» → preparazione (condizioni, «Sei tu a
giudicare», Q-CART4) → «Inizia la prova» → runner (4 esercizi, tempo) →
«Consegna» → confronto → giudizi → riepilogo. Con l'account il lavoro è una bozza.
**Il vicolo cieco:** dal runner «Torna al Carteggio» → preparazione → «Inizia la
prova» → errore rosso «Hai una valutazione di carteggio in corso. Riprendi il
confronto o scarta il lavoro prima di iniziarne un'altra.» senza un pulsante: la
ripresa sta in fondo al Carteggio, dopo «Come funziona» e «Vedi un esempio».
**Il dirottamento:** con una bozza aperta, chi apre `/` arriva al Carteggio, alla
scheda «Valutazione in corso».

**11 Tornare indietro.**
Home → «Allenati con 10 domande» → preparazione (Quante 10) → «Inizia
l'allenamento» → una risposta → «Termina l'attività» → riepilogo parziale →
«Torna alla Home». Il ritorno nomina l'origine vera. Nessun vicolo cieco.

**12 Trovare i progressi.**
Home → Statistiche. H0/H1: «Le attività di questa pagina», «Vai ad Allenati» e
«Perché qui manca lo storico»; HA: «Dove pesa di più adesso», la mappa, le prove,
l'andamento, le sessioni. Un tocco, ma in HA i numeri della mappa per tema sono
quelli di tutta la banca (P-120 n. 1, P0): il percorso arriva, la meta mente.

**Rifare gli errori di ieri.**
Due strade, nessuna con quel nome. (a) Statistiche ⇢⇢ «Sessioni» → la riga di
ieri → Revisione → ⇢ «Riprova» → «Inizia la riprova»: quattro tocchi e uno
scorrimento lungo, e funziona. (b) Allenati → «Da rifare · 93» → tutti gli errori
aperti di sempre: più facile da trovare, ma non è quello che si chiedeva. Nessun
vicolo cieco; la strada giusta è nascosta.

**Capire che cosa manca prima dell'esame.**
Home (HA): «Che cosa vuoi fare adesso?», nessun conto dei giorni → Statistiche:
«Dove pesa di più adesso» sui quiz base, «Prova 295 mai visti», «Rifai 10
errori», la barra dei cinque stati (con i numeri di tutta la banca, P-120 n. 1) →
Esame: «Stai preparando: motore e vela, prima patente · esame il 22 gennaio», in un
sommario. **Nessuna meta**: il compito non ha una pagina che risponda; il
carteggio, la prova eliminatoria, compare solo nell'elenco delle prove consegnate delle Statistiche, e nessuna pagina conta i giorni che restano.


## 8. Le persone

Le tre della specifica, e i personaggi di impeccable che A ha scelto per un'app di
studio al telefono: **Jordan** (la prima volta), **Casey** (una mano, interrotta:
è il contesto d'uso dichiarato), **Riley** (Indietro, ricarica, link vecchi,
bozza). **Sam** no: nessuna prova con un lettore di schermo, e sarebbe stato
immaginato. Per ognuno, che cosa si rompe e dove.

| Persona | Che cosa si rompe | Dove |
|---|---|---|
| **Chi comincia da zero** (Z) | la Home al telefono non nomina il carteggio, e non c'è un link al Carteggio fra i suoi comandi (P-120 n. 21); cerca la prova eliminatoria sotto «Esame» e trova i quiz (n. 5); toccato un tema non lo ritrova scritto (n. 3); senza account le Statistiche offrono solo «Vai ad Allenati» | `home-h0-375x812.png`, `c01-esame-h0-375x812.png`, `c02-scegli-h0-375x812.png`, `c12-stat-h0-375x812.png` |
| **Chi è in formazione** (F) | c02 sono tre tocchi ma con uno scorrimento per arrivare al tema; c04 ha «Mai fatti» sotto la piega e poi si risale a «Inizia»; le due «Scegli tu» hanno ritorni diversi («Torna ad Allenati», «Cambia attività»); «Che tecnica serve?» torna «ad Allenati · Carteggio» (P-120 n. 34) | `c02-allenati-h0-375x812.png`, `c04-prep-h0-375x812.png` |
| **Chi ripassa sotto esame** (R) | le tre cose che cerca: gli errori di ieri (n. 9), quanto manca all'esame (n. 4), i numeri dei temi (P-120 n. 1, quelli di tutta la banca); e la prova di carteggio ripresa (n. 1, n. 2) | `ieri-sessioni-ha-375x812.png`, `manca-stat-ha-375x812.png`, `bozza-inizia-di-nuovo-ha-375x812.png` |
| **Jordan** | nel modulo «Accedi o crea un account» non trova una chiusura nel primo schermo e il pulsante dice «Continua» (P-120 n. 8); nella preparazione dei Segnali non vede come tornare (n. 6); «Attività interrotta» dopo aver finito (P-120 n. 26); «Allenati con 10 domande» lo porta in un posto che non si chiama Allenati (n. 13) | `c07-modulo-h0-375x812.png`, `c06-prep-h0-375x812.png`, `c11-riepilogo-h0-375x812.png` |
| **Casey** | interrotta a metà prova di carteggio, torna, tocca Carteggio: vede «Prepara la simulazione», la bozza è in fondo; tocca «Inizia la prova» e riceve un errore senza uscita (n. 1); nel runner della carta l'uscita è un «×» in alto, lontano dal pollice; uscendo dall'account con una bozza il pulsante pieno è «Scarta il lavoro ed esci» | `bozza-torna-ha-375x812.png`, `esci-ha-375x812.png` |
| **Riley** | `/allenati` dà il 404 in testo (n. 15); una ricarica con una bozza scavalca la Home (n. 2); nella preparazione dei Segnali Esc non fa niente, mentre nel modulo e nel runner sì (n. 6); «Data d'esame» del Profilo apre un altro pannello e Info offre «Accedi o apri Account» a chi è dentro (P-120 n. 15) | `vecchio--allenati-h0-375x812.png`, `bozza-home-ha-375x812.png`, `data-profilo-ha-375x812.png` |

## 9. I dark pattern, sui percorsi che chiedono una scelta

Il catalogo di Intent, con la filosofia accanto («un imbuto che c'è non si usa
contro chi ci passa»), sui cinque percorsi del prompt. **Nessun dark pattern.**

- **Registrarsi.** L'invito sta dopo le azioni del riepilogo e in fondo alla Home
  H1; «Continua senza account» lo chiude senza chiedere altro. Il pulsante che
  crea l'account e fa accettare le condizioni si chiama «Continua»: è un attrito,
  già in P-120.
- **Continuare senza account.** Un tocco, nessuna seconda domanda, e la frase
  dice la perdita senza drammi.
- **Uscire.** Trattenuto solo da fatti veri; con una bozza il pulsante pieno è
  «Scarta il lavoro ed esci», l'azione che perde il lavoro (attrito già in P-120;
  `esci-ha-375x812.png`). Non c'è «Riapri il lavoro» fra le scelte.
- **Azzerare.** Non rifatto (password e spunta, P-120).
- **Consegnare.** «Consegna» pieno e «Continua la prova» secondario, conferma in
  pagina; manca solo il prezzo delle risposte vuote (P-120 n. 27).
- **Il dirottamento della bozza** (n. 2) non è un dark pattern: non porta niente
  al sito, toglie solo la Home a chi la cerca. È un difetto di struttura.

## 10. La tabella dei difetti

«Chi»: **I-A** il giudizio di impeccable (Assessment A), **I-B** il rilevatore e
le misure del browser (Assessment B), **O** intent:organize, **J** intent:journey,
**T** taste, **M** la mia misura sui percorsi. Gravità come impeccable: P0 blocca
un compito, P1 un problema serio, P2 un fastidio con una via d'uscita, P3 una
rifinitura. «Che cosa farne»: **correggere**, **diventa una regola** (con il suo
controllo), **da decidere** (con il numero della decisione del §13), **scartato**.
Una decisione dell'autore si cita, non si ribalta. I difetti di una sola
schermata già in P-120 non si ripetono: sono nel §11.

| # | Difetto | Compito, stato | Chi | Regola o decisione nostra (che lo copre o lo contraddice) | Standard (UI UX Pro Max) | Gravità | Che cosa farne |
|---|---|---|---|---|---|---|---|
| 1 | **La prova di carteggio interrotta ha un vicolo cieco.** Dal runner, «Torna al Carteggio» porta alla preparazione della simulazione, non al Carteggio; lì «Inizia la prova» risponde con un avviso rosso, «Hai una valutazione di carteggio in corso. Riprendi il confronto o scarta il lavoro prima di iniziarne un'altra.», e nessun pulsante per farlo: la ripresa sta in fondo al Carteggio, dopo «Come funziona» e «Vedi un esempio». Dalla barra il Carteggio mostra nel primo schermo solo «Prepara la simulazione» | riprendere una prova interrotta, 05; HA | M, J, I-A | §7.6 della specifica; R-BOZZA-06 prova la ricarica, non questo ritorno | Error Recovery (Medium), «provide clear next steps» | **P1** | correggere: con una bozza la porta «Simulazione d'esame» e la sua preparazione dicono «Prova di carteggio in corso» con «Riprendi la prova» al posto di «Inizia», e l'avviso porta le sue due azioni; «Torna al Carteggio» torna al Carteggio. **Diventa una regola**: dal runner con del testo, «Torna al Carteggio» poi «Inizia la prova» ha in vista un'azione di ripresa |
| 2 | **Con una bozza aperta `/` non apre la Home.** `offriBozze()` chiama `mostraVista('cart')` e scorre alla scheda in fondo: l'indirizzo diventa `/?sezione=carteggio`, a ogni apertura e a ogni ricarica, finché la bozza c'è | ogni compito che parte dalla Home; HA | M, J, I-A | §6.3 (la Home è `/`); §7.6 («dopo una ricarica il lavoro **si propone**») | Back Button (High), «preserve navigation history properly» | **P1** | da decidere (decisione 1) |
| 3 | **Il nome della porta prende il posto di quello che si sta studiando.** Toccato «Meteorologia», la preparazione si intitola «Scegli tu» e dice «120 quesiti con questa selezione»; il runner «Scegli tu · Quiz base»; il riepilogo «Attività interrotta · Scegli tu»; la revisione «Scegli tu · Quiz base · 12 dicembre»; dalle Statistiche «Scegli tu · da Statistiche», senza tema né «Da rifare». La parola «Meteorologia» non c'è in nessuno di questi primi schermi | 02, rifai, allena, segnate, rifare gli errori di ieri; H0, H1, HA | I-A, M, O | A-1 (tre tocchi dalla Home al tema: rispettato, ma il tema si perde); §4.4 del progetto | Active State (Medium), il più vicino; nessuna voce sull'orientamento in una preparazione | **P1** | correggere: il titolo dice la selezione, da quella configurazione che apre la lista («Meteorologia · 20 domande», «Da rifare · Navigazione», «Domande segnate»), la porta scende a occhiello (decisione 4 per la forma). Aggrava P-120 n. 5 (le scelte sotto la piega) |
| 4 | **Nessuna superficie risponde a «che cosa manca prima dell'esame».** La data (fra 40 giorni) compare solo nel sommario di Esame e nel Profilo come «2027-01-22»; nessuna pagina conta i giorni; le Statistiche parlano dei quiz base, la vela sta dietro un interruttore, il carteggio solo fra le prove consegnate | capire che cosa manca; HA (R) | O, J, I-A, M | §4.3 (`traccia()` ha quota e giorni); decisione 16 di P-59 (il Percorso con il «sei qui», P-76, non ancora scritto) | nessuna corrispondenza | **P1** | da decidere (decisione 2): è il terreno di P-76 |
| 5 | **«Esame» vuol dire due cose.** La voce della barra è la simulazione dei quiz; «Simulazione d'esame» nel Carteggio è quella del carteggio; i due runner si chiamano «Simulazione quiz base» e «Simulazione d'esame». Chi comincia da zero cerca la prova eliminatoria sotto «Esame» | 01, 05; H0 (Z) | O, I-A | **decisioni 8, 15 e 20 del §10.2**, prese dall'autore: il nome resta, la prova di carteggio sta nel Carteggio, una riga in Esame la nomina. La riga c'è, sotto «Inizia la prova» | nessuna corrispondenza | P2 | **si cita, non si ribalta**: la proposta per l'autore è la decisione 3 |
| 6 | **Le uscite non hanno un vocabolario.** Sei forme: «Torna ad Allenati» (preparazioni dei quiz), «Cambia attività» (preparazioni della carta, che tornano al Carteggio senza dirlo, mentre il §5.3 vuole «Torna al Carteggio»), «Torna ad Allenati · Carteggio» («Che tecnica serve?», P-120 n. 34), **nessuna** nella preparazione dei Segnali (e Esc non fa niente: misurato da A), «×» nei runner della carta e dei Segnali, «Termina l'attività» in quello dei quiz, «Scegli un'altra attività» nei risultati | 03, 04, 05, 06, 01, 11 | I-A, M | §5.2–§5.4 del progetto (i ritorni nominati); R-ACC-88 (la stessa regola, per il solo modulo) | Back Button (High) | P2 | correggere; **diventa una regola**: il ritorno di ogni preparazione nomina la sua sezione, provato su tutte; Esc chiude ogni preparazione (decisione 5 per la forma) |
| 7 | **Le porte gemelle non si somigliano.** In Allenati ogni porta ha titolo e pulsante con le stesse parole («Allenamento consigliato» due volte, «Scegli tu» due volte); nel Carteggio «Esercizi consigliati» e «Scegli tu» sono schede intere toccabili, senza pulsante | 02, 03, 04 | M, O, I-A | decisione 16 (la coppia «consigliato / Scegli tu» nelle due sezioni: il nome sì, la forma non è decisa) | nessuna corrispondenza | P2 | da decidere (decisione 8) |
| 8 | **Le parole della bozza non dicono quello che è.** «Valutazione in corso» e «Riprendi il confronto» per una prova non consegnata, senza confronto; il lavoro ha quattro nomi (lavoro, bozza, valutazione, confronto); la data «2026-12-09T10:27» negli esiti autovalutati | riprendere una prova; HA | M, O, I-A | — | nessuna corrispondenza | P2 | correggere: un nome solo, «prova in corso», con gli esercizi scritti e l'ora della scadenza; «confronto» solo dopo la consegna |
| 9 | **Rifare gli errori di ieri è nascosto.** La strada c'è: Statistiche (alta 3.990 px) ⇢ «Sessioni» → la riga → Revisione ⇢ «Riprova» → «Inizia la riprova», quattro tocchi e due scorrimenti lunghi. «Da rifare · 93» in Allenati, più in vista, apre tutti gli errori di sempre | rifare gli errori di ieri; HA (R) | M, J, I-A | §4.4 della specifica (la riprova è l'istantanea di un'attività) | nessuna corrispondenza | P2 | da decidere (decisione 6) |
| 10 | **Le Sessioni sono righe uguali**: nove «Allenamento consigliato» che differiscono solo per la data, con «raggruppamento da verificare» in corsivo e il punteggio colorato (P-120 n. 23) | rifare gli errori di ieri, 12; HA | I-A, M | §4.4 (il confine ricostruito si dichiara: giusto, ma la parola è gergo) | nessuna corrispondenza | P2 | correggere: ogni riga dice che cosa ha toccato (i temi principali, o la fase «esplora · COLREG, Motori»); «confine ricostruito» in parole («gruppo ricostruito dalle risposte») |
| 11 | **La voce attiva della barra si distingue solo per una barretta di 3 px.** Il colore dell'attiva e delle altre è a 1,04:1 fra loro, il peso è 700 per tutte | ogni compito | I-B, T | R-NAV-03 (la barra, non lo stato attivo) | Active State (Medium), «highlight active nav item with color/underline» | P2 | da decidere (decisione 9) |
| 12 | **Allenati ha 14 decisioni in una pagina**: 2 porte, 8 temi, «Da rifare», «Segnate», la ricerca (campo, banca, «Cerca»), i Segnali; il primo schermo ne mostra tre solo perché le altre sono spinte sotto | 02, 06, ricerca, segnate | I-A | R-RIF-22 (al più quattro bersagli nel primo schermo: rispettato); decisione 3 del §10.1 (le scorciatoie solo sopra zero) | nessuna corrispondenza | P2 | correggere insieme a P-120 n. 17 (i temi in una griglia compatta): ricerca e Segnali raccolti sotto un titolo «Altri modi» |
| 13 | **Tre nomi per la stessa porta.** «Allenati con 10 domande» (Home H0 e H1), «Apri l'allenamento consigliato» (Home HA), «Allenamento consigliato» (Allenati); e «Allenati con 10 domande» non apre la sezione Allenati, apre una preparazione sopra la Home con «Torna alla Home» | 11; H0, HA | O, I-A | decisione 16; «Allenati con 10 domande» è fra i nomi chiusi il 14 ottobre | nessuna corrispondenza | P3 | da decidere (decisione 7) |
| 14 | **«Prova 295 mai visti»**: dove «prova» è la prova d'esame, il verbo si legge come un nome | 12, capire che cosa manca; HA | O | — | nessuna corrispondenza | P3 | correggere: «Allena i 295 mai visti», come «Allena» delle righe |
| 15 | **`/allenati`, e ogni percorso non servito, è «404 Not Found» in testo**, senza barra né link, senza meta viewport (a 375 la pagina è larga 981) | arrivare da un link vecchio | M, I-B, I-A | §6.3 («niente nel sito produce un indirizzo che una ricarica paga con un 404»: vero, il sito non lo produce); R-ARCH-12 riproduce il 404 dell'host com'è | nessuna corrispondenza in due ricerche | P3 | da decidere (decisione 10) |
| 16 | **Al telefono l'intestazione se ne va scorrendo, e con lei l'avatar**: chi cerca «Account» a metà pagina deve tornare in cima (−649 px sulla Home, −671 su Allenati) | 08, uscire, scaricare | I-B, M | — | Sticky Navigation (Medium) | P3 | scartato per ora: libera spazio, e la barra resta; si riapre se le persone (riga 18) cercano l'avatar |
| 17 | **«Accedi» senza account porta l'icona di Info (ⓘ)**: il segno dice «informazioni», il pulsante apre il modulo; con l'account l'icona sparisce | 08; H0, H1 | M, T | — | nessuna corrispondenza | P3 | correggere: una sagoma di persona in tutti e due gli stati, o nessuna icona |
| 18 | **Quattro verbi per gli errori, con quattro ambiti**: «Rifai N errori» (una riga delle Statistiche), «Da rifare · N» (i deboli di sempre), «Riprova questi N» (un'attività), «Rivedi gli errori» (la revisione); e «Rifai 1 errori» | rifai, rifare gli errori di ieri, 07 | I-A, O | Q-STATI («da rifare» sono i deboli) | nessuna corrispondenza | P3 | correggere: il nome dice l'ambito («Rifai gli errori di Meteorologia», «Riprova gli errori di questa attività») e il plurale giusto |
| 19 | **La simulazione finisce senza un seguito che riguardi l'esame**: aperta dalla Home, il risultato ha «Torna alla Home» pieno e «Scegli un'altra attività», mentre la barra accende Esame | 01; H0, H1 | I-A, M | §7.6 del progetto (il ritorno è l'origine vera: rispettato) | nessuna corrispondenza | P3 | correggere senza toccare il ritorno: una riga di seguito, «Rifai la simulazione» o «La prima prova è il carteggio → Carteggio» |
| 20 | **La specifica dice due cose su `/allenati`**: R-NAV-08 «`/allenati` è 404»; la tabella del §2.3 del progetto «Home, Questa destinazione non è disponibile…» | arrivare da un link vecchio | I-A | R-NAV-08 contro §2.3 di `docs/porte-progetto.md` | — | P3 | correggere il documento (la riga del §2.3 descrive `navigazioneSito()`, non l'host), nella sessione che ha la penna sulla specifica |

## 11. Che cosa conferma, smentisce o aggiunge rispetto a P-120

**Conferma, visto dai percorsi.**

- **P-120 n. 1 (P0), i cinque stati dei temi con i numeri di tutta la banca.**
  Tre compiti di chi ripassa ci passano (12, rifai, capire che cosa manca): il
  percorso arriva, la meta mente («mai visti 1169» su un tema di 322 domande).
  Resta il difetto più grave del sito, e il primo da correggere.
- **n. 5, le scelte delle preparazioni sotto la piega**: aggravata dal n. 3 di
  qui. Con le scelte sotto e il titolo «Scegli tu», nel primo schermo non c'è
  niente che dica che cosa si sta per aprire.
- **n. 8, il modulo**, **n. 10 e n. 15, il Profilo**: quattro compiti su
  venticinque passano dal Profilo (accedere, cambiare le scelte, scaricare,
  uscire), e in tre la porta non porta dove dice o sta in fondo a undici
  pulsanti uguali.
- **n. 21, la Home al telefono non nomina il carteggio**: A lo conferma dai
  comandi della Home, e per chi comincia da zero è l'inizio del n. 5 di qui.
- **n. 26, il riepilogo con troppe uscite e «Attività interrotta»**, **n. 34,
  «Torna ad Allenati · Carteggio»**: confermati, e il secondo è un caso del n. 6.
- **Nessun dark pattern**: confermato.

**Smentisce.** Niente di quello che P-120 ha visto. Una precisazione: P-120 diceva
che il fuoco sui titoli si vede solo con la tastiera o con i clic sintetici
(nota 4). Nel dirottamento della bozza (n. 2) la pagina mette il fuoco sul titolo
«Valutazione in corso» da script, e il contorno compare: è un caso in cui lo si
vede anche senza tastiera (`bozza-home-ha-375x812.png`).

**Aggiunge**, perché sta fra le pagine: la bozza del carteggio (n. 1, 2, 8), il
nome della porta al posto della selezione (n. 3), «che cosa manca» senza casa
(n. 4), «Esame» con due significati (n. 5), le uscite (n. 6), le porte gemelle
(n. 7), gli errori di ieri e le Sessioni (n. 9, 10), la voce attiva (n. 11), le
14 decisioni di Allenati (n. 12), i nomi (n. 13, 14, 18), il 404 (n. 15),
l'intestazione che scorre (n. 16), l'icona di «Accedi» (n. 17), il seguito della
simulazione (n. 19) e la discordanza della specifica (n. 20).

**Che cosa regge, e va tenuto**: i tocchi del §7.6 tornano tutti (01 2, 02 3, 03
3, 04 4, 05 3, 06 3, 08 1, 11 2, 12 1, segnalibri 3, ricerca 4); gli alias
portano tutti al posto giusto e scrivono l'indirizzo canonico; un runner non si
apre da un indirizzo; il marchio, a metà attività, chiede di uscire invece di
perdere il lavoro; «Torna ad Allenati» rimette lo scorrimento sul tema; un solo
pulsante pieno per superficie.

## 12. Righe proposte per il registro del §3

Non le ho scritte nella procedura: sono per l'autore e per la regia.

| Regola della skill | Proposta | Perché |
|---|---|---|
| taste §2.7, domanda 7: «al telefono la navigazione è piegata?» | **non si applica** | al telefono la barra in basso a cinque voci è la convenzione delle app ed è la decisione 17 del §10.2; taste ha studiato schermate da computer |
| intent:organize, la domanda iniziale sulla visualizzazione | nota per la procedura | in una sessione laterale non c'è chi risponde: uno schema in testo nel README basta |

E tre **note per la procedura**, che non tocco:

- critique.md vuole un bersaglio solo; per la navigazione il bersaglio è un
  insieme di percorsi. Ha funzionato così: B su tutti gli indirizzi dove i
  percorsi passano, A sul registro dei tocchi e sulle fotografie.
- Il rilevatore di impeccable non vede la navigazione: le sue regole sono di
  pagina. Per i percorsi serve un registro dei tocchi.
- Un registro dei tocchi che conta le scelte del primo schermo deve escludere
  quello che sta sotto un dialogo aperto: il mio no, e A l'ha corretto contando
  sulle fotografie.

## 13. Le decisioni per l'autore

Ognuna con una domanda chiusa; la mia risposta per prima.

1. **Con una prova di carteggio in corso, dove si propone di riprenderla?** (n. 2)
   - **(a) in testa alla Home e sulla porta «Simulazione d'esame»**, con
     «Riprendi la prova»; chi apre il sito arriva dove ha chiesto;
   - (b) com'è: il Carteggio si apre da solo, scorso alla scheda.
2. **«Che cosa manca prima dell'esame»: dove risponde, e quando?** (n. 4)
   - **(a) adesso una riga in testa alle Statistiche**, dalla data: «Esame il 22
     gennaio · fra 40 giorni», e i numeri che il motore già dà; il «sei qui» con
     P-76;
   - (b) tutto con P-76, niente prima;
   - (c) la riga nella Home con l'account invece che nelle Statistiche.
3. **«Esame» e la prova di carteggio** (n. 5; decisioni 8, 15 e 20, che restano):
   - **(a) la riga del carteggio sale sopra «Inizia la prova»**, nel primo
     schermo, senza cambiare nome né sezione;
   - (b) due schede in Esame, il quiz e una seconda che porta al Carteggio;
   - (c) com'è.
4. **Il titolo delle preparazioni di «Scegli tu»** (n. 3):
   - **(a) il titolo è la selezione** («Meteorologia · 20 domande»), il nome
     della porta sopra, piccolo;
   - (b) il titolo resta «Scegli tu», con una riga sotto che dice la selezione.
5. **Le uscite** (n. 6):
   - **(a) una regola**: nelle preparazioni «← {Sezione}» sempre nello stesso
     posto e Esc che chiude; nei runner «Termina» in parole; «Scegli un'altra
     attività» esce, perché la barra c'è;
   - (b) correggere solo le etichette sbagliate («Cambia attività», «Torna ad
     Allenati · Carteggio», il ritorno dei Segnali).
6. **Gli errori di ieri** (n. 9):
   - **(a) «Le ultime attività» in testa alle Statistiche con l'account**, tre
     righe con «Riprova gli errori»;
   - (b) la stessa riga nella Home con l'account;
   - (c) com'è.
7. **Il nome della porta consigliata** (n. 13):
   - **(a) «Allenamento consigliato» ovunque**, con «10 domande» come dettaglio
     nella Home;
   - (b) com'è.
8. **La forma delle porte di Allenati e del Carteggio** (n. 7):
   - **(a) una sola**: scheda con un pulsante che dice l'azione («Inizia»,
     «Scegli»), in tutte e due le sezioni;
   - (b) schede intere toccabili in tutte e due;
   - (c) com'è.
9. **La voce attiva della barra** (n. 11):
   - **(a) l'etichetta attiva nel colore pieno e le altre più chiare**, con la
     barretta che resta;
   - (b) com'è.
10. **Un indirizzo che il sito non serve** (n. 15):
    - **(a) prima misurare se statichost.eu serve un `404.html`**, e se sì una
      pagina con «Vai alla Home»;
    - (b) com'è.

## 14. Le fotografie

Qui accanto, 35, a 375×812 salvo dove il nome dice 1280×800. Il nome dice il
compito, il passo e lo stato.

| Fotografia | Che cosa mostra |
|---|---|
| `home-h0-375x812.png`, `home-h0-1280x800.png` | la Home senza risposte (fotografie di B) |
| `home-ha-375x812.png` | la Home con l'account: «Che cosa vuoi fare adesso?», nessun conto dei giorni |
| `c01-esame-h0-375x812.png`, `c01-esame-h0-1280x800.png` | Esame: la riga del carteggio sotto «Inizia la prova» |
| `c01-risultato-h0-375x812.png` | il risultato della simulazione: «Torna alla Home», la barra accesa su Esame |
| `c02-allenati-h0-375x812.png`, `c02-allenati-h0-1280x800.png` | Allenati: titolo e pulsante con le stesse parole; i temi sotto |
| `c02-scegli-h0-375x812.png` | toccato «Meteorologia»: «Scegli tu», «120 quesiti con questa selezione», il tema non c'è |
| `c02-ritorno-h0-375x812.png` | «Torna ad Allenati»: lo scorrimento torna al tema |
| `c03-carteggio-h0-375x812.png` | il Carteggio: la prima porta con un pulsante, le altre schede senza |
| `c04-prep-h0-375x812.png` | «Scegli tu» sulla carta: nessuna scelta nel primo schermo, «Cambia attività» |
| `c06-prep-h0-375x812.png` | la preparazione dei Segnali dentro Allenati, senza un ritorno |
| `c07-riepilogo-h1-375x812.png` | il riepilogo con errori: cinque uscite, l'invito sotto |
| `c07-modulo-h0-375x812.png` | il modulo dal riepilogo, «Conserva le risposte» |
| `c08-modulo-h1-375x812.png` | il modulo dall'invito della Home H1 |
| `c08-profilo-ha-375x812.png` | il Profilo: undici pulsanti uguali |
| `c11-riepilogo-h0-375x812.png` | «Attività interrotta» dopo una risposta |
| `c12-stat-h0-375x812.png` | Statistiche senza risposte: «Vai ad Allenati» |
| `manca-stat-ha-375x812.png` | Statistiche con l'account: «Dove pesa di più adesso», «Prova 295 mai visti» |
| `manca-esame-ha-375x812.png` | Esame con l'account: la data solo nel sommario |
| `ieri-sessioni-ha-375x812.png` | le Sessioni: righe uguali, «raggruppamento da verificare» |
| `ieri-riprova-ha-375x812.png` | la riprova degli errori di un'attività, quattro tocchi dopo |
| `rifai-scegli-ha-375x812.png` | «Scegli tu · da Statistiche»: né il tema né «Da rifare» |
| `ricerca-h0-375x812.png` | la ricerca per numero, sotto gli otto temi |
| `runner-meta-h0-375x812.png` | il runner: niente barra, il marchio e «Termina l'attività» |
| `runner-termina-h0-375x812.png` | dopo «Termina l'attività» |
| `bozza-home-ha-375x812.png` | `/` con una bozza: il Carteggio scorso alla scheda «Valutazione in corso», col contorno sul titolo |
| `bozza-torna-ha-375x812.png` | dal runner, «Torna al Carteggio»: la preparazione della simulazione |
| `bozza-inizia-di-nuovo-ha-375x812.png` | «Inizia la prova» con la bozza aperta: l'avviso rosso, nessuna azione |
| `dati-ha-375x812.png` | «Dati» apre «Info e diagnostica» |
| `data-profilo-ha-375x812.png` | «Data d'esame» apre «Che cosa stai preparando?» |
| `esci-ha-375x812.png` | «Esci» con una bozza: pieno «Scarta il lavoro ed esci» |
| `vecchio--allenati-h0-375x812.png` | `/allenati`: «404 Not Found» in testo |
| `vecchio--sezione-progressi-h0-375x812.png` | `/?sezione=progressi` diventa le Statistiche |

## 15. Che cosa non ho controllato

- **Nessuna persona vera** (riga 18 della coda, Q-PROVE). Le tre persone e i
  personaggi di impeccable sono immaginati da A e da me sui tocchi misurati; un
  tree test e una prova dei cinque secondi sulla barra (organize) restano da fare.
- **Safari e un telefono vero**: nessuno dei due. I tocchi sono eventi del mouse
  mandati dal protocollo di Chrome, non dita: un tocco vero, il pollice, lo
  scorrimento con la mano non sono misurati.
- **375×667** sui percorsi: non rifatto (P-120 l'ha misurato superficie per
  superficie); **768** neppure (P-120 n. 2).
- **Un lettore di schermo** (Sam): nessuna prova.
- **Gli stati con un guasto**: offline, `401` durante il lavoro, un conflitto,
  un azzeramento fatto altrove. Non preparati.
- **Azioni che non ho fatto davvero**: creare un account dal modulo (fino al
  modulo sì), azzerare, cancellare l'account; l'uscita si è fermata al dialogo
  della bozza.
- **Una bozza scaduta** a pagina chiusa: non aspettata.
- **I conteggi di due giri**: il compito 02 in H1 e a 1280×800 ha contato 64
  tocchi per un guasto del mio script (l'interruttore «Avanti da solo» preso per
  «Avanti»); per quel compito valgono i conteggi di H0 a 375, che sono quelli
  dello stesso percorso.
- **Le suite**: non lanciate, perché `site/` e `tests/` non sono cambiati.

## 16. File

Entrano nel repo questo README e le 35 fotografie citate. Restano nella cartella
temporanea della sessione: il registro dei tocchi (`giri.jsonl`), le altre
fotografie, gli script di guida, i rapporti di A e di B, i JSON del rilevatore e
il server degli account temporaneo con il suo database.

## Le decisioni dell'autore (13 dicembre 2026)

Prese dall'autore sulla stessa pagina di revisione delle decisioni di P-120
(`docs/collaudo-p120/README.md`, «Le decisioni dell'autore»), con il parere
dell'advisor accanto dove c'era. Tutte e dieci come proposto.

| # | Che cosa | Decisione |
|---|---|---|
| 1 | Una prova di carteggio lasciata a metà | Una striscia «Riprendi la prova» in testa alla Home e sulla Simulazione d'esame; il sito apre sempre dove si è chiesto, e `/` non salta più al Carteggio |
| 2 | «Che cosa mi manca prima dell'esame?» | Una riga in testa alle Statistiche: la data, i giorni che mancano, e i numeri che il motore già calcola |
| 3 | Esame e la prova di carteggio | La riga del carteggio sale sopra «Inizia la prova», nel primo schermo. Da tenere insieme alla nota della decisione 6 di P-120: senza dire che il carteggio viene prima |
| 4 | Il titolo quando scegli un argomento | Il titolo è quello che si studia («Meteorologia · 20 domande»), con «Scegli tu» piccolo sopra; così anche nel runner, nel riepilogo e nella revisione |
| 5 | Le uscite | Una regola sola: nelle preparazioni «← nome della sezione» sempre nello stesso posto, ed Esc che chiude; nelle attività «Termina» |
| 6 | Rifare gli errori di ieri | «Le ultime attività» in testa alle Statistiche, tre righe con «Riprova gli errori» |
| 7 | Il nome della porta consigliata | «Allenamento consigliato» ovunque, con «10 domande» come dettaglio nella Home |
| 8 | La forma delle porte | Una forma sola: una scheda con un pulsante che dice l'azione |
| 9 | La voce attiva della barra | In colore pieno, le altre più chiare, e la barretta resta |
| 10 | Un indirizzo che il sito non ha | Prima verificare se statichost.eu permette una pagina d'errore nostra; se sì, una pagina con «Vai alla Home» |
