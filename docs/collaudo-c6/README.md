# Collaudo C-6 — l'account, il Profilo e le pagine legali (P-128, 16 dicembre 2026)

Schermate prese con Chrome headless (`tests/browser.mjs`), sul sito servito in
locale, con il server degli account in locale su un database temporaneo, a
**375×667**, **375×812** e **1280×800** (le pagine legali a 375×812 e 1280×800).
*prima-* è `main` a `2cc466b` (dopo P-127), *dopo-* è il ramo di P-128.
`conf-` è un account con l'email confermata, `nonconf-` uno da confermare.

| File | Che cosa guardare |
|---|---|
| `*-modulo-avatar-*` | Il modulo aperto da «Accedi»: i campi, la frase delle condizioni e dei 18 anni, «Continua», il ritorno — tutti nel primo schermo anche a 375×667. Sotto, la password dimenticata, una sola porta a Info («Info e risposte di questa pagina») e l'informativa chiusa. Prima «Continua» stava a 677–726 px su 667, e il modulo portava sette porte del Profilo. |
| `*-modulo-riepilogo-*` | Lo stesso modulo aperto da «Conserva le risposte» nel riepilogo: «Continua» e «Torna al risultato» nel primo schermo, anche a 1280×800 (prima il ritorno a 761–811 su 800). |
| `*-sbagliato-*` | Dopo un accesso con un'email che non c'è: i campi restano scritti, la frase non è un avviso rosso, «Riprova» e «Crea l'account con questi dati» hanno lo stesso aspetto. Prima i campi sparivano e la creazione era l'unico pulsante pieno. |
| `*-nonconf-home-*` | La striscia della conferma nella Home, con la scadenza: resta qui. |
| `*-nonconf-riepilogo-*`, `*-nonconf-revisione-*` | Nel riepilogo la striscia c'è (è dove torna chi si è appena registrato); nella revisione no. Prima copriva l'inizio della revisione. |
| `*-conf-profilo-*`, `*-nonconf-profilo-*` | Il Profilo a gruppi: in testa l'email, la conferma e lo stato dell'invio; poi «Profilo» con le porte e i legali; poi «Accesso»; in fondo, separate, «Azzera i progressi» e «Cancella l'account» in rosso (si vedono scorrendo). Il ritorno in cima dice «Torna alla Home». Prima «Riprova l'invio» c'era anche con tutto confermato, e le due azioni distruttive stavano in mezzo alle altre. |
| `*-conf-info-*`, `*-nonconf-info-*` | Info senza gergo: «Su questo dispositivo: risposte ai quiz N · …» e dove stanno le risposte in parole; IndexedDB e MB in «Dettagli tecnici», chiusi. A chi è dentro Info non offre «Accedi». |
| `*-conf-dopo-info-*`, `*-nonconf-dopo-info-*` | Chiuso Info aperto dal Profilo, si torna al Profilo con il fuoco sulla porta «Info e diagnostica». Prima il Profilo non tornava. |
| `*-legale-privacy-*`, `*-legale-avvertenza-*` | Le pagine legali da sole: fondo bianco, Manrope, titoli a 20 px, righe corte e «In questa pagina» con l'indice. Prima tema scuro, titoli a 13 px in maiuscolo, righe fino a 103 caratteri. |
| `*-legale-sopra-privacy-*` | La privacy aperta sopra il lavoro dal Profilo: dall'inizio, con «Chiudi» in alto e l'indice. Prima la finestra scorreva fino al titolo e «Chiudi» restava fuori dallo schermo. |

L'uscita con una prova di carteggio in corso («Prova di carteggio in corso», «Resta
qui», «Scarta la prova ed esci») non ha una schermata qui: la provano C-19 e
C-30:uscita nel banco, sul testo che si vede.

## Da guardare, per l'autore

- **Le parole nuove**, che sono proposte: dopo un `401` «Non troviamo un account
  con questa email e questa password. Controlla l'email e la password e riprova;
  se è la prima volta, puoi creare l'account con questi dati.»; in Info «Su questo
  dispositivo: …», «Le risposte stanno nel tuo account e, finché non arrivano al
  server, anche qui», «Dettagli tecnici»; nel modulo la porta «Info e risposte di
  questa pagina»; nell'indice dei legali «In questa pagina»; nel Profilo il titolo
  «Cancellare» e la frase «Tutte e due chiedono la password, e non si tornano
  indietro. Scarica i progressi da Dati, prima.»
- **Il peso dopo un `401`**: «Riprova» e «Crea l'account con questi dati» sono
  tutti e due di contorno. Se uno dei due deve guidare, è una decisione.
- **Le pagine legali**: il testo non è cambiato — sono stati aggiunti l'indice e
  gli `id` dei titoli. Il contenuto resta del gate dell'autore.
- **«Mostra password»** sta dentro la frase dei 15 caratteri, con un bersaglio di
  44 px: la riga dopo è un po' più alta delle altre.
- Niente di questo è stato provato su Safari, su un telefono vero o con un lettore
  di schermo.
