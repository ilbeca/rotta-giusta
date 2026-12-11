# Eccezioni dichiarate dell'interfaccia

**Un file a parte, e non per comodità.** I controlli stanno in
`tests/test_interfaccia.py`; le **eccezioni** stanno qui, perché a toglierle è
chi corregge il difetto, nello stesso commit della pagina. La separazione è nata
quando chi correggeva l'interfaccia lavorava su `ui/*`, dove `tests/` gli era
precluso (fino al 28 ottobre 2026, ADR-007): senza, una correzione avrebbe
lasciato la suite rossa e nessuno avrebbe potuto chiuderla. Resta perché tiene
il contratto (i test) distinto dallo stato della pagina (le eccezioni).

**Come si usa.** Correggi il difetto → togli la sua riga da qui, nello stesso
commit. Se lasci la riga, il controllo te lo dice: **un'eccezione che non serve
più nasconde la prossima.** Se aggiungi una riga, scrivi il perché e l'area che
la chiuderà: una dichiarazione senza motivo non è una decisione, è un rinvio.

Le tabelle sono lette da `tests/test_interfaccia.py`. Non cambiare le
intestazioni né l'ordine delle colonne.

## Testi sotto gli 11 px

Sotto quella soglia un testo non è piccolo: è illeggibile per una parte delle
persone, e il contesto d'uso primario dichiarato di questo prodotto è il
telefono. I difetti qui sotto vengono dall'audit del 12 settembre 2026.

| file | px | selettore | perché è ancora qui |
|---|---|---|---|

*Nessuno, al momento: le sette eccezioni di `app.html` le ha chiuse l'area 1, quella di `index.html` la vetrina (12 settembre 2026).*

## Testi alternativi generici

`alt=""` è corretto per un'immagine decorativa affiancata da un testo
equivalente. Un alt **generico** è peggio di nessuno: dichiara che c'è
un'immagine e non dice quale.

| file | alt | perché è ancora qui |
|---|---|---|

*Nessuno, al momento: l'alt `figura` di `app.html` l'ha chiuso l'area 3 (26 settembre 2026) — runner e revisione dei quiz prendono il testo alternativo dal quesito. Era l'unica inserzione delle figure del decreto nella pagina; il Carteggio non ne ha una sua.*

## Funzioni del motore che nessuno chiama

Una funzione esportata e testata che nessuno chiama è codice che sembra vivo. A
volte è voluto — sta lì in attesa dell'area che la consumerà — e allora si
dichiara qui, **con l'area che la chiuderà**.

Quando la pagina comincia a chiamarla: togli la riga da qui e aggiungi il nome
alla tabella sotto, nello stesso commit. Il controllo lo pretende in tutti e due
i versi, perché una funzione dichiarata orfana *mentre* la pagina la usa è una
dichiarazione che mente.

| funzione | perché è ancora qui |
|---|---|
| `estrai` | La prova di carteggio la chiama nel motore tramite `provaCarteggio()`; la pagina non la passa più come valore. Resta esportata per il motore e i suoi test, senza chiamanti diretti nella pagina |
| `rimescola` | La composizione della prova è nel motore; la pagina non rimescola più la lista |
| `fondi` | Fusione di due specchi: serviva alla sincronia col server, tolta nella 0.19.0. Resta esportata e testata perché descrive la semantica della fusione, ma nessuno la chiama. Non ha un'area: è storia |
| `rigaAvvio` | La riga d'avvio di una simulazione, con le previsioni registrate (P-72, A-1 del §10.1 di `docs/esito-esame-progetto.md`). La scrive la pagina a Inizia, con l'account e solo se il server dichiara `'a'` fra i `tipi_riga`: B-2, su `ui/main`. `previsioniProva()` non è qui perché la chiama `rigaAvvio()` |
| `allenati` | La selezione della porta «Allenati» (P-105, B-1 di `docs/piano-2026-11.md`): `screening()` finché una voce è sotto `ALLENATI_MIN_PER_VOCE`, poi `mirata()`, con il perché e la fase di ogni quesito. Li consuma B-5 |
| `giroTecnicheDaRivedere` | Il giro delle tecniche della porta «Allenati» del carteggio, con la precedenza alle tecniche degli esercizi andati male (P-105). `giroTecniche()` resta protetta e com'è. Li consuma B-5 |
| `sceltaCarteggio` | «Scegli tu» sulla carta (P-110, decisione 12 di `docs/porte-progetto.md`): tecnica, argomento e carta che si compongono, e tutti, mai fatti o da rivedere, con la lista e i tre conteggi dalla stessa chiamata. Con «mai fatti» e nessun filtro è `tappeto()`, che resta protetta e com'è. La consuma B-5b |
| `rigaDiRisposta` | Il predicato con cui la pagina conta le «risposte» senza le righe d'avvio e i tag (§4.3 e §7 di `docs/esito-esame-progetto.md`; i chiamanti sono elencati nel §10.1, A-1): B-2, su `ui/main` |

