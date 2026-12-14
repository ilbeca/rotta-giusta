# Collaudo C-1 — il Carteggio e la prova interrotta (P-123, 13 dicembre 2026)

Schermate prese con Chrome headless guidato dal banco del client, sul sito del
worktree servito in locale, a **375×812** e **1280×800**. *prima-* è `main` a
`15cfa96`, *dopo-* è il ramo di P-123. Gli stati «bozza» sono con un account di
prova sul server degli account in locale (database temporaneo), con una prova di
carteggio aperta: due risultati scritti su quattro.

| File | Che cosa guardare |
|---|---|
| `*-home-bozza-*` | Prima `/` saltava al Carteggio. Dopo `/` resta la Home, e in testa c'è la striscia «Prova di carteggio in corso · 2 su 4 con un risultato scritto · il tempo scade alle hh:mm» con «Riprendi la prova». È l'unica cosa toccata della Home. |
| `*-carteggio-bozza-*` | Prima la ripresa stava in fondo, come «Valutazione in corso». Dopo è dentro la porta «Simulazione d'esame»: «Riprendi la prova» pieno, «Scarta la prova» di contorno, e «Prepara la simulazione» passa di contorno. |
| `*-prep-bozza-*` | Prima, nella preparazione, «Inizia la prova» rispondeva con un avviso rosso senza un'azione (`prima-inizia-di-nuovo-*`). Dopo, al posto di «Inizia la prova», ci sono la ripresa e lo scarto. |
| `*-torna-*` | Dal runner, «Torna al Carteggio»: prima apriva la preparazione, dopo apre il Carteggio. |
| `*-runner-*` | Il fuoco va sul titolo «Esercizio 1 di 4», non sul campo: al telefono la tastiera non si apre da sola. |
| `*-fine-*` | Prima la scritta più grande era «Simulazione d'esame consegnata», e c'era «1 risultati scritti». Dopo l'esito, «Superata · 3 su 4», è la scritta più grande, con i plurali giusti. |
| `*-confronto-*` | Nel confronto la risposta ministeriale non è più colorata prima del giudizio: si confronta, poi si giudica. I due pulsanti del giudizio hanno un'area di tocco vera. |
| `*-prep-sim-*` | Prima le condizioni della prova comparivano due volte e c'era «Q-CART4». Dopo le condizioni ci sono una volta, e l'assunzione è una frase per chi studia, che rimanda alla scuola. |
| `*-carteggio-*` | Prima la porta diceva «È la prima prova dell'esame…». Dopo dice che cosa si fa, senza presentare il carteggio come la prova che viene prima (nota della decisione 6). |
| `*-tecniche-*` | «Che tecnica serve?» spiegata una volta, senza una scheda dentro un'altra; le parole non si spezzano più a metà. |

## Che cosa resta a te

- Le parole della striscia («Prova di carteggio in corso», «il tempo scade
  alle…», «Riprendi la prova», «Scarta la prova») e il testo dell'assunzione:
  sono proposte.
- La striscia della Home c'è solo con l'account, perché senza account dopo una
  ricarica non resta niente da riprendere (ADR-004).
- Non toccato, perché è di altre sessioni: «Com'è fatto l'esame» (C-2), il
  ritorno «Torna ad Allenati · Carteggio» dalla preparazione delle tecniche
  (C-2/C-4), la finestra d'uscita dall'account con un carteggio non concluso
  (C-6).
- Non provato: Safari, un telefono vero, un lettore di schermo.
