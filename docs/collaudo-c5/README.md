# Collaudo C-5 — la Home e le Statistiche (P-127, 16 dicembre 2026)

Schermate prese con Chrome headless (`tests/browser.mjs`), sul sito servito in
locale come lo serve statichost.eu, a **375×812**, **375×667** e **1280×800**.
*prima-* è `main` a `e203349` (la v0.39.0), *dopo-* è il ramo di P-127.
`h0-` è la Home senza risposte, `h1-` con una risposta senza account, `ha-` con
un account di prova sul server degli account in locale: database temporaneo,
account non confermato, quattro attività dei quiz in quattro giorni su più temi,
con errori in tre di loro.

| File | Che cosa guardare |
|---|---|
| `*-h0-home-righe-375x812` | Al telefono «Che cosa trovi qui» dice «All’esame le parti sono tre: il quiz base, il quiz vela se prendi la vela, e il carteggio», e ha una riga per il Carteggio accanto a quella di Esame. Prima la Home al telefono non nominava le tre parti. |
| `*-h0-pannello-1-1280x800` | Il pannello «Da dove si comincia»: le prove nell'ordine quiz base, vela, carteggio (prima «il carteggio, il quiz base e… il quiz vela»), e la miniatura «Le prove dell'esame» nello stesso ordine. |
| `*-h0-pannello-3-1280x800` | Il pannello del carteggio dice «La prova di carteggio: 4 esercizi sulla carta nautica in 60 minuti, almeno 3 giusti». Prima: «All’esame si comincia da qui, e va superato per andare avanti». |
| `*-h1-home-1280x800` | Con risposte senza account, al computer: un solo pulsante pieno, «Simula il quiz base», con il fondo chiaro della carta; «Conserva le risposte» è di contorno. Prima «Conserva le risposte» era pieno e «Simula il quiz base» navy sul mare scuro (1,08:1), cioè non si vedeva come pulsante. |
| `*-ha-home-1280x800` | Con l'account non confermato, i due pulsanti della striscia della conferma sono di contorno sul mare; prima erano chiari e pieni, accanto a «Simula il quiz base». |
| `*-ha-statistiche-senza-data-*`, `*-ha-statistiche-con-data-*` | In testa alle Statistiche la riga di che cosa manca: senza data «Quando sai la data dell’esame, scrivila in Esame» con il collegamento, e nessun numero; con la data i giorni, i giusti, i da rifare, i mai visti dei quiz base e i quesiti al giorno fino al traguardo, quattro giorni prima. Sotto, «Le ultime attività» con «Riprova gli errori». Prima non c'erano. |
| `*-h0-statistiche-*`, `*-h1-statistiche-*` | Senza account la riga c'è lo stesso, con la sola data (qui: senza data, la frase che dice dove scriverla). Il riepilogo della pagina resta com'era. |
| `*-ha-statistiche-mappa-*`, `*-ha-statistiche-tema-aperto-*` | La barra dei cinque stati già sul tema chiuso; i temi nella forma di Allenati e non in maiuscolo; «1 domanda nella prova», non «1 domande»; la nota «Conta soltanto la prima risposta» una volta, sul totale (prima su ogni tema e ogni voce). Nel tema aperto «Rifai i N errori di {tema}». |
| `*-ha-statistiche-sessioni-*` | Le righe delle sessioni senza colori d'esito, e con i temi che hanno toccato; prima nove righe «Allenamento consigliato» uguali con il punteggio colorato. |
| `prima-ha-riprova-revisione-375x812`, `*-ha-riprova-anteprima-375x812`, `*-ha-riprova-domanda-375x812` | Prima la riprova degli errori di un'attività passava da Sessioni → la riga → Revisione → «Riprova». Dopo «Riprova gli errori» delle Ultime attività apre subito l'anteprima della riprova di quell'attività, e Inizia la prima domanda. |

## Da guardare, per l'autore

- **Le parole** della riga della data («Esame il … : mancano N giorni», «Quiz
  base: X giusti all’ultima risposta, Y da rifare, Z mai visti», «Per vederli tutti
  entro il …, quattro giorni prima dell’esame: circa N quesiti al giorno»), delle
  sessioni («gruppo ricostruito dalle risposte», «gruppo da verificare: le
  risposte non tornano con una lista sola») e dei verbi («Rifai i N errori di
  Meteorologia», «Rifai l’errore di …», «Riprova gli errori»): proposte.
- **«Simula il quiz base» bianco sul mare**: è il fondo chiaro della carta,
  l'unico pieno; da vedere se piace.
- **La striscia della conferma dell'account** (`ha-home-1280x800`) ha avuto solo i
  pulsanti resi di contorno, perché la misura delle azioni piene lo chiede; il
  resto della striscia — e che compaia anche sopra la revisione
  (`dopo-ha-riprova-anteprima-375x812`) — è di C-6.
- **La riga al telefono** «Che cosa trovi qui» aggiunge parole alla Home H0, ma
  sotto il primo schermo a 375×812: il tetto di 78 parole (T-13:home) resta verde.
- **Le prove sostenute** in Statistiche hanno ancora il colore dell'esito: una
  prova ha un voto vero, e il prompt chiede di togliere i colori dalle sole
  sessioni di allenamento.
- Non provato: Safari, un telefono vero, un lettore di schermo, il gesto vero.
