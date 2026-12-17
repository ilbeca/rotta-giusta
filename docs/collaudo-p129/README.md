# Collaudo P-129 — il risultato di una simulazione al telefono (17 dicembre 2026)

Schermate prese con Chrome headless (`tests/browser.mjs`), sul sito servito in
locale da `strumenti/serve.py`, a **375×812**, **375×667** e **1280×800**, il
risultato com'è appena consegnato, senza scorrere. *prima-* è `main` a `21fb221`
(la v0.40.0), *dopo-* è il ramo di P-129. *-conto-* è con un account confermato
sul server degli account in locale, su un database temporaneo; senza *-conto-*
è senza account.

| File | Che cosa si vede |
|---|---|
| `*-nonsuperata-*` | Quiz base, una risposta sbagliata e «Consegna»: «Prova non superata», riprova di un quesito. Prima la piena «Riprova questo quesito» stava a 747–797 px sotto la barra delle sezioni (742–812) e le altre uscite fino a 981; dopo le uscite stanno a 424–650, e anche a 375×667 ci stanno tutte. |
| `*-superata-*` | Quiz base risposto per intero, con uno o due errori: «Prova superata». Stesse posizioni. |
| `*-basevela-base-*` | «Base e vela», la fine della base: «Prosegui comunque con la vela» piena, la nota del quiz base non superato dopo le uscite. Prima il ritorno stava a 951–1001. |
| `*-basevela-vela-*` | La fine della vela, con «Rivedi il quiz base» e «Rifai la simulazione»: il caso con più uscite. A 375×812 ci stanno tutte (fino a 704 senza account, 748 con); a 375×667 la piena e il ritorno sì, le due righe di seguito si trovano scorrendo. |

Con l'account, in testa al risultato c'è la riga dello stato dell'invio («Le
risposte di questo dispositivo sono confermate sul server»), che spinge tutto giù
di circa 45–65 px: è la ragione per cui al telefono la barra delle sezioni non
torna sul risultato di una simulazione. Con la barra in fondo, a 375×667 il
ritorno con l'account finiva a 603–652 sotto di lei (597).

## Da guardare, per l'autore

- **La barra delle sezioni sparisce sul risultato di una simulazione, al
  telefono**, come nel runner. Si va altrove dalle uscite (Esame, la sua
  preparazione), dal marchio e dall'avatar. Sul riepilogo di un allenamento e al
  computer la barra c'è come prima. Se preferisci la barra anche lì, il risultato
  con l'account a 375×667 torna ad avere il ritorno sotto di lei.
- **Il titolo del risultato è a 24 px al telefono** (era 32): su due righe
  comunque, ma 19 px più basso. Al computer resta a 32.
- **L'esito sta accanto a «Prova consegnata.»**, subito sotto il titolo, e i
  quattro valori su due colonne; «Domande senza risposta:» va a capo in due righe.
- **Le frasi di spiegazione** («Le domande senza risposta non entrano nella
  riprova…», «Puoi rivedere le risposte…») sono scese sotto le uscite.
- **Safari su iPhone non è guardato**: il Simulatore iOS non rispondeva
  (CoreSimulatorService interrotto, nessun dispositivo acceso), e l'iPhone 17e era
  in uso anche in un'altra sessione. Le barre di Safari tolgono altro spazio: va
  guardato su un telefono vero o nel Simulatore.
