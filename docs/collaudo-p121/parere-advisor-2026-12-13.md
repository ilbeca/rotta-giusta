# Parere esterno su navigazione, banco di utenti simulati e controlli senza persone (v0.37.0)

**13 dicembre 2026.** Chiesto dalla regia su richiesta dell'autore, a un
advisor su un altro modello (Fable), in sola lettura: nessun file toccato.
Ha letto `AGENTS.md`, `PRODUCT.md`, specifica §1 e §5–§7,
`docs/porte-progetto.md` (§2–§5, §7.6, §10), le due analisi
(`docs/collaudo-p120/README.md` e il README di questa cartella), I-09 e
I-22…I-26 di `docs/idee-dopo-gli-account.md`, e i punti di `site/index.html`
e `site/engine.js` citati sotto. Non ha aperto il sito in un browser: dove
dice «da verificare» è perché ha solo letto il codice.

**È un parere di un modello, non una misura.** La regia ha verificato nel
codice tre affermazioni, e reggono: `offriBozze()` chiama
`mostraVista('cart')` a ogni chiamata quando non c'è un runner aperto;
l'intestazione è dichiarata `position:sticky` anche al telefono (righe 527 e
650 di `site/index.html`, alla v0.37.0); `contaStati()` legge `temi` e
`voci` al plurale e riceve il filtro al singolare di `quadro()`. Il resto è
da verificare prima di diventare lavoro. I numeri di riga sono quelli della
v0.37.0.

Il testo che segue è il parere com'è stato consegnato.

---

### A. La navigazione

**Lo scheletro regge.** Cinque voci, un pannello sotto l'avatar, indirizzi
canonici, alias, runner senza barra: è la forma giusta per un'app da
telefono, e i conti dei tocchi del §7.6 tornano. I problemi che contano
stanno tutti un livello sotto la barra.

**I cinque problemi strutturali, in ordine.**

1. **Al telefono, senza account, la barra spende male tre voci su cinque.**
   - «Simula il quiz base» della Home ed «Esame» portano alla stessa
     preparazione (decisione 18): due posti, una funzione.
   - «Statistiche» in H0 è una pagina che dice «Vai ad Allenati»
     (`#progressi-porta`, riga 1312).
   - «Allenati» intanto porta 14 decisioni.
   - La spiegazione di come è fatto il sito esiste solo al computer: i
     pannelli `home-tappa-1…5` (righe 1211–1215), con le tre prove e la mappa
     delle quattro sezioni, compaiono solo con `data-volto=carta`
     (≥1200×680, riga 6372). Al telefono «Che cosa trovi qui» ha una riga
     sola, verso Esame (riga 1216; `#home-banca-righe` nasce vuoto).
   - Il caso di riferimento (telefono, chi comincia da zero) riceve quindi
     l'orientamento più povero, e il carteggio eliminatorio non è
     raggiungibile dal contenuto della Home. P-120 n. 21 ne vede un pezzo.
   - Rimedio a basso costo: la lista `.mappa` di quattro righe, già scritta,
     anche nella Home al telefono al posto della riga singola.

2. **Il lavoro in corso non è un oggetto di prima classe.** Sono lo stesso
   difetto: la bozza del carteggio che dirotta `/` (`offriBozze()`, righe
   5380–5384: `mostraVista('cart')` a ogni chiamata, anche dopo l'accesso,
   righe 2107, 5440, 5466), il vicolo cieco «Inizia la prova» (P-121 n. 1),
   «Le attività di questa pagina» solo in Home e Statistiche, le Sessioni in
   fondo a 3.990 px.
   - Manca un solo posto e una sola forma per «riprendi / hai lasciato
     questo».
   - Regola proposta: una striscia «In corso» in testa alla Home e sulla
     porta relativa, mai un reindirizzamento; `/` mostra sempre la Home.
   - Questo non è «da decidere» come scrive P-121: il §7.6 della specifica
     dice che il lavoro «si propone, non si riapre da solo», e il §6.3 che la
     Home è `/`. È una correzione con il suo controllo.

3. **Il titolo dice la porta, non il contenuto** (P-121 n. 3). È la scoperta
   migliore delle due analisi e va allargata.
   - Vale per preparazione, runner, riepilogo, revisione e Sessioni.
   - Ci sono tre strade per scegliere un argomento: i temi, «Dove» in Scegli
     tu, Rifai/Allena dalle Statistiche.
   - Ci sono quattro verbi per gli errori.
   - Senza il nome dell'oggetto, chi torna da un'interruzione (uso con una
     mano, a ritagli) non sa dov'è.

