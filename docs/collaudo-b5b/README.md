# B-5b (P-119) — le due porte dei quiz e della carta: la pagina

12 dicembre 2026 · ramo `claude/p119-b5b-due-porte-0d6909`, da `main` a `41dcadf`.
Versione 0.36.0 invariata. Il contratto è [porte-progetto.md](../porte-progetto.md),
§4, §5.2, §5.3 e §7.2–§7.12, con le decisioni 21 e 22 del §10.3; il metro sono le
pagine di riferimento `tests/pagina-quiz-porte.html`,
`tests/pagina-ciclo-carteggio-porte.html`, `tests/pagina-mappa-progressi-porte.html`
e `tests/pagina-client-porte.html`. Questa è una consegna da far guardare
all'autore, non la sua approvazione: il rilascio v0.37.0 lo fa la regia, con il
suo sì.

## Come sono fatte le schermate

Chrome headless con `tests/browser.mjs`, il sito servito da `strumenti/serve.py`
com'è servito da statichost.eu, una scheda nuova per misura. Ogni immagine è il
viewport, non la pagina intera. Il «prima» è `site/` di `41dcadf` servito da una
copia (`git archive`); il «dopo» è la pagina di questo worktree. Le schermate di
«Rifai» e «Allena» vengono dalle Statistiche con un account: il server degli
account avviato in locale sulla 8620, su un database temporaneo, con risposte
sintetiche; nessun servizio remoto, nessun account vero. Tutte le altre sono
senza account, a pagina appena aperta.

## Prima e dopo

| Superficie | 375 × 667 | 375 × 812 | 1280 × 800 |
|---|---|---|---|
| Allenati | [prima](prima-allenati-375x667.png) · [dopo](dopo-allenati-375x667.png) | [prima](prima-allenati-375x812.png) · [dopo](dopo-allenati-375x812.png) | [prima](prima-allenati-1280x800.png) · [dopo](dopo-allenati-1280x800.png) |
| Carteggio | [prima](prima-carteggio-375x667.png) · [dopo](dopo-carteggio-375x667.png) | [prima](prima-carteggio-375x812.png) · [dopo](dopo-carteggio-375x812.png) | [prima](prima-carteggio-1280x800.png) · [dopo](dopo-carteggio-1280x800.png) |
| La preparazione di un argomento (prima «Scegli un argomento», dopo Scegli tu dal tema) | [prima](prima-prep-argomento-375x667.png) · [dopo](dopo-prep-argomento-375x667.png) | [prima](prima-prep-argomento-375x812.png) · [dopo](dopo-prep-argomento-375x812.png) | [prima](prima-prep-argomento-1280x800.png) · [dopo](dopo-prep-argomento-1280x800.png) |
| La preparazione del giro (prima il giro delle tecniche, dopo gli Esercizi consigliati) | [prima](prima-prep-giro-375x667.png) · [dopo](dopo-prep-giro-375x667.png) | [prima](prima-prep-giro-375x812.png) · [dopo](dopo-prep-giro-375x812.png) | [prima](prima-prep-giro-1280x800.png) · [dopo](dopo-prep-giro-1280x800.png) |
| Statistiche, con l'account | [prima](prima-statistiche-375x667.png) · [dopo](dopo-statistiche-375x667.png) | [prima](prima-statistiche-375x812.png) · [dopo](dopo-statistiche-375x812.png) | [prima](prima-statistiche-1280x800.png) · [dopo](dopo-statistiche-1280x800.png) |
| «Rifai» dalle Statistiche | [prima](prima-statistiche-rifai-375x667.png) · [dopo](dopo-statistiche-rifai-375x667.png) | [prima](prima-statistiche-rifai-375x812.png) · [dopo](dopo-statistiche-rifai-375x812.png) | [prima](prima-statistiche-rifai-1280x800.png) · [dopo](dopo-statistiche-rifai-1280x800.png) |
| «Allena» dalle Statistiche | [prima](prima-statistiche-allena-375x667.png) · [dopo](dopo-statistiche-allena-375x667.png) | [prima](prima-statistiche-allena-375x812.png) · [dopo](dopo-statistiche-allena-375x812.png) | [prima](prima-statistiche-allena-1280x800.png) · [dopo](dopo-statistiche-allena-1280x800.png) |

## Solo dopo: le superfici nuove

