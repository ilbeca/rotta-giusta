# B-5a (P-116) — il menu, Esame e l'account: la pagina

10 dicembre 2026 · ramo `claude/p116-menu-pagina-625404`, da `main` a `0ab04d1`.
Versione 0.36.0 invariata. Il contratto è [porte-progetto.md](../porte-progetto.md),
§2, §3, §5.1, §5.4, §6, §7.1 e §7.6–§7.10, con le decisioni del §10; il metro sono
le pagine di riferimento `tests/pagina-client-porte.html` e `tests/pagina-porte.html`.
Questa è una consegna da far guardare all'autore, non la sua approvazione: il
rilascio v0.37.0 viene solo dopo B-5b.

**Il lavoro non è chiuso.** La pagina è nel regime «porte», ma un gruppo di
controlli che la tabella «Difetti aperti dichiarati» non sa dichiarare è rosso: la
misura e le tre strade sono nella nota del §7.11 di
[porte-progetto.md](../porte-progetto.md). Per questo, come chiede il prompt, la
sessione si è fermata prima del commit della pagina.

## Come sono fatte le schermate

Chrome headless con `tests/browser.mjs`, il sito servito da
`strumenti/serve.server` com'è servito da statichost.eu, una scheda nuova per
misura, movimento ridotto emulato. Ogni immagine è il viewport, non la pagina
intera. Il «prima» è `site/` di `0ab04d1` servito da una copia (`git archive`);
il «dopo» è la pagina di questo worktree. Il caso del `401` usa il server degli
account avviato in locale sulla 8620, su un database temporaneo, con l'origine
della pagina servita: nessun servizio remoto, nessun account vero.

## Prima e dopo

| Superficie | Misura | Prima | Dopo |
|---|---|---|---|
| Home | 375 × 667 | [prima](prima-home-375x667.png) | [dopo](dopo-home-375x667.png) |
| Home | 375 × 812 | [prima](prima-home-375x812.png) | [dopo](dopo-home-375x812.png) |
| Home | 1280 × 800 | [prima](prima-home-1280x800.png) | [dopo](dopo-home-1280x800.png) |
| Allenati | 375 × 667 | [prima](prima-allenati-375x667.png) | [dopo](dopo-allenati-375x667.png) |
| Allenati | 375 × 812 | [prima](prima-allenati-375x812.png) | [dopo](dopo-allenati-375x812.png) |
| Allenati | 1280 × 800 | [prima](prima-allenati-1280x800.png) | [dopo](dopo-allenati-1280x800.png) |
| Esame | 375 × 667 | [prima](prima-esame-375x667.png) | [dopo](dopo-esame-375x667.png) |
| Esame | 375 × 812 | [prima](prima-esame-375x812.png) | [dopo](dopo-esame-375x812.png) |
| Esame | 1280 × 800 | [prima](prima-esame-1280x800.png) | [dopo](dopo-esame-1280x800.png) |
| Carteggio (prima un segmento, dopo una sezione) | 375 × 667 | [prima](prima-carteggio-375x667.png) | [dopo](dopo-carteggio-375x667.png) |
| Carteggio | 375 × 812 | [prima](prima-carteggio-375x812.png) | [dopo](dopo-carteggio-375x812.png) |
| Carteggio | 1280 × 800 | [prima](prima-carteggio-1280x800.png) | [dopo](dopo-carteggio-1280x800.png) |
| Barra | 320 × 667 | [prima](prima-barra-320x667.png) | [dopo](dopo-barra-320x667.png) |
| Barra | 375 × 812 | — | [dopo](dopo-barra-375x812.png) |
| «Accedi» dall'intestazione | 375 × 812 | [prima](prima-accedi-intestazione-375x812.png) | [dopo](dopo-accedi-intestazione-375x812.png) |
| «Accedi» dall'intestazione | 1280 × 800 | [prima](prima-accedi-intestazione-1280x800.png) | [dopo](dopo-accedi-intestazione-1280x800.png) |
| Dal riepilogo | 375 × 812 | [prima](prima-accedi-riepilogo-375x812.png) | [dopo](dopo-accedi-riepilogo-375x812.png) |
| Dal riepilogo | 1280 × 800 | [prima](prima-accedi-riepilogo-1280x800.png) | [dopo](dopo-accedi-riepilogo-1280x800.png) |
| Esame, vela spenta | 375 × 812 | — | [dopo](dopo-esame-vela-spento-375x812.png) |
| Esame, vela accesa | 375 × 812 | — | [dopo](dopo-esame-vela-acceso-375x812.png) |
| Modulo unico dopo un `401` | 375 × 812 | — | [dopo](dopo-modulo-401-375x812.png) |
| Modulo unico dopo un `401` | 1280 × 800 | — | [dopo](dopo-modulo-401-1280x800.png) |

## Che cosa si vede, guardato

- **La barra.** Cinque parole, Home · Esame · Allenati · Carteggio · Statistiche,
  larghe quanto la parola con un minimo di 44 px (decisione 17). Misurato a 320
  px: da 12 a 308 px, 10 px fra una voce e l'altra, nessuno sbordamento; a 375
  px da 12 a 363, 23 px fra le voci. Prima, a 320 px, le quattro voci andavano da
  0 a 320 senza spazio fra loro.