4. **«Esame» spezza l'esame in due.** La voce della barra è il solo quiz; la
   prova eliminatoria è «Simulazione d'esame» nel Carteggio.
   - Sono le decisioni 8, 15, 18 e 20 dell'autore e le rispetto: i nomi
     restano.
   - Proposta motivata: in testa a Esame, sopra la preparazione, una riga a
     tre passi dell'esame vero («1 Carteggio → 2 Quiz base → 3 Quiz vela»),
     con il primo che porta al Carteggio. Oggi quella riga sta sotto «Inizia
     la prova», dopo la nota sulla vela (riga 1309).
   - Il motivo: nella lettura del 20 ottobre 0 lettori su 5 sapevano dire la
     differenza fra Allenati ed Esame, e nessuno aveva aperto Esame (I-23).
     Era il menu vecchio, quindi va rimisurato con un test ad albero prima di
     toccare altro (vedi B).

5. **Chi ripassa sotto esame e ha l'account non ha una casa**, ed è lì che
   l'account deve mostrare il suo valore (scopo 2 di `PRODUCT.md`).
   - La Home con l'account cambia titolo e un pulsante (righe 3134, 3147).
   - Le Statistiche sono un rapporto lungo, con le azioni utili (Sessioni →
     riprova) in fondo.
   - Il Profilo è un cassetto di 11 pulsanti dove «Dati» apre Info.
   - Rimedio minimo senza aspettare P-76: riordinare le Statistiche (ultime
     attività e riprova in testa), il Profilo a gruppi.
   - Sulla riga «fra 40 giorni» (P-121, decisione 2) starei attento: una data
     accanto ai numeri si legge come prontezza, cosa che il §7.4 vieta.

**Dove le due analisi sbagliano, sono troppo sicure o incomplete.**

- **I tocchi «atteso → misurato» di P-121 sono quasi tautologici.** Lo
  script conosce la strada e cerca il testo che il suo autore sa esserci.
  «Riuscito» vuol dire «la strada esiste», non «si trova». L'informazione
  vera è nella colonna «dove si esita», che è un giudizio.
- **I punteggi (Nielsen 23/40, 22–29 per sezione, «carico alto») non vanno
  confrontati né seguiti nel tempo.** Sono un giro solo di un modello, e I-09
  stesso cita che i giudizi di gravità sono instabili fra un giro e l'altro.
  Tenere solo i difetti riprodotti.
- **«Nessun dark pattern» è troppo sicuro, ed è un'autovalutazione.** Due
  casi sono etichettati «attrito» e meritano P1:
  - «Scarta il lavoro ed esci» come pulsante pieno (riga 2651): un'azione
    distruttiva come predefinita.
  - Dopo il `401`, l'azione piena «Crea l'account con questi dati»: una
    registrazione spinta da un messaggio d'errore.
- **P-121 n. 16 «scartato» è probabilmente sbagliato.** Il CSS dichiara
  l'intestazione `position:sticky` anche al telefono (righe 527 e 650),
  mentre la misura dice che se ne va (−649 px). Il CHANGELOG di P-112 aveva
  già trovato «la testata sticky spariva perché `body` è alto uno schermo».
  Se è così è un bug, non una scelta, e porta via il pallino dei guasti che
  sta sull'avatar (§6.3: i guasti visibili da ogni superficie, R-STA-05). Da
  verificare nel browser prima di archiviarlo.
- **P-120 n. 1 (P0) lo confermo dal codice.** `contaStati()` legge `temi` e
  `voci` al plurale (`engine.js` 183–188) e riceve il filtro al singolare di
  `quadro()` (`index.html` 4413). È l'unica scoperta con una verità di
  fondo, e va prima di tutto. La lezione generale è che il banco confrontava
  con la stessa chiamata sbagliata: servono invarianti indipendenti
  dall'oracolo.
- **P-120, decisione 1:** d'accordo con (a). La causa va detta chiara: una
  soglia «nostra» (R-RIF-22, quattro bersagli) ha prodotto la striscia
  bianca. I controlli fatti in casa vengono ottimizzati contro.
- **Mancano in tutte e due:**
  - i percorsi a 375×667 e 320;
  - Safari: gesto Indietro, ripristino della pagina dalla cache del browser
    (bfcache) con lo stato in memoria, tastiera, `100svh`;
  - gli stati di guasto;
  - chi torna senza account, che vede ogni volta la Home di chi arriva per la
    prima volta;
  - la ricarica accidentale con risposte in memoria: `beforeunload` c'è solo
    per il carteggio (riga 5324).

---

### B. Il banco di utenti simulati, rifatto

