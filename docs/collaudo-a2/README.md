# A-2 (P-112) — la Home a 6 pannelli: la pagina

6 dicembre 2026 · ramo `claude/p112-home-pagina-3ccf8a`, da `main` a `101f7fd`.
Versione 0.35.1 invariata. Il contratto è il §14 di
[volto-progetto.md](../volto-progetto.md), con la nota di consegna del §14.9; i
testi sono il §3 di
[argomenti-pannelli.md](../prototipi/stitch-2026-10/argomenti-pannelli.md); il
disegno della carta viene dal prototipo
[carta-corretta](../prototipi/stitch-2026-10/carta-corretta/index.html), con le
correzioni di taste rimaste. Questa è una consegna da far guardare all'autore:
**non** è la sua approvazione e non è una pubblicazione. Il rilascio v0.36.0 lo
fa la regia dopo il sì sulle schermate.

## Come sono fatte le schermate

Chrome headless con `tests/browser.mjs`, il sito servito da
`strumenti/serve.py` (cioè come lo serve statichost.eu), una scheda nuova per
misura, movimento ridotto emulato dove non è detto altro. Ogni immagine è il
viewport, non la pagina intera. Il «prima» è `site/` di `101f7fd` (la U di
P-98) servito da una copia; il «dopo» è la pagina di questo ramo. Le schermate
dei pannelli si fanno con un tocco sulla tappa del percorso, quindi il titolo
del pannello ha l'anello del fuoco: è il comportamento voluto (§5.3), non un
difetto. H1 è una risposta vera data nella pagina all'allenamento breve, poi
«Termina» e il ritorno alla Home; HA è un account vero creato sul server degli
account avviato in locale sulla 8620 (nessun servizio remoto), con l'accesso
dalla finestra «Accedi».

## Prima e dopo, alle sei misure del giro A

| Misura | Prima | Dopo |
|---|---|---|
| 375 × 667 | [prima-375x667.png](prima-375x667.png) | [dopo-375x667.png](dopo-375x667.png) |
| 375 × 812 | [prima-375x812.png](prima-375x812.png) | [dopo-375x812.png](dopo-375x812.png) |
| 1200 × 700 | [prima-1200x700.png](prima-1200x700.png) | [dopo-1200x700.png](dopo-1200x700.png) |
| 1280 × 800 | [prima-1280x800.png](prima-1280x800.png) | [dopo-1280x800.png](dopo-1280x800.png) |
| 1280 × 1024 | [prima-1280x1024.png](prima-1280x1024.png) | [dopo-1280x1024.png](dopo-1280x1024.png) |
| 1920 × 1080 | [prima-1920x1080.png](prima-1920x1080.png) | [dopo-1920x1080.png](dopo-1920x1080.png) |

