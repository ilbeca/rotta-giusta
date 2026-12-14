# Collaudo C-3 — il sistema visivo (P-125, 14 dicembre 2026)

Schermate prese con Chrome headless (`tests/browser.mjs`), sul sito servito in
locale come lo serve statichost.eu (anche la pagina d'errore), a **375×812**,
**768×1024** e **1280×800**. *prima-* è `main` a `57a8787` (la v0.38.0), *dopo-* è
il ramo di P-125. `*-conto-*` è con un account di prova sul server degli account
in locale (database temporaneo); le altre sono senza account. A 375 px la barra
è ritagliata in basso, a 768 e 1280 px l'intestazione in alto.

| File | Che cosa guardare |
|---|---|
| `*-barra-<sezione>-*` | La barra con ogni voce attiva. Prima l'attiva e le altre avevano quasi lo stesso colore (1,04:1) e lo stesso peso, e la distingueva soltanto la barretta. Dopo l'attiva è nel blu pieno e in grassetto, le altre più chiare (grigio `#4D6772`, a 6:1 sul bianco) e meno pesanti; la barretta resta, sotto al computer e sopra al telefono. |
| `*-barra-*-768x1024`, `*-sezione-*-768x1024` | A 768 px prima «Accedi» usciva dallo schermo (la pagina scorreva di lato di 48 px, su ogni sezione). Dopo marchio, cinque voci e avatar stanno, a 8 px fra una voce e l'altra. |
| `*-fuoco-titolo-*` | La preparazione dell'Allenamento consigliato aperta da tastiera. Prima il titolo che prende il fuoco aveva il contorno del browser, giallo, a gradino e largo tutta la riga; dopo non c'è, e il fuoco è ancora sul titolo. Prima si vede anche l'ombra sotto «Inizia l'allenamento»; dopo il pulsante è piatto. |
| `*-finestra-accedi-*` | La finestra «Accedi» sopra la pagina: l'unica ombra del sito. Prima anche il titolo della finestra, che prende il fuoco all'apertura, aveva il contorno a gradino. Al computer «Continua» è largo quanto la parola (prima tutta la colonna); i pulsanti di contorno sotto restano larghi tutta la finestra. |
| `*-conto-intestazione-*`, `*-conto-pannello-*` | Con l'account. Prima senza account «Accedi» portava l'icona di Info (ⓘ), e con l'account l'icona spariva; a 768 px «Account» era tagliato. Dopo una sagoma di persona con e senza account. |
| `*-404-*` | `/allenati`, un indirizzo che il sito non ha. Prima «404 Not Found» in testo, senza un link, e al telefono largo 981 px. Dopo la pagina d'errore del sito, con il marchio, «Vai alla Home» e le quattro sezioni. |
| `*-runner-1.8.1-5-1280x800` | Il runner dei quiz al computer: prima il titolo «Quesito per numero» stava a sinistra, a 40 px, e la domanda in mezzo; dopo il titolo sta nella colonna della domanda. |
| `*-runner-1.1.2-31-375x812` | Un quesito oscurato, con la nota prima della risposta: il ⚠ era un'emoji, ora è un triangolo disegnato. |
| `*-home-miniatura-1280x800` | La miniatura «Come funziona una domanda» nella Home al computer: il ✓ accanto alla risposta esatta era un'emoji, ora è un segno disegnato. Prima si vede anche l'ombra della scheda. |

## Da guardare, per l'autore

- **Il grigio delle voci non attive** (`#4D6772`, peso 600) e il blu dell'attiva
  (`#0A4F6E`, 700): fra loro 1,48:1. È la decisione 9 di P-121 letta come «colore
  pieno = il blu del sito»; un fondo pieno sotto la voce attiva sarebbe un'altra
  lettura.
- **La sagoma di persona** sull'avatar, in tutti e due gli stati, al posto di ⓘ.
- **I pulsanti pieni al computer** ora sono larghi quanto la parola: tocca anche
  le schede della Home a pannelli («Simula il quiz base») e di Allenati
  («Allenamento consigliato»), che sono di C-5 e C-4.
- **Nella finestra «Accedi» al computer** «Continua» è stretto e i pulsanti di contorno sotto restano larghi: la regola vale per i soli pulsanti pieni. Se stona, è una regola anche per quelli di contorno.
- **Le parole della pagina d'errore** («Questa pagina non c'è», «Vai alla Home»,
  «Oppure vai dritto a una sezione»): proposte.
- In produzione la pagina d'errore si vede solo dopo il rilascio: la verifica vera
  (un `curl -i https://rottagiusta.it/allenati`) è della regia.
- Non provato: Safari, un telefono vero, un lettore di schermo.