<!-- P-81: classifica esce dalle protette: l’unico chiamante diretto era il motivo
     rotta-rec-motivo nella vecchia Home, tolto dal ridisegno. Resta nel motore
     tramite quadro, dovePesa e traccia (§10.1 del progetto, decisione 18 ottobre). -->

## Chiamate al motore protette

Le funzioni che `app.html` consuma **oggi**. Il controllo pretende che ognuna
resti consumata: è il gemello del controllo sugli orfani visto dall'altro lato —
quello prende una funzione che nessuno chiama, questo prende una funzione che la
pagina chiamava e non chiama più. Nasce dal caso `peggiori()`, uscita dal
prodotto nella merge del 9 settembre 2026 senza che nessuno l'avesse deciso.

**Aggiungi una riga** quando la pagina comincia a chiamare qualcosa di nuovo: da
quel momento è protetta. **Togli una riga** solo insieme alla chiamata, e scrivi
nel commit perché: quello che non va bene non è che una chiamata sparisca, è che
sparisca in silenzio.

L'elenco comprende anche ciò che la pagina consuma **senza chiamarlo**:
`SEGNALI` è una costante. La prova di carteggio usa ora il raccordo con
`provaCarteggio()`; `estrai` ed `estraiNuoviPrima` restano nel motore, senza una
seconda composizione nella pagina.

| funzione |
|---|
| `contaStati` |
| `rigaScrivibile` |
| `codaSegnalibri` |
| `cercaNumero` |
| `estraiNuoviPrima` |
| `riepilogoPagina` |
| `accoda` |
| `attivitaCarteggio` |
| `addGiorni` |
| `applica` |
| `concludiBozza` |
| `coda` |
| `daAllenare` |
| `dettaglioCarteggio` |
| `domandeSegnali` |
| `dopoInvio` |
| `dopoRicezione` |
| `dovePesa` |
| `erroriSessione` |
| `esito` |
| `fondiArchivio` |
| `giorniTra` |
| `giroTecniche` |
| `isoLocale` |
| `lottoDaInviare` |
| `lunghezzaPartita` |
| `lunghezzaScreening` |
| `mirata` |
| `modificaBozza` |
| `nonInviabili` |
| `nuovaCoda` |
| `nuovaBozza` |
| `nuovoTrasferimento` |
| `ordinaRighe` |
| `poolSegnali` |
| `provaCarteggio` |
| `quadro` |
| `registraEsito` |
| `riepilogoTrasferimento` |
| `ripiega` |
| `riprendiBozza` |
| `risolviConflitto` |
| `ritmo` |
| `sbagliato` |
| `screening` |
| `SEGNALI` |
| `serieGruppi` |
| `sessioni` |
| `simulazione` |
| `simulazioneVela` |
| `stato` |
| `stimaImpegno` |
| `sostituisciBozza` |
| `tagPerTentativo` |
| `tappeto` |
| `tendenza` |
| `validaBozza` |
| `traccia` |

## Letture che possono mascherare un guasto

Una lettura che ripiega su un valore di comodo quando fallisce trasforma un
errore in un dato plausibile: è la forma esatta del guasto muto. Qui stanno
quelle che esistono ancora, con l'area che le chiude.

| file | espressione | perché è ancora qui |
|---|---|---|

## Difetti aperti dichiarati

Un controllo che dimostra un difetto del prodotto, e che resta rosso finché il
difetto c'è. Dichiararlo qui tiene `main` verde senza spegnere il controllo:
la suite pretende che la verifica nominata **giri sulla pagina vera e sia
rossa**, con i passi prima di lei verdi — cioè che il difetto sia ancora vero e
misurato per il motivo giusto. Il giorno che la verifica diventa verde, la riga
è una dichiarazione che mente, e la suite lo dice: chi corregge il difetto
toglie la riga nello stesso commit, e il banco esegue il gruppo per intero
sulla pagina vera.