Al telefono (375) la Home della Regata è quella di prima: cambiano soltanto
l'h1, «La patente nautica, un passo alla volta.» (D-36), e l'etichetta
«errori ammessi» sotto il 4 (vedi «Per l'autore»).

## I sei pannelli al computer

Con il movimento ridotto (tutto già disegnato), un pannello per tappa:

| Pannello | 1200 × 700 | 1280 × 800 | 1920 × 1080 |
|---|---|---|---|
| 0 Inizio | [p0](dopo-pannelli-1200x700-p0.png) | [p0](dopo-pannelli-1280x800-p0.png) | [p0](dopo-pannelli-1920x1080-p0.png) |
| 1 Da dove si comincia | [p1](dopo-pannelli-1200x700-p1.png) | [p1](dopo-pannelli-1280x800-p1.png) | [p1](dopo-pannelli-1920x1080-p1.png) |
| 2 Come funziona una domanda | [p2](dopo-pannelli-1200x700-p2.png) | [p2](dopo-pannelli-1280x800-p2.png) | [p2](dopo-pannelli-1920x1080-p2.png) |
| 3 Il carteggio, al tavolo | [p3](dopo-pannelli-1200x700-p3.png) | [p3](dopo-pannelli-1280x800-p3.png) | [p3](dopo-pannelli-1920x1080-p3.png) |
| 4 Quello che non torna | [p4](dopo-pannelli-1200x700-p4.png) | [p4](dopo-pannelli-1280x800-p4.png) | [p4](dopo-pannelli-1920x1080-p4.png) |
| 5 Con l'account | [p5](dopo-pannelli-1200x700-p5.png) | [p5](dopo-pannelli-1280x800-p5.png) | [p5](dopo-pannelli-1920x1080-p5.png) |

Senza il movimento ridotto, a 1280 × 800, il primo pannello a costruzione in
corso: [dopo-movimento-1280x800.png](dopo-movimento-1280x800.png); e con il
faro toccato, la sigla nella scheda:
[dopo-faro-1280x800.png](dopo-faro-1280x800.png).

## H1 e HA al computer, e H-4

| Stato | 1200 × 700 | 1280 × 800 | 1920 × 1080 |
|---|---|---|---|
| H1, una risposta senza account | [h1](dopo-h1-1200x700.png) | [h1](dopo-h1-1280x800.png) | [h1](dopo-h1-1920x1080.png) |
| HA, con l'account | [ha](dopo-ha-1200x700.png) | [ha](dopo-ha-1280x800.png) | [ha](dopo-ha-1920x1080.png) |

**H-4, misurato**: il primo pannello resta alto uno schermo meno la testata, e
il suo contenuto ci sta, in H1 e in HA, alle tre misure:

| | 1200 × 700 | 1280 × 800 | 1920 × 1080 |
|---|---|---|---|
| H1: alto / contenuto | 612 / 612 | 712 / 712 | 992 / 992 |
| HA: alto / contenuto | 612 / 612 | 712 / 712 | 992 / 992 |

HA è il caso peggiore: un account appena creato, non confermato e vuoto, quindi
con l'avviso della verifica in cima. Le prime misure non ci stavano: H1 789 px
di contenuto in 712 a 1280 × 800, con l'h1 sotto la testata; HA 705 in 612 a
1200 × 700. In H1 e in HA il primo pannello si stringe:

- l'h1 a 32 px; il sottotitolo, la nota della prova e la riga «Con la
  correzione dopo ogni risposta» via;
- la scheda della prova ridotta al solo «Simula il quiz base»;
- i due pulsanti dell'invito, e quelli della verifica, affiancati; il testo
  dell'avviso della verifica a 14 px;
- margini e padding delle schede di un passo più stretti (12 invece di 16), e
  sotto i 760 px di altezza il pannello ha 16 px sopra e sotto invece di 24;
- in «Ultima simulazione» resta la prima riga: l'indicazione di caricare un
  file dei progressi si trova in Profilo → Dati.

L'invito resta intero, con i suoi vantaggi e la frase sul trattamento; la
proposta resta con il suo perché e con «Vedi i Progressi». Il contenuto, se un
giorno non ci stesse, cresce verso il basso e non sotto la testata
(`justify-content: safe center`).

## Per l'autore

**La frase in parole del carteggio (H-3 e H-7).** Testo, calcolato dalla
pagina con i dati del caso (`CORRENTE`, gli stessi di `CORRENTI` del banco) e
non scritto a mano:

> Il carteggio disegnato sulla carta, all'inizio della pagina: rotta vera
> voluta 165°, corrente verso 075° a 2,0 nodi, velocità della barca 6,0 nodi.
> Ne vengono la rotta di superficie 184° e la velocità effettiva 5,7 nodi; con
> lo scarroccio di −5°, la prua vera 189°. È un esempio, non un esercizio della
> banca.

**Il posto**: il pannello 3, «Il carteggio, al tavolo», come nella pagina di
riferimento, dopo la riga di H-8 e prima di «Apri il Carteggio» e «Rivedi
l'esercizio sulla carta», che riporta al disegno. Schermata:
[dopo-pannelli-1280x800-p3.png](dopo-pannelli-1280x800-p3.png). Sotto il
disegno (H-3) non c'è spazio: il disegno sta dietro il pannello 0, che è già
pieno (vedi H-4). Rispetto alla pagina di riferimento cambia una parola: «in
cima alla pagina» diventa «all'inizio della pagina», perché la carta si vede
anche scorrendo, e «in cima» sembrava una posizione sullo schermo.

Altre scelte prese qui, da guardare:

1. **Le miniature (H-5)**, una per pannello dove il §14.5 la propone:
   - pannello 1, le tre prove in fila, nell'ordine dell'esame, con i numeri da
     `E.PROVA_CARTEGGIO` e `meta.prove`;
   - pannello 2, una domanda vera senza figura e non tolta dall'esame (la prima
     della banca abbastanza corta: oggi base-15, 1.1.1-15) con la risposta
     esatta segnata, e i due cartellini da `E.TAG_ATTUALI`;
   - pannello 3, **nessuna**: c'è già la frase in parole, e il §14.5 lo
     prevede;
   - pannello 4, la domanda tolta più corta (oggi base-593, 1.4.4-43) con la
     sua nota «prima di rispondere», accorciata alla prima frase e a «all'esame
     non uscirà»;
   - pannello 5, due schermi con la stessa riga di Progressi: la barra a cinque
     colori di Progressi e le cinque parole di Q-STATI, nessun numero.

   Sono illustrazioni `aria-hidden`, scritte con `div` e `span` e non con
   `li` e `p`: non sono testo corrente (T-13 le avrebbe misurate a 16 px, e
   a 16 px il pannello 2 a 1200 × 700 non ci sta più). La risposta esatta
   porta la classe `giusta` e la nota la classe `nb`, come nel runner.