- **Esame** ([spenta](dopo-esame-vela-spento-375x812.png),
  [accesa](dopo-esame-vela-acceso-375x812.png)). La scheda del quiz base con le
  condizioni da `meta.prove.base`, l'interruttore «Aggiungi le 5 domande di
  vela» (il 5 da `meta.prove.vela.n`), il conteggio, l'avviso senza account
  accanto a «Inizia la prova», la riga sulla sola vela, il link alla Simulazione
  d'esame del Carteggio e «Che cosa stai preparando?» chiuso sotto. Spento,
  «Inizia la prova» finisce a 593 px a 375 × 667, sopra la barra (597). **Acceso,
  a 375 × 667 finisce a 666 px, sotto la barra**: è un punto del §7.11.
- **Il Carteggio** ([dopo](dopo-carteggio-375x812.png)). «Sei tu a giudicare»
  per primo, poi la Simulazione d'esame con «Prepara la simulazione», la sola
  azione piena; poi «Esercizi su carta» e «Che tecnica serve?» come oggi.
- **Allenati** ([dopo](dopo-allenati-375x812.png)). Senza segmenti: le
  intenzioni di oggi, i temi, i segnalibri e la ricerca, e i Segnali in un
  riquadro loro, «Gioca ai Segnali», fuori dai quiz.
- **Il modulo unico.** Dall'intestazione «Accedi o crea un account» con
  «Continua»; dopo un `401` ([dopo](dopo-modulo-401-375x812.png)) «Non troviamo
  un account con questa email e questa password.», le condizioni e i 18 anni,
  poi «Crea l'account con questi dati»: nessun account nasce prima di quel
  tocco. Dal riepilogo ([dopo](dopo-accedi-riepilogo-375x812.png)) «Conserva le
  risposte», che prova prima la registrazione. Il ritorno nomina l'origine
  («Torna alla Home»).
- **La Home.** Al telefono il primo schermo non cambia: 60 parole nel primo
  schermo di H0 a 375 × 812, prima e dopo (tetto 78). «Simula il quiz base» apre
  Esame. Al computer cambiano i testi dei pannelli 1, 2, 3 e 5 del §2.5.

## I tre difetti trovati da P-117, corretti (11 dicembre 2026)

Li ha trovati P-117 (§7.12 di `docs/porte-progetto.md`) quando T-12 e T-13 hanno
smesso di fermarsi sulle preparazioni nuove. Misurati nella pagina servita da
`strumenti/serve.py`, con il movimento ridotto, prima e dopo.

| difetto | prima | dopo | schermate |
|---|---|---|---|
| T-13:spazi, Allenati, fra i quiz e il riquadro dei Segnali | 0 px | 48 px: dentro la sezione ce ne sono 32, e fra due sezioni ne servono di più | [prima](prima-allenati-segnali-375x812.png) · [dopo](dopo-allenati-segnali-375x812.png) |
| T-13:pesi, Esame, la riga verso la Simulazione d'esame del Carteggio | 13 parole a peso 700 | peso 400, il link resta sottolineato e con la freccia | [prima](prima-esame-link-375x812.png) · [dopo](dopo-esame-link-375x812.png) |
| T-12:primo-schermo, Carteggio → Simulazione d'esame a 375 × 667 | «Inizia la prova» a 623–675 px | 445–497 px, sopra la barra | [prima](prima-carteggio-simulazione-375x667.png) · [dopo](dopo-carteggio-simulazione-375x667.png) |

Per il terzo nessun testo è tolto: le condizioni («4 esercizi, uno per
argomento, in 60 minuti; servono 3 giusti») e «Sei tu a giudicare» restano prima
di «Inizia la prova», e anche l'avviso senza account. Il secondo paragrafo, che
ripeteva le condizioni e diceva quando parte il tempo, è passato sotto «Cambia
attività», accanto alle altre opzioni.

## Per l'autore

- **La riga sulla sola vela, in Esame:** «La sola vela, senza il quiz base, si
  allena in Allenati, con i quiz vela.» Il §6.1 non la elenca; è la frase
  provvisoria della pagina di riferimento (§7.9), qui sotto «Inizia la prova»
  perché sopra spingeva l'avvio fuori dal primo schermo.
  [Schermata](dopo-esame-vela-spento-375x812.png).
- **La riga «Che cosa trovi qui» della Home al telefono**, sotto il primo
  schermo, diceva «Le prove, in ordine» · «Carteggio, quiz base, quiz vela», cioè
  l'Esame di prima con la prova di carteggio. Dice ora «La prova dei quiz» ·
  «Quiz base, e se prendi la vela il quiz vela»: il §2.5 non la scrive, ed è
  una proposta.
- **«vedere i Progressi»** resta nella frase dell'invito senza account, perché il
  controllo F-01 la ammette solo così (e così la scrive la pagina di
  riferimento). Ovunque altrove la pagina dice Statistiche.

## Non guardato

Safari, un telefono vero, un lettore di schermo; le preparazioni nuove di B-5b,
che qui non ci sono.
