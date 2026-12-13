# Collaudo P-122 — le Statistiche dicono i cinque stati di ogni riga

13 dicembre 2026. Il P0 di P-120 (`docs/collaudo-p120/README.md`, §6, n. 1).

## Come

- Il sito servito con `strumenti/serve.py` su `localhost:8790`, due copie di
  `site/`: **prima** con `engine.js` di `HEAD` (`d3516c3`), **dopo** con quello
  corretto. La pagina è la stessa: `site/index.html` non è cambiato.
- Il server degli account del repo avviato in locale sulla 8620, su un database
  temporaneo, con la posta finta e un account finto (`studio@esempio.it`): 731
  risposte sintetiche, base e vela, in proporzioni diverse per tema, così le
  barre di temi diversi devono essere diverse. Nessun servizio remoto, nessun
  account vero.
- Chrome headless guidato con `tests/browser.mjs`: accesso dal modulo unico,
  Statistiche, il tema «Navigazione cartografica ed elettronica» aperto, a
  375 × 812 e a 1280 × 800. I numeri sotto sono letti dal testo che la pagina
  mostra, non dal motore.

## Che cosa si vede

| | Navigazione (322 quesiti) | gli altri temi |
|---|---|---|
| **prima** | mai visti 1047 · da rifare 97 · da confermare 204 · recuperati 0 · acquisiti 124 = **1472**, accanto a «Visti 73 su 322» e «Rifai 16 errori» | tutti e otto la stessa legenda e la stessa barra, 1472; anche le voci dentro il tema |
| **dopo** | mai visti 249 · da rifare 16 · da confermare 35 · recuperati 0 · acquisiti 22 = **322**; «da rifare 16» è il numero di «Rifai 16 errori» | Manovra 64+21+51+0+19 = 155; Sicurezza 197+4+4+0+10 = 215; Normativa 107+19+28+0+30 = 184; COLREG 236+6+3+0+2 = 247; Meteorologia 21+25+48+0+26 = 120; Teoria dello scafo 87+5+22+0+11 = 125; Motori 86+1+13+0+4 = 104: ogni somma è il totale del tema |

Il totale in cima (tutta la banca base) era giusto anche prima, perché si
chiede con `{ kind }` soltanto: 1047+97+204+0+124 = 1472.

## Le schermate

| File | Che cosa mostra |
|---|---|
| `prima-statistiche-navigazione-375x812.png` | il tema aperto: la legenda dice 1047 mai visti sopra «Visti 73 su 322»; la barra è quella di tutta la banca |
| `prima-statistiche-navigazione-1280x800.png` | lo stesso a 1280: la barra di «Coordinate geografiche», sotto, è identica a quella del tema |
| `dopo-statistiche-navigazione-375x812.png` | la legenda somma 322, e «da rifare 16» coincide con «Rifai 16 errori» |
| `dopo-statistiche-navigazione-1280x800.png` | la barra del tema e quella di «Coordinate geografiche» (33+1+9+0+2 = 45, «Visti 12 su 45») sono diverse |

## Che cosa non si è guardato

Safari, un telefono vero, la vela aperta in schermata (i numeri della vela li
tiene il banco della mappa), e gli altri difetti delle Statistiche di P-120
(temi chiusi senza barra, la nota ripetuta, i nomi in maiuscolo): sono della
riga 54.
