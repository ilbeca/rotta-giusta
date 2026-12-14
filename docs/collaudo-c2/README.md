# Collaudo C-2 — il runner dei quiz, il riepilogo ed Esame (P-124, 14 dicembre 2026)

Schermate prese con Chrome headless guidato dal banco del client, sul sito del
worktree servito in locale, a **375×812**, **375×667** e **1280×800**. *prima-* è
`main` a `47ce904`, *dopo-* è il ramo di P-124. `*-esame-conto-*` è con un account
di prova sul server degli account in locale (database temporaneo); le altre sono
senza account. Il quesito lungo del runner è base-1293, il più lungo della banca,
aperto per numero, con «Avanti da solo» spento.

| File | Che cosa guardare |
|---|---|
| `*-esame-spenta-*`, `*-esame-accesa-*` | Prima la riga del carteggio stava sotto «Inizia la prova» e diceva «Il carteggio, la prima prova dell'esame…»; con la vela accesa, a 375×667, «Inizia la prova» finiva sotto la barra. Dopo la riga dice «Il carteggio ha la sua Simulazione d'esame nel Carteggio →» e sta sopra «Inizia», tutti e due nel primo schermo; il selettore dice «Spento» o «Acceso» in parole; con la vela accesa una riga sola con le condizioni del quiz vela. Più in basso «Com'è fatto l'esame» comincia dal quiz base, poi vela, poi carteggio, senza «propedeutico». |
| `*-esame-conto-*` | Con l'account. Prima l'avviso accanto a «Inizia la prova» non c'era: il codice nascondeva con l'account ogni avviso «senza account», anche quello di Esame. Dopo c'è la frase dell'account («Puoi fermarti quando vuoi. Le risposte vengono inviate al tuo account…»). |
| `*-runner-prima-*`, `*-runner-giusta-*` | Il runner prima di rispondere e dopo una risposta giusta: al telefono come prima; al computer prima le risposte erano tre colonne strette e «Avanti» largo tutta la riga, dopo una colonna larga quanto il testo e «Avanti» largo quanto serve. |
| `*-runner-sbagliata-*` | Dopo una risposta sbagliata. Prima, a 375×812, verdetto e richiesta del tag stavano sopra le risposte e le spingevano fuori dallo schermo: la corretta a 619–838 px, la scelta a 850–1024. Dopo il verdetto e il tag stanno sotto, e il runner porta nel primo schermo la corretta e la scelta (la domanda scorre su). |
| `*-sim-tempo-*` | Il tempo della simulazione: prima ambra da 30:00, dopo con il colore del testo; diventa rosso sotto i cinque minuti. |
| `*-sim-consegna-*` | La conferma della consegna con una risposta su 20: dopo dice che le altre 19 sono senza risposta e che con domande senza risposta la prova non è superata. |
| `*-sim-risultato-*` | Il risultato di una simulazione: tre uscite al più, e sotto «Rifai la simulazione», che riapre Esame. Prima c'erano «Rivedi gli errori», «Rivedi le risposte», «Scegli un'altra attività» e il ritorno tutti insieme. |
| `*-riepilogo-finito-*` | Un quesito risposto e poi «Vedi il riepilogo»: «Attività conclusa», tre uscite, una sola piena. Prima, se dopo l'ultima risposta si premeva «Termina», il titolo era «Attività interrotta». |
| `*-riepilogo-interrotto-*` | Un allenamento fermato dopo una risposta su dieci: «Attività interrotta», e le stesse tre uscite al più. |
| `*-tecniche-*` | La preparazione di «Che tecnica serve?»: il ritorno dice «Torna al Carteggio», non più «Torna ad Allenati · Carteggio». |

## Che cosa resta a te

- Le parole nuove sono proposte: «Il carteggio ha la sua Simulazione d'esame nel Carteggio →», la
  riga d'apertura di Esame («Come all'esame: la correzione arriva alla fine»),
  «Acceso»/«Spento» sul selettore, la frase della conferma della consegna,
  «Rifai la simulazione».
- Per stare nel primo schermo con la vela accesa, Esame ha perso il riquadro
  intorno al quiz base e la riga lunga d'apertura: la frase «le domande sono
  estratte con le regole del decreto… non garantisce l'esito dell'esame» è passata
  in «Com'è fatto l'esame». Il fatto che all'esame il carteggio si sostenga per
  primo sta una volta sola, nell'approfondimento chiuso.
- Con un errore il riepilogo non offre più «Rivedi le risposte» accanto a «Rivedi
  gli errori»: la revisione si apre sugli errori e dentro si passa a tutte le
  risposte. «Scegli un'altra attività» è uscito dal riepilogo: c'è la barra.
- Al computer «Inizia la prova» di Esame resta largo tutta la colonna: è disegno
  della sezione, di C-3.
- Non provato: Safari, un telefono vero, un lettore di schermo, e il tempo della
  simulazione sotto i cinque minuti in Chrome (il colore rosso non è cambiato).
