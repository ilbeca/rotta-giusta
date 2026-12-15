# Collaudo C-4 — Allenati e le preparazioni (P-126, 14 dicembre 2026)

Schermate prese con Chrome headless (`tests/browser.mjs`), sul sito servito in
locale come lo serve statichost.eu, a **375×812**, **375×667** e **1280×800**.
*prima-* è `main` a `800caa5` (la v0.38.0 con C-3), *dopo-* è il ramo di P-126.
`*-conto-*` è con un account di prova sul server degli account in locale (database
temporaneo, venticinque risposte giuste in Navigazione, perché la frase delle
Statistiche indichi i mai visti di Manovra); le altre sono senza account. Il tema
del giro runner → riepilogo → revisione è Meteorologia, con una risposta e poi
«Termina».

| File | Che cosa guardare |
|---|---|
| `*-prep-consigliato-*`, `*-prep-scegli-*` | Prima sotto «Inizia» c'era uno schermo vuoto, alto quanto il telefono, e le scelte cominciavano a 912–961 px su 812; il ritorno «Torna ad Allenati» stava in fondo. Dopo il ritorno «← Allenati» sta in cima, sopra il titolo, e Banca e Quante stanno subito sotto «Inizia», larghe uguali, in una griglia; nell'Allenamento consigliato la fase e la riga su che cosa vede il sito scendono sotto le scelte. |
| `*-prep-scegli-*`, `*-tema-prep-*` | Il titolo di Scegli tu è la selezione — «Tutti gli argomenti · 20 domande», «Meteorologia · 20 domande» — con «Scegli tu» piccolo sopra. Prima era «Scegli tu» e basta. |
| `*-tema-runner-*`, `*-tema-riepilogo-*`, `*-tema-revisione-*` | Lo stesso titolo nel runner (prima «Scegli tu · Quiz base»), una riga sotto il nome dell'attività nel riepilogo, e nella revisione. Nel runner l'uscita dice «Termina» (prima «Termina l'attività»). |
| `*-allenati-*` | Le due porte sono schede con un pulsante che dice l'azione: «Prepara l'allenamento» e «Scegli argomenti e quante» (prima ripetevano il titolo). A 1280 px i temi su quattro colonne (prima due, larghi 524 px). A 375 px «Gioca ai Segnali» su una riga (prima tre righe in 83 px). |
| `*-carteggio-*` | Le tre porte dopo la simulazione sono schede con un titolo e un pulsante: «Prepara gli esercizi», «Scegli che cosa svolgere», «Riconosci le tecniche». |
| `*-prep-carta-*`, `*-prep-tecniche-*` | Il ritorno «← Carteggio» in cima al posto di «Cambia attività» e «Torna al Carteggio» in fondo. A 1280 px la preparazione sta in una colonna centrata come quella dei quiz (prima a sinistra). In Scegli tu sulla carta «Che cosa» e «Quante» sono due gruppi di pulsanti larghi uguali, e «Da rivedere · 0» non si sceglie, con il perché accanto. |
| `*-segnali-*` | La preparazione dei Segnali ha il suo titolo, «Riconosci fanali e segnali», e il ritorno «← Allenati» in cima; sopra non c'è più «Allenati». |
| `*-home-*` | La porta della Home si chiama «Allenamento consigliato», con «10 domande» accanto (prima «Allenati con 10 domande»). Al computer il link del pannello «Da dove si comincia» dice «Allenamento consigliato · 10 domande» (fuori dal primo pannello). |
| `*-conto-statistiche-frase-*` | Con l'account, la frase in cima alle Statistiche: il pulsante dice «Allena i 155 mai visti» (prima «Prova 155 mai visti»). |
| `*-conto-scegli-da-statistiche-*` | Il pulsante apre Scegli tu con «Scegli tu · da Statistiche» sopra e «Mai viste · Manovra e condotta» nel titolo; il ritorno «← Statistiche». Prima il titolo era «Scegli tu» e l'origine non c'era. |

## Da guardare, per l'autore

- **Le parole dei titoli** di Scegli tu (le forme sono nel §7.14 di
  `docs/porte-progetto.md`) e dei pulsanti delle porte: proposte.
- **La freccia «←»** dei ritorni, con il nome della sezione: il nome accessibile
  resta «Torna ad Allenati», «Torna al Carteggio».
- **«Termina»** anche nel runner dei Segnali e della carta, dove prima c'era «×».
- **Scegli tu sulla carta** ha ancora il titolo «Scegli tu»: la regola del titolo
  come selezione il prompt la chiede per i quiz; per la carta sarebbe un seguito.
- **Al computer, nelle preparazioni** «Dove» è un menu largo tutta la colonna,
  sopra pulsanti larghi una colonna di griglia: si vede in `dopo-prep-carta-scegli-1280x800`.
- Non provato: Safari, un telefono vero, un lettore di schermo, il gesto vero.