| parte | verifica | perché è ancora qui |
|---|---|---|
| quiz-porte:porte | la pagina dichiara PORTE = ['allenati', 'scegli'] | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la pagina dichiara COSE, le cinque scelte di «Che cosa» | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la porta «allenati» ha un ingresso nella pagina | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la porta «scegli» ha un ingresso nella pagina | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la pagina dichiara preparaAllenati() | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la pagina dichiara avviaAllenati() | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la pagina dichiara preparaScelta() | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:porte | la pagina dichiara avviaScelta() | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:allenati | il gruppo «allenati» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:scelta | il gruppo «scelta» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:filtri | il gruppo «filtri» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:conti | il gruppo «conti» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| quiz-porte:raccordo | il gruppo «raccordo» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | La prova cieca: carte, motivi, condizioni, assunzione, variante, argomenti, mancanti, completamento e riprese dal motore | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | La prova «prima i mai provati»: carte, motivi, condizioni, assunzione, variante, argomenti, mancanti, completamento e riprese dal motore | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | La prova su una banca di tre esercizi: carte, motivi, condizioni, assunzione, variante, argomenti, mancanti, completamento e riprese dal motore | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | La prova su una banca senza carburante: carte, motivi, condizioni, assunzione, variante, argomenti, mancanti, completamento e riprese dal motore | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | La prova cieca con la lettura fallita: carte, motivi, condizioni, assunzione, variante, argomenti, mancanti, completamento e riprese dal motore | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Esercizi consigliati: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Esercizi consigliati con esercizi da rivedere: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Esercizi consigliati su una banca senza tecniche: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Scegli tu sulla carta, Mai fatti, tutto il foglio: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Scegli tu sulla carta, Mai fatti, a foglio finito: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Scegli tu sulla carta, le correnti, Da rivedere: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Scegli tu sulla carta, niente da rivedere: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Scegli tu sulla carta, la carta 42/D, Tutti, 8: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Scegli tu sulla carta, la tecnica «PN per rilevamenti successivi sulla stessa mira», Mai fatti, 2: si esegue | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | Il riconoscimento delle tecniche: carte, motivi, condizioni, assunzione, variante, argomenti, mancanti, completamento e riprese dal motore | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:preparazione | il gruppo «preparazione» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:avvio | il gruppo «avvio» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:righe | il gruppo «righe» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:riepilogo | il banco: la prova ha un esito, il tappeto no, e tutti e due hanno «da rivedere» | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:riepilogo | il gruppo «riepilogo» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| carteggio-porte:riprova | il gruppo «riprova» ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| statistiche-porte | la pagina dichiara preparaScelta() | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| statistiche-porte | la pagina dichiara sceltaDaRiga() | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| statistiche-porte | il gruppo ha fatto tutte le verifiche | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Allenamento consigliato → la preparazione Allenamento consigliato, Quante = 25, una fase scritta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Allenati con 10 domande, dalla Home → la preparazione Allenamento consigliato, Quante = 10 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Un giro tra gli argomenti → la preparazione Allenamento consigliato, fase «esplora» a pagina vuota | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Ripassa gli errori → la preparazione Scegli tu, «Da rifare» | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Scegli un argomento (METEOROLOGIA) → la preparazione Scegli tu, Dove = METEOROLOGIA | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Solo domande mai fatte → la preparazione Scegli tu, «Mai viste» con il suo numero | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Solo quesiti con figura → la preparazione Scegli tu, il filtro acceso, 117 quesiti con figura | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | I miei segnalibri → la preparazione Scegli tu, «Segnate» | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | Giro delle tecniche → la preparazione Esercizi consigliati | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| M-01 | A tappeto → la preparazione Scegli tu sulla carta, con «Mai fatti» | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| C-01 | Quiz per argomento: la porta dei Quiz apre la configurazione con Inizia | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-02 · F-H0-02 · R-H0-02 (Quiz su un argomento): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-02 · F-H0-02 · R-H0-02 (Quiz su un argomento): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-03 · F-H0-03 · R-H0-03 (Giro delle tecniche): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-03 · F-H0-03 · R-H0-03 (Giro delle tecniche): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-04 · F-H0-04 · R-H0-04 (A tappeto): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-04 · F-H0-04 · R-H0-04 (A tappeto): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-11 · F-H0-11 · R-H0-11 (Tornare indietro): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H0 | Z-H0-11 · F-H0-11 · R-H0-11 (Tornare indietro): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H1 | Z-H1-02 · F-H1-02 · R-H1-02 (Quiz su un argomento): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H1 | Z-H1-02 · F-H1-02 · R-H1-02 (Quiz su un argomento): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H1 | Z-H1-03 · F-H1-03 · R-H1-03 (Giro delle tecniche): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H1 | Z-H1-03 · F-H1-03 · R-H1-03 (Giro delle tecniche): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H1 | Z-H1-04 · F-H1-04 · R-H1-04 (A tappeto): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-H1 | Z-H1-04 · F-H1-04 · R-H1-04 (A tappeto): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-HA | Z-HA-02 · F-HA-02 · R-HA-02 (Quiz su un argomento): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-HA | Z-HA-02 · F-HA-02 · R-HA-02 (Quiz su un argomento): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-HA | Z-HA-03 · F-HA-03 · R-HA-03 (Giro delle tecniche): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-HA | Z-HA-03 · F-HA-03 · R-HA-03 (Giro delle tecniche): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-HA | Z-HA-04 · F-HA-04 · R-HA-04 (A tappeto): si arriva, e i tocchi sono quelli del §9 | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| N-01:tragitti-HA | Z-HA-04 · F-HA-04 · R-HA-04 (A tappeto): il ritorno riporta alla porta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-13:superfici | T-13 apre e misura la preparazione dell'Allenamento consigliato | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-13:superfici | T-13 apre e misura la preparazione di Scegli tu | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-13:superfici | T-13 apre e misura la preparazione delle Esercizi consigliati | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-13:superfici | T-13 apre e misura la preparazione di Scegli tu sulla carta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-12:superfici | T-12 apre e misura Allenati | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-12:superfici | T-12 apre e misura la preparazione dell'Allenamento consigliato | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-12:superfici | T-12 apre e misura la preparazione di Scegli tu | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-12:superfici | T-12 apre e misura la preparazione delle Esercizi consigliati | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |
| T-12:superfici | T-12 apre e misura la preparazione di Scegli tu sulla carta | Lo chiude B-5b: la pagina di B-5a ha ancora le porte di ieri (porte-progetto §7.8) |