Principio: **misurare ciò che il bot fa, con un banco di cui si conosce la
sensibilità**, e usare i modelli dove sono meno compiacenti, cioè quando
producono o scelgono al buio, non quando giudicano.

**Disegno in cinque strati, in ordine di priorità.**

| # | Strato | Che cosa dà | Costo (stima sui numeri di I-09) |
|---|---|---|---|
| 0 | **Taratura con difetti seminati** | La sensibilità del banco, senza la quale nessun risultato si legge | 1 sessione, pochi $ |
| 1 | **Test ad albero, solo testo** | Il segnale più pulito sui nomi | 1 sessione, < 15 $ con Haiku più un modello di un altro fornitore |
| 2 | **Primo tocco su schermate vere** | La profondità che il testo non vede | mezza sessione, circa 5 $ |
| 3 | **Giri sul sito, corretti** | Sequenze, esitazioni, stati | 2 sessioni sul kit; campagna 20–60 $ dentro l'abbonamento |
| 4 | **Giri scritti nella suite** | Ogni scoperta riprodotta diventa un controllo, come N-01 | nel lavoro ordinario |

**Strato 0 — taratura.**
- Una copia di `site/` con difetti noti rimessi dentro: «Avanti» fuori
  schermo della v0.32, il modulo sotto il riepilogo, il vicolo cieco della
  bozza, due etichette scambiate, un titolo «Scegli tu» senza tema.
- Più il sito intatto come controllo.
- Si misura quanti difetti ogni tipo di bot trova e quanti «problemi»
  inventa sul controllo.
- Ne esce anche l'elenco di ciò che il banco non può vedere.

**Strato 1 — test ad albero.**
- L'albero della v0.37.0: barra, porte, funzioni minori, Profilo.
- 20–25 compiti scritti senza le parole del sito. Li scrive l'autore con il
  lessico della sua classe, oppure un modello di un'altra famiglia. Un
  controllo automatico rifiuta un compito che condivide una parola con
  l'etichetta giusta.
- Si aggiungono 3–4 compiti impossibili (la simulazione della sola vela,
  «quanti giorni mancano»): misurano i falsi arrivi.
- Misure: primo tocco, successo, strada diretta, e la matrice «dove vanno
  invece».
- 30 giri per compito, variante e modello, più una variante con l'ordine
  mescolato per misurare l'effetto della posizione.
- Varianti A/B come misura, non come proposta: «Esame» contro un nome che
  dice quiz; la riga a tre passi; dove stanno ricerca e Segnali; «Scegli tu».
- Accanto, la **produzione libera**: si descrive la funzione e si chiede
  «come si chiamerebbe il pulsante?», poi si confronta con le etichette vere.
  Chi produce non può dire di sì per compiacenza.

**Strato 2 — primo tocco su schermate.**
- Schermate a 375×667 di Home (H0, H1, con account) e di ogni sezione.
- Un compito; risposta: l'elemento toccato, oppure «scorro».
- È ciò che manca al limite scritto «vede le parole, non la profondità».

**Strato 3 — giri sul sito.** Correzioni al kit:
- **Un braccio «a pixel»**: solo schermata, tocchi a coordinate, scorrimento
  contato, senza albero di accessibilità (che mostra anche ciò che sta sotto
  la piega). Lo scarto fra braccio a pixel e braccio con l'albero è già una
  misura.
- **Schermo predefinito 375×667**, più un braccio a 320×568.
- **Aspettativa prima del tocco**: il bot scrive che cosa si aspetta di
  vedere, e un giudice separato, con la schermata dopo, codifica se torna. È
  il segnale del percorso cognitivo, indipendente dall'arrivo.
- **Misure prese dal banco**: traguardo sullo stato, `falso_arrivo`, primo
  tocco, tocchi oltre il minimo, ritorni, scorrimenti, sezioni sbagliate
  visitate, abbandono per regola. Il tempo non serve.
- **Domande a giro chiuso** con chiave di risposta e l'opzione «non l'ho
  visto».
- **Handicap veri**: il profilo impaziente riceve solo titoli e pulsanti più
  le prime N parole; lettore B1; nessuna memoria oltre due schermate.
- **Stati**: H0, H1, con account e dati seminati; bozza aperta; ricarica in
  H1; rete caduta a metà; `401`; email non confermata; banca che non
  risponde.