2. **«errori ammessi»** al posto di «errori al più» sotto il 4 della scheda,
   anche al telefono: la scheda è una sola, e «errori al più» sotto il numero
   si legge al contrario (argomenti-pannelli.md §3).
3. **Il sottotitolo** dice «a motore e a vela. Gratis.» solo al computer; al
   telefono resta «Quiz e carteggio per la patente senza limiti dalla costa.»,
   con «Gratis e open source.» più sotto.
4. **«In 5 una nota»**: il numero è contato dalla banca, e da P-103 le note
   dopo la risposta sono 5, non le 4 di argomenti-pannelli.md.
5. **La testata** resta quella del sito, bianca e alta 88 px, sticky; i
   pannelli sono alti uno schermo meno la testata. Il §14.9 diceva una
   testata scura di 64 px come nel prototipo: quella bianca è quella che
   l'autore ha approvato con la U (P-98), e i controlli la accettano.
6. **Le correzioni di taste**: i fondali stanno lontani dal faro, dalla boa,
   dalla rosa e da ogni tratto del carteggio; la sigla della boa sta a destra
   della rotta; su uno schermo più alto della carta (1280 × 1024) il disegno
   segue la larghezza invece dell'altezza, e la costruzione non finisce più
   sotto il velo; la Rv finisce prima del bordo, e la barca del primo pannello
   non si taglia a 1280 × 800. La costruzione è scesa di 30 unità, perché a
   1200 × 700 «Dc 075°» finiva sotto la testata.
7. **In HA** il titolo resta «Che cosa vuoi fare adesso?», e nel pannello 1 la
   frase «Per cominciare non serve registrarsi: bastano dieci domande.» non c'è
   (H-10).

## Che cosa queste schermate non vedono

Safari, un iPad, un mouse vero e un trackpad sugli scatti, un lettore di
schermo; la Home al computer con la banca che non risponde (la misura la fa
T-15:stati); le prestazioni del vento su una macchina lenta.