*P-101 (29 ottobre 2026) ha scritto i controlli della Home a pannelli prima della pagina, a 11 pannelli; P-104 (20 novembre 2026) li ha portati a 6. A-2 (P-112, 6 dicembre 2026) ha portato la pagina e tolto le undici righe nello stesso commit: misure e schermate in [collaudo-a2/README.md](collaudo-a2/README.md).*

*P-98 chiude i difetti del volto dichiarati da P-97: misure e schermate in [collaudo-p98/README.md](collaudo-p98/README.md).*

*P-95 ha chiuso le dieci verifiche T-13 e le quattro della scala CSS.
I gruppi girano per intero sulla pagina vera; confronto visivo e limiti
in [collaudo-p95/README.md](collaudo-p95/README.md).*

*P-91 ha chiuso T-10 e T-11: proseguimento raggiungibile scorrendo il runner
e figura in vista prima della risposta. I gruppi girano per intero sulla
pagina vera; misure e limiti in [runner-quiz-ux.md](runner-quiz-ux.md).*

*P-25 ha chiuso i cinque difetti di fuoco, reflow, contrasto e bersagli: i gruppi T-* girano per intero sulla pagina vera.*

*P-58 ha chiuso C-20: il pannello comune dell'account sta sopra runner,
revisione e riepiloghi. R-ACC-76 gira verde sulla pagina vera, senza eccezione.*

*P-61 ha chiuso C-21 e C-22: la pagina non legge né cancella l'archivio di
prima, non registra un service worker e non apre cache. I due gruppi girano
per intero sulla pagina vera, senza difetti dichiarati.*

## Valori fuori scala

Eccezioni geometriche della decisione C, non nuovi spazi della scala.
Lo statico ammette solo le coppie esatte qui elencate; T-13 limita l'eccezione
calcolata al selettore e alla proprietà descritti.

| proprietà | valore | perché |
|---|---|---|
| `padding-top` | `calc(var(--altezza-testata) + 12px)` | Il runner e la revisione lasciano libera la testata fissa: 70 o 88 px più 12, cioè 82 o 100 px; misura geometrica, non spaziatura editoriale |
| `padding-bottom` | `90px` | main sul telefono lascia libero il posto della barra fissa e il respiro del contenuto sotto di essa; decisione C |
| `padding` | `0 16px calc(90px + var(--safe-b))` | La stessa riserva sotto la barra con l'area sicura del dispositivo; decisione C |