- **Modelli**: Haiku per l'ampiezza (un modello debole che fallisce è un
  candidato), Sonnet solo sulle celle dove Haiku inciampa, e un braccio di
  un altro fornitore (il gemello `giro-codex.mjs` di I-26 c'è già).

**Come leggere senza sopravvalutare.**
- Prima di lanciare si scrive quale decisione cambia con quale risultato. Se
  nessuna decisione cambia, non si lancia.
- Un fallimento è un segnale forte, un successo è debole.
- Un rilievo vale se compare in due famiglie di modelli e si riproduce a mano
  con una schermata. Poi diventa un controllo, oppure si scarta.
- Fra varianti si confronta solo a pari modello, profilo e compito. Con 30
  giri l'intervallo è circa ±18 punti: sotto i 25 punti di differenza non si
  conclude.
- I giri di uno stesso modello sono correlati: il campione vero è il numero
  di celle modello × profilo.
- Non si scrive mai «il X % degli utenti».
- Ciò che il bot dice di gradire non si registra.
- Il kit sta su un altro Mac: va portato in `Standards`, come già proposto
  in I-09, prima di tutto il resto.

---

### C. Altri controlli senza persone, per valore

1. **Esplorazione automatica con invarianti**, nel banco di Chrome che c'è.
   Da ogni stato (H0, H1, con account, bozza) tocca ogni comando visibile
   fino a profondità N e pretende:
   - un'uscita visibile in ogni stato;
   - Esc e Indietro che tornano;
   - `/` che mostra la Home;
   - nessuna azione piena che risponde con un errore senza azione;
   - il titolo d'arrivo che continua l'etichetta toccata (regola 1 di I-23).

   Avrebbe preso il vicolo cieco della bozza, i Segnali senza ritorno,
   «Dati» che apre Info.
2. **La misura propria (I-19)** su cinque punti dell'imbuto: primo tocco in
   Home, abbandono in preparazione, fine attività, modulo, ritorno. Il sito è
   pubblicato: gli utenti veri ci sono anche se non si possono convocare. È
   l'unico segnale non simulato. Serve l'ADR già previsto.
3. **Invarianti sui numeri indipendenti dall'oracolo**:
   `stati.totale === riga.n`, somme, plurali («1 domande», «1 errori»). È la
   lezione del P0.
4. **Controllo del lessico**: un file di glossario (una parola, un
   significato) e un controllo sulle stringhe visibili per sinonimi vietati,
   codici (`Q-CART4`, «IndexedDB») e gergo.
5. **Il primo schermo negli stati, non solo nelle superfici**: R-RIF-17 e
   R-RIF-20 a 375×667 e 320 con vela accesa, dopo un errore, con la tastiera
   aperta, sugli stati che l'esplorazione del punto 1 produce.
6. **Quindici minuti dell'autore sul suo iPhone con Safari**, registrando lo
   schermo, su dieci compiti fissi: gesto Indietro, ripristino dalla cache
   del browser, contorno al tocco, tastiera, e una passata con VoiceOver
   (R-RIF-15). Non è un test con utenti, ma è l'unico occhio umano
   disponibile.
7. **Replica indipendente con un'altra famiglia di modelli** dei rilievi P1
   delle due analisi, sulle sole schermate. Dove le due letture concordano ci
   si fida di più; dove divergono si guarda a mano.
8. **Ricerca del lessico di fuori**: come scuole, manuali e concorrenti
   chiamano prove e attività. Serve ai compiti dello strato 1.
9. **Leggibilità per schermata**: Gulpease e parole nel primo schermo, estesi
   dalle sole 78 parole della Home alle preparazioni e al Carteggio.

---

### Raccomandazioni, in ordine

1. Correggere il P0 delle Statistiche con invarianti indipendenti; verificare
   nel browser se l'intestazione sticky al telefono è rotta (P-121 n. 16)
   prima di scartarla.
2. Trattare la bozza come correzione, non come decisione: mai reindirizzare
   `/`, una ripresa in vista, «Scarta il lavoro ed esci» non più pieno.
3. Il titolo dice il contenuto (P-121 n. 3), con un vocabolario unico delle
   uscite.
4. La mappa delle quattro sezioni e il carteggio nella Home al telefono; la
   riga a tre passi in testa a Esame, come proposta da misurare.
5. Prima di rifare i giri sul sito: taratura con difetti seminati, poi test
   ad albero con produzione libera e un modello di un altro fornitore, poi
   primo tocco su schermate; solo dopo i giri, con il braccio a pixel a
   375×667.
6. Scrivere prima quale decisione dipende da ogni misura; contano solo i
   fallimenti riprodotti a mano, che diventano controlli.
7. Costruire l'esplorazione automatica con invarianti e avviare la misura
   propria: sono i due controlli che rendono di più senza persone.
8. Smettere di usare i punteggi Nielsen e i verdetti «nessun dark pattern»
   come misure: sono opinioni di un giro solo.