| Superficie | 375 × 667 | 375 × 812 | 1280 × 800 |
|---|---|---|---|
| Allenamento consigliato, da Allenati | [dopo](dopo-allenamento-consigliato-375x667.png) | [dopo](dopo-allenamento-consigliato-375x812.png) | [dopo](dopo-allenamento-consigliato-1280x800.png) |
| Allenamento consigliato, da «Allenati con 10 domande» della Home | [dopo](dopo-allenati-10-dalla-home-375x667.png) | [dopo](dopo-allenati-10-dalla-home-375x812.png) | [dopo](dopo-allenati-10-dalla-home-1280x800.png) |
| Scegli tu · Tutte | [dopo](dopo-scegli-tutte-375x667.png) | [dopo](dopo-scegli-tutte-375x812.png) | [dopo](dopo-scegli-tutte-1280x800.png) |
| Scegli tu · Mai viste | [dopo](dopo-scegli-mai-375x667.png) | [dopo](dopo-scegli-mai-375x812.png) | [dopo](dopo-scegli-mai-1280x800.png) |
| Scegli tu · Da rifare | [dopo](dopo-scegli-rifare-375x667.png) | [dopo](dopo-scegli-rifare-375x812.png) | [dopo](dopo-scegli-rifare-1280x800.png) |
| Scegli tu · Da confermare | [dopo](dopo-scegli-confermare-375x667.png) | [dopo](dopo-scegli-confermare-375x812.png) | [dopo](dopo-scegli-confermare-1280x800.png) |
| Scegli tu · Segnate | [dopo](dopo-scegli-segnate-375x667.png) | [dopo](dopo-scegli-segnate-375x812.png) | [dopo](dopo-scegli-segnate-1280x800.png) |
| Scegli tu sulla carta, con un filtro (argomento · navigazione costiera) | [dopo](dopo-carta-scegli-filtro-375x667.png) | [dopo](dopo-carta-scegli-filtro-375x812.png) | [dopo](dopo-carta-scegli-filtro-1280x800.png) |

Le schermate di Scegli tu con una scelta di «Che cosa» sono fotografate scorrendo
fino ai controlli; le altre a scorrimento zero.

## Che cosa ho guardato

- **Allenati** (`dopo-allenati-375x667`, `-1280x800`): le due porte, l'Allenamento
  consigliato piena e Scegli tu di contorno; a 375 × 667 nel primo schermo stanno
  le due porte, e i temi scendono sotto, in ordine di peso d'esame con «N domande
  nella prova» (Manovra e Navigazione 4, Sicurezza e Normativa 3, …). Senza
  account «Da rifare · N» e «Segnate · N» non ci sono, perché sono zero.
- **Allenamento consigliato** (`dopo-allenamento-consigliato-375x667`): il titolo,
  la frase della porta, la fase («Adesso il sito esplora… Ti mancano 85 risposte»),
  «Ne aprirai 25», l'avviso senza account e «Inizia l'allenamento» tutto nel primo
  schermo (fine a 594 px su 667). Da «Allenati con 10 domande»
  (`dopo-allenati-10-dalla-home-375x812`) la stessa preparazione dice «Ne aprirai
  10» e torna alla Home.
- **Scegli tu** (`dopo-scegli-rifare-375x667`, `dopo-scegli-segnate-1280x800`): le
  cinque scelte di «Che cosa», ognuna con il suo numero senza tetto (Tutte e Mai
  viste 1472, gli altri 0 senza account), «Solo con figura», «Quante» 20, 50, 100,
  Tutte. Con «Segnate» il «Dove» dice che i segnalibri si scelgono per banca, e
  con la lista vuota «Inizia i quiz» è spento.
- **«Rifai» e «Allena» dalle Statistiche** (`dopo-statistiche-rifai-375x812`,
  `dopo-statistiche-allena-375x812`): Scegli tu già compilato, con il titolo
  dell'origine «Scegli tu · da Statistiche» e il ritorno «Torna alle Statistiche»;
  «Rifai» apre i 6 da rifare della riga, «Allena» 20 dei 302 mai visti.
- **Carteggio** (`dopo-carteggio-375x812`): «Sei tu a giudicare», la Simulazione
  d'esame con la sola azione piena, poi le Esercizi consigliati e Scegli tu.
- **Esercizi consigliati** (`dopo-prep-giro-375x812`): 7 esercizi, carta 5/D,
  l'avviso e «Inizia gli esercizi»; senza esercizi da rivedere lo dice.
- **Scegli tu sulla carta** (`dopo-carta-scegli-filtro-375x812`): «Dove» con
  l'argomento scelto, «Che cosa» Tutti · 36, Mai fatti · 36, Da rivedere · 0,
  «Quante» 1, 2, 4, 8.

## Per l'autore

- **Lo spazio sopra i controlli delle preparazioni, al telefono.** Perché nel
  primo schermo di una preparazione stiano al più quattro cose da toccare
  (R-RIF-22), l'avvio occupa tutto il primo schermo e le scelte cominciano sotto.
  Scorrendo, sopra «Dove» resta un tratto bianco (si vede in
  `dopo-carta-scegli-filtro-375x812`). È la stessa soluzione della pagina di
  riferimento; se dà fastidio, la strada è un controllo ripiegato, da decidere.
- **«Prova N mai visti» della frase in cima alle Statistiche** apre Scegli tu con
  Mai viste, sul tema, senza tetto e senza il titolo dell'origine: nel §4.4 del
  progetto c'erano soltanto «Rifai» e «Allena». È scritto nel §7.13.
- **Il carico della macchina durante la suite.** L'ultimo giro dell'interfaccia è
  durato 12 minuti invece dei 6–7 di ieri: un gioco aperto teneva il 265 % della
  CPU (carico medio 12–14). La suite era verde lo stesso.

## Non guardato

Safari e un telefono vero; le preparazioni con l'account oltre a «Rifai» e
«Allena»; un lettore di schermo.
