# Prossime sessioni — la coda, con i prompt

**Aggiornato il 28 ottobre 2026.** **Penna: la sessione di regia** (sotto, «Come si usa»).

> **Questo file invecchia.** È una coda, non una verità: quando un lavoro è
> fatto, il suo prompt si chiude con l'esito e resta, la riga della coda si
> toglie. Se una riga contraddice un documento di progetto,
> **ha ragione il documento**. I prompt qui sotto sono corti apposta: **puntano,
> non ripetono.** Un prompt che riassume un piano diverge dal piano appena il
> piano cambia — è il difetto che qui dentro è costato tre versioni divergenti
> dello stesso documento.

---

## Dove sta che cosa

**Questo è l'unico file con l'ordine dei lavori e con i prompt.** Gli altri
documenti dicono *che cosa* e *come*, e non portano né una sequenza né un
prompt: se ne trovi uno altrove, è vecchio, e vale questo. Il motivo è lo
stesso della specifica unica: un ordine scritto in due posti diverge, ed è
successo — la tabella delle aree in `prossima-versione.md` §5.1 ha tenuto per
due settimane una numerazione che nessuno seguiva più.

**Le domande aperte, invece, restano dove si decidono**, e qui si puntano:
quelle di prodotto nel §10 della specifica, quelle degli account nel §20 di
`account-progetto.md`. Copiarle qui farebbe due elenchi da tenere allineati.

| Documento | Che cos'è | Penna | Stato |
|---|---|---|---|
| **`docs/prossime-sessioni.md`** | la coda, con i prompt | **la sessione di regia**, su `main` | vivo |
| `docs/specifica.md` | che cosa è il prodotto, i requisiti col loro controllo, le domande aperte (§10) | una penna alla volta (§0 della specifica) | vivo |
| `docs/filosofia.md` | il perché, e il tono dei testi | una penna alla volta | vivo |
| `docs/adr/` | le decisioni, una per file | la regia, con l'autore | ADR-002 superato; 001 e 003…007 validi, il 004 sostituito in parte dal 005; il 007 toglie i territori e ChatGPT |
| `docs/idee-dopo-gli-account.md` | il brainstorming P-59: le idee, e in fondo «Le decisioni di P-59» | neutro | chiuso il 4 ottobre 2026; le decisioni diventano vincolanti quando entrano nella specifica o in un ADR (P-63) |
| `docs/prossima-versione.md` | il piano del ridisegno in sei aree, e i contratti col motore | neutro | vivo; l'ordine delle aree sta qui sotto |
| `docs/account-progetto.md` | come si fanno gli account; aperte nel §20, non misurate nel §19 | neutro | vivo |
| `docs/area-1-progetto.md` | il progetto dell'area 1 | neutro | **fatto** — resta come modello per le aree successive |
| `docs/decisioni-aperte.md` | i cinque punti sull'esperienza discussi in tre dal 10 settembre | neutro | lo stato di ciascuno sta nel file; non verificato il 26 settembre quali siano ancora aperti |
| `docs/eccezioni-interfaccia.md` | le eccezioni che i test dell'interfaccia leggono | chi corregge la pagina | vivo, lo legge `test_interfaccia.py` |
| `docs/volto-progetto.md`, `docs/regole-disegno-progetto.md`, `docs/esito-esame-progetto.md` | i progetti del volto, delle regole di disegno e di «com'è andata» | neutro | vivi; i passi che assegnano a ChatGPT sono di Claude (ADR-007, la nota in testa a ciascuno) |
| `docs/migrazione-hosting.md` | il trasloco su statichost.eu | neutro | resta la fase D, dell'autore |
| `docs/recupero-progetto.md` | il backup con una frase | neutro | **superato** dall'ADR-003; valgono §5, 8, 9, 10 |
| `docs/specifiche-ux.md`, `riscontro-ux.md`, `percorso-ux.md` | come si è arrivati alle decisioni UX | — | storici, non si aggiornano |
| `docs/motore.md` | puntatore alla specifica | — | storico |

---

## Come si usa: la regia

Dal 26 settembre 2026 la versione con gli account si conduce così, perché è la
modifica più grande del progetto e nessuna informazione deve vivere solo in una
chat.

1. **Una sessione di regia**, Claude su `main`, è **l'unica penna di questo
   file**. Le altre sessioni lo leggono e non lo toccano. È una regola, non un
   controllo: il `pre-commit` non sa quale sessione scrive.
   Per questo la regia, a ogni resoconto, guarda
   `git log --oneline -- docs/prossime-sessioni.md`: un commit che non è suo è
   un'altra penna, e si dice.
2. **Ogni prompt ha un numero, `P-NN`, e sta nel §6.** L'autore lo copia da
   qui, mai dalla chat della regia: così quello che una sessione ha ricevuto è
   quello che è scritto.
3. **Niente vive solo in un resoconto.** Ogni sessione, prima di chiudere,
   scrive nel repo tutto quello che vale oltre la chat — nel CHANGELOG, nel
   documento del suo lavoro, nel §10 della specifica se è una domanda per
   l'autore. Il resoconto **punta** a quei posti, non li sostituisce.
4. **Il resoconto ha una forma sola**, quella qui sotto. L'autore lo incolla
   nella regia; la regia lo confronta con il repo — i commit esistono, le suite
   danno quei numeri —, chiude il prompt con il suo esito, aggiorna la coda,
   scrive i prompt che il risultato ha sbloccato, e fa un commit.
5. **Le merge dei rami dei worktree le fa la regia**, con il controllo sul diff
   del ramo prima (`AGENTS.md`). Fino al 28 ottobre 2026 qui c'erano i rami
   `ui/*` di ChatGPT, da allineare a `main` solo con nessuna sessione di
   ChatGPT aperta; dall'ADR-007 ChatGPT non c'è più, e un ramo di un worktree
   non si sposta: parte da `main` aggiornato, si fonde, e la sessione dopo
   parte da un worktree nuovo.
6. **Una sessione di Claude può partire da un pulsante** che la regia propone
   nella sua chat. Il pulsante non ripete il prompt: dice soltanto di copiarlo
   dal §6, così resta uno solo. **Ogni sessione che scrive lavora in un
   worktree suo** (ADR-007), qualunque file tocchi — `site/`, `tests/`, il
   motore, la specifica —, e il suo commit arriva su `main` con la merge della
   regia. Nel checkout principale, su `main`, scrive solo la regia. Fino al 28
   ottobre 2026 un prompt che toccava `motore` o `regole` doveva aprirsi a mano
   nel checkout principale, perché il recinto rifiutava quei file dai rami dei
   worktree; in pratica il controllo da lì non girava (ADR-007).

7. **Ogni prompt dice nella sua prima riga per quale agente è e in quale
   cartella**, e chiede all'agente sbagliato di fermarsi senza scrivere. Il
   titolo lo diceva già, ma il titolo non si incolla: il 26 settembre P-34, un
   prompt per Claude, è partito in ChatGPT nella cartella principale, e nessuno
   dei due aveva modo di accorgersene. La riga la legge l'agente, non l'autore.
   Con un agente solo la riga resta per la cartella: «in un worktree da
   `main`», o «nel checkout principale» per la regia.

8. **Quando l'autore glielo delega, la regia lancia lei le sessioni di Claude**,
   come sotto-sessioni in background, ognuna nel suo worktree da `main`, una
   alla volta (fino al 28 ottobre 2026 nella cartella principale). Deciso dall'autore il 30 settembre 2026, per la fila P-49,
   P-32…P-35, perché non poteva stare al computer. Il prompt è quello del §6,
   parola per parola; il resoconto arriva alla regia invece che all'autore, e
   la regia fa i suoi passi — commit, suite sullo stato vero, esito, commit
   della coda — **prima** di lanciare la successiva. La fila si ferma, e aspetta
   l'autore, a una suite rossa o che non torna con il resoconto, a una
   decisione per l'autore che blocca il passo dopo, o a una sessione che si
   ferma da sola.

### Che cosa fa la regia, passo per passo

Scritto il 30 settembre 2026 perché la regia possa passare da una sessione
all'altra senza perdere il metodo. A ogni resoconto incollato dall'autore:

1. **Chi è al lavoro.** `git status --short` nella cartella principale e
   `git worktree list`; se una sessione lavora nella principale, contro la
   regola, la regia tocca solo questo file, lo mette in stage per nome e lo
   dice.
2. **Il commit esiste** (`git log`), con il trailer giusto, e questo file l'ha
   toccato solo la regia (`git log -- docs/prossime-sessioni.md`).
3. **Per il ramo di un worktree:** `python3
   ../Standards/tools/check_territories.py --range main...<ramo>`, poi `git diff
   main...<ramo> --stat`, poi `git merge --no-ff <ramo>`. Il CHANGELOG si fonde
   da sé (`merge=union`): dopo, si aggiunge la riga vuota che manca fra due
   voci. Se una merge si ferma con un conflitto su file non condivisi, si
   annulla (`git merge --abort`) e non si aggira il `pre-commit`. **Dopo la
   merge, `git log main..<ramo>` dev'essere vuoto**: se non lo è, il ramo è
   andato avanti rispetto al resoconto, e si guarda che cosa c'è prima di
   chiudere il prompt. Una merge del commit citato nel resoconto invece della
   punta del ramo ha lasciato fuori, per quattro giorni, una correzione di P-08
   (registro, 30 settembre).
4. **Le suite, sullo stato fuso**, e i numeri confrontati con il resoconto:
   motore, server, dati, interfaccia, specifica. Prima dell'interfaccia,
   `lsof -iTCP:8620 -sTCP:LISTEN` vuoto. Una suite rossa una volta sola si
   rilancia: se è instabile, è un prompt, non un dettaglio.
5. **Il resoconto letto contro il repo**: una riga «Trovato» o «Per l'autore»
   senza un posto scritto torna indietro. Un documento di progetto nuovo si
   legge nel suo §10.1: le dipendenze per Claude diventano prompt.
6. **La coda:** il prompt si chiude con **Stato** e **Esito** (che cosa ha
   fatto, che cosa la regia ha controllato e che cosa no); i prompt sbloccati
   passano a pronti; i nuovi si scrivono con la riga «per chi è»; la tabella,
   il §4 e il registro si aggiornano. Poi un commit, solo di questo file e dei
   documenti che la decisione tocca.
7. **Niente rami da allineare.** Fino al 28 ottobre 2026 qui si allineavano
   `ui/main` e `ui/vetrina` a `main`; dall'ADR-007 restano fermi, puliti e
   senza niente che manchi a `main`, finché l'autore non decide di toglierli
   (§4, «Dopo l'ADR-007»).
8. **Una decisione dell'autore si scrive subito** dove si decide — specifica
   §10, §20 di `account-progetto.md`, un progetto d'area — e qui nel §4; se una
   sessione sta scrivendo in quel file, la si porta dentro il prompt che lo
   toccherà.
9. **Un rilascio** lo fa la regia con il sì dell'autore, come dice `AGENTS.md`;
   e fino al traguardo `main` non si pusha (§4).

### Come si riprende la regia in una sessione nuova

Quando la sessione di regia si avvicina al limite del suo contesto, se ne apre
una nuova di Claude Code nella cartella principale, e le si dà questo:

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sei la nuova sessione di regia di Rotta Giusta. Leggi AGENTS.md, e poi
docs/prossime-sessioni.md per intero: «Come si usa», «Che cosa fa la
regia, passo per passo», la coda, il §4 e il §6 con gli esiti di tutti
i prompt chiusi. È l'unica memoria della regia precedente: quello che
non c'è scritto non lo sai, e non lo inventi. Poi leggi in
docs/idee-dopo-gli-account.md la sezione finale, «Le decisioni di
P-59».

Poi controlla lo stato vero — git log, git status nella cartella
principale, git worktree list, i rami non fusi — e
dimmi in poche righe dove siamo, che cosa è in corso, che cosa è pronto
e che cosa aspetta una mia decisione.

Dove siamo, perché tu lo verifichi e non lo prenda per buono: la
v0.31.0 è in linea dal 18 ottobre 2026 su rottagiusta.it, .pages.dev e
api.rottagiusta.it — il server allo schema 6, con le raccolte nuove
(previsioni, esiti, scelte di preparazione) spente in
server/raccolte.mjs finché non si decidono (account-progetto.md
§2.7-bis); i segnalibri accesi, per decisione dell'autore («non
abbiamo iscritti»). main e il tag sono su GitHub; dopo, main ha
commit non pushati. La pagina pubblicata è ancora quella di prima del
ridisegno. Il ridisegno è fuso in main il 20 ottobre 2026 (P-81,
merge ebe2e47): Home · Allenati · Esame · Progressi su /, la porta
/app, la suite dell'interfaccia 3.462 in regime ridisegno, guardato a
vista dalla regia (docs/ridisegno-progetto.md §10.1, in fondo). Lo
stesso giorno P-89 ha tolto dai controlli il regime di prima (la
suite dell'interfaccia è a 3.488) e P-90 ha allineato privacy e
avvertenza al Profilo, con la privacy datata 20 ottobre (merge
44c70b3). La v0.32.0 è in linea dal 20 ottobre 2026: tag su e281865,
«Build now», rg-aggiorna allo stesso tag, GET /v1/salute con le sole
scelte di preparazione accese (CHANGELOG, «Verificato — la v0.32.0»).
Nessun prompt è pronto. Le decisioni dell'autore del
17 e 18 ottobre: Q-COSTANZA chiusa (specifica §10), il criterio della
soglia degli allarmi (account-progetto.md §15.4), le raccolte spente e
i segnalibri accesi (§2.7-bis). P-62 con l'autore. P-75 aspetta la
base giuridica e accende esiti e previsioni; P-76 aspetta l'ambito
della conclusione (§4, «Dopo P-59», 10) e le fasi (punto 15), e il
ridisegno esce senza, dichiarandolo. Da chiedere all'autore sempre in
parole semplici: che cos'è, perché adesso, che cosa cambia per chi
studia.

I prossimi passi, in quest'ordine:
1. Le decisioni dell'autore nel §4, «Dopo P-59» e «Dopo P-64»:
   ricordagliele quando il lavoro che le aspetta sta per partire. La
   base giuridica di esito e previsioni ferma P-75; l'ambito della
   decisione 22 e le fasi fermano P-76. Il resto non ferma niente.
2. Il §4, «Dopo il traguardo»: il redirect di .pages.dev — con /sw.js
   che deve restare a 200 —, la soglia degli allarmi dal 2 novembre; e
   la riga 18, la prova con le persone sul sito vero, ora che il
   ridisegno è in linea.

Non lanciare niente e non scrivere niente finché non te lo chiedo: da
lì ti incollerò i resoconti.
```

**I due paragrafi «Dove siamo» e «I prossimi passi» li riscrive la regia
uscente**, nel suo ultimo commit: sono l'unica parte del prompt che invecchia.
Il 2 ottobre 2026 la sessione nuova è partita dal prompt corto, e l'ordine dei
passi è arrivato dall'autore in chat: un'informazione che viveva fuori dal file.

La prima risposta della sessione nuova è anche la prova che questo file basta:
se dice qualcosa di sbagliato o le manca qualcosa, il difetto è qui, e va
scritto qui.

**Tre cose che la regia non può fare da sé, misurate il 2 ottobre 2026:**
fermare la sessione di un'altra attività, lanciare «Run now» di un'attività
programmata, e aprire sullo schermo una sessione che non ha avviato lei — il
controllo dei permessi dell'app le nega, e non si aggira. Le fa l'autore; la
regia legge l'esito. E il passaggio di una routine non è una riga della barra
laterale: sta sotto la sua routine, nel pannello dei passaggi.

### Il resoconto

Ogni prompt finisce con «Chiudi con il resoconto di docs/prossime-sessioni.md»,
e la sessione risponde con questo blocco, compilato, e con niente altro dopo:

```
RESOCONTO P-NN
Ramo e commit: <ramo> — <hash> <titolo>, uno per riga
Suite: motore <passati>/<totale> · dati <n> · interfaccia <n> · specifica <n>
       (e server, quando esiste)
Fatto: <che cosa, in poche righe>
Non fatto, e perché: <o «niente»>
Trovato: <difetti, sorprese, misure> — e dove sta scritto nel repo
Per l'autore: <decisioni che servono> — e dove sta scritto nel repo
Per la coda: <che cosa cambia nei passi successivi>
Fuori dal repo: <pannelli, macchine, account toccati; o «niente»>
```

Una riga «Trovato» o «Per l'autore» **senza un posto nel repo** è
un'informazione che vive solo in chat, e la regia la rimanda indietro.

---

## La coda, in ordine

| # | Lavoro | Chi | Dove | Aspetta | Prompt |
|---|---|---|---|---|---|
| 14 | **La casella `privacy@` sull'iPhone**, e la prova `dkim=pass` | Claude con l'autore | `main`, solo `account-progetto.md` | niente | P-62 |
| 18 | **La prova con le persone**, sul sito vero, dopo il rilascio del ridisegno — i bot sui mock sono fatti (P-70, 14 ottobre) | l'autore, con Claude | — | il rilascio del ridisegno, e tre-cinque persone, dell'autore | P-70 resta la ricetta; prompt da riscrivere allora |
| 19 | **Le ricerche**: il parere del professionista sulle donazioni (14 domande, I-11); se all'esame vero si torna indietro fra le domande; Lighthouse su telefono e Safari veri (I-08) | l'autore | — | — | §4, «Dopo P-59» |
| 20-bis | **I contratti del motore, seconda parte**: Percorso con il «sei qui», costanza, obiettivo, «hai concluso quello che ti avevamo proposto» | Claude | `main` | l'ambito della decisione 22 e le fasi (§4, «Dopo P-59», 10 e 15); Q-COSTANZA è chiusa il 17 ottobre 2026, e P-68 è fatto | P-76, da scrivere |
| 21 | **Il ridisegno**: il progetto (P-79), i raccordi e la specifica (P-80), i due campi del profilo (P-83), il banco dei tragitti in Chrome (P-82), la copia intera sotto i controlli (P-84) e la barra a link nei banchi (P-85) sono fatti; la realizzazione (P-81) è fusa in `main` il 20 ottobre (`ebe2e47`), il regime di prima è uscito dai controlli (P-89) e i legali sono allineati (P-90). Resta il rilascio, che accende le scelte di preparazione | la regia | `main` | il sì dell'autore al push | il rilascio |
| 22 | **Spiegazioni**: il primo lotto di 50, «Segnala un problema», la misura dell'effetto | Claude con l'autore, poi Claude | un worktree da `main` | l'indirizzo e la licenza (§4, «Dopo P-59», 2 e 6) | da scrivere |
| 24 | **La misura propria**: conteggi aggregati di eventi sul server del sito, senza cookie né terzi, a cominciare dal contatore degli ingressi; le registrazioni fra le metriche; MISURA → BRAINSTORM come quinto passo del ciclo (I-19, decisioni 1–3 e 5 del 17 ottobre in `docs/idee-dopo-gli-account.md`) | Claude con l'autore, poi Claude | `main` | un ADR che riscrive «nessun analytics» (specifica §2.1) e R-ACC-09, e la riga nell'informativa; dopo il rilascio del ridisegno | da scrivere |
| 23 | **La stima**, come ricerca parallela: il modello, gli studenti finti, la validazione | Claude | `main` | niente dal motore: `PREVISIONI` c'è (P-72), e un modello entra come metodo accanto alla regola semplice; Q-STIMA solo per quando si mostra | da scrivere |
| 27 | **Esito e previsioni, la pagina e l'informativa** (B-1, B-2), poi un rilascio | Claude | un worktree da `main` | soltanto la base giuridica (§4, «Dopo P-64», 1–3): P-74 è chiuso | P-75, da scrivere |
| 37 | **Le regole di disegno, giro 2**: la scala di corpi, spazi e pesi, le distanze fra i bersagli, la lunghezza delle righe (D-15…D-23, D-25, D-28; `docs/regole-disegno-progetto.md` §5, decisione C) | regia | `main` | l'approvazione dell'autore sulle 24 schermate di `docs/collaudo-p95/` (decisione C) | P-95 fuso, da rilasciare |
| 38 | **Le regole di disegno, giro 3**: le parole e i nomi (`docs/regole-disegno-progetto.md`, giro 3) — prima il controllo, poi la pagina | Claude, poi Claude | un worktree da `main` per ciascuno | sospeso dall'autore il 24 ottobre 2026 per la direzione del ridisegno, scelta il 25 (riga 39); riparte dopo il giro A del volto, dentro la Regata: decisione 17 di `docs/volto-progetto.md` §12, presa dall'autore il 26 ottobre 2026 | da scrivere |
| 39 | **Ripensare il disegno da capo**: la direzione è scelta dall'autore il 25 ottobre 2026 — la Regata, con la Home al computer «U — Terra beige» (I-29; `docs/volto-progetto.md`, decisioni 1–14). I mock sono in `docs/prototipi/redesign-2026-10-claude/`, fusi in `main` | la regia | `main` | niente: le decisioni 15–18 del §12 di `docs/volto-progetto.md` le ha prese l'autore il 26 ottobre 2026, come raccomandato | fatto; P-96 superato dalla scelta, da non lanciare se non è già partito |
| 40 | **Il volto, giro A — i controlli**: `SCALA_CSS` con i token della Regata, T-12 e T-13 al computer, T-15 nuovo, la pagina di riferimento con la Home U, R-VOLTO nel §9.11, i rossi dichiarati sulla pagina vera (`docs/volto-progetto.md` §6, §9, §11) | Claude | un worktree da `main` | niente | P-97 fuso il 26 ottobre 2026 (`9950388`, merge `4085f30`) |
| 41 | **Il volto, giro A — la pagina**: il `:root` della Regata, i componenti condivisi, la Home al telefono e al computer, prima e dopo alle sei misure (`docs/volto-progetto.md` §11) | ChatGPT | `ui/main` | il sì dell'autore sulle schermate di `docs/collaudo-p98/` e sui testi didattici delle due luci (§10 di `docs/volto-progetto.md`); per il rilascio anche quello su `docs/collaudo-p95/` (riga 37) | P-98 fuso il 28 ottobre 2026 (`9da12f4`, merge `a94b3c1`), da rilasciare. Prima, P-99 — il banco del client con Chrome 156, `--disable-backgrounding-occluded-windows` e `dimensioni()` che aspetta il disegno — fuso lo stesso giorno (`1c2881a`, merge `379a26e`) |
| 42 | **La Home a pannelli, a 6 pannelli** (I-30; deciso dall'autore il 29 ottobre 2026, testi in `docs/prototipi/stitch-2026-10/argomenti-pannelli.md` §3): A-1, i controlli — il ramo `claude/p101-home-pannelli-656f00` di P-101 riportato da 11 a 6 pannelli, con il controllo di D-36 —; poi A-2, la pagina, e il rilascio v0.36.0 (`docs/piano-2026-11.md` §4, «A») | Claude, poi Claude | un worktree da `main` per ciascuno | A-1: niente — la riga 52 è ritirata il 20 novembre 2026; le decisioni H-1 e H-3 sono prese. A-2: A-1 e la riga 43 fusi; l'attesa del giro B è tolta (H-11). Il pannello «Da dove si comincia» resta sulle sezioni di oggi: lo riscrive B-5a con il menu nuovo | A-1 è P-104, **fuso** il 29 novembre 2026 (merge `b8f76c9`, con P-101): interfaccia 5.348, specifica 1.174, dati 268; nella merge la voce di P-101 è passata da [0.35.1] a [Unreleased]. A-2 è **P-112**, **fuso** il 6 dicembre 2026 (merge `c083f58`): interfaccia 5.326 secondo il suo resoconto, le 11 righe «Lo chiude A-2» tolte nello stesso commit; **rilasciato come v0.36.0** il 6 dicembre 2026 (tag su `a8182f2`, pagina e server in linea), con le schermate e la frase del carteggio approvate dall’autore lo stesso giorno. Il contratto è il §14.9 di `docs/volto-progetto.md` e le 11 righe «Lo chiude A-2» di `docs/eccezioni-interfaccia.md`; testo e posto della frase in parole del carteggio (H-3, §14.4) li approva l'autore con le schermate di `docs/collaudo-a2/`. P-100 è assorbito da P-101, e P-101/P-102 restano scritti com'erano, a 11 pannelli |
| 43 | **Le porte di Esame e del Carteggio a 375 px**: titolo sopra e descrizione sotto, il sommario chiuso di Esame che dice che cosa manca (ramo `worktree-uiux-quick-check`, `fec1c85`; piano Q-1) | la regia | `main` | niente: guardarlo nel browser a 375 e 1280 px e far girare l'interfaccia; va prima di A-2, perché tocca `site/index.html` | **fusa** il 19 novembre 2026 (`b70a46b`); al primo giro dell'interfaccia T-04 è uscito rosso sulla pagina di riferimento del client («Info dice risposte ai quiz 0») con il carico a 4,6, al secondo verde |
| 44 | **`base-763` sul decreto**: «Oc (3) W 5s» con una risposta che sembra senza i gruppi (piano Q-3) | Claude | un worktree da `main` | niente | P-103 fuso il 18 novembre 2026 (`aa7e564`): il decreto scrive così, la risposta resta e una nota `nb` lo dice |
| 45 | **Il guardiano salta `.claude/worktrees/`**: oggi è rosso nel checkout per le copie delle sessioni, e con le otto sessioni dei concetti lo sarebbe di più (piano §5) | Claude | un worktree da `main` | niente; prima della riga 47 | P-108 fuso il 18 novembre 2026 (`0ce5f05`): il guardiano è verde anche nel checkout principale |
| 46 | **Il motore per le due porte** (I-32): i cinque stati come selettore in `coda()`, `allenati()`, il giro delle tecniche con la precedenza a quelle andate male — tutto additivo (piano B-1) | Claude | un worktree da `main` | niente: non tocca la specifica, e i requisiti che propone li scrive B-4 | P-105 fuso il 18 novembre 2026 (`d692ab1`): `statiQuesito` in `coda()`, `allenati()`, `giroTecnicheDaRivedere()`; i requisiti proposti sono nel suo resoconto |
| 47 | **I concetti su tutta la banca**: una sorgente per tema in `strumenti/concetti/`, composta in `site/dati/concetti.json`, con una seconda lettura indipendente del 10% (piano B-2) | Claude, una sessione per tema, in parallelo | un worktree da `main` per tema | niente: la riga 45 è fusa, la granularità decisa (C-2: concetti e famiglie) | P-106: **prima lettura fusa** il 19 novembre 2026, nove temi, 318 concetti in 118 famiglie, tutti i 1.722 quesiti etichettati; **seconde letture fuse** il 19 novembre 2026, nove temi: su 175 quesiti 161 uguali, 14 in parte, nessuno diverso; la prima lettura corretta in 5 tag (Navigazione 3, COLREG 1, Normativa 1), e la composizione rigenerata uguale a quella fusa |
| 48 | **Il progetto del menu e delle due porte**, `docs/porte-progetto.md`: il menu, le porte, il pulsante unico per l'account (C-6) (piano B-3). **Il menu è deciso di nuovo dall'autore il 20 novembre 2026**: Home · Esame · Allenati · Carteggio · Statistiche, Esame con il solo selettore «aggiungi le 5 domande di vela», preselezionato da «che cosa stai preparando?» (piano §2.2) | Claude | un worktree da `main` | niente | P-107 fuso il 18 novembre 2026 (`5c759f8`), sul menu di C-0; **P-111 fuso** il 20 novembre 2026 (`fb7c686`, `4cc349c`), sul menu nuovo, con le nove decisioni del §10.2 prese dall'autore lo stesso giorno: la 8 cambiata — nel Carteggio la prova è la prima porta, «Simulazione d'esame», con il pulsante pieno —, la 20 di conseguenza, le altre come proposto |
| 49 | **Il menu e le due porte, i controlli e la pagina**, in quattro sessioni come dice il §7 di `docs/porte-progetto.md`: B-4a i controlli del menu e dell'account, B-4b quelli delle porte, B-5a la pagina del menu e dell'account, B-5b la pagina delle porte; poi il rilascio v0.37.0 | Claude, quattro sessioni in fila | un worktree da `main` per ciascuna | P-111 è fuso (20 novembre 2026): la navigazione del progetto c'è. B-4a: A-2 fusa (i banchi sono gli stessi). B-4b: B-4a e la riga 53. B-5a: B-4b. B-5b: B-5a. Le 15 decisioni di `docs/porte-progetto.md` sono prese, come proposto (18 novembre 2026); le righe 46 e 48 sono fuse. B-5: B-4 | B-4a è **P-113**, **fuso** il 7 dicembre 2026 (`68a72dd`, merge `7937c03`): il regime «porte» con le sue pagine di riferimento e i controlli del menu, di Esame e dell'account; da decidere il testo della riga «Simula il quiz vela» (§7.9 di `docs/porte-progetto.md`). B-4b è **P-114**, **fuso** il 7 dicembre 2026 (`792dacb`, merge `3e2d3d3`): i controlli delle due porte dei quiz e della carta, con le decisioni 21 e 22 dell'autore (§10.3 di `docs/porte-progetto.md`). Prima di B-5b la sessione del motore piccola, **P-115**, **fuso** il 10 dicembre 2026 (`d572b68`, merge `788bdad`): `'scelta'` fra i modi della bozza, e la verifica del banco del Carteggio girata (decisione 21); il testo nuovo di R-SEL-17 lo porta B-5b. Fuso lo stesso giorno anche il rosso falso di P-01:visto (`c68a3e3`, merge `236865b`): il banco nasconde domanda e risposte come elementi, e il numero del quesito resta intero. B-5a è **P-116**, scritto e lanciato il 10 dicembre 2026: la pagina del menu, di Esame e dell'account. Si è fermata prima del commit: 231 rossi che la tabella delle dichiarazioni non sa leggere, nessuno della pagina (§7.11 di `docs/porte-progetto.md`, sul suo ramo). L'autore ha scelto la strada (c): P-116 committa sul suo ramo, poi **P-117**, scritto lo stesso giorno, porta i controlli al menu nuovo e rende dichiarabili le porte di B-5b; P-116 si fonde dopo P-117. P-117 è **fuso** l'11 dicembre 2026 (`d703dd6`, merge `41922a4`): i controlli leggono il regime della pagina, le porte di B-5b si dichiarano una per una con «Lo chiude B-5b», T-12 e T-13 misurano ogni superficie a sé; sulla pagina di P-116 i rossi scendono da 231 a 102, 77 dichiarabili (elenco nel §7.12 di `docs/porte-progetto.md`) e 3 difetti veri della pagina (T-13:spazi, T-13:pesi, T-12:primo-schermo). P-116 ha portato `main` nel suo ramo, aggiunto le 77 righe a `docs/eccezioni-interfaccia.md` e corretto i 3 difetti (`dd38195`, `aecccc1`), ed è **fuso** l'11 dicembre 2026 (merge su `main`): la pagina vera è nel regime «porte», e su `main` l'interfaccia fa 7.100 verifiche verdi in regime «porte» (431 s), motore 239/243 con i quattro skip previsti, server 89/89, dati 268, specifica 1.222. Restano all'autore: in Esame con la vela accesa «Inizia la prova» a 375×667 sotto la barra, la frase dell'invito «vedere i Progressi», il testo della riga «Simula il quiz vela». **P-118**, scritto il 12 dicembre 2026, ha tolto il regime del ridisegno dai controlli, riscritto §5–§7 della specifica e registrato sulla pagina vera C-24, N-01:esame e N-01:scelte (R-ACC-87, R-ACC-88, R-ESAME-01); uscite `pagina-ridisegno.html`, `pagina-client-ridisegno.html` e `pagina-porta-app.html`, con le rotture portate sulle pagine «porte»; il sito di v0.36.0 è rosso al primo controllo, e `test_copia_del_sito` lo pretende. **Fuso** il 12 dicembre 2026 (`759ff1a`, merge `7f24621`): su `main` interfaccia 7.297 verdi (409 s), motore 239/243, server 89/89, dati 268, specifica 1.222. Le 77 righe «Lo chiude B-5b» sono intatte. B-5b è **P-119**, scritto il 12 dicembre 2026: la pagina delle due porte, con l'uscita dei controlli delle porte di ieri nella stessa sessione. **Fuso** il 12 dicembre 2026 (`d5d3a37`, merge `ba36f6f`): Allenati con l'Allenamento consigliato e Scegli tu, il Carteggio con gli Esercizi consigliati e Scegli tu sulla carta, «Rifai» e «Allena» delle Statistiche su Scegli tu già compilato; uscite le 77 righe «Lo chiude B-5b» e i controlli delle porte di ieri; tre controlli fuori dalle due porte adattati senza abbassare soglie (§7.13 di `docs/porte-progetto.md`). Su `main` interfaccia 7.447 verdi in regime «porte», motore 239/243, server 89/89, dati 268, specifica 1.222. Restano all'autore, oltre ai tre di B-5a: la fascia bianca sopra i controlli delle preparazioni al telefono, e «Prova N mai visti» che apre Scegli tu senza il titolo dell'origine (`docs/collaudo-b5b/README.md`). Prossimo passo: il rilascio v0.37.0, con il sì dell'autore sulle schermate di `docs/collaudo-b5b/` |
| 50 | **Il giro B del volto, domanda e riepilogo** (decisione 18 di `docs/volto-progetto.md`): controlli, poi pagina | Claude, poi Claude | un worktree da `main` per ciascuno | B-5 fusa: il fatto dei concetti va nel riepilogo nuovo | da scrivere |
| 51 | **I concetti in pagina: il fatto nel riepilogo e il «dove» in *Scegli tu*** (piano B-6), poi il rilascio v0.38.0 | Claude, poi Claude | un worktree da `main` per ciascuno | la riga 47 completa, le righe 49 e 50 fuse, il nome in schermata è deciso (C-1: «punti da studiare») | da scrivere |
| 52 | **La simulazione preseleziona le prove** da «che cosa stai preparando?» (C-5, «subito», deciso dall'autore il 18 novembre 2026; piano Q-4) | Claude | — | — | **ritirata** il 20 novembre 2026: con il menu nuovo la preselezione è lo stato di partenza del selettore di Esame, e la regola va nel progetto del menu (riga 48, P-111). P-109 non ha scritto niente |
| 53 | **`sceltaCarteggio()` nel motore**: la porta «Scegli tu» del Carteggio, additiva come P-105 (decisione 12 di `docs/porte-progetto.md`) | Claude | un worktree da `main` | niente: P-105 è fuso | P-110, **fuso** il 19 novembre 2026 |
| 54 | **Le correzioni decise sulle due analisi** — la revisione di B-5b (`docs/collaudo-b5b/README.md`), i difetti di P-120 e P-121 e le diciannove decisioni dell'autore («Le decisioni dell'autore» in `docs/collaudo-p120/README.md` e `docs/collaudo-p121/README.md`) — in sei sessioni in fila, perché tutte scrivono `site/index.html` e la penna è una: **C-1** il Carteggio e la prova interrotta (P-121 n. 1, 2, 8 e decisione 1; P-120 n. 6, 7, 16, 30, 32, 33; la striscia «Riprendi la prova» anche nella Home); **C-2** il runner, il riepilogo ed Esame (P-120 n. 3, 4, 25, 26, 27, 28, 34 e decisione 3; P-121 n. 5, 19 e decisione 3); **C-3** il sistema visivo (P-120 n. 2, 11, 35, 36 e decisioni 4 e 8; P-121 n. 11, 15, 17, 20 e decisioni 9 e 10); **C-4** Allenati e le preparazioni (P-120 n. 5, 13, 14, 17, 18, 19 e decisione 1, che sostituisce il «riquadro che si apre col tocco» della revisione di B-5b e cambia R-RIF-22; «Prova N mai visti» con il titolo dell'origine; P-121 n. 3, 6, 7, 13, 14 e decisioni 4, 5, 7, 8); **C-5** la Home e le Statistiche (P-120 n. 20, 21, 22, 23, 24 e decisioni 6 e 9; P-121 n. 4, 9, 10, 18 e decisioni 2 e 6); **C-6** l'account, il Profilo e le pagine legali (P-120 n. 8, 9, 10, 12, 15, 29, 31, 37 e decisioni 5 e 7). **La nota della decisione 6 di P-120 vale per tutte:** il sito non si costruisce sul carteggio come prima prova, anche per chi fa l'esame entro le 12 miglia, e dove elenca le parti dell'esame l'ordine è quiz, vela, carteggio; C-1 rivede i testi del Carteggio, C-2 la riga di Esame, C-5 la Home. Ogni sessione: prima i controlli rossi, poi la pagina, poi le schermate prima e dopo. Il rilascio lo decide la regia con l'autore; proposta: dopo C-2, dopo C-4 e dopo C-6 | Claude, sei sessioni in fila | un worktree da `main` per ciascuna | C-1: la riga 57 rilasciata (v0.37.1, 13 dicembre 2026). Ogni C-n: la precedente fusa | C-1 è **P-123**, scritto il 13 dicembre 2026, **fuso** il 14 dicembre 2026 (`fdddad7`, merge `d2cd43f`): la prova di carteggio interrotta si riprende dal Carteggio, dalla preparazione e da una striscia nella Home, e `/` resta la Home; su `main` interfaccia 7.595 verdi, motore 240/244, server 89/89, dati 268, specifica 1.242; restano all'autore le parole della striscia e il testo dell'assunzione (`docs/collaudo-c1/README.md`). C-2 è **P-124**, scritto e **fuso** il 14 dicembre 2026 (`6a971e6`, merge `481905d`): dopo un errore scelta e corretta nel primo schermo, Esame con la vela accesa e la riga del carteggio sopra «Inizia la prova» senza dire che viene prima, il runner al computer, il riepilogo, la simulazione; su `main` interfaccia 7.773 verdi, motore 240/244, server 89/89, dati 268, specifica 1.266; restano all'autore le parole nuove (`docs/collaudo-c2/README.md`). C-3 è **P-125**, scritto e **fuso** il 14 dicembre 2026 (`0723c71`, merge su `main`): l'intestazione a 768 px non sborda più, la voce attiva della barra si distingue, niente contorno sui titoli col fuoco, un'ombra sola, la sagoma di persona su «Accedi»/«Account», niente emoji, i pulsanti pieni larghi quanto la parola, e la pagina `site/404.html`; su `main` interfaccia 7.824 verdi, motore 240/244, server 89/89, dati 289, specifica 1.294; restano all'autore il grigio delle voci non attive, la sagoma e le parole della 404 (`docs/collaudo-c3/README.md`); la 404 in produzione verificata con la v0.39.0 (15 dicembre); resta un seguito di C-2: le uscite del risultato di una simulazione sotto il primo schermo a 375×812. C-4 è **P-126**, scritto il 14 dicembre 2026 e **fuso** il 15 (`b561a82`, merge `cde37a2`): le scelte delle preparazioni nel primo schermo, il titolo che dice la selezione («Meteorologia · 20 domande») anche in runner, riepilogo e revisione, «← sezione» ed Esc nelle preparazioni e «Termina» nei runner, le porte come schede con un pulsante che dice l'azione, «Allenamento consigliato» dappertutto, le pillole uguali, i temi su quattro colonne al computer, i Segnali a 375 px, la carta centrata, il titolo della ricerca solo con risultati; su `main` interfaccia 8.073 verdi, motore 240/244, server 89/89, dati 289, specifica 1.342; restano all'autore le parole dei titoli e dei pulsanti, la freccia «←», «Termina» nei runner della carta e dei Segnali, e «Dove» come menu largo quanto la colonna al computer (`docs/collaudo-c4/README.md`); un seguito possibile: Scegli tu sulla carta ha ancora il titolo «Scegli tu». C-5 è **P-127**, scritto e **fuso** il 16 dicembre 2026 (`2b2603a`, merge `2c5d4e3`): la Home dice le tre parti dell'esame nell'ordine quiz base, vela, carteggio, un solo pulsante pieno in H1 e HA al computer, in testa alle Statistiche la data d'esame con i giorni e i numeri di `traccia()` e «Le ultime attività» con «Riprova gli errori», le sessioni senza i colori dell'esito e con i temi toccati, la barra dei cinque stati anche sui temi chiusi, i plurali e i verbi degli errori; su `main` interfaccia 8.256 verdi al terzo giro (i primi due con un rosso ciascuno, diverso, C-19:uscita e N-01:gesti, verdi da soli tre volte su tre), motore 240/244, server 89/89, dati 289, specifica 1.370; restano all'autore le parole nuove e «Simula il quiz base» bianco sul mare (`docs/collaudo-c5/README.md`); un seguito: nella mappa delle Statistiche a 375 px un «?» da solo sopra il primo tema. C-6 è **P-128**, scritto e **fuso** il 16 dicembre 2026 (`fa00664`, merge `0bf281c`): il modulo unico nel primo schermo e senza le porte del Profilo da anonimi, dopo un 401 il modulo compilato e due strade dello stesso peso, la striscia della conferma fuori da runner e revisione, il Profilo a quattro gruppi con «Azzera» e «Cancella l'account» in fondo e in rosso, le porte del Profilo che aprono il loro pannello e il ritorno con il fuoco, Info senza gergo, privacy e avvertenza con l'aspetto del sito e un indice (testo identico parola per parola), la riga del menu in `PRODUCT.md`; su `main` interfaccia 8.466 verdi a macchina scarica — due giri con un gioco al 300% di CPU avevano dato lo stesso rosso, il ritorno di Z-HA-02 con lo scorrimento a 1058, verde da solo e non riprodotto dalla sessione; il commit di diagnosi `2f49e7c`, che fa dire al rosso lo scorrimento di partenza e l'altezza della pagina, resta sul ramo, non fuso —, motore 240/244, server 89/89, dati 289, specifica 1.402; restano all'autore le parole nuove e i gruppi del Profilo (`docs/collaudo-c6/README.md`). **La riga 54 è chiusa** |
| 55 | **L'analisi di tutte le superfici con impeccable e poi taste** (procedura A di `docs/procedure-disegno.md`), sul sito della v0.37.0: ogni sezione, ogni preparazione, il runner, il riepilogo, il modulo dell'account, il Profilo, le pagine legali | Claude | un worktree da `main`, in sola lettura su `site/` | niente | **P-120**, scritto il 13 dicembre 2026, **fuso** lo stesso giorno (`0fc680e`, merge `36aa548`): `docs/collaudo-p120/`, 39 difetti, nove decisioni per l'autore, 42 fotografie. Il più grave, riprodotto dalla regia col motore vero: nelle Statistiche i cinque stati di ogni tema e di ogni voce contano tutta la banca (la pagina passa `tema`/`voce` al singolare, `contaStati()` legge `temi`/`voci`; Navigazione 322 quesiti, stati 1472), e R-MAPPA-18 non lo vede perché confronta con la stessa chiamata |
| 56 | **L'analisi della struttura e della navigazione**, per compiti e non per pagine: impeccable (critique sui percorsi, con le persone), `intent:organize` e `intent:journey`, sui dodici compiti del §7.6 di `docs/porte-progetto.md` e sulle porte secondarie, nei tre stati della Home | Claude | un worktree da `main`, in sola lettura su `site/` | la riga 55 fusa (deciso dall'autore il 13 dicembre 2026: dopo P-120, per non analizzare due volte le stesse cose) | **P-121**, scritto il 13 dicembre 2026, **fuso** lo stesso giorno (`f5f1c4f`, merge `bda7905`): `docs/collaudo-p121/`, 25 compiti, 20 difetti (4 P1), dieci decisioni per l'autore. Accanto, il parere di un advisor su un altro modello (`parere-advisor-2026-12-13.md`): la navigazione, come rifare il banco di utenti simulati (taratura, test dei nomi, primo tocco, poi i giri) e altri controlli senza persone. Il banco `~/bot-ux` è rimasto sul MacBook Air: va portato qui prima di rifarlo |
| 57 | **Le Statistiche dicono i cinque stati di ogni tema e di ogni voce, non quelli di tutta la banca** (il P0 di P-120, decisione 2 dell'autore: prima di tutto e da solo). Prima un controllo rosso che non usi lo stesso oracolo del raccordo — per esempio la somma dei cinque stati di ogni riga uguale ai suoi quesiti —, perché R-MAPPA-18 è verde confrontando con la stessa chiamata; poi la correzione del filtro (`tema`/`voce` al singolare di `quadro()` contro `temi`/`voci` letti da `contaStati()`); poi un rilascio PATCH | Claude | un worktree da `main` | niente | **P-122**, scritto il 13 dicembre 2026, **fuso** lo stesso giorno (`93da9a8`, merge `f988b72`) e **rilasciato** nella v0.37.1 (`51e85c0`): sito e server degli account in linea |
| 58 | **Il risultato di una simulazione al telefono**: le uscite nel primo schermo. Seguito di C-2, trovato da C-3 e rimisurato dalla regia il 17 dicembre 2026 sulla v0.40.0: a 375×812 «Riprova questo quesito», l'unica piena, sta a 748–797 px sotto la barra delle sezioni (742–812), che la copre, e le altre tre uscite sotto (fino a 981); a 375×667 nessuna uscita è nel primo schermo, e nemmeno in Safari su un iPhone 17e nel Simulatore iOS | Claude | un worktree da `main` | niente: la riga 54 è chiusa | **P-129**, scritto il 17 dicembre 2026, **fuso** il 18 (`ccc08e9`, merge `4dffccd`): le uscite nel primo schermo a 375×812, e la barra delle sezioni che sparisce sul risultato di una simulazione al telefono (R-UX-11, C-26:uscite). Guardato dalla regia in Safari su un iPhone 17e nel Simulatore iOS. Non ancora rilasciato. Per l'autore: la frase «senza account» che compare due volte, e «Puoi concludere qui.» |
| 59 | **I testi del sito, letti tutti**: titoli, pulsanti, frasi, avvisi, con una tabella «oggi / proposta» per l'autore. Nota dell'autore del 18 dicembre 2026: ci sono ancora molti segni di «AI slop», titoli compresi («Revisione della simulazione quiz base»); P-120 non aveva usato `clarify`, il passo di impeccable sui testi | Claude | un worktree da `main`, in sola lettura su `site/` | niente | **P-130**, scritto il 18 dicembre 2026 |
| 60 | **I testi nella pagina**: le proposte di P-130 che l'autore sceglie, con i controlli che cercano quelle frasi e la specifica | Claude | un worktree da `main` | la riga 59 fusa, e le scelte dell'autore | da scrivere allora |
| 61 | **Il rework della grafica**, dagli esempi alle bozze: la grafica di oggi all'autore «sembra fatta da un'AI» (18 dicembre 2026); il riferimento è GreenWay di V. Alipov. Due direzioni, quattro schermate, niente `site/` | Claude, con l'autore | un worktree da `main`, solo `docs/prototipi/rework-2026-12/` | niente; insieme alle righe 59 e 62 | **P-131**, scritto il 18 dicembre 2026 |
| 62 | **Le barche isometriche, come farle**: Blender, FreeCAD, ChatGPT o Nano Banana, pixel o render; una prova uguale per tutte, poi la ricetta | Claude, con l'autore | un worktree da `main`, solo `docs/prototipi/isometrico-2026-12/` | niente; lo stile finale lo dà la riga 61 | **P-132**, scritto il 18 dicembre 2026 |
| — | Decisioni e passi dell'autore | l'autore | — | — | §4, «Dopo P-59», «Dopo P-64», «Dopo il traguardo» e le voci non barrate |

**Dal 18 novembre 2026 l'ordine è quello di `docs/piano-2026-11.md`**,
approvato dall'autore lo stesso giorno con le sue decisioni: tutte come
proposto, tranne il menu, che cambia in questo giro (C-0), la preselezione
della simulazione, subito (C-5, riga 52), e un pulsante solo per l'account
(C-6); il §2 del piano le dice. Le righe 42–52 sono i suoi passi. **Il 20
novembre l'autore ha deciso di nuovo il menu** — Home · Esame · Allenati ·
Carteggio · Statistiche —, e con lui ha assorbito C-5: la riga 52 è ritirata,
P-111 ha riscritto il progetto del menu, fuso il 20 novembre con le sue
decisioni, e la riga 49 non aspetta più lui (§2.2 del piano). Sulla pagina
vanno in fila — 43, 52, A-2, B-5, giro B, B-6 —, e così sui banchi e sulla
specifica — 52, A-1, B-4, B-6; in parallelo vanno 44, 45, 46, 47 e 48, che non
toccano `site/index.html` né `docs/specifica.md`. P-103, P-105, P-107 e P-108
sono fusi il 18 novembre 2026, e le 15 decisioni di `docs/porte-progetto.md`
sono prese come proposto. **Per Claude** sono pronti P-106, nove sessioni in
parallelo, e P-110; la regia fonde la riga 43, poi P-104, che non aspetta più P-109. P-105 non scrive la specifica: i requisiti che
propone li porta B-4, che ha la penna.

**Dal 28 ottobre 2026 (ADR-007) su questo repo lavora un agente solo.**
ChatGPT è uscito dal progetto, e con lui il territorio dell'interfaccia: le
righe che gli erano assegnate — 22 per la pagina, 27 (P-75), 38 (il giro 3),
42 (P-102) e il giro B del volto — sono di Claude, ognuna in un worktree da
`main`, con la merge della regia. Nel checkout principale scrive solo la regia.
I prompt chiusi qui sotto restano scritti come sono andati.

**La v0.31.0 è in linea dal 18 ottobre 2026**, sulla pagina e sul server, con le raccolte nuove spente (prima, la v0.30.0 dal 3 ottobre); P-59,
il brainstorming, è chiuso il 4 ottobre, e questa tabella è il suo
smistamento. Chiusi dopo il rilascio: P-63 e P-64 il 4 ottobre; P-72, P-73 e
P-71 — il motore delle previsioni, il server dell'esito, i contratti del motore
per il ridisegno — il 12 ottobre; P-74, P-77 e P-78 — i controlli della pagina
e la specifica per esito e previsioni, la banca riletta sul decreto, il server
che conta le risposte come risposte — il 13 ottobre, e le loro righe 26, 28 e
29 sono uscite; P-80 e P-83 — i raccordi, gli export, i due regimi e la
specifica del ridisegno; i due campi del profilo sul server — il 15 ottobre.
Pubblicati su GitHub fino alla chiusura di P-79; il server in esercizio è
ancora la v0.30.0: lo schema 6, con il 5 e la correzione del `500` sulla data
d'esame, arriva con il prossimo rilascio; P-82, il banco dei tragitti in
Chrome, è chiuso il 17 ottobre. P-75 aspetta la base giuridica, P-76 aspetta
l'ambito della decisione 22 e le fasi; alla merge di P-81 la regia toglie il
regime di oggi dai controlli. P-62 con l'autore quando vuole.
P-84, `RG_SITO`, è chiuso il 17 ottobre. P-85, la barra a link nei banchi, è chiuso lo stesso giorno. P-86, le raccolte spente sul server, e P-87, due rossi falsi del banco, sono chiusi il 18 ottobre. P-88, il banco che accende le raccolte per parte, è chiuso il 18 ottobre, e la v0.31.0 è in linea dallo stesso giorno. P-81, il ridisegno, è fuso in `main` il 20 ottobre (`ebe2e47`), all'ottavo avvio; P-89 e P-90 sono chiusi lo stesso giorno. **Per Claude** e **per ChatGPT** oggi non c'è un prompt pronto: il passo dopo è il rilascio del ridisegno, che fa la regia con il sì dell'autore. La misura propria (riga 24) aspetta il suo ADR, dopo il rilascio. L'ordine è quello deciso con l'autore il 4 ottobre: prima le decisioni
che cambiano una promessa (un ADR, la filosofia, la specifica), poi i mock e la
prova con le persone, poi il codice; «com'è andata» parte presto perché i suoi
dati arrivano mesi dopo. **Il §5, il §6 e i controlli R-NAV della specifica non
si riscrivono con P-63**: descrivono la pagina che c'è, e cambiano con il
progetto del ridisegno, dopo la prova con le persone. Rilasci piccoli e frequenti (deciso dall'autore il 3
ottobre 2026): ogni rilascio è un «Build now», più `rg-aggiorna` quando cambia
il server. I prompt di Claude vanno ognuno nel suo worktree da `main` (fino
al 28 ottobre 2026 uno alla volta nella cartella principale), e la suite
dell'interfaccia di un worktree esclude quella dell'altro, per la porta 8620. Il numero di una riga è il suo nome, non la sua posizione.

I prompt «da scrivere» li scrive la regia quando si chiude quello da cui
dipendono, non prima: un prompt scritto in anticipo punta a uno stato che nel
frattempo è cambiato. Quelli già scritti con lo stato «in attesa di» si
rileggono alla chiusura del loro predecessore, e si correggono lì se il
resoconto ha cambiato qualcosa.

## Lo stato al 26 settembre 2026

**Chiuso.** La migrazione a `rottagiusta.it` su statichost.eu (v0.26.0–0.26.2).
`lunghezzaScreening()` nel motore con i suoi test. **ADR-003**: account con email
e password, verifica dell'indirizzo, righe sul server in chiaro, cancellazione
dopo due anni di inattività con avviso. **ADR-004**, lo stesso giorno: l'account
serve per **salvare**, non per usare. Senza account si fanno tutte le prove e
non resta niente, nemmeno nel browser; con l'account si salva, si vedono i
Progressi e si passa da un onboarding. Quattro condizioni fanno parte della
decisione: R-ACC-02…05 nel §9.9 della specifica.

**Il 26 settembre:** `validaRiga()` nel motore, e l'import che non scarta più i
tag; tutte le decisioni del §20 di `account-progetto.md`;
**l'account Scaleway è aperto**. `ui/main` e `ui/vetrina` sono stati allineati a
`main` (8857b79) lo stesso giorno: fino ad allora ChatGPT lavorava su una base
senza ADR-003, ADR-004 e questo file. `main` è avanti su `origin`, e il push
si chiede: quanti commit lo dice `git rev-list --count origin/main..main`, non
questo file — un numero scritto qui invecchia al commit successivo, ed è
successo (erano «undici», misurati quattordici poche ore dopo).

**Superati, e marcati come tali** — non cancellati, perché contengono il
ragionamento su cui le decisioni successive hanno dovuto rispondere:
`docs/adr/ADR-002-…`, la parola «obbligatorio» dell'ADR-003, e
`docs/recupero-progetto.md` (di quest'ultimo restano valide le sezioni 5, 8, 9 e
10).

---

## 1 · I testi di `site/` che gli account renderanno falsi — per `ui/*`

*Fatto: i testi sono cambiati con P-18 e P-26, e sono nel sito pubblicato dalla
v0.29.0. La sezione resta com'era, come traccia di che cosa si è cercato.*

`docs/filosofia.md` e il §2 di `docs/specifica.md` sono riscritti. Restano i
testi che chi studia legge davvero, e sono tutti dell'interfaccia.

**Non si cambiano adesso.** Oggi sono **veri**: il sito pubblicato non ha
account e tiene tutto nel browser. Si cambiano **nella stessa versione** in cui
gli account entrano — un'informativa che descrive un server che non c'è è falsa
quanto una che tace quello che c'è. Le frasi nuove si prendono da
`docs/filosofia.md`, non si reinventano.

**Con l'ADR-004 il sito ha due stati, e ogni testo va letto in tutti e due.**
Senza account non resta niente, quindi quasi ogni frase di oggi sul «tuo
browser» diventa falsa **in entrambi**: per chi prova, perché non si salva più
nemmeno lì; per chi si registra, perché si salva sul server.

Cercato con `grep` sul checkout di `main` il 25 settembre 2026, non ricordato;
i numeri di riga invecchiano, le frasi no.

**La privacy — `site/privacy.html`.** È quella che pesa di più, perché è un
documento con valore giuridico. Va riscritta per i due stati, non ritoccata:

| Riga | Oggi dice | Senza account | Registrato |
|---|---|---|---|
| 8 | `description`: «nessun account, nessun cookie, nessun analytics. Le tue risposte restano nel tuo browser» | falso su «restano nel browser»: non restano | falso su cookie e browser; «nessun analytics» resta vero |
| 42 | «questo sito non sa chi sei. Niente account, niente cookie, niente analytics, niente form da compilare» | vero | falso quasi per intero |
| 44–50 | «Cosa resta nel tuo browser»: le risposte in IndexedDB, «non esiste un server che li riceva»; scarica, ricarica, cancella dalla schermata Info | falso: non resta niente oltre la pagina aperta | falso: le righe stanno sul server, in chiaro, e il titolare le legge per supporto e statistiche |
| 56 | «L'autore di questo sito non riceve quell'indirizzo e non ha log da consultare» | vero | falso per il server degli account: l'ADR-003 chiede log per accorgersi di una violazione |
| 58–59 | «Cosa non c'è»: «Nessun dato personale viene trattato … non c'è un registro dei trattamenti … né una base giuridica … né dati da cancellare» | vero per chi prova | falso per intero, e il paragrafo è formulato per tutti |
| 62 | contatto solo dalle issue pubbliche su GitHub, «non scriverci dati personali» | — | serve un contatto del titolare per esercitare i diritti, e non può essere un canale pubblico |

E quello che l'informativa nuova deve contenere, dall'ADR-003 (§Consequences,
tabella GDPR) e dall'ADR-004: che **senza account** non si tratta niente e non
si conserva niente, nemmeno nel browser; e per chi si registra — titolare e
contatto; che cosa si tratta (email, risposte legate all'account, comprese
quelle della pagina aperta al momento della registrazione, i dati
dell'onboarding come la data d'esame); per che cosa (accesso, supporto,
statistiche); **base giuridica: contratto, art. 6.1.b**; il fornitore del server
come responsabile, e dove stanno i dati; il cookie di sessione, tecnico;
**conservazione: due anni di inattività, con avviso prima**; i diritti —
accesso e portabilità (l'export), cancellazione — e come esercitarli. La
sezione su statichost.eu resta; quella sull'offline va riletta, perché senza
account il service worker tiene in cache il sito ma nessuna risposta.

**La vetrina — `site/index.html`.**

| Riga | Oggi dice | Con gli account |
|---|---|---|
| 7 | `description`: «Gratis, senza account, tutto nel tuo browser» | falso: senza account non resta niente, con l'account sta sul server |
| 12 | `og:description`: «Gratis, senza account, open source» | ambiguo: si prova senza, si salva con |
| 220 | sottotitolo dell'hero: «Gratis, senza account, tutto nel tuo browser» | come riga 7 |
| 238 | pregio «**Senza account** — Le risposte restano nel tuo browser» | falso per intero, ed è una delle tre promesse in prima vista |
| 380 | spunta «Nessun account, nessun cookie, nessun analytics» | falso su account e cookie per chi si registra |
| 381 | spunta «Funziona offline, anche in barca» | vero per provare, anche alla prima visita; per salvare offline serve essere entrati almeno una volta |

**La palestra — `site/app.html`.** Dice le stesse cose, e alcune nel momento in
cui chi studia decide se fidarsi:

| Riga | Oggi dice | Con gli account |
|---|---|---|
| 20, 23 | `og:description` e `description`: «senza account», «Tutto nel tuo browser, nessun account» | come la vetrina |
| 729 | «I progressi restano in questo browser. Non si sincronizzano e possono andare persi» | falso in entrambi gli stati; è il posto naturale di R-ACC-02 — senza account «non resta niente» — e dell'invito a registrarsi |
| 981–982 | «non arrivano a nessun server: non esiste un account e non c'e' niente da recuperare se le perdi» | falso: senza account non c'è niente da perdere perché non si salva; con l'account si recupera |
| 1025, 1613 | «Non serve un account. Le risposte restano in questo browser; puoi scaricarle in un file» — due copie della stessa frase, la seconda riscrive la prima | vero a metà: non serve per provare, serve per salvare |
| 1136 | commento: «Non c'e' un server. Tutto quello che l'app sa di te sta in questo browser» | falso in entrambi gli stati |

**E il lavoro nuovo che l'ADR-004 chiede alla pagina**, oltre ai testi:

- dire senza account che non resta niente, prima di cominciare e alla fine di
  ogni attività (R-ACC-02);
- raccomandare la registrazione alla fine di un'attività, con i vantaggi che
  esistono — il salvataggio, i Progressi, le metriche, l'onboarding — e non a
  ogni schermata (R-ACC-03);
- tutte le attività con riepilogo e revisione anche senza account; Progressi e
  metriche ai soli registrati (R-ACC-04);
- il passaggio di chi ha già un archivio nel browser il giorno del rilascio: nell'account o
  scaricato, mai perso in silenzio (R-ACC-05);
- l'onboarding di chi si registra, con la data d'esame **facoltativa**
  (specifica §2.4); il resto del contenuto è Q-ONBOARD;
- **senza account, niente nel `localStorage`**, nemmeno le preferenze — `pn.filtro`,
  `pn.auto`, `pn.segModo`, `pn.diagOrdine`, `pn.prep`, `pn.esame`, `pn.segPunti`:
  valgono per la pagina aperta (R-ACC-09, deciso dall'autore il 26 settembre;
  `docs/account-progetto.md` §13.3). Con l'account restano nel dispositivo e si
  cancellano all'uscita;
- la schermata di accesso lascia lavorare i gestori di password e il
  riempimento automatico, permette di incollare, e alla scadenza dice «sono
  passati 30 giorni» (P-07; `account-progetto.md` §5.2 e §6.2);
- l'informativa nomina `privacy@rottagiusta.it` come contatto del titolare, la
  Polonia come luogo dei dati e i Paesi Bassi per le copie, e porta i punti del
  §15.4 una volta decisi (P-08).

Il *come* lo decide il progetto di realizzazione, §2.

**Fuori da `site/`, su `main`, nella stessa versione:** `README.md` righe 9–10
e 113 («Niente account, niente registrazione … non arrivano mai a nessuno»), e
`.claude/skills/rotta-giusta/SKILL.md` righe 15 e 18 («Nessun server»). Sono del
territorio `regole`.

## 2 · Il progetto di realizzazione degli account — fatto

È `docs/account-progetto.md`, e le decisioni del suo §20 sono prese tutte,
l'ultima il 26 settembre: l'account non confermato vive sette giorni.
**Restano le misure su Scaleway** del suo §19: l'account è aperto dal 26 settembre,
quindi sono il primo passo della sessione del server (§3-bis).

`validaRiga()` è nel motore dal 26 settembre, misurata sull'archivio vero, e
l'import accetta ora i tag. Resta un lavoro piccolo, **prima** del client degli
account:

- ~~Il difetto dei tag N/L/C che resta~~ — **chiuso da P-01** il 26 settembre:
  l'archivio è append-only anche per i tag, e l'import dice perché scarta.

## 3 · ChatGPT, su `ui/main` — storico

*Fino al 28 ottobre 2026. Dall'ADR-007 ChatGPT non lavora più su questo repo:
questa sezione resta com'era, perché racconta l'ordine in cui le aree sono
state fatte.*

**Una penna sola su `app.html`**: i punti qui sotto si fanno uno dopo l'altro,
un commit ciascuno, e fra l'uno e l'altro c'è la merge su `main`.

### 3.0 Prima di tutto: allinearsi, e il difetto dei tag

ChatGPT non è stato informato di niente di quello che è successo dal 25
settembre. Il ramo è allineato; il prompt è **P-01** nel §6.

### 3.1 Il ridisegno: le aree

**L'ordine che vale è questo**, deciso da ChatGPT il 12 settembre. La tabella
del §5.1 di `prossima-versione.md` lo riporta ora con la stessa numerazione;
fino al 26 settembre ne aveva un'altra.

| Area | Che cosa | Stato |
|---|---|---|
| 1 | Percorso e primo ingresso | **fatta** (v0.25.0), progetto in `area-1-progetto.md` |
| 2 | Quiz: cinque intenzioni con gerarchia, screening rinominato | **prossima** |
| 3 | Il ciclo che si chiude: riepilogo, revisione, «riprova questi N» | |
| 4 | Carteggio | |
| 5 | Progressi | |
| 6 | Rifinitura trasversale | |

Il ridisegno non aspetta la registrazione: con l'ADR-004 il primo quesito resta
senza account. Ma va letto l'ADR-004 prima di disegnare una schermata che
promette di ricordare qualcosa: senza account non si salva, e i Progressi sono
dei registrati. Come per l'area 1, **prima il progetto, poi la realizzazione**,
in due sessioni.

I due prompt sono **P-04** (progetto) e **P-05** (realizzazione), nel §6.

## 3-bis · Il codice: due metà con vincoli opposti

Dopo il progetto (§2) il codice **non è un lavoro solo**, e le due metà si
possono fare in momenti diversi.

**Il server può partire subito.** API, database, ciclo di vita dell'account,
verifica dell'email, cancellazione a due anni: **non tocca `site/`**, quindi non
collide con il ridisegno. È la metà che si può costruire e collaudare mentre
l'interfaccia è in mano a qualcun altro.

**Il client aspetta.** Registrazione, accesso, conversione del file esportato,
stato della sessione vivono in `site/app.html` e `site/index.html` — cioè nelle
stesse schermate che il ridisegno sta rifacendo. Costruirle prima significa
rifarle. O entra dentro una fetta del ridisegno, o viene dopo.

### Tre cose da sistemare **prima** della prima riga di codice server

1. **Il territorio non esiste.** `territori.yaml` conosce `motore`, `regole`,
   `interfaccia` e i condivisi. Un server non è nessuno dei quattro: va aggiunto,
   con il ramo che lo rivendica, altrimenti il recinto a due agenti ha un buco
   proprio dove stanno i dati delle persone.

2. **Serve una quinta suite.** Oggi sono `node --test` sul motore e tre suite
   Python su dati, interfaccia e specifica. Il server ha bisogno della sua, e
   vale la regola di casa: **prima il test che fallisce**.

3. **Il backup del database, con il ripristino provato.** È la lezione della
   0.4.6, pagata su un archivio di una persona sola: *un backup mai ripristinato
   non è un backup, è un file*. Allora fu risolta con un `--prova` che faceva il
   giro intero — scrive, salva, cancella, ripristina, confronta — su un'istanza
   sacrificabile. Dal primo giorno in cui il server tiene i dati di **altri**,
   quella prova vale più di prima, non meno.

### I prompt

Il server comincia con **P-02** e **P-03**, nel §6; i pezzi successivi li
scrive la regia quando P-03 è chiuso. Il client entra dentro una fetta del
ridisegno, con un prompt che si scrive quando il server c'è ed è testato: lì si
consuma, non si riprogetta.

## 4 · Fuori dalle sessioni — l'autore

- **Dopo l'ADR-007** (28 ottobre 2026) — i rami e le cartelle dell'interfaccia.
  `ui/main` e `ui/vetrina`, in locale e su GitHub (`origin/ui/main`,
  `origin/ui/vetrina`), non hanno niente che manchi a `main`; i worktree
  `~/Software/rotta-giusta-ui` e `~/Software/rotta-giusta-vetrina` sono puliti,
  senza stash. Restano per tua scelta: quando vuoi, si tolgono le due cartelle
  e i rami locali, e — azione pubblica, da chiedere a parte — i due rami su
  GitHub. Niente li tocca finché non lo dici.

- **Dopo P-59** (4 ottobre 2026) — quello che «Le decisioni di P-59» lasciano
  a te, con il lavoro che ciascuna ferma:
  1. **La frase della filosofia sulla stima** (I-12): la proposta è lì, «Non
     ti diciamo che supererai l'esame. Ti diciamo, quando abbiamo abbastanza
     risposte per dirlo, come andresti in una prova estratta come all'esame —
     e che cosa questa stima non sa». Ferma la riga 23, e la riga della
     filosofia che P-63 lascia marcata.
  2. **L'indirizzo per le segnalazioni** (C-03): `privacy@` o uno nuovo; la
     proposta è `segnalazioni@`. Ferma «Segnala un problema» (riga 22), e va
     nell'informativa. **Deciso dall'autore il 17 ottobre 2026** (I-21,
     decisione 7 in `docs/idee-dopo-gli-account.md`): `segnalazioni@`, una
     seconda casella Zimbra Starter su OVH accanto a `privacy@`, non un alias,
     perché le richieste con scadenze di legge non si mescolino con le
     segnalazioni. **La crea l'autore**; finché non c'è, in pagina resta il
     segnaposto (A-3), e l'indirizzo entra nell'informativa dopo P-81.
  3. ~~**Quante risposte fanno un giorno di attività** (I-15)~~ — **deciso
     dall'autore il 17 ottobre 2026** (Q-COSTANZA, chiusa nel §10 della
     specifica, dopo un parere di ChatGPT): 10 quesiti distinti nel giorno fra
     quiz e tecniche, oppure un esercizio di carteggio con il giudizio
     registrato, anche negativo; quattordici date, oggi compreso; ripetizioni e
     righe di consegna non contano di più; una simulazione vela da sola non
     basta; la schermata dice che cosa viene contato; i Segnali fuori, come
     revisione esplicita della decisione 19 (nota nell'ADR-006 §3). Il 10 è
     una soglia pratica iniziale, non una misura dello studio. Il testo di
     prima: la proposta è un'attività conclusa, anche da dieci domande. Ferma
     la costanza nella riga 20.
  4. **I nomi definitivi delle voci**: Home · Allenati · Esame · Progressi è
     deciso; «si prova con persone che chi cerca i quiz li trovi». I bot del 4
     ottobre dicono che nella struttura approvata «quiz su un argomento» cade a
     1/5, perché «Allenati con 10 domande» in Home ruba l'intenzione alla voce
     «Allenati»: è un segnale debole, e lo guarda P-65. Si chiude dopo P-70.
     *Da P-65 (12 ottobre 2026):* otto nomi con le alternative e il rischio di
     ciascuna, in `docs/prototipi/interfaccia-2026-10/tragitti.md`, «Nomi
     ancora aperti» — fra gli altri il secondo pulsante della Home, «Allenati
     con 10 domande» o «Prova 10 domande»; il richiamo «Quiz · Carteggio ·
     Segnali» accanto alla porta Allenati per chi cerca «i quiz»; la porta
     account, «Accedi» o «Accedi o registrati». P-65 propone e non decide; i
     mock mostrano la variante accanto al nome approvato, così scegli
     guardando. *Da P-70 (14 ottobre 2026), i bot sui mock, 300 giri, senza
     persone* (`docs/prototipi/interfaccia-2026-10/prova-persone.md`, «Che
     cosa l'esito dice»): **nessun nome promosso**. Il solo segnale netto è
     **contro** il richiamo «Quiz · Carteggio · Segnali» accanto alla porta
     Allenati: porta chi cerca il carteggio su una porta che si apre su
     Quiz, dieci mancati su dodici, zero senza il richiamo. «Allenati con 10
     domande» e «Prova 10 domande» non si distinguono, e «Prova» non ruba
     nessuno alla simulazione in 36 giri; «Accedi» contro «Accedi o
     registrati» su carta non si misura. **Decidi tu**: aspettare tre-cinque
     persone e rifare P-70 con loro — la ricetta è in fondo al verbale, «Per
     rifare la prova» —, oppure chiudere i nomi sui soli bot, che sono un
     segnale debole. Il progetto del ridisegno (riga 21) aspetta questa
     scelta. **Deciso il 14 ottobre 2026: «non ho le persone», e il
     ridisegno non le aspetta.** I nomi sono chiusi **provvisori**: quelli
     approvati — Home · Allenati · Esame · Progressi, «Simula il quiz base»,
     «Allenati con 10 domande», «Accedi» — e **senza** il richiamo accanto
     ad Allenati; le alternative di P-65 restano nei mock. La prova con le
     persone passa a dopo il rilascio, sul sito vero, con chi lo usa: la riga
     18 della coda, con la ricetta di P-70. La decisione 33 è marcata nel §10
     della specifica come non rispettata per metà. **Il prezzo:** i nomi
     entrano nel codice senza che una persona li abbia letti, come la barra
     del 9 settembre; stavolta è scritto, e si prova dopo.
  5. **Il parere del professionista sulle donazioni** (I-11): le 14 domande
     sono nella scheda. Ferma le donazioni, e nient'altro.
  6. **La licenza delle spiegazioni** (I-10): MIT come il codice, o una licenza
     per i testi. Ferma la pubblicazione del primo lotto (riga 22).
  7. **Se all'esame vero si torna indietro fra le domande**: nessuna fonte
     guardata lo dice; se sì, la simulazione dovrebbe permetterlo. Da chiedere
     alla scuola nautica, come Q-CART4.
  8. **La issue #1 su GitHub** si chiude in un verso con la decisione 14 (due
     giuste ad almeno 12 ore): la regia la commenta e la chiude con il tuo sì.
     *Chiusa dalla regia il 4 ottobre 2026, con il sì dell'autore.*
  9. **Dal resoconto di P-63, le tre domande nuove del §10 della specifica:**
     ~~**Q-STATI**, le parole dei cinque stati sulla barra (ferma P-68, il mock
     di Progressi; il motore non le aspetta)~~ — **chiusa il 13 ottobre 2026
     dalla regia, su tua delega («decidi tu e procedi»)**: «mai visti · da rifare · da confermare · recuperati · acquisiti», con le ragioni e le
     scartate fra le chiuse del §10 della specifica; si riapre dopo P-70 se le
     persone non le capiscono; **Q-COSTANZA** (*chiusa il 17 ottobre 2026,
     punto 3*), che è il punto 3
     qui sopra più una cosa trovata scrivendo: i Segnali non entrano
     nell'archivio e non lasciano una data, quindi contarli nella costanza
     vuol dire una riga nuova o un dato nuovo nel profilo; **Q-STIMA**, che è
     il punto 1 più chi fissa le soglie con cui la stima si mostra.
  10. **«Hai concluso quello che ti avevamo proposto»** (decisione 22): o si
      costruisce dalle righe, senza uno stato salvato, o tocca il §4.4 della
      specifica, «non esiste una sessione prospettica». Se serve uno stato
      salvato lo decidi tu; lo dirà il progetto di P-76. Ferma soltanto quel
      pezzo della riga 20-bis. *Da P-68 (13 ottobre 2026):* il mock lo mostra
      e distingue i due ambiti — una conclusione limitata all'attività della
      pagina aperta si deriva dalle righe con il contesto in memoria, senza
      toccare il §4.4; una «proposta» che sopravvive alla pagina è un obiettivo
      prospettico salvato, e tocca il §4.4. **L'ambito lo scegli tu**, prima
      di P-76 (`progressi-note.md`, «Hai concluso quello che ti avevamo
      proposto»).
  11. **«Una palestra onesta e sicura»**, nell'impegno in testa a
      `docs/filosofia.md`: P-63 l'ha lasciata, perché è una parola
      dell'impegno e non il nome di una pagina. Se va tolta con «vetrina» e
      «palestra» (decisione 7) lo dici tu. Non ferma niente.
  12. **Progressi senza account, nell'ADR-006** (§1, ultimo punto): P-63 l'ha
      letto come la spiegazione di una vista che manca, non come un quarto
      posto per l'invito a registrarsi. Se lo intendi come invito, va scritto
      lì. Lo guarda P-68.
  13. **Quattro tocchi per un quiz su un argomento scelto** (da P-65, tragitto
      F-H0-02): due alla Preparazione, uno per il tema, «Inizia». Il §1 chiede
      «due tocchi e una batteria parte». Con i temi direttamente nel segmento
      Quiz si scende a tre, e P-67 lo mostra; per arrivare a due serve un
      richiamo diretto dell'argomento dalla Home o il salto della
      Preparazione, e questa è una scelta tua. Non ferma niente; la prova con
      le persone (P-70) dice se i tre bastano. *Da P-66 (13 ottobre 2026):* la
      Home offre un tocco alla porta Allenati; i temi direttamente nel
      segmento Quiz e il costo tre contro quattro li mostra P-67. *Da P-67
      (13 ottobre 2026):* misurato sul mock, Allenati → tema → Inizia fa tre,
      con «Scegli un argomento» in mezzo fa quattro; ma a 375 px i temi nel
      segmento richiedono scorrimento, e tre tocchi non provano che si
      trovino. Le due varianti sono in `attivita.html`: scegli guardando, e
      P-70 lo prova con le persone. *Da P-70 (14 ottobre 2026):* i bot
      confermano i tre tocchi come conteggio — «i quiz su un argomento»
      arriva 3/3 in tutte le varianti —, non come trovabilità, che la dice
      solo una persona.
  14. **Il punto come trattino nella ricerca per numero** (da P-77, 13
      ottobre 2026): tre progressivi il decreto li scrive con un punto dove
      gli altri hanno il trattino — base-385 «1.3.2.113», base-943
      «1.6.1.97», base-1326 «1.8.1.38» — e `cercaNumero()` non li trova. Se
      la ricerca accettasse il punto come trattino li troverebbe, senza
      ricostruire nessun numero; è una scelta sul contratto del motore
      (R-NUM-01 e 02), non presa. Non ferma niente: se la vuoi, entra nel
      prompt che tocca `cercaNumero()` o in P-76.
  15. **Le fasi del «sei qui»** (da P-68, 13 ottobre 2026; decisione 16). Il
      mock ne propone tre — Esplorare, Ritornare sulle risposte, Mettersi
      alla prova — con il criterio del 50 % della banca pertinente mai vista
      come **proposta da discutere**, e «N quesiti da confermare oggi» come
      criterio proposto (gli incerti con la prima giusta da almeno 12 ore):
      `progressi-note.md`, «Le fasi proposte per P-76», con i numeri del
      motore su cui ciascuna si regge. Decidi tu fasi e criterio, oppure
      lasci che li proponga il progetto di P-76: ferma P-76, non P-69.
  16. **I temi in Quiz o nella Preparazione** (A-1 del §11 di
      `docs/ridisegno-progetto.md`, 15 ottobre 2026): è il punto 13 arrivato
      al codice. Tre tocchi con i temi nel segmento Quiz, quattro nella
      Preparazione; i due tocchi del §1 non li fa nessun mock, e farli
      vorrebbe dire un accesso diretto dalla Home o saltare la Preparazione,
      che è una decisione nuova. Ferma la disposizione in P-81; P-80 prova
      tutte e due. *Proposta della regia: i temi nel segmento Quiz, tre
      tocchi — i bot arrivano 3/3, e lo scorrimento a 375 px si prova con le
      persone dopo il rilascio.* **Deciso dall'autore il 15 ottobre 2026:
      così, i temi nel segmento Quiz, tre tocchi.** Scritto nel §11 del
      progetto.
  17. **Le scelte di preparazione nel profilo** (A-5): l'onboarding chiede
      «che cosa stai preparando?» (decisione 13), e il profilo sul server
      oggi non lo conserva. O due campi facoltativi nel profilo —
      `abilitazione` e `conseguimento`, nulli per chi non risponde, in
      `/v1/io` e nell'export, con una capability dichiarata —, che è un
      lavoro del server (P-83) e una riga nell'informativa; oppure scelte
      dichiarate temporanee, che non si dicono salvate. Ferma il «salvate»
      dell'onboarding in P-81. *Proposta della regia: sì ai due campi,
      additivi e piccoli; senza, la domanda dell'onboarding promette una
      cosa che non tiene.* **Deciso dall'autore il 15 ottobre 2026: sì, i
      due campi.** Scritto nel §11 del progetto e nel §20 di
      `account-progetto.md`; **fatti da P-83 il 15 ottobre 2026**, schema 6.
      Due cose trovate da P-83, per l'autore, nel §20 di `account-progetto.md`:
      se le **statistiche** debbano vedere le scelte — oggi nessuna fonte le
      porta, metterle è una riga e una riga nell'informativa; *proposta della
      regia: no finché non c'è una domanda che le richieda* — e se l'**export**
      debba portare anche la data d'esame, che non porta dalla v0.28.0 mentre
      ora porta le scelte; *proposta della regia: sì, nella prima sessione che
      tocca l'export.* Nessuna delle due ferma P-81.
  18. **La frase nel risultato di una simulazione** (A-6): l'ADR-006 dice
      «Conserva questa prova e ritrovala quando torni. Da queste risposte
      possiamo proporti da dove iniziare», e la seconda metà promette il
      Percorso con il «sei qui», che aspetta P-76. Il progetto tiene solo la
      prima metà fino a P-76. *Proposta della regia: così; una promessa
      futura non si pubblica come esistente.* **Deciso dall'autore il 15
      ottobre 2026: solo la prima metà.** L'ADR-006 lo diceva già nel suo
      secondo prezzo; scritto nel §11 del progetto.
  **Dal brainstorming del 17 ottobre 2026** (`docs/idee-dopo-gli-account.md`,
  «Il miglioramento continuo»; smistato dalla regia lo stesso giorno): la
  misura propria è la riga 24 della coda, e aspetta un ADR che riscriva
  «nessun analytics» e R-ACC-09 — oggi la specifica e l'informativa dicono il
  contrario, e niente si conta prima che lo dicano loro; **che cosa conta il
  contatore degli ingressi è da definire**, con la metrica scritta prima;
  **da dove vengono le persone vere e ogni quanto** resta da decidere
  (decisione 8), e la classe (I-20) è sospesa finché l'autore non la propone
  alle scuole. Il file delle idee è uno solo, quello.
  **Dal resoconto di P-86, deciso dall'autore il 18 ottobre 2026, e rivisto lo
  stesso giorno:** il segnalibro (`_t:'b'`) resta acceso — «ancora non abbiamo
  iscritti», la strada più semplice —; il tag «Svista» resta acceso; la riga dell'informativa di
  P-81 nomina le classificazioni degli errori e i segnalibri
  (`account-progetto.md` §2.7-bis e §20, §11.2 del progetto del client).
  **Da P-79, senza una decisione nuova:** A-2 è il punto 12 (Progressi senza
  account spiega, non invita); A-3 è il punto 2 (l'indirizzo delle
  segnalazioni, con un segnaposto visibile fino ad allora); A-4 è P-76, i
  punti 3, 10 e 15.
  **Da sapere, da P-63:** la struttura nuova dà al Carteggio due porte, in
  Allenati e in Esame, e nessuna voce di barra: cambia la decisione dell'8
  settembre nel §6.1 della specifica, ed è scritto nel §10 accanto alla
  decisione 3. E il banco dei bot di `~/bot-ux/` prende a intermittenza la
  porta 8620: prima della suite dell'interfaccia si guarda che sia libera da
  un po', non solo in quell'istante.
- **Dopo P-64** (4 ottobre 2026) — le dodici decisioni del §11 di
  `docs/esito-esame-progetto.md`. Sono lì per esteso, con la proposta di
  ognuna; qui c'è che cosa ferma che cosa:
  1. **La base giuridica dell'esito** (punto 1), **quella delle previsioni, e
     se sono una profilazione** (punto 2), **e se chiedere un parere** (punto
     3). Fermano P-75, cioè la pagina e l'informativa: senza, niente si
     pubblica. Non fermano il motore e il server. *Dal 17 ottobre 2026* il
     server tiene le due raccolte spente finché questi punti non sono decisi:
     scritture rifiutate, non solo taciute alla pagina (P-86,
     `account-progetto.md` §2.7-bis); P-75 le accende.
  2. **La regola da battere, `regola-semplice-1`** (punto 8: le ultime 5
     prove, (superate + 1) / (n + 2)), **«senza aiuti» non si chiede** (9),
     **la vela sì e il carteggio no** (10). **Confermate dall'autore il 4
     ottobre 2026**, come proposte: P-72 può partire. La regola si fissa prima
     della prima riga e non si ritocca.
  3. **Gli errori, se li sai** (punto 4), **l'azzeramento che non tocca
     l'esito** (7), **la soglia di 20 persone** (11). **Confermate dall'autore
     il 4 ottobre 2026**, come proposte: P-73 può partire.
  4. **Novanta giorni** (5) e **niente email dopo l'esame, per ora** (6):
     fermano P-75. La 6 è la terza parte di Q-STIMA.
  5. **Partire con una raccolta sola** (12): le previsioni possono uscire
     prima, con P-72 e la loro metà dei controlli, se l'esito aspetta.
  6. **Dal resoconto di P-73 — la procedura del titolare, fuori dal repo:**
     un conteggio sugli esiti con meno di 20 persone non esce dalla macchina,
     e con ogni numero va il tasso di risposta. `statistica.mjs` lo ricorda a
     ogni statistica sugli esiti, ma non può farlo rispettare: va scritto
     nella procedura, accanto alle altre due righe (`account-progetto.md`
     §15.2 e §20). Non ferma niente.
  7. **Dal resoconto di P-73 — gli esiti scritti o corretti dopo una copia si
     perdono con un ripristino** (`account-progetto.md` §14.4 e §20), come
     le letture del titolare: dodici ore al più, e un esito nuovo la pagina lo
     richiede da sé. La proposta è tenerla così; l'alternativa è scrivere il
     valore dell'esito nel file delle cancellazioni, fuori dal database. Non
     ferma niente.
  8. **Da P-74 (13 ottobre 2026):** A-3 e A-4 sono fatti, e P-75 aspetta
     soltanto i punti 1 e 4 qui sopra. Finché la pagina non ha il raccordo, i
     gruppi E-01 e P-01 pretendono che non chiami `/v1/esito` e non scriva
     righe d'avvio; alla merge di P-75 quel regime esce.
  **Una nota da riallineare:** una sessione parallela sul menu, riportata in
  P-59 e non nel repo, scrive «congelamento della serie scartato, visto che hai
  deciso che si azzera». La decisione 19 dice il contrario — «giorni di
  attività negli ultimi 14», senza serie che si spezza —, e vale lei: i prompt
  dei mock lo dicono, e quella sessione, se è ancora aperta, va corretta da te.
  **Fuori dal repo, e da sapere:** `~/bot-ux/` (il banco dei bot e la lettura
  del 4 ottobre) e le 14 schermate di quella sessione parallela. Quello che
  serve ai mock è riassunto in I-09 e I-18; il resto, se conta, va portato in
  `docs/prototipi/` da chi lo usa.
- **Dopo il traguardo** (3 ottobre 2026, dal resoconto di P-27):
  1. **Il passaggio dell'archivio di prima degli account — deciso
     dall'autore il 3 ottobre 2026: si toglie subito.** Il suo criterio: se
     per chi usa il sito l'esperienza non cambia, si toglie. Non cambia per
     nessuno che arrivi dalla 0.29.0 in poi; cambia, in peggio, per chi aveva
     risposte nel browser prima del 3 ottobre e non le ha ancora portate —
     non le vedrà più, e nessuno glielo dirà —, e quante siano queste persone
     non si sa. Scartata la proposta della regia, toglierlo con una data.
     **Precisato dall'autore lo stesso giorno: si considera che nessuno abbia
     usato il sito prima degli account.** La pagina non legge e non tocca più
     quelle risposte. Un lavoro solo con il punto 6: P-60 e P-61. Il testo di
     prima: togliere o no.
     Al traguardo l'autore ha deciso di non provarlo su un archivio vero
     (R-ACC-05 sull'archivio vero, R-ACC-62), perché pensa di togliere la
     funzionalità. Oggi l'intenzione è scritta soltanto nella voce
     «Verificato — la v0.29.0, in esercizio» del CHANGELOG. Se si toglie, è
     una decisione da scrivere — un ADR, o il §10 della specifica, perché
     cambia la quarta condizione dell'ADR-004 (§2.4 della specifica) —, e poi
     un prompt che tolga insieme codice, testi e controlli (R-ACC-05, C-09,
     R-ACC-62, e le righe della specifica che la nominano — §2.4, §3.2, §5.4,
     §7.1, §7.8; l'informativa non la nomina, cercato il 3 ottobre),
     sapendo che R-ARCH-07 tiene il nome del database proprio per quel
     passaggio. Finché c'è, la tiene soltanto il banco, su un archivio
     sintetico.
  2. ~~**Il ramo `fix/0.28.1` si può togliere**~~ — **tolto il 3 ottobre
     2026**, dal Mac e da GitHub, con il sì dell'autore. Il testo di prima: il campo
     «Branch» di statichost.eu è tornato `main` al passo 4 di P-27, e il suo
     unico commit fuori da `main`, `affc37d`, è il tag `v0.28.1`, che resta.
     Toglierlo da GitHub è una scrittura sul remoto: la fa la regia con il sì
     dell'autore.
  3. **Dal 16 ottobre 2026** — e con una condizione nuova da P-60: anche dopo
     il redirect, `.pages.dev/sw.js` deve rispondere 200 con il `sw.js` che si
     disinstalla, altrimenti chi ha la palestra installata lì resta fermo
     (`migrazione-hosting.md`, ADR-005) —, il redirect di `.pages.dev` (fase D2 di
     `docs/migrazione-hosting.md`): oggi serve anche lui la 0.29.0.
  4. **Dal 2 novembre 2026**, trenta giorni dopo il traguardo, la soglia degli
     allarmi riletta sul registro vero (§15.4 di `account-progetto.md`).
     **Il criterio è deciso dall'autore il 17 ottobre 2026, prima di guardare:**
     resta 100 salvo falsi allarmi documentati dovuti all'uso legittimo,
     contati sulle finestre mobili di 24 ore del controllo; un picco apre
     un'indagine e non alza la soglia. Scartata la proposta della regia,
     «cinque volte il massimo», perché un attacco l'avrebbe alzata (§15.4). Nel
     registro vero ci sono le righe delle prove del traguardo — una lettura
     del titolare, un'opposizione messa e una ritirata, con un motivo che lo
     dice —, anche nel file `/var/lib/rg/cancellazioni` (§2.8).
  5. **Safari su iPhone e in navigazione privata**: non provati al traguardo,
     restano in Q-PROVE (§19 di `account-progetto.md`).
  7. **Da P-60, per l'autore** (ADR-005): la decisione è in tensione con la
     frase della filosofia «una che scopri dopo è un inganno», e
     `filosofia.md` lo dice accanto, senza riscriverla («Che cosa si perde»,
     punto 5); i due anni di `sw.js` pubblicato sono una scelta di P-60, e si
     possono accorciare; e una variante non considerata — dire che l'archivio
     di prima c'è, senza leggerlo — è fra le «Alternatives Considered».
  6. **L'offline — deciso dall'autore il 3 ottobre 2026: si toglie, per
     semplicità.** I suoi motivi: la «seconda ricarica» dopo un rilascio è un
     comportamento strano che pochi utenti capirebbero; dubita che l'offline
     serva a una parte discreta di chi studia; e con gli account le risposte
     stanno sul server. Il prezzo: senza rete il sito non si apre, e «anche in
     barca» esce dalla vetrina. **Ne deriva la regia:** un `sw.js` che si
     disinstalla da solo e cancella le cache, senza forzare la ricarica — la
     0.29.0 in linea installa il service worker a chi la visita, e senza quel
     file quei browser resterebbero sulla versione vecchia per sempre —; la
     versione in due posti invece di tre; la copia delle risposte nel
     dispositivo, per chi ha l'account, **resta**, perché è la coda che le tiene
     quando la rete cade e ci vive la bozza del carteggio (proposta della
     regia, che l'autore non ha cambiato). Un lavoro solo con il punto 1:
     P-60 per Claude, P-61 per ChatGPT, poi il rilascio 0.30.0.
- ~~**Da `b50edec`, il 29 settembre 2026, `main` non si pusha fino al
  traguardo.**~~ — **superato il 3 ottobre 2026**: `main` e `v0.29.0` sono
  pushati (P-27). Da qui vale la regola di `AGENTS.md`: nessun push senza
  chiedere, e «Build now» con il commit di rilascio in cima. Il testo di
  prima: Contiene la pagina con gli account, e il server in produzione non
  c'è ancora: finché `.pages.dev` è acceso un push la pubblica lì da solo, con
  una registrazione che non può funzionare e un'informativa che descrive un
  server che non esiste. Su `rottagiusta.it` servirebbe «Build now», ma il
  rischio di `.pages.dev` basta. Se serve un rilascio prima del traguardo — una
  correzione urgente —, si fa da un ramo che parte dal tag `v0.28.0`, non da
  `main`. Il redirect di `.pages.dev` (fase D2, dal 16 ottobre) toglie la
  metà automatica del rischio, non l'altra.
- ~~**Quattro proposte di P-24 da decidere prima di P-25**~~ — **decise il 1°
  ottobre 2026**, tutte «no, per ora» (più sotto, «Decise dall'autore il 1°
  ottobre»). Erano nel §8 di `docs/area-6-progetto.md`.
- ~~**La privacy scritta da P-18 è una bozza**~~ — **completata il 1° ottobre
  2026** con le tue decisioni; resta «bozza» fino al parere e alle cose da fare
  del §15.4 di `account-progetto.md`.
- ~~Q-ONBOARD~~ — **chiusa il 1° ottobre 2026**: solo la data, facoltativa
  (più sotto).
- ~~Il push di `main`, quando lo si vuole~~ — **superato dalla prima riga di
  questo §4**: `main` si pusha al traguardo, passo 2 di P-27. Resta vero che su
  `rottagiusta.it` il push non pubblica niente da solo: serve «Build now».
- **Dal 16 ottobre 2026**, non prima: il redirect da `.pages.dev` (fase D2 di
  `docs/migrazione-hosting.md`).
- Le altre questioni aperte stanno dove si decidono: specifica §10,
  `account-progetto.md` §20, `prossima-versione.md` §9.
- ~~Le decisioni del §20~~ — **tutte prese il 26 settembre**, e scritte in
  `account-progetto.md`: le tue, quelle su delega (Argon2id, il limite dei 100
  tentativi) e i due standard scelti da P-07.
- ~~I record DNS di `posta.`, la pulizia dopo P-02, il contatto del titolare~~ —
  **fatti in P-08**: quattro record verificati, `privacy@rottagiusta.it` provato,
  la chiave SSH delle prove tolta.
- ~~La registrazione dice chi è iscritto~~ — **deciso dall'autore il 26
  settembre 2026, nella regia: si dice apertamente.** Registrarsi con un'email
  già iscritta dà un errore esplicito, e la pagina scrive «Questa email è già
  registrata», con le due strade: accedere, o reimpostare la password. È la
  prima delle tre strade del §20 di `account-progetto.md`, resa esplicita invece
  che nascosta dietro la stessa frase; il freno resta il limite di 5
  registrazioni l'ora (§6.5). Conseguenze, che la regia ne deriva: la mail «hai
  già un account» del §5.3 non parte più, perché serviva solo a non dirlo; il
  `202` del §7.1 diventa un errore con il suo perché; l'accesso sbagliato e la
  password dimenticata restano come sono, e R-ACC-28 con loro — non proteggono
  più l'iscrizione, ma non costano niente e non danno un'informazione in più.
  Scritta anche in `account-progetto.md` (§5.3, §7.1, §20) e nella specifica
  come R-ACC-30; il server la fa con P-11, con il suo test.
- ~~La merge di P-05 è ferma~~ — **fatta il 26 settembre** (`ccd98f0`) con
  `merge=union`, che l'autore ha scelto: si è chiusa da sola. Il difetto di
  `Standards` resta, con la sua segnalazione,
  [ilbeca/standards#1](https://github.com/ilbeca/standards/issues/1).
- ~~Il testo del carteggio non è salvato «a ogni tasto»~~ — **deciso
  dall'autore il 26 settembre: l'avviso, e la conferma del browser prima di
  lasciare la pagina.** Tutti e due in P-36, per ChatGPT. La frase del §7.6
  della specifica è corretta dalla regia, e il difetto è fra i «Difetti noti,
  aperti» di `AGENTS.md`. La correzione vera resta P-34, con l'area 4.
- **Q-PROVE**, riaperta da P-05: le prove con persone e lo zoom nativo al 200 %,
  che il browser integrato non fa. `docs/area-2-collaudo-ux.md` dice che cosa
  manca.
- ~~Q-DUE~~ — **chiusa il 29 settembre 2026**: Progressi diventa una mappa per
  tema. I sette punti sono nel §10 della specifica, fra le chiuse; da lì P-41 e
  P-22.
- **La suite che dura, e Safari** — *Q-SUITE è chiusa dal 1° ottobre 2026,
  accettata a circa 240 s (più sotto); Safari resta dentro Q-PROVE.* Il testo
  di prima: rimandati dall'autore il 29 settembre, e
  scritti come punti aperti nel §10 della specifica: Q-SUITE, e Safari dentro
  Q-PROVE. **Q-SUITE è cresciuta:** dal 30 settembre la suite dell'interfaccia
  dura circa 150 s (erano 117), per le parti di P-46 che girano in fila sulla
  corsia della 8620; misura e motivo nel §10 della specifica. Resta tua.
- ~~Tre scelte di P-41 da confermare~~ — **confermate dall'autore il 29
  settembre**, e il §4.3 della specifica lo dice. Il testo di prima: La vela non ha
  la frase «Dove pesa di più adesso», perché un peso per voce non esiste; la
  soglia della frase è **20 quesiti visti**, quante le domande di una prova
  base; il motivo della frase è «da rifare» quando gli errori sono almeno
  quanti i mai visti, altrimenti «mai visti». Se ne cambi una, è una riga nel
  §4.3 e un test: dillo prima di P-23.
- ~~I file di esplorazione dell'area 5~~ — **tolti il 29 settembre, per scelta
  dell'autore.** La regia li ha spostati nel Cestino del Mac
  (`~/.Trash/rotta-giusta-area5-esplorazione-2026-09-29/`), non cancellati:
  si recuperano finché il Cestino non si svuota. Il worktree `ui` è pulito e
  `ui/main` è allineato.
- ~~Tre cose da P-34 e P-35~~ — **confermate dall'autore il 30 settembre
  2026**, tutte e tre, e scritte come confermate nel §9.4 del progetto del
  client e in D-03 e D-04 dell'area 4. P-21 è pronto. Il testo di prima:
  1. **Una scelta presa su delega di D-03**: un'attività di carteggio
     cominciata senza account resta senza bozza fino alla fine, anche se
     intanto entri; le sue righe passano nell'account dalle solite porte, alla
     fine. §9.4 di `account-client-progetto.md` e D-03 dell'area 4.
  2. **Tre testi nuovi** nel §9.4 del progetto del client: all'uscita con
     lavoro in corso «Su questo dispositivo c'è del lavoro di carteggio non
     concluso: uscendo lo perdi.», con «Resta qui», «Copia i risultati»,
     «Scarta il lavoro ed esci»; e la conferma dello scarto, con «Sì, scarta la
     bozza». C-19 li cerca parola per parola: cambiarli è una riga lì e una
     nel test.
  3. **Una scelta presa su delega di D-04** (P-35): il lavoro del runner della
     carta ha la forma della bozza in tutti e due gli stati — in memoria senza
     account, scritto in `meta` con l'account —, così le righe finali vengono
     da `concludiBozza()` in tutti e due, e senza account niente arriva in uno
     storage. §10.1 D-04 dell'area 4 e §7.6 della specifica.
  E Q-SUITE cresce ancora: con C-19 la suite dell'interfaccia dura circa 170 s.
  P-21 le porta nella pagina.
- **Decise dall'autore il 1° ottobre 2026**, su una proposta che la regia ha
  verificato prima di chiedere:
  1. **Le quattro proposte del §8 dell'area 6: «no, per ora», tutte e quattro.**
     Nessun cambio di gerarchia; nessun ingresso rinominato o spostato prima di
     prove con persone (Q-PROVE); le figure tengono l'alt di oggi, con il limite
     dichiarato; il tema scuro (Q-TEMA) è un'opzione futura, non un requisito.
     P-25 diventa rifinitura: i cinque difetti T-* misurati.
  2. **Q-ONBOARD: solo la data**, facoltativa (R-ACC-55), e nessun piano di
     studio per il traguardo: si riapre se l'uso lo chiede.
  3. **Q-SUITE: accettata**, circa 240 s. Le alternative toccano sicurezza o
     affidabilità; durante il lavoro si fa girare un gruppo, la suite intera
     prima del commit.
  4. **Zoom nativo al 200 % e lettore di schermo vero** (R-RIF-10, 13, 14, 15)
     restano prove dell'autore, fuori dalla merge di P-25 e dal traguardo.
  5. **Il rilascio di correzione 0.28.1, con il solo P-36**: sì (punto sotto).
  **Scritte il 1° ottobre** nel §8 dell'area 6 e fra le chiuse del §10 della
  specifica, da cui escono Q-TEMA, Q-ONBOARD e Q-SUITE.
- **Il sito pubblicato perde il testo del carteggio senza dirlo** (trovato da
  P-50 il 1° ottobre 2026, verificato dalla regia sul tag): la v0.28.0 non ha
  l'avviso e la conferma del browser di P-36, che sono su `main` dal 26
  settembre ma non sono mai usciti. Due strade: aspettare il traguardo, che
  porta la bozza vera; oppure un rilascio di correzione da un ramo che parte da
  `v0.28.0`, con il solo P-36, come dice la prima riga di questo §4. **Deciso
  dall'autore il 1° ottobre: il rilascio di correzione, 0.28.1 — pubblicato lo
  stesso giorno**, vedi sotto e il registro. *Dal 3 ottobre 2026 il ramo di
  build è di nuovo `main` (passo 4 di P-27).* **Il ramo di build di statichost.eu
  era `fix/0.28.1`**: nel pannello, sito rotta-giusta → «Source & build» →
  riquadro «Repository» → campo «Branch», poi «Save» sotto quel riquadro e
  «Build now» in «Builds». Al traguardo, lo stesso campo torna `main` (P-27). Due cose che
  il §4 non diceva, verificate dalla regia: **statichost.eu costruisce da
  `main`** (`migrazione-hosting.md`, «Un push non arriva a statichost.eu»),
  quindi l'autore porta nel pannello il ramo di build su `fix/0.28.1`, preme
  «Build now», e **al traguardo rimette `main`** — lo intercetta il `curl` di
  `sw.js` del traguardo, che mostrerebbe `rg-0.28.1`; e **il `pre-commit` non
  lascia a nessun ramo toccare `app.html`, `VERSION` e `meta.json` insieme**,
  quindi la regia prepara tutto in un worktree, `../rotta-giusta-fix`, e il
  commit lo lancia l'autore con `TERRITORI_OK=1`, che è suo. P-36 si applica a
  `v0.28.0` senza conflitti (provato in memoria). `.pages.dev` resta alla 0.28.0
  fino al redirect del 16 ottobre. Il traguardo diventa la 0.29.0.
- **Aperto il 2 ottobre 2026, per l'autore — che cosa resta dopo la sessione
  di quel giorno:**
  1. **L'attività «Registro privacy»: gira di nuovo, manca la prova senza
     nessuno davanti.** Era ferma dal 26 settembre sulla sua prima chiamata
     `Bash`. Il 2 ottobre, con l'autore: la sessione del 29 settembre non è
     stata fermata ma lasciata passare, e ha chiuso con il prompt di prima di
     OVH (riga del diario delle 21:52 del 1° ottobre, ora di Roma: tre messaggi,
     due prove e una pubblicità, nessuna richiesta né violazione); un passaggio
     partito subito dopo è stato interrotto a mano e non ha scritto niente; il
     «Run now» dell'autore ha chiuso in 48 secondi con il prompt nuovo (riga
     delle 21:55). `stato-scansione.json` è aggiornato, con
     `repo_ultimo_commit_letto` a `1f9601f`. **Si considera sbloccata quando un
     passaggio programmato chiude da solo**: il primo è alle 08:12 dell'orologio
     del Mac del 2 ottobre, e si vede dalla riga nuova in `diario-scansioni.md`.
     Tre cose trovate: l'elenco dei passaggi segna «succeeded» anche quello
     interrotto, quindi fa fede il diario; due mail nel cestino l'attività non
     è riuscita ad aprirle con `get_thread` («permesso negato») e le ha
     classificate da mittente, oggetto e anteprima — non si sa se il rifiuto
     vale solo per il cestino, e un avviso vero di un fornitore andrebbe letto
     per intero —; l'orologio del Mac è a +05:00, quindi «alle 8 e alle 20»
     sono le 5 e le 17 di Roma. **Guardato il 3 ottobre, dall'elenco dei
     passaggi e senza aprire la cartella:** il passaggio delle 08:12 del 2
     ottobre non è mai partito; quello partito il 2 ottobre alle 18:29 UTC è
     «failed», «Request timed out», dopo più di quattro ore; quello del 3
     ottobre alle 04:01 UTC è «succeeded», ma con attività fino alle 05:17, per
     un lavoro da un minuto. **Non è quindi dimostrato che giri da solo.** Da
     fare, con il sì dell'autore: leggere il diario e le trascrizioni dei due
     passaggi per vedere dove si sono fermati — un permesso che manca, o
     Gmail che non risponde.
     **Letto il 3 ottobre 2026, con il sì dell'autore:** l'attività gira da
     sola, e quando il Mac è sveglio fa il suo lavoro. Il passaggio fallito del
     2 ottobre si è fermato perché **il Mac è andato in stop a metà risposta**
     («Your computer went to sleep mid-response»), e poi è scaduto; quello del
     3 ottobre ha chiuso bene — riga nel diario, JSON riletto, riepilogo
     «Niente di nuovo» — con la prima ricerca Gmail scaduta e riuscita al
     secondo tentativo. Un passaggio saltato non perde niente: la finestra di
     ricerca parte da due giorni prima dell'ultima scansione, quindi il prezzo
     di un Mac spento è il **ritardo**, non una mail persa. Due limiti veri, da
     decidere: l'attività legge solo gli avvisi dei fornitori in Gmail, mentre
     richieste e allarmi del server — la parte con le scadenze — arrivano nella
     casella OVH di `privacy@`, che nessuna automazione legge; e il suo orario
     segue un fuso diverso da quello del Mac (`nextRunAt` alle 15:00 UTC per
     «20:00»), cioè gira alle 05 e alle 17 di Roma.
     **Deciso dall'autore il 3 ottobre 2026, e fatto:** l'attività dice
     quante ore sono passate dall'ultima scansione, in ogni riga del diario, e
     un RITARDO in cima al riepilogo sopra le 36 ore (il prompt di prima è in
     una copia della regia, fuori dal repo). Gli orari restano: il Mac è acceso
     di solito sempre — ma il 2 ottobre è andato in stop, e impedire lo stop è
     un'impostazione di sistema dell'autore. **Da fare:** la casella OVH di
     `privacy@` nell'app Mail dell'iPhone, con le notifiche, per le richieste e
     gli allarmi — la aggiunge l'autore, perché chiede la sua password, ed è
     in corso il 3 ottobre —. **Il filtro in Gmail è fatto**, il 3 ottobre
     2026, dalla regia con il sì dell'autore, nel suo Chrome: da Scaleway,
     IONOS, statichost.eu e OVHcloud, con le parole e le esclusioni della
     ricerca B dell'attività, mette una stella, l'etichetta rossa «Rotta Giusta
     — sicurezza fornitori», «importante» e «mai in spam». Funziona anche a Mac
     spento. Non è stato applicato alla posta già arrivata: zero messaggi
     corrispondevano.
  2. **Il DPA di statichost.eu: firmato e spedito dall'autore, la copia
     controfirmata è attesa.** Detto dall'autore alla regia il 2 ottobre 2026;
     la data di spedizione non è scritta. Quando torna: accanto al registro, e
     la riga del registro aggiornata. **Il traguardo non la aspetta** (sotto).
  3. ~~**Gli MX sono quattro**~~ — **sono cinque dal 2 ottobre 2026.** La guida
     OVHcloud elenca `mx0`…`mx4` (priorità 1, 5, 50, 100, 200) per tutte le
     offerte, Zimbra compresa; la diagnostica di Zimbra dà «Configurazione OK»
     anche con quattro. La regia ha aggiunto su IONOS, con il sì dell'autore e
     nella sua sessione di Chrome, `MX @ mx4.mail.ovh.net` priorità 200, TTL
     un'ora; verificato con `dig` sui quattro nameserver IONOS, su 1.1.1.1 e
     8.8.8.8; SPF, DMARC e i record di `posta.` intatti, sito e `api.` a 200.
  4. ~~**«Bozza» nella privacy**~~ — **deciso dall'autore il 2 ottobre 2026: si
     pubblica.** Niente parere firmato: vale il primo parere del 1° ottobre,
     non firmato. Niente PEC nell'informativa. E il traguardo **non aspetta**
     la copia controfirmata del DPA di statichost.eu: la privacy esce dicendo
     «responsabile del trattamento con un accordo scritto» con la firma
     dell'autore spedita e quella di statichost.eu attesa. La parola «Bozza»
     esce da `site/privacy.html` nel commit di rilascio, con la data del
     rilascio (passo 1 di P-27). **Il cancello degli adempimenti di P-27 è
     chiuso da questa decisione.**
  5. ~~**La firma DKIM di `privacy@` non è attiva**~~ — **attivata il 2 ottobre
     2026**, dalla regia con il sì dell'autore: la diagnostica di Zimbra dice
     «Configurazione OK» anche per il DKIM, e sul DNS le due chiavi rispondono.
     Resta da guardare `dkim=pass` nel sorgente di una mail vera spedita da
     `privacy@`: la manda l'autore. Il testo di prima: (trovato il 2 ottobre 2026,
     guardando la diagnostica di Zimbra su richiesta dell'autore, che aveva
     visto «Configurazione SPF anomala»). Nella diagnostica MX, SRV e **SPF
     sono «Configurazione OK»** — l'SPF dell'apice è quello della guida OVH,
     `v=spf1 include:mx.ovh.com ~all`, uno solo —; la scheda DKIM dice «La
     firma DKIM non è attiva», con il pulsante «Attivare la firma DKIM». Sul
     DNS i due CNAME `ovhmo-selector-1/2._domainkey` ci sono, ma le loro
     destinazioni su `om.dkim.mail.ovh.net` rispondono `NXDOMAIN`: le chiavi non
     esistono. Conta solo per la posta **spedita da** `privacy@`, cioè le
     risposte agli interessati; le mail del sito partono da `posta.`, con il
     DKIM di Scaleway, e non c'entrano. Si attiva dal pannello, con il sì
     dell'autore; non blocca il traguardo.
  **Fatti il 2 ottobre** con la regia, nella cartella del titolare: il registro
  dei trattamenti riletto (cinque trattamenti), le due LIA, la nota sulla DPIA,
  il PDF di Scaleway accanto, il `LEGGIMI.md` allineato a OVH; l'inoltro IONOS
  eliminato con il sì dell'autore (DNS verificato intatto); l'incoerenza del
  §15.4 su `privacy@` corretta. Deciso dall'autore: **niente copia di
  `privacy@` su Gmail** — riaprirebbe il punto 5 del parere e renderebbe falsa
  la privacy —; la casella OVH va nell'app Mail.
- **Trovato dal controllo del 2 ottobre 2026** — l'autore ha chiesto alla regia
  di verificare che l'ultima parte, fatta fuori dai prompt, non avesse lasciato
  indietro niente. La regia ha riletto l'informativa frase per frase contro il
  codice, cercato nel repo le frasi che il rilascio rende false, e guardato le
  ultime righe delle sessioni «Adempimenti progetto account» e della regia
  precedente. **Due cose bloccavano il traguardo, e sono fatte lo stesso
  giorno:** la prima con P-55 (`server/leggi.mjs`), la seconda con P-56 (la
  frase nel modulo, fusa), e il controllo della seconda con P-57 — che ha
  trovato il modulo di registrazione **sotto** il riepilogo, da P-18: lo chiude
  P-58, e il traguardo lo aspetta. **Da P-55,
  per l'autore**, nel §20 di `account-progetto.md`: nella procedura del
  titolare gli account si leggono con `leggi.mjs`, mai con `sqlite3`; e se le
  letture annotate debbano sopravvivere a un ripristino (proposta: tenerla
  così). Il testo di prima: **Due cose bloccano il traguardo finché l'autore non decide:**
  1. **L'informativa promette che ogni lettura del titolare è annotata, e lo
     strumento che la annota non esiste.** `site/privacy.html` dice «ogni
     lettura è annotata nel registro di sicurezza» e mette «le letture fatte
     dal titolare» fra le cose che il server annota. Il §15.1 di
     `account-progetto.md` descrive lo strumento — `leggi --email … --motivo`
     — come «Proposto», e nessun prompt l'ha mai fatto: in `server/` non c'è, e
     il registro non conosce un evento di lettura. È la stessa forma di P-54:
     una promessa che non è falsa solo finché nessuno legge. Due strade: lo
     strumento, sul modello di `server/opposizione.mjs`, prima del traguardo
     (consigliata: arriva sulla macchina con lo stesso tag); oppure togliere le
     due frasi dall'informativa.
  2. **Il modulo di registrazione non nomina le condizioni per l'account né i
     18 anni.** L'informativa poggia il salvataggio sull'esecuzione del
     contratto, «cioè delle condizioni per l'account», e dice che l'account è
     per chi ha compiuto 18 anni; le condizioni stanno in
     `/avvertenza#condizioni`, scritte il 1° ottobre. `moduloRegistrazione()`
     in `site/app.html` rimanda solo a `/privacy`: chi si registra non le
     incontra. Da decidere la forma — una frase con il link prima di «Crea
     l'account e salva», o una casella da spuntare —, poi è un lavoro piccolo
     su `ui/main`.
  **Non bloccano, e restano scritte:** i due fattori sull'account OVHcloud, che
  le sue condizioni chiedono e che il §15.4 non dice fatti (punto 6: Gmail,
  Scaleway, IONOS); la data di spedizione del DPA di statichost.eu;
  `dkim=pass` da guardare in una mail vera di `privacy@`; la cartella
  `~/Software/rotta-giusta-quarantena/p34-2026-09-26/`, che non serve più da
  P-34; la sessione «Donazioni PayPal e tassazione» del 25 settembre, di cui
  nel repo non c'è traccia — se conteneva una decisione, vive solo lì. *Letta il 3 ottobre 2026: era una ricerca, senza decisioni.*
  Diceva che il pulsante «Donazione» di PayPal è solo per enti benefici
  registrati, che a un privato resta un link PayPal.Me sul conto personale, che
  una donazione resta una liberalità solo se non promette niente in cambio, che
  Liberapay e GitHub Sponsors sono alternative, e che anche un semplice link va
  dichiarato nell'informativa. Fonti del 25 settembre, prima degli account: da
  riverificare quando si decide. E una
  cosa già falsa oggi nella specifica, che il passo 1 di P-27 corregge con le
  altre: dice «v0.28.0» dove il sito pubblicato è la 0.28.1, con l'avviso di
  P-36.
- **Da P-54, per l'autore** (1° ottobre 2026), nel §20 di
  `account-progetto.md`: l'opposizione alle statistiche vale per l'account —
  chi si cancella e si riscrive la chiede di nuovo —, da portare al parere; e
  se la pagina debba dire «sei fuori dalle statistiche». Nella procedura del
  titolare, fuori dal repo: quando arriva una richiesta,
  `server/opposizione.mjs`; e le statistiche si lanciano con
  `server/statistica.mjs`, mai con `sqlite3`.
- **Gli adempimenti, dopo il primo parere** (1° ottobre 2026) — *lo stato di
  oggi è nel punto «Aperto il 2 ottobre 2026» qui sopra e nel §15.4: resta la
  copia controfirmata del DPA; PEC e parere firmato sono decisi «no».* Il testo di prima: Le decisioni e
  l'esito punto per punto sono nel §15.4 di `account-progetto.md`, con
  l'elenco di che cosa resta: il DPA di statichost.eu da firmare **subito**, la
  casella `privacy@` su OVH (fatta il 1° ottobre: restano l'inoltro IONOS, il
  DMARC e l'attività programmata), la PEC, le due LIA e la nota sulla DPIA, il
  registro con quattro trattamenti, il PDF del DPA di Scaleway, un parere
  firmato se lo vuoi. E due pezzi di codice: l'esclusione dalle statistiche, su
  `main`, e Manrope servito da `site/`, su `ui/main`. I due fattori sono fatti.
- ~~**Alla messa in esercizio**~~ — **fatta il 1° ottobre 2026 con P-15**: la
  STARDUST1-S, le chiavi sulla macchina, il record di `api.`. Esito nel §6.
- ~~I worktree `rotta-giusta-p07` e `-p08`~~ — **tolti il 1° ottobre 2026**,
  con i loro rami già fusi, insieme a `rotta-giusta-fix`. *Dal 3 ottobre il
  ramo `fix/0.28.1` non serve più: «Dopo il traguardo», punto 2.* Il ramo `fix/0.28.1`
  resta, locale e su GitHub: statichost.eu costruisce da lì fino al traguardo,
  e **il campo «Branch» del pannello non va rimesso a `main` prima**, perché il
  `main` di GitHub è la 0.28.0 senza P-36, e una build qualunque lo
  ripubblicherebbe.

## 5 · Il traguardo: la versione con gli account

**Fatto il 3 ottobre 2026: la v0.29.0** (P-27, esito nel §6). Quello che segue
è il piano com'era scritto prima.

È il lavoro più grande della coda, e **non è una sessione**: è il punto in cui
quattro filoni arrivano insieme, e la regola del §1 — i testi cambiano nella
stessa versione in cui entrano gli account, non prima né dopo — vale per tutti.

| Filone | Chi | Dove è scritto | Pronto quando |
|---|---|---|---|
| Il server, testato | Claude | `account-progetto.md` §2–15, §16.2 | la sua suite è verde e il backup è stato ripristinato davvero |
| Il server, in esercizio su Scaleway | Claude e l'autore | `account-progetto.md` §2, §9.4, §19 | risponde su `api.rottagiusta.it`, spedisce da `posta.`, copia verso `nl-ams` |
| Il client e i testi | ChatGPT | §1 qui sopra, `account-progetto.md` §10–13 | R-ACC-01…11 hanno il loro controllo o un «scoperto» motivato |
| Gli adempimenti | l'autore | §4 qui sopra, ADR-003 | firmati e scritti, prima che una sola email arrivi al server |

Poi il rilascio, come ogni altro: merge, numero, tag, push chiesto, «Build now».
**Con una differenza**: il server non si pubblica con «Build now», e oggi **non
è scritto da nessuna parte come si aggiorna e come si torna indietro** sulla
macchina Scaleway. La chiude P-02, prima di ogni riga di server, non il giorno
del rilascio.

E due verifiche che solo il giorno vero può fare: un archivio esistente nel
browser che passa nell'account senza perdere una riga (R-ACC-05, il guasto muto
più probabile di tutta la versione), e il cookie fra `rottagiusta.it` e `api.`
su un Safari vero (§19, Q-PROVE).

## 6 · I prompt

Ognuno si copia **da qui**, per intero, blocco compreso. «Stato» e «Esito» li
scrive la regia. Le regole comuni — territori, trailer di ChatGPT, niente
`git add -A`, niente push — stanno in `AGENTS.md`, che ogni sessione legge da
sé: i prompt non le ripetono.

### P-01 — ChatGPT: allinearsi, e il difetto dei tag

**Stato:** **chiuso il 26 settembre 2026**, merge `6e07525`. **Dove:** app di
ChatGPT, progetto `~/Software/rotta-giusta-ui`, ramo `ui/main`, modalità Local.

```
Sessione P-01. Il ramo ui/main è stato allineato a main, e da allora
sono cambiate decisioni di fondo: leggi, in quest'ordine,
docs/adr/ADR-003-…, docs/adr/ADR-004-…, docs/filosofia.md e
docs/prossime-sessioni.md per intero — l'ordine dei lavori e i prompt
stanno solo lì. I tre docs/*-ux.md, docs/recupero-progetto.md e
docs/motore.md sono storici: non si aggiornano e non si spostano.

Il lavoro: il difetto dei tag N/L/C che resta,
docs/account-progetto.md §4.2 — le righe di tag nascono con ts,
ritaggare aggiunge una riga e non cancella, chi legge prende l'ultima
per tentativo; e l'import mostra i motivi degli scarti, che
fondiArchivio() restituisce ora in `motivi`.

Non toccare docs/prossime-sessioni.md. Quattro suite verdi, voce in
fondo a [Unreleased], un commit con il trailer, versione non toccata.
Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `aabfb7a` su `ui/main`, merge `6e07525` su `main`, voce
«Corretto — P-01» nel CHANGELOG. Ritaggare aggiunge una riga con `ts`; il
riepilogo legge l'ultima classificazione per tentativo con `E.ordinaRighe()`;
l'import scrive i motivi degli scarti. Controllato dalla regia: il commit e il
trailer esistono, il diff tocca solo `site/app.html` e `CHANGELOG.md`, i
territori sono puliti, e dopo la merge le suite danno motore 131 + 1 skip, dati
221, interfaccia 135, specifica 262, come dichiarato. La regia **non** ha
ripetuto il collaudo nel browser: vale quello della sessione, a 375 e 1280 px,
con un file sintetico di tre righe rotte e tre motivi. Il file è rimasto nella
cartella Download dell'autore. I cinque controlli «sotto Node» della sessione
non sono nella suite, perché `tests/` è fuori dal territorio di `ui/*`: il
comportamento nuovo dei tag resta coperto solo dal collaudo di quel giorno.

### P-02 — Claude: le misure su Scaleway, e come si aggiorna il server

**Stato:** **chiuso il 26 settembre 2026**, merge `f452c67`. **Dove:** dal
pulsante della regia, worktree `~/Software/rotta-giusta-p02`, ramo `sessione/p-02`.

```
Sessione P-02. Leggi docs/account-progetto.md, e in
docs/prossime-sessioni.md «Come si usa» e il §5.

Due cose, e nessuna riga di codice del server:
1. Le misure su Scaleway del §19 di account-progetto.md, sulla forma
   decisa nel §2.2. Ogni risorsa che costa si crea solo con il sì
   dell'autore, e i record DNS non si toccano: si leggono, e li mette
   l'autore. Se una misura smentisce una scelta del documento,
   fermati e dillo prima di proseguire.
2. Come si aggiorna il server e come si torna indietro: oggi non è
   scritto da nessuna parte. Scrivilo in account-progetto.md, con
   quello che hai misurato.

I segreti restano sulla macchina, mai nel repo. Non toccare
docs/prossime-sessioni.md. Suite verdi, voce in fondo a [Unreleased],
un commit. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `4a0b185`, merge `f452c67` su `main`, voce «Misurato —
Scaleway» nel CHANGELOG. Le misure stanno in `account-progetto.md` §2.6, come si
aggiorna e si torna indietro nel §2.7 (provato: 1,5 s per aggiornare, 1,1 per
tornare, circa 105 ms senza risposta), i record di `posta.` nel §9.4, il bucket
nel §2.5, quello che manca nel §19, e tre decisioni nuove nel §20. Si è fermata
a chiedere quando una misura ha smentito il costo del §2.2, come il prompt
chiedeva. Controllato dalla regia: il commit esiste, il diff tocca solo
`account-progetto.md` e `CHANGELOG.md`, territori puliti. **La merge ha avuto un
conflitto nel CHANGELOG**, perché P-01 e P-02 avevano aggiunto entrambe una voce
in fondo a `[Unreleased]`: risolto tenendo le due voci, senza una riga tolta,
poi le suite su `main` — motore 131 + 1 skip, dati 221, interfaccia 135,
specifica 262. È il conflitto che `AGENTS.md` prevede; con due sessioni che
chiudono lo stesso giorno succederà ogni volta, e si risolve così.

### P-03 — Claude: i tre prerequisiti del server

**Stato:** **chiuso il 26 settembre 2026**, commit `d12b0ad` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`,
ramo **`main`** — non da un pulsante: tocca `territori.yaml` e `tests/`, che il
`pre-commit` accetta solo da `main`.

```
Sessione P-03, su main. Leggi docs/account-progetto.md §2.5, §2.7 e
§16, il §3-bis di docs/prossime-sessioni.md, e l'esito di P-02 nel
suo §6.

I tre prerequisiti, prima del server vero: server/** nel territorio
di territori.yaml indicato dal §16.2; la suite tests/test_server.mjs,
che avvia nello stesso processo un server che per ora risponde solo
alla salute, che AGENTS.md elenca fra i comandi, e che gira anche con
Node 24 LTS, non solo con la versione del Mac; il backup con il
ripristino provato, dentro la stessa suite. Il database nasce con
PRAGMA user_version, con l'epoca, e con il file delle cancellazioni
fuori dal database, come dice il §2.7: ripristina --prova li
esercita tutti, e R-ACC-20 e R-ACC-24 hanno il loro controllo.
controlla.py passa anche su server/ e fallisce su una chiave di
Scaleway scritta in un file.

Prima il test che fallisce. Non toccare docs/prossime-sessioni.md.
Suite verdi, voce in fondo a [Unreleased], un commit. Chiudi con il
resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `d12b0ad`, voce nel CHANGELOG. `server/**` nel territorio
`motore`; `tests/test_server.mjs`, la quinta suite, con un server che risponde
solo a `GET /v1/salute`; il database con `user_version`, l'epoca e
`secure_delete`; `server/copie.mjs` e `ripristina --prova` in 20 controlli;
R-ACC-20 e R-ACC-24 nella specifica; `controlla.py` su `server/` e contro le
chiavi di Scaleway. Tre cose trovate scrivendo il codice, nel §2.7: l'`id` che si
riusa dopo un ripristino, l'azzeramento da non rifare, il cursore da un
contatore. **R-ACC-24 è coperto a metà**: manca la regola del client nella
contabilità della coda, che va nel pezzo 4b; e il nome per l'epoca lato client
va scelto diverso da `epoca(ts)`, che nel motore esiste già e fa un'altra cosa.
Controllato dalla regia: suite del server 23/23 con Node 25; con la 24 LTS lo
dichiara la sessione, non l'ha rifatto la regia.

### P-04 — ChatGPT: il progetto dell'area 2, Quiz

**Stato:** **chiuso il 26 settembre 2026**, merge `c57ac3e`. **Dove:** app di
ChatGPT, progetto `~/Software/rotta-giusta-ui`, ramo `ui/main`.

```
Sessione P-04. Progetta l'area 2 di docs/prossima-versione.md §5.1,
Quiz, in docs/area-2-progetto.md, sul modello di
docs/area-1-progetto.md. Solo il documento e la voce di CHANGELOG:
niente site/. Comprende il ricablaggio di E.lunghezzaScreening() al
posto di totScreening() — vedi docs/eccezioni-interfaccia.md. Prima
di disegnare una schermata che promette di ricordare qualcosa, rileggi
l'ADR-004: senza account non si salva.

Non toccare docs/prossime-sessioni.md. Un commit con il trailer,
versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `9f397a1`, merge `c57ac3e`: `docs/area-2-progetto.md` e la
sua voce nel CHANGELOG. Cinque intenzioni al posto delle sei modalità, filtri
locali invece che globali, i testi letti con l'ADR-004, e il ricablaggio a
`E.lunghezzaScreening()`. **Ha trovato la dipendenza che blocca P-05**: i test e
la specifica pretendono ancora le sei modalità (`test_modalita_quiz`, R-NAV-04,
R-NAV-05); il §10.1 del progetto dice come vanno allineati senza lasciare `main`
rosso, ed è P-06. Controllato dalla regia: territori puliti, il diff tocca solo
il progetto e il CHANGELOG; secondo conflitto additivo nel CHANGELOG, risolto
tenendo le due voci; suite su `main` invariate (131 + 1 skip, 221, 135, 262).

### P-05 — ChatGPT: la realizzazione dell'area 2

**Stato:** **chiuso il 26 settembre 2026**, merge `ccd98f0`. **Dove:** come P-04.

```
Sessione P-05. Realizza docs/area-2-progetto.md in site/app.html.

Il §10.1 del progetto è ora un contratto che la suite esegue: una
selezioneQuiz(intenzione, conf, fonte) di primo livello e pura, le
porte con data-modo, nessun totScreening. tests/quiz_intenzioni.mjs la
estrae e la esegue sulla banca vera, e tests/pagina-quiz-intenzioni.html
è la pagina di riferimento con cui è stata provata. Se il contratto ti
sta stretto, fermati e dillo nel resoconto: cambiarlo tocca tests/, che
non è del tuo ramo. Non tenere una sesta modalità per far passare un
controllo.

Non toccare docs/prossime-sessioni.md. Quattro suite verdi, collaudo
guardato a 375 e 1280 px, voce in fondo a [Unreleased], un commit con
il trailer, versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `0645970` su `ui/main`: le cinque
intenzioni, i filtri locali, un'istantanea condivisa fra anteprima e avvio, la
simulazione in due fasi, ritorni e focus; il collaudo in
`docs/area-2-collaudo-ux.md`. Controllato dalla regia: territori puliti, il diff
tocca `site/app.html`, il CHANGELOG, `docs/eccezioni-interfaccia.md` e il
collaudo; con la merge provata, le cinque suite danno motore 130 + 2 skip,
server 42, dati 242, interfaccia 277, specifica 312. Il secondo skip è voluto: il
controllo di compatibilità di `totScreening()` si ritira da solo ora che la
pagina chiama `lunghezzaScreening()`. Trovato: `ritmo()` dice «orologio» anche
senza orologio, e diventa P-16.

La prima merge si era fermata sul `pre-commit` e la regia l'aveva annullata;
rifatta dopo `merge=union` e dopo il commit di P-10, si è chiusa da sola. Suite
sullo stato fuso: motore 141 + 2 skip, server 52, dati 242, interfaccia 295,
specifica 344. La regia ha aggiunto la riga vuota che il driver non mette fra le
voci di P-10 e P-05.

### P-06 — Claude: i controlli dei quiz allineati all'area 2

**Stato:** **chiuso il 26 settembre 2026**, commit `af28901` su `main`. **Dove:** Claude
Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano: tocca `tests/` e la
specifica.

```
Sessione P-06, su main. Leggi docs/area-2-progetto.md, soprattutto §6
e §10.1, e R-NAV-04 e R-NAV-05 in docs/specifica.md.

Il progetto sostituisce le sei modalità dei quiz con cinque
intenzioni, e i controlli di oggi pretendono ancora le sei. Allinea
tests/test_interfaccia.py e la specifica come chiede il §10.1: il
controllo riconosce il regime di oggi, a sei ingressi, e quello
progettato, a cinque, e in quest'ultimo esercita le funzioni e i
parametri, non la presenza dei nomi. Non basta togliere l'asserzione
su Batteria. Main resta verde con la pagina di oggi; il regime vecchio
lo toglie la regia quando integra P-05.

Provalo al contrario: una pagina a cinque ingressi che perde
un'intenzione, o ne apre una con i parametri sbagliati, deve
diventare rossa. Non toccare docs/prossime-sessioni.md. Suite verdi,
voce in fondo a [Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `af28901`, voce «Test — P-06» nel CHANGELOG. I controlli
dei quiz riconoscono i due regimi leggendo `MODI`: in quello di oggi, a sei
ingressi, restano quelli di prima e in più si rifiuta l'ibrido; in quello a
cinque, un banco nuovo (`tests/quiz_intenzioni.mjs`) estrae `selezioneQuiz()` e
la esegue sulla banca vera con una spia sul motore, intenzione per intenzione.
Il contratto sta nel §10.1 di `area-2-progetto.md`; R-NAV-04 e R-NAV-05
riscritti, R-NAV-07 nuovo. **Il banco è stato provato contro sé stesso**:
sedici rotture di una pagina di riferimento, e quattro controlli indeboliti uno
per volta, uno dei quali è passato verde e ha fatto nascere la sedicesima
rottura. Non coperti dal banco, e dichiarati nel §9.4 della specifica: «Base e
vela», la gerarchia visiva, i testi, il focus, i ritorni; restano al collaudo.
Controllato dalla regia: cinque suite su `main` — motore 131 + 1 skip, server
23, dati 236, interfaccia 183, specifica 274 —, e la coda toccata solo dalla
regia. Dopo P-05 la regia toglie il regime vecchio: punto 5b della coda.

### P-07 — Claude: uno standard per la sessione e per le password comuni

**Stato:** **chiuso il 26 settembre 2026**, merge `f926819`. **Dove:** worktree
`~/Software/rotta-giusta-p07`, ramo `sessione/p-07`.

```
Sessione P-07. Due righe del §20 di docs/account-progetto.md l'autore
le ha affidate a uno standard: la durata della sessione e l'elenco
delle password comuni. Per ciascuna scegli uno standard riconosciuto,
citato nella sua versione corrente: per la sessione, il livello che
corrisponde a un sito come questo; per l'elenco, una fonte la cui
licenza ne permetta l'uso in un repo MIT, e che cosa pesa. Scrivi la
scelta e il perché nel §5.2, nel §6.2 e nel §20; se serve un
requisito, proponilo nel §17. Se uno standard contraddice qualcosa
già deciso nel documento, fermati e dillo.

Solo docs/account-progetto.md e CHANGELOG.md. Non toccare
docs/prossime-sessioni.md. Suite verdi, voce in fondo a [Unreleased],
un commit. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `cc8b5cb`, merge `f926819`. Lo standard è **NIST SP
800-63B-4** per tutte e due: sessione AAL1, **30 giorni dall'accesso**, senza
rinnovo né scadenza per inattività; elenco delle password comuni di Burnett
(pubblico dominio) dal file di SecLists (MIT), fissato per commit e SHA-256,
tenendo le sole 10.898 voci da 15 caratteri. Proposti R-ACC-25 e R-ACC-26 nel
§17. Ha trovato che il «mai un blocco» del §6.5 contraddice un obbligo dello
standard: **deciso dalla regia**, dentro la delega dell'autore, il limite dei
100 tentativi (§6.5 e §20). Non fatti, e giustamente: lo script che genera
l'elenco e il file, che sono codice del server (pezzo 4a). La licenza di Burnett
poggia su una copia marcata su Internet Archive: l'articolo originale risponde
403, ed è scritto nel §5.2. Controllato dalla regia: territori puliti; conflitti
additivi nel CHANGELOG e nel registro del documento, risolti tenendo le due
voci.

### P-08 — Claude con l'autore: i passi a mano

**Stato:** **chiuso il 26 settembre 2026**, merge `1760df9`. **Dove:** worktree
`~/Software/rotta-giusta-p08`, ramo `sessione/p-08`.

```
Sessione P-08: accompagni l'autore nei passi che deve fare a mano per
gli account. Ha chiesto molto aiuto: un passo alla volta, spiegando
che cosa fa e perché, aspettando che dica «fatto», e verificando tu
dove si può — dig per il DNS, la console di Scaleway in lettura.

L'elenco è il §4 di docs/prossime-sessioni.md; il perché di ogni passo
sta nei punti di docs/account-progetto.md e dell'ADR-003 a cui
rimanda. In questa sessione: i record DNS di posta.rottagiusta.it su
IONOS (§9.4); che cosa tenere di quello che P-02 ha lasciato sul Mac e
su Scaleway; gli adempimenti dell'ADR-003 — l'accordo con Scaleway, il
registro dei trattamenti, un contatto del titolare, come ci si accorge
di una violazione. La macchina di produzione e la chiave del bucket
vengono con la messa in esercizio: se l'autore vuole creare subito la
STARDUST1-S per non trovarla esaurita, gli spieghi il costo e decide
lui.

Non inserisci credenziali, non accetti condizioni e non firmi niente
al suo posto. I documenti con i suoi dati personali non entrano nel
repo, e strumenti/controlla.py lo impedisce: nel repo si scrive solo
che cosa è fatto, quando, e dove sta, in docs/account-progetto.md nei
punti a cui appartiene. Non toccare docs/prossime-sessioni.md. Un
commit, e chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `76d8e5c`, merge `1760df9`. Fatti con l'autore: i quattro
record di `posta.` su IONOS, verificati con `dig` e «Verified» su Scaleway;
`privacy@rottagiusta.it`, provato; la chiave SSH delle prove tolta da Scaleway e
dal Mac, il worktree di P-02 rimosso; il DPA di Scaleway verificato come parte
del contratto. Il nuovo §15.4 porta lo stato degli adempimenti e sei punti
aperti per l'autore (§4 qui sopra). **Ha corretto una deduzione del progetto**:
sull'apice non c'era nessuna casella di posta, quindi «rompere la posta
dell'autore» non era un rischio vero; `posta.` resta la scelta giusta (§9.4). Ha
rispettato i limiti: due cancellazioni di credenziali fermate dai permessi le ha
fatte l'autore, non sono state aggirate. La STARDUST1-S non è creata: l'autore
la crea alla messa in esercizio. Per il server: gli allarmi al titolare
(accessi falliti oltre soglia, una copia con meno righe) vanno nel pezzo 4c.
Controllato dalla regia: territori puliti, conflitti additivi risolti, cinque
suite verdi su `main` dopo le tre merge.

### P-09 — Claude: il server, pezzo 1 — l'account

**Stato:** **chiuso il 26 settembre 2026**, commit `b6ce503` su `main`. **Dove:**
Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano.

```
Sessione P-09, su main. Leggi docs/account-progetto.md per intero —
soprattutto §3, §5, §6, §7.1 e §9, e il §20 dove tutte le decisioni
sono prese — e gli esiti di P-03 e P-07 nel §6 di
docs/prossime-sessioni.md.

Il primo pezzo del server: l'account. Le tabelle che servono, la
registrazione e l'accesso con Argon2id e i parametri del §20, la
password di almeno 15 caratteri contro l'elenco delle password comuni
del §5.2 — lo script che lo genera dalla fonte in strumenti/, il file
in server/, la dichiarazione nel README con la nota MIT di SecLists —,
la sessione del §6 a 30 giorni, i limiti del §6.5 con i 100 tentativi,
il §5.3 che non dice chi è iscritto, e la verifica dell'email del §9
con un fornitore finto nella suite. Le righe e la sincronia no: sono il
pezzo dopo. I requisiti del §17 che questo pezzo tocca entrano nella
specifica con il loro controllo in test_server.mjs.

Prima il test che fallisce, uno per requisito. Se il pezzo è troppo per
un commit, fermati a un confine pulito e dillo nel resoconto. La suite
del server gira anche con Node 24 LTS. Non toccare
docs/prossime-sessioni.md. Suite verdi, voce in fondo a [Unreleased],
un commit. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `b6ce503`, voce nel CHANGELOG. Le rotte del §7.1 dalla
registrazione al cambio della password; Argon2id con i parametri del §20; la
sessione `__Host-` di 30 giorni; i gettoni monouso; i limiti del §6.5 con i 100
tentativi, e il conto dei fallimenti **nel database**; gli account non
confermati cancellati al settimo giorno; lo schema 2 con una migrazione
additiva; l'elenco delle password comuni generato da `strumenti/password_comuni.py`
e dichiarato nel README. Nove requisiti del §9.9 con il loro test, scritti prima
e provati al contrario su 18 rotture. **Si è fermata a un confine pulito**: il
cambio d'indirizzo, il profilo, l'azzeramento e `DELETE /v1/account` vanno con i
pezzi dopo, il fornitore di Scaleway è scritto e non misurato. Cinque cose
trovate, tutte scritte nei §5.3, §6.5 e §9.3; la più importante torna
all'autore (§4): **la registrazione dice chi è iscritto**. E una, la seconda,
vale per tutto il progetto: il conto tenuto in memoria lasciava la suite verde
solo perché nessun test riavviava il server. Controllato dalla regia: cinque
suite su `main` — motore 131 + 1 skip, server 42, dati 242, interfaccia 183,
specifica 310.

### P-10 — Claude: il server, pezzo 2 — le righe e la sincronia

**Stato:** **chiuso il 26 settembre 2026**, commit `c5dc396` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo
**`main`**, a mano.

```
Sessione P-10, su main. Leggi docs/account-progetto.md — soprattutto
§1, §2.3, §2.7, §4, §7.2, §8 e §16.1 — e gli esiti di P-03 e P-09 nel
§6 di docs/prossime-sessioni.md.

Il secondo pezzo del server: le righe. L'API del §7.2 sopra
aggiungiRighe e righeDopo, che esistono già in server/db.mjs, con
validaRiga() del motore; il cursore, l'epoca in ogni risposta, la
generazione e l'azzeramento con il suo 409 (§8.4). E la metà che sta
nel motore (§16.1): la contabilità della coda — quali righe inviare,
che cosa togliere dopo una risposta, il 409, e l'epoca che cambia —,
logica pura in site/engine.js con i suoi test, che chiude la metà
client di R-ACC-24. Il nome per l'epoca del database va scelto diverso
da epoca(ts), che nel motore esiste già e fa un'altra cosa. Il
cambio d'indirizzo, il profilo e la cancellazione no: sono il pezzo
dopo.

Prima il test che fallisce, uno per requisito, e un test che riavvia il
server dove lo stato potrebbe vivere in memoria. Se il pezzo è troppo
per un commit, fermati a un confine pulito e dillo. La suite del server
gira anche con Node 24 LTS. Non toccare docs/prossime-sessioni.md.
Suite verdi, voce in fondo a [Unreleased], un commit. Chiudi con il
resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `c5dc396`, voce nel CHANGELOG. Il §7.2 in
`server/righe.mjs`: invio con `validaRiga()` e la banca accanto, lettura a pagine
di 5.000, `GET /v1/esporta` che `importa()` ricarica, `POST /v1/azzera` con la
password e il file delle cancellazioni; epoca e generazione in ogni risposta, e
il `409` che non scrive niente. Nel motore la contabilità della coda — sei
funzioni, con l'epoca del database che si chiama `epocaDb` —, e con lei **la
metà client di R-ACC-24 è chiusa**. Otto requisiti nel §9.9 con il loro test,
scritti prima e provati al contrario su 13 rotture. Trovato, e scritto sotto il
§7.2: `ultima_seq` non è un cursore (R-ACC-31); il primo `413` chiudeva la
connessione; e **un test a due dispositivi lasciava passare un client che
ignorava l'epoca** — ora sono tre. Rimandati a P-11: cambio d'indirizzo,
profilo, `DELETE /v1/account` e i punteggi dei Segnali nell'export. Controllato
dalla regia: cinque suite su `main` — motore 142 + 1 skip, server 52, dati 242,
interfaccia 201, specifica 344.

### P-11 — Claude: il server, pezzo 3 — quello che chiude le sue rotte

**Stato:** **chiuso il 26 settembre 2026**, commit `cd490ac` su `main`. **Dove:** Claude
Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano.

```
Sessione P-11, su main. Leggi docs/account-progetto.md — soprattutto
§5.3, §7.1, §9.3, §13, §14 e §15 — e gli esiti di P-09 e P-10 nel §6
di docs/prossime-sessioni.md.

Il terzo pezzo del server, che chiude le sue rotte:
- «email già registrata», deciso dall'autore il 26 settembre (§5.3):
  409 senza sessione e senza mail, e R-ACC-30 con il suo test;
- il cambio d'indirizzo e il profilo, con la data d'esame
  dell'onboarding (§13), e i punteggi dei Segnali nell'export (§13.2),
  che P-10 ha lasciato fuori;
- DELETE /v1/account, che cancella davvero, e i due anni di
  inattività con l'avviso prima (§14), passando dal file delle
  cancellazioni del §2.7;
- gli allarmi al titolare del §15.4 — accessi falliti oltre soglia,
  una copia con meno righe, una mail rifiutata —, letti dalla tabella
  registro, e il conto delle 300 mail del §9.3: un avviso, mai un
  blocco.

Prima il test che fallisce, uno per requisito, e un test che riavvia
il server dove lo stato potrebbe vivere in memoria. Se è troppo per un
commit, fermati a un confine pulito e dillo. La suite del server gira
anche con Node 24 LTS. Non toccare docs/prossime-sessioni.md. Suite
verdi, voce in fondo a [Unreleased], un commit. Chiudi con il
resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `cd490ac`, voce nel CHANGELOG. Tutte le rotte del §7.1:
«email già registrata» con `409`, senza sessione né mail (R-ACC-30); il cambio
d'indirizzo con una rotta in più, `POST /v1/email/conferma`, e l'avviso al
vecchio indirizzo (R-ACC-34); il profilo con la data d'esame e i punteggi dei
Segnali, anche nell'export (R-ACC-35); `DELETE /v1/account` (R-ACC-19); i due
anni con l'avviso (R-ACC-36); gli allarmi al titolare (R-ACC-37) e il conto
delle 300 mail (R-ACC-38). Schema 3, additivo. **Trovato il difetto più serio
del server finora: una cancellazione non cancellava davvero** — email e
risposte restavano leggibili nel `-wal` anche con `secure_delete`, e solo
`wal_checkpoint(TRUNCATE)` le toglie; valeva anche per le cancellazioni al
settimo giorno di P-09 (§14.4). Per P-15: `RG_TITOLARE` nell'ambiente della
macchina, altrimenti gli allarmi restano nel registro, e `server/copia.mjs`
che scrive il suo esito nel registro. Una decisione per l'autore, nel §4: la
soglia degli allarmi. Controllato dalla regia: server 58, motore 141 + 2 skip,
dati 242, interfaccia 295, specifica 370, `ripristina --prova` 20 su 20.

### P-12 — Claude: chiudere il regime vecchio dei controlli dei quiz

**Stato:** **chiuso il 30 settembre 2026**, commit `fd67e7d` su `main`, lanciato dalla regia (punto 8). Prima era: pronto: P-11 è chiuso, e P-05 è fuso. Il README ha già le cinque intenzioni (P-26); restano le righe del §5 della specifica. **Dove:**
Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-12, su main. P-05 ha realizzato l'area 2 e la regia l'ha
fusa: leggi i suoi esiti e quello di P-06 nel §6 di
docs/prossime-sessioni.md, e il §10.1 di docs/area-2-progetto.md.

Chiudi il regime vecchio, come P-06 ha lasciato scritto: togli
MODI_SEI e il ramo a sei ingressi da tests/test_interfaccia.py, così
la pagina a cinque intenzioni è l'unica che passa, e decidi che cosa
resta di tests/pagina-quiz-intenzioni.html. Aggiorna il §5 della
specifica, che descrive ancora Batteria e il selettore globale, e ogni
altro punto che nomina le sei modalità. Provalo al contrario: la
pagina di prima, a sei ingressi, ora dev'essere rossa.

Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `fd67e7d`, voce nel CHANGELOG. I quiz hanno un regime solo:
tolti `MODI_SEI`, il ramo a sei ingressi e `regime_quiz()`; il banco gira su
qualunque pagina, pretende le cinque intenzioni in `MODI`, e la pagina vera fa
tante verifiche quante quella di riferimento, gruppo per gruppo. Provato al
contrario con `RG_PAGINA` sulla pagina di `ccd98f0^1`: prima passava i controlli
dei quiz con 5 verifiche e zero rossi, ora ha 7 rossi, ognuno col suo difetto.
La pagina di riferimento resta per le 16 rotture. Specifica §2.5, §5.3, §5.4,
§7.2, R-NAV-04/05/07, «Un regime solo per i quiz» nel §9.4; nota di chiusura
nel §10.1 dell'area 2. **Trovato:** del selettore globale «solo mai fatte»
resta il codice ma non l'interruttore — `S.prep` è sempre falso, e
`dipingiPrep()`, `quotaPrep()`, `#c-prep`, i rami «`S.prep ?`» e il CSS `.prep`
sono codice morto —; va a P-52. Controllato dalla regia: motore 185/187, server
60/60, dati 242, specifica 758, guardiano verde, interfaccia 1.873 in 189 s.

### P-13 — ChatGPT: il progetto del client degli account

**Stato:** **chiuso il 26 settembre 2026**, merge `f875e0c`. **Dove:** app di ChatGPT,
progetto `~/Software/rotta-giusta-ui`, ramo `ui/main`.

```
Sessione P-13. Progetta il client degli account in
docs/account-client-progetto.md, sul modello di
docs/area-1-progetto.md: la registrazione alla fine di un'attività,
l'accesso e l'uscita, «email già registrata», la verifica dell'email,
il passaggio di chi ha già un archivio nel browser, la conversione di
un file esportato, l'onboarding con la data facoltativa, e il sito
senza account che non conserva niente.

Le fonti: l'ADR-004; docs/account-progetto.md dal §5 al §13 — il
server c'è già ed è testato, qui si consuma, non si riprogetta —; il
§1 di docs/prossime-sessioni.md, con i testi di site/ che diventano
falsi e le cose che la pagina deve fare; i requisiti R-ACC nel §9.9
della specifica. La contabilità della coda sta nel motore: la pagina
la chiama, non la rifà. Dove un comportamento non ha un controllo,
scrivi nel documento quale serve: lo aggiunge Claude su main.

Solo il documento e la voce di CHANGELOG: niente site/. Non toccare
docs/prossime-sessioni.md. Un commit con il trailer, versione non
toccata. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `3aa4e9e`, `docs/account-client-progetto.md` e la sua voce.
Flussi, testi, stati, i contratti con il motore, e **diciotto gruppi di
controlli, C-01…C-18, che chiede a Claude di scrivere su `main` prima della
realizzazione, in un browser vero** (§12): il resoconto non lo diceva, la regia
l'ha letto nel documento. Più due contratti del motore da risolvere prima del
codice. Scritto sulla base di prima di P-11: il `202` della registrazione e le
rotte mancanti sono descritti com'erano. Da qui P-28 (i contratti, e il
progetto riallineato a P-11) e P-29 (la prova nel browser), prima di P-18.
Controllato dalla regia: territori puliti, il diff tocca solo il progetto e il
CHANGELOG, merge chiusa da sola con `merge=union`.

### P-14 — ChatGPT: il progetto dell'area 3, il ciclo che si chiude

**Stato:** **chiuso il 26 settembre 2026**, merge `adf84a0`. **Dove:** come P-13.

```
Sessione P-14. Progetta l'area 3 di docs/prossima-versione.md §5.1, il
ciclo che si chiude — riepilogo, revisione, «riprova questi N» —, in
docs/area-3-progetto.md, sul modello di docs/area-1-progetto.md e
docs/area-2-progetto.md. erroriSessione() è già nel motore, ed è
dichiarata orfana in docs/eccezioni-interfaccia.md fino a questa area.
Rileggi l'ADR-004: senza account la revisione vale per la pagina
aperta. Se il progetto chiede di cambiare test o specifica, scrivi la
dipendenza come fa il §10.1 dell'area 2.

Solo il documento e la voce di CHANGELOG: niente site/. Non toccare
docs/prossime-sessioni.md. Un commit con il trailer, versione non
toccata. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `3bcc4b7`, `docs/area-3-progetto.md` e la sua voce.
Riepilogo, revisione e «riprova questi N», con testi, stati, contratti e
accettazione. **Ha trovato un difetto vivo del motore**, e la regia l'ha
riprodotto: una pausa di più di 20 minuti dentro la stessa attività registrata
la spezza in due, ed `erroriSessione()` restituisce un errore su due
dichiarando il confine registrato. Diventa P-30. Le dipendenze del §10.1 —
controlli in due regimi e specifica — diventano P-31, e il contrasto con il
§4.1 del progetto del client entra in P-28. Controllato dalla regia: territori
puliti, il diff tocca il progetto e il CHANGELOG, merge chiusa da sola.

### P-15 — Claude con l'autore: la messa in esercizio su Scaleway

**Stato:** **chiuso il 1° ottobre 2026**, commit `4d530e6` su `main`, in una sessione di Claude Code aperta dall'autore. Il tag `v0.28.0` contiene il server, senza R-ACC-49 (P-43): il prompt lo dice. **Dove:** Claude Code, `~/Software/rotta-giusta`,
ramo **`main`**, a mano: gli strumenti della macchina stanno nel repo. È una
sessione che si fa **insieme**, come P-08.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-15: la messa in esercizio del server su Scaleway, insieme
all'autore. Lui agisce nei pannelli e con le chiavi; tu spieghi un
passo alla volta, prepari, aspetti che dica «fatto», e verifichi.
Leggi docs/account-progetto.md §2 per intero, §9.4, §15.4 e §19, e gli
esiti di P-02, P-08, P-09, P-10 e P-11 nel §6 di
docs/prossime-sessioni.md.

Nell'ordine: la STARDUST1-S a pl-waw-2 con una chiave SSH nuova; la
macchina come dice il §2.7 — utente, unità di systemd, Node LTS,
cartelle, rg-aggiorna e rg-torna —; il gruppo di sicurezza guardato
prima di aprire la 443; il record di api. su IONOS e il certificato;
la chiave di Transactional Email e quella di sola scrittura sul
bucket, messe dall'autore sulla macchina, e RG_TITOLARE nell'ambiente,
senza il quale gli allarmi restano nel registro; le copie due volte al
giorno verso nl-ams con server/copia.mjs, che scrive il suo esito nel
registro; il server avviato da un tag pubblicato. Poi le misure
che il §19 lascia a questo giorno: il sorgente di una mail vera, una
copia arrivata a nl-ams e ripristinata, il riavvio dopo un
aggiornamento del kernel, Argon2id sulla macchina vera.

Il tag da avviare è v0.28.0, l'unico pubblicato. Ha il server di
prima di P-43 — gli manca R-ACC-49, il Retry-After esposto dal CORS — e
un motore più vecchio di quello su main: per mettere in esercizio la
macchina basta, perché nessuna pagina la chiama, e al traguardo
rg-aggiorna la porta al tag nuovo. Scrivilo nel resoconto. Se serve
un altro tag, fermati: il rilascio lo fa la regia. Il
server in esercizio non riceve ancora nessuno, perché la pagina non lo
chiama fino alla versione con gli account. Non inserisci credenziali e
non accetti condizioni al posto dell'autore; nessun segreto nel repo.
Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `4d530e6` — un commit solo: la sessione ha corretto con
`--amend` il suo `3771d33` per aggiungere il riavvio, e su quello non si
appoggiava niente —, voce nel CHANGELOG, §2.8 nuovo e §19 di
`account-progetto.md`. **Il server è in esercizio**: STARDUST1-S `rg-api` a
`pl-waw-2` con una chiave SSH nuova; la macchina come il §2.7, con gli
strumenti in `strumenti/macchina/`; il gruppo di sicurezza chiuso prima di
aprire la 443; `api.` su IONOS con un certificato Let's Encrypt da Caddy; due
applicazioni IAM con policy minime e le loro chiavi messe sulla macchina
dall'autore; `RG_TITOLARE`; le copie due volte al giorno verso `nl-ams`; il
server avviato da `v0.28.0`; il riavvio automatico dopo un kernel di sicurezza
alle 03:30 UTC, deciso dall'autore nella sessione (§20). **Le misure del §19**:
una mail vera con i link intatti e DKIM/SPF/DMARC che passano, una copia
scaricata da `nl-ams` e ripristinata, un riavvio dopo il kernel in 32,5 s con
tutto ripartito, Argon2id 148 ms di mediana. **Non fatto**: le regole IPv6 da
fuori, le istantanee del disco, un ripristino con righe da confrontare.
**Trovato**: il gruppo di sicurezza creato dalla console era tutto aperto; il
server di `v0.28.0` avviato dal collegamento `/srv/rg/attuale` usciva con 0
senza log — `server.mjs` su `main` corretto con un test rosso prima, e l'unità
risolve il collegamento —; il kernel trattenuto dagli aggiornamenti graduali;
Ubuntu che non riavvia da solo (§2.8). **Per la coda**: il primo tag dopo
`v0.28.0` porta R-ACC-49 e la correzione del modulo principale, e si installa
con `rg-aggiorna <tag> <commit>`; un cambio a `strumenti/macchina/` va portato
a mano sulla macchina, perché `main` non si pusha. Controllato dalla regia:
motore 193/197, server **62/62**, dati 242, specifica 784, guardiano verde,
interfaccia 2.168; `https://api.rottagiusta.it/v1/salute` risponde 200 con
`versione 0.28.0`, schema 3 e un'epoca. La regia **non** è entrata nella
macchina.

### P-16 — Claude: `ritmo()` dice «orologio» anche senza orologio

**Stato:** **chiuso il 30 settembre 2026**, commit `be44fe6` su `main`, lanciato dalla regia (punto 8). Prima era: pronto: P-30 è chiuso, e ha lasciato un test che P-16 deve tenere verde. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** il resoconto
di P-05.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-16, su main. Il collaudo di P-05 ha trovato che E.ritmo()
può restituire affidabile: true e fonte: 'orologio' su trenta righe
con sim_uid e ms ma senza ts, perché sessioni() ripiega sulla somma
dei tempi quando non può misurare l'intervallo fra prima e ultima
risposta: docs/area-2-collaudo-ux.md, «Trovato e contatto con la
regia». Il Quiz se ne difende passando solo righe con ts; gli altri
chiamanti no.

Prima elenca i chiamanti di ritmo(), di sessioni() e di stimaImpegno(),
e scrivi che cosa cambia per ciascuno (AGENTS.md). Poi un test che
fallisce e riproduce il caso, e la correzione nel motore, così che
nessun chiamante debba difendersene da sé. R-TEMPO-05 e R-TEMPO-07
nella specifica restano veri, o si correggono dicendo perché. Il test
di P-30 «sessioni: il confine per pausa resta quello di prima, e
ritmo lo usa» resta verde.

Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `be44fe6`, voce nel CHANGELOG. Elencati prima i chiamanti di
`ritmo()`, `sessioni()` e `stimaImpegno()`. Nel motore: la `durata` di una
sessione senza orologio è `null`, non `ms`; `ritmo()` misura solo le sessioni
che l'orologio misura e dice quante in `misurate`; `MIN_MISURATE` si confronta
con le risposte misurate. Quattro test scritti prima, cinque rotture rosse; i
test di P-30 e P-33 restano verdi. `ritmo()` entra nella tabella delle soglie
del §4.3; nuovi R-TEMPO-09…12. **Trovato:** una seconda metà del difetto —
anche con l'orologio, `affidabile` contava le risposte viste e non le misurate,
e il Percorso, che non filtrava, era esposto; R-TEMPO-05 era falso sulle righe
senza data e il suo controllo non lo vedeva: ora è vero col testo di prima. Il
filtro sulle date prima di `E.ritmo()` nell'anteprima dei Quiz è ora superfluo:
va a P-52. Controllato dalla regia: motore 189/191, server 60/60, dati 242,
specifica 774, guardiano verde, interfaccia 1.873 in 188 s.

### P-17 — Claude: l'ultimo tag di una risposta, nel motore

**Stato:** **chiuso il 30 settembre 2026**, commit `059d717` su `main`, lanciato dalla regia (punto 8). Prima era: pronto quando la cartella principale è libera. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** l'esito di
P-01, che lo lasciava scritto come difetto di copertura.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-17, su main. P-01 ha messo in site/app.html una funzione,
tagPerTentativo(), che sceglie l'ultima classificazione N/L/C di ogni
tentativo con E.ordinaRighe(). È una regola sulle righe dell'archivio,
vive nella pagina, e nessun test la esercita: l'esito di P-01 nel §6
di docs/prossime-sessioni.md lo dice.

Portala nel motore come funzione pura, con i suoi test scritti prima:
tag storici senza data, date miste UTC e offset locale, lo stesso
istante, un ritag. La pagina non si tocca: la nuova funzione entra fra
gli orfani dichiarati in docs/eccezioni-interfaccia.md, con l'area che
la ricablerà. Quella riga è un punto della coda, non un ricordo.

Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `059d717`, voce nel CHANGELOG. `E.tagPerTentativo(righe)`
nel motore, con lo stesso nome della funzione della pagina: vale l'ultima riga
`_t:'g'` nell'ordine di `ordinaRighe()`, con le date confrontate come istanti e
i tag storici senza data prima di ogni tag datato. Sei test scritti prima, fra
cui il confronto con la copia della pagina su cinque archivi, che si ritira da
solo quando la copia esce; otto rotture rosse. Fra gli orfani dichiarati, con
«P-52, o la prossima penna su app.html»; R-ARCH-13 e 14. **Trovato:** una
differenza voluta — nel motore una riga di tag che `validaRiga()` rifiuterebbe
non decide niente, nella copia della pagina sì —; oggi non si vede, perché
import e server quelle righe le scartano. Controllato dalla regia: motore
195/197, server 60/60, dati 242, specifica 782, guardiano verde, interfaccia
1.876 in 188 s.

### P-28 — Claude: i contratti del motore che il client chiede

**Stato:** **chiuso il 26 settembre 2026**, commit `9bced09` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo
**`main`**, a mano. **Nasce da:** P-13, §12 di `docs/account-client-progetto.md`,
«Contatti da risolvere su main prima del codice che ne dipende».

```
Sessione P-28, su main. Leggi il §9 e il §12 di
docs/account-client-progetto.md, il §16.1 di docs/account-progetto.md,
e gli esiti di P-10, P-11 e P-13 nel §6 di docs/prossime-sessioni.md.

P-13 chiede al motore quello che la pagina non deve calcolare da sé:
un risultato che riepiloghi un trasferimento su più lotti — uid già
confermati, scarti locali e del server, ritenti —, e uno che descriva
le righe che non si possono inviare entro il limite. Prima guarda se
le sei funzioni della coda di P-10 bastano già: se sì, scrivilo nel
§9 del progetto del client con l'esempio d'uso, e non aggiungere
niente. Se no, le funzioni nuove con i loro test scritti prima, fra
gli orfani dichiarati finché P-18 non le chiama.

Il progetto del client è stato scritto prima di P-11: dove il suo §1 o
il §9 descrivono il server com'era — il 202 della registrazione, le
rotte che mancavano —, correggili con quello che P-11 ha fatto,
dicendo che cosa è cambiato. E il suo §4.1 sulla simulazione
consegnata senza risposte, che P-14 ha trovato in contrasto con il
§4.1 di docs/area-3-progetto.md (il suo §10.1 dice come). Non
ridisegnare niente del client.

Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `9bced09`, voce nel CHANGELOG. Le sei funzioni di P-10 non
bastavano, e la sessione l'ha misurato: dopo un `409` davano per salvate righe
che non lo erano. Quattro funzioni nuove — `nuovoTrasferimento`,
`registraEsito`, `riepilogoTrasferimento`, `nonInviabili` —, fra gli orfani
fino a P-18; `lottoDaInviare` non si ferma più su una riga troppo grande in
testa alla coda. R-ACC-39 e 40. Il progetto del client riallineato a P-11, con
un nuovo §9.3 e il §4.1 allineato all'area 3. Per P-29: lo stato «da
verificare» apre una corsa fra schede che C-06, C-11 e C-15 devono esercitare.
Controllato dalla regia: motore 155 + 2 skip, server 59, dati 242, interfaccia
307, specifica 402.

### P-29 — Claude: la prova nel browser, per i controlli del client

**Stato:** **chiuso il 26 settembre 2026**, commit `194aafe` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`,
ramo **`main`**, a mano. **Nasce da:** P-13, §12 di
`docs/account-client-progetto.md`.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-29, su main. Il §12 di docs/account-client-progetto.md
chiede diciotto gruppi di controlli, C-01…C-18, che guardano la pagina
vera: storage, rete, cookie, due schede, offline. La suite oggi non
guida nessun browser, e il repo non ha dipendenze.

Prima una misura, poi il codice. Un tentativo fermato di P-34 ha già
guidato Chrome headless senza dipendenze, con il protocollo di Chrome e
l'HTTP di Node: è in
~/Software/rotta-giusta-quarantena/p34-2026-09-26/tests/test_bozza_carteggio.mjs,
non verificato. Misura le strade per guidare un browser vero dalla suite — per esempio Chrome headless attraverso il
suo protocollo con il WebSocket che Node ha già — e scrivi nel §12
del progetto quale regge, con che cosa costa e che cosa non copre. Se
nessuna regge senza una dipendenza nuova, fermati e dillo nel
resoconto: aggiungerne una è una decisione dell'autore.

Poi il banco, con il meccanismo di P-06: i controlli riconoscono se la
pagina ha il client degli account o no, main resta verde con la pagina
di oggi, e il regime nuovo si esercita su una pagina di riferimento
finché P-18 non c'è. Comincia da C-01, C-02 e C-05, e prova ognuno al
contrario; gli altri entrano quando il banco regge, in questa
sessione o in una dopo — dillo nel resoconto. R-ACC dal banco nel §9.9
della specifica. Lo stato «da verificare» di P-28 apre una corsa fra
schede (§9.3 del progetto del client, ultimo paragrafo): C-06, C-11 e
C-15 la esercitano.

Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `194aafe`, voce nel CHANGELOG. La misura prima: una strada sola
regge senza dipendenze, Chrome headless con il suo protocollo su una pipe, che
legge da fuori cookie, IndexedDB, localStorage, sessionStorage e Cache Storage,
fa l'offline, il service worker e due schede. Il banco: `tests/browser.mjs`
pilota Chrome, `tests/client_account.mjs` serve il sito e avvia il server vero
sulla porta 8620; regime riconosciuto da `indirizzoApi()`, come P-06; C-01 in
parte, C-02 e C-05; ventitré rotture rosse e il banco provato contro sé stesso.
R-ACC-01, 02, 09 coperti; R-ACC-41 e 42 nuovi. Trovato: l'offline emulato vale
per la scheda e non per il service worker; il cookie `__Host-` va e torna fra
due porte di localhost in Chrome. **La suite dell'interfaccia ora vuole Chrome e
la porta 8620 libera, e dura circa un minuto.** **Verificato dalla regia: il
banco è instabile** — quattro giri sullo stesso albero, due rossi su controlli
diversi della pagina di riferimento, due verdi —, e diventa P-38, prima di P-18.
Il resto dei controlli è P-39. Per l'autore, nel §4: il tempo della suite, e
Safari.

### P-18 — ChatGPT: la realizzazione del client degli account

**Stato:** **chiuso il 29 settembre 2026**, merge `b50edec`. **Dove:**
app di ChatGPT, progetto `~/Software/rotta-giusta-ui`, ramo `ui/main`.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main. Se sei un altro agente o sei in un'altra cartella,
fermati e dillo, senza scrivere niente.

Sessione P-18. Realizza docs/account-client-progetto.md in
site/app.html e site/index.html. Prima leggi gli esiti di P-11, P-28 e
P-29 nel §6 di docs/prossime-sessioni.md: il server ha le rotte che il
progetto dava per mancanti, e i controlli del §12 ora esistono e
girano. I testi del §1 di docs/prossime-sessioni.md cambiano in questa
stessa sessione, tutti — la privacy compresa, che poi passa
dall'autore.

La contabilità della coda è nel motore: la pagina la chiama, non la
rifà. Se la funzione di P-17 esiste, sostituisce tagPerTentativo().
Il contratto del banco è cresciuto con P-39 — gli agganci delle
attività, le porte e i testi dell'account, aria-modal, l'archivio
rg-account-<chiave> — ed è nel §12, «Il contratto»: la pagina lo
rispetta. I due difetti che P-39 ha trovato costruendo il client minimo
— la richiesta che parte con il cookie di un altro account, la
registrazione persa che lascia il cookie — valgono anche per te.
Altri controlli (P-43) arrivano su main mentre lavori: quelli che
trovi alla merge li deve passare anche la pagina. La suite dell'interfaccia vuole
Chrome, la porta 8620 e tre porte libere, e dura circa un minuto: se nel tuo
ambiente non gira, fermati e dillo, non saltarla.
Se un contratto o un controllo ti sta stretto, fermati e dillo: cambiarlo
tocca main.

Non toccare docs/prossime-sessioni.md. Tutte le suite verdi, i
controlli del §12 compresi, collaudo guardato a 375 e 1280 px e in un
Safari vero se c'è, voce in fondo a [Unreleased], un commit con il
trailer, versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `abbd564`, merge `b50edec`. Il client degli account in
`site/app.html`, i testi dei due stati in `index.html` e `privacy.html`, la
contabilità della coda chiamata dal motore. I due difetti che P-39 aveva
trovato — la richiesta con il cookie di un altro account, la registrazione con
la risposta persa — hanno i loro controlli nella pagina. Collaudo a 375 e 1280
px in Chrome, e il dialogo di accesso in un Safari vero. Non fatto:
`tagPerTentativo()` resta, perché P-17 non c'è ancora. **La privacy è una bozza
da completare e verificare dall'autore prima del rilascio** (§15.4 di
`account-progetto.md`). Controllato dalla regia: territori puliti, merge chiusa
da sola; **la pagina vera passa i diciotto gruppi di P-43**, 1.094 verifiche
dell'interfaccia in due giri di fila, circa 115 s l'uno, e le altre suite
invariate. La regia non ha rifatto il collaudo nel browser.

### P-30 — Claude: un'attività registrata resta intera, anche dopo una pausa

**Stato:** **chiuso il 26 settembre 2026**, commit `bec716a` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a
mano. **Nasce da:** P-14, §10.1 di `docs/area-3-progetto.md`.

```
Sessione P-30, su main. Il progetto dell'area 3 ha trovato un difetto
del motore, e la regia l'ha riprodotto: tre risposte con lo stesso
sim_uid, la terza dopo 21 minuti, due sbagliate. sessioni() le spezza
in due gruppi con lo stesso id, ed erroriSessione() restituisce un
errore su due dichiarando fonte 'sim_uid' — il confine registrato,
proprio mentre lo taglia. I cinque test di erroriSessione() passano
perché nessuno esercita una pausa: il conteggio resta coerente con la
lista sbagliata. Il caso esatto è nel §10.1 di
docs/area-3-progetto.md.

Prima elenca i chiamanti di sessioni() ed erroriSessione() — ritmo()
compreso — e scrivi che cosa cambia per ciascuno (AGENTS.md). Poi il
test che fallisce, e il contratto del §7.1 del progetto: l'attività
registrata intera anche oltre la pausa, la sessione ricostruita
dichiarata, l'isolamento fra attività, un id ambiguo rilevato. Il
raggruppamento che ritmo() usa non cambia in silenzio; il test del
quesito ripetuto resta. Se il contratto finale differisce dal §7.1,
correggi il §7.1 nello stesso commit.

Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `bec716a`, voce nel CHANGELOG. `sessioni()` ha due confini
scelti per nome: `'pausa'`, il predefinito, che non cambia e che `ritmo()`
continua a usare — un test lo pretende —; e `'attivita'`, che tiene insieme
tutte le righe di un `sim_uid` anche oltre una pausa. `erroriSessione()` usa
sempre il secondo; un id ambiguo restituisce `ambigua` con i motivi, i quesiti
che la banca non ha finiscono in `mancanti`. Sette test, cinque rossi per la
ragione misurata; quindici rotture, tutte rosse. Specifica §4.4, R-FLU-05…09,
R-TEMPO-08; il §7.1 di `area-3-progetto.md` riscritto sul contratto consegnato.
**Trovato, e vivo nel prodotto pubblicato**: nella pagina l'elenco delle
sessioni, la revisione e l'ultima attività del Percorso mostrano un'attività
con una pausa in due righe con lo stesso id, che aprono entrambe la metà più
recente. Letto nel codice, non guidato nel browser; va a P-19. Controllato dalla
regia: cinque suite su `main` — motore 148 + 2 skip, server 58, dati 242,
interfaccia 295, specifica 394 —, e il caso del §10.1 ora dà 2 errori su 2.

### P-31 — Claude: i controlli del ciclo, allineati all'area 3

**Stato:** **chiuso il 26 settembre 2026**, commit `efcf385` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`,
ramo **`main`**, a mano. **Nasce da:** P-14, §10.1 di
`docs/area-3-progetto.md` — è per l'area 3 quello che P-06 è stato per l'area 2.

```
Sessione P-31, su main. Leggi il §7 e il §10.1 di
docs/area-3-progetto.md, l'esito di P-30 e quello di P-06 nel §6 di
docs/prossime-sessioni.md: il meccanismo di P-06 è il modello.

I controlli del ciclo in due regimi: il ciclo di oggi riconosciuto, e
quello progettato riconosciuto dalla funzione di raccordo che chiama
davvero erroriSessione() e avvia la sua lista, non da un pulsante.
Nel regime nuovo il banco esegue riepilogo → anteprima → avvio con il
motore e la banca veri, con uno storico estraneo e i dati che cambiano
fra un clic e l'altro. Una pagina di riferimento e rotture deliberate,
ognuna rossa. Il contratto estraibile scritto nel repo prima del codice
della pagina, come selezioneQuiz() per l'area 2. Nella specifica:
§4.4, §7.5, R-FLU-01…04 e R-UX-06 come chiede il §10.1, con ogni
copertura dichiarata; R-FLU-01 dice coperti i quiz e scoperti i cicli
non ancora fatti.

Non toccare docs/prossime-sessioni.md. Main resta verde con la pagina
di oggi. Suite verdi, voce in fondo a [Unreleased], un commit. Chiudi
con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `efcf385`, voce nel CHANGELOG. I controlli del ciclo dei quiz
in due regimi, come P-06: quello di oggi riconosciuto da `fine()` e
`rivediQuiz()`, quello progettato da tre funzioni di raccordo — `riepilogoQuiz`,
`anteprimaRiprova`, `avviaRiprova` —, con il contratto scritto nel §10.1 di
`area-3-progetto.md` prima del codice. `tests/ciclo_quiz.mjs` fa il giro
riepilogo → anteprima → avvio con motore e banca veri e i dati che cambiano fra
i clic; ventisette rotture della pagina di riferimento, tutte rosse, una delle
quali nata perché la prova contro sé stesso ha mostrato un buco. Il lettore
delle pagine è ora uno, `tests/pagina_js.mjs`, e P-35 lo riusa. Non coperti, e
dichiarati: testi, focus, ritorni, avvisi, figure — restano al collaudo di
P-19. Controllato dalla regia: motore 155 + 2 skip, server 59, dati 242,
interfaccia 402, specifica 412.

### P-19 — ChatGPT: la realizzazione dell'area 3

**Stato:** **chiuso il 26 settembre 2026**, merge `4129dfc`. Fatto da una sessione di **Claude** nel worktree `ui`, con ChatGPT fermo, come `AGENTS.md` permette. **Dove:** app di ChatGPT, progetto
`~/Software/rotta-giusta-ui`, ramo `ui/main`.

```
Sessione P-19. Realizza docs/area-3-progetto.md in site/app.html.
Prima leggi gli esiti di P-28, P-30 e P-31 nel §6 di
docs/prossime-sessioni.md: il contratto del motore e i controlli del
ciclo ora esistono, e il §7.1 del progetto è allineato a quello che il
motore fa. Il contratto di P-31 obbliga la pagina a tre cose, scritte
nel §10.1: le funzioni di raccordo riepilogoQuiz, anteprimaRiprova e
avviaRiprova; apri() che legge opt.simUid e opt.auto; nessuna chiamata
a E.erroriSessione fuori dal raccordo. Le tre chiamate a sessioni() di app.html passano al confine
dell'attività; P-30 ha letto nel codice un difetto già pubblicato — una
sessione con una pausa compare due volte, e le due righe aprono la
stessa metà —: riproducilo nel browser prima di correggerlo, e
guardalo sparire dopo. erroriSessione() passa dagli orfani alle
chiamate protette di docs/eccezioni-interfaccia.md nello stesso
commit. Se un contratto o un
controllo ti sta stretto, fermati e dillo: cambiarlo tocca main.

Non toccare docs/prossime-sessioni.md. Tutte le suite verdi, collaudo
guardato a 375 e 1280 px, voce in fondo a [Unreleased], un commit con
il trailer, versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `a4c0f68`, merge `4129dfc`. L'area 3 in `site/app.html`: il
raccordo del §10.1 è l'unico punto che chiama `E.erroriSessione`, quindi il banco
di P-31 ora gira sulla pagina vera; un riepilogo comune a ogni attività quiz;
una revisione sola per l'attività appena fatta e per lo storico, con i tag e la
riprova; «Termina l'attività» e «Consegna la prova» confermati in pagina; le
figure con il loro `alt`. **Il difetto già pubblicato di P-30 riprodotto nel
browser prima della correzione e guardato sparire dopo**, come il prompt
chiedeva. Trovati e chiusi tre difetti di tastiera e fuoco, fra cui un «1» sul
riepilogo che rispondeva al quesito nascosto sotto; tolta dalla revisione di una
prova la durata che era il tempo concesso, noto dalla 0.19.2. Non fatti: zoom al
200 %, lettore di schermo, prova con persone (§10.4 del progetto). **Una
scorrettezza, dichiarata dalla sessione stessa**: per servire il worktree ha
scritto per qualche minuto `.claude/launch.json` nella cartella principale, ed è
quello che ha fermato P-34. Controllato dalla regia: territori puliti, merge
chiusa da sola; suite sullo stato fuso — motore 155 + 2 skip, server 59, dati
242, interfaccia 469, specifica 412. La regia non ha rifatto il collaudo nel
browser.

### P-20 — ChatGPT: il progetto dell'area 4, Carteggio

**Stato:** **chiuso il 26 settembre 2026**, merge `dff203c`. **Dove:** app di ChatGPT, progetto
`~/Software/rotta-giusta-ui`, ramo `ui/main`. È un documento, non codice: si fa mentre P-18 e P-19 aspettano
il lavoro di Claude, e la sua realizzazione (P-21) viene dopo di loro.

```
Sessione P-20. Progetta l'area 4 di docs/prossima-versione.md §5.1, il
Carteggio, in docs/area-4-progetto.md, sul modello dei progetti delle
aree 1, 2 e 3: i capitoli 12–15 della Specifica UX/UI, con i materiali
e il giudizio all'ingresso, il confronto con la risposta ministeriale,
l'autovalutazione, e le tre porte — prova, esercizi su carta, «Che
tecnica serve?».

Tre vincoli che non si spostano: il carteggio non si corregge da solo,
e il giudizio è di chi studia, detto prima di iniziare (specifica §4.5,
§7.3, R-UX-03); la composizione della prova è un'assunzione, Q-CART4;
carteggio_e12.json resta nel cassetto, Q-AMBITO.

Il Carteggio ha due stati, e il progetto li disegna tutti e due. Senza
account non resta niente (ADR-004): il tappeto non sa da dove
riprendere, il giro non sa che cosa hai già fatto, e un'ora di lavoro
scritto vale finché la pagina è aperta — il progetto dice come lo si
dichiara, prima e alla fine. Con l'account si salva come oggi. Il
progetto del client (docs/account-client-progetto.md) è la fonte per
gli stati di accesso: si consuma, non si ridisegna. Il ciclo dell'area
3 — riepilogo, revisione — vale anche qui, o il progetto dice perché
no.

Dove serve un controllo o un contratto del motore, scrivi la
dipendenza come fanno il §10.1 dell'area 2 e dell'area 3: la chiude
Claude su main. Solo il documento e la voce di CHANGELOG: niente
site/. Non toccare docs/prossime-sessioni.md. Un commit con il
trailer, versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `e49d5f7`, `docs/area-4-progetto.md` e la sua voce. Tre porte,
materiali, autovalutazione, i due stati con gli account, riepilogo e revisione,
quindici criteri di accettazione. **Ha trovato un difetto già pubblicato**:
`annotaCart()` scrive solo in memoria, contro la promessa «a ogni tasto» del
§7.6 — verificato dalla regia nel codice, e nel §4 c'è la domanda. Quattro
dipendenze per Claude su `main`, D-01…D-04, diventano P-32…P-35. La base era
stata spostata sotto la sessione: rilette le sezioni dell'area 3 su richiesta
della regia, nessuna modifica necessaria, e il raccordo con P-30 era già nel
documento. Controllato dalla regia: territori puliti, merge chiusa da sola.

### P-32 — Claude: la composizione della prova di carteggio, nel motore

**Stato:** **chiuso il 30 settembre 2026**, commit `f14681a` su `main`; lanciato dalla regia (punto 8). Apre la fila del carteggio, P-32 → P-33 → P-34 → P-35. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** P-20, §10.1 di `docs/area-4-progetto.md`.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-32, su main. Leggi il §10.1 di docs/area-4-progetto.md,
voce D-01, e il suo §5 sulla prova.

La composizione della prova di carteggio vive oggi in app.html, in
componiProva(). Portala nel motore come contratto puro, o consegna un
raccordo eseguibile verificato come selezioneQuiz() per l'area 2, con
gli ingressi e le uscite che D-01 elenca: argomenti rappresentati e
mancanti, riprese per argomento, il ripiego dichiarato su una banca
incompleta. Una sorgente sola per 4 esercizi, 60 minuti e 3 su 4.
Q-CART4 resta un'assunzione, e si dice. Prima elenca i chiamanti di
estrai() ed estraiNuoviPrima() e che cosa cambia per ciascuno: la
prima resta cieca.

Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `f14681a`, voce nel CHANGELOG. D-01 consegnata come contratto
puro: `E.provaCarteggio(banca, specchio, oggi, { seme, nuoviPrima })` dà da una
chiamata lista, argomenti rappresentati e mancanti, riprese — `null` nella prova
cieca, non zero —, il completamento dichiarato su una banca incompleta, e le
condizioni; `E.PROVA_CARTEGGIO` è la sorgente unica di 4, 60 e 3 su 4, con
Q-CART4 scritta accanto. `estrai()` ed `estraiNuoviPrima()` non cambiano, e i
loro chiamanti sono elencati. Un test estrae `componiProva()` dalla pagina e
pretende la stessa lista; si ritira quando la copia sparisce. R-SEL-12…16
coperti, R-SEL-17 (la pagina) scoperto; `provaCarteggio` fra gli orfani fino a
P-21. **Trovato:** il ripiego su una banca incompleta era muto, e ora nomina
l'argomento mancante; il vecchio test «uno per argomento» verificava una copia
trascritta nel test, non il codice; il §5.3 della specifica diceva
`estraiNuoviPrima()` per la prova predefinita, che è cieca. **Per la coda:** il
contratto per P-21 è nel §10.1 di `area-4-progetto.md` — escono dalla pagina
`componiProva()`, `argomentiSenzaNuovi()` e le `PROVA_*`, le righe della prova
portano `variante`, si avvia solo se `pronta` —; se P-33 cambia lo schema della
variante, riallinea quel paragrafo. Controllato dalla regia: motore 166/168,
server 60/60, dati 242, specifica 608, guardiano verde, interfaccia 1.436 in
149 s.

### P-33 — Claude: l'attività intera anche per carteggio e tecniche

**Stato:** **chiuso il 30 settembre 2026**, commit `e7dd417` su `main`; lanciato dalla regia (punto 8). **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** P-20, §10.1 di `docs/area-4-progetto.md`.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-33, su main. Leggi il §10.1 di docs/area-4-progetto.md,
voce D-02, e l'esito di P-30 nel §6 di docs/prossime-sessioni.md.

P-30 ha dato a sessioni() il confine dell'attività, ma solo per le
righe _t:'q'. Il carteggio (_t:'c') e le tecniche (_t:'t') ne hanno
bisogno allo stesso modo, con quello che D-02 aggiunge: giro e tappeto
oggi scrivono sim_uid null, correggiTec() non registra un legame, e i
giudizi e i «da rivedere» vanno contati. Un contratto puro, completo
oltre le pause, distinto dalle sessioni ricostruite e isolato dalle
attività estranee. Il confine per pausa che ritmo() usa non cambia; lo
schema e la compatibilità con le righe vecchie si documentano prima
del raccordo nella pagina.

Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `e7dd417`, voce nel CHANGELOG. D-02 consegnata come contratto
puro: `E.attivitaCarteggio(righe, { tipo })` tiene insieme le righe di un
`sim_uid` di carta (`'c'`) o tecniche (`'t'`) oltre ogni pausa e ricostruisce,
dichiarandolo, quelle senza legame; `E.dettaglioCarteggio(righe, banca, id, …)`
dà schede, conteggi e filtro dalla stessa chiamata, senza fare di un giudizio
mancante un «da rivedere». `sessioni()`, `erroriSessione()` e `ritmo()` restano
dei soli quiz, e un test lo pretende. Lo schema delle righe nuove e la
compatibilità con le vecchie sono nel §10.1 D-02 dell'area 4 e nel §3.2 della
specifica, prima della pagina. R-FLU-12…22 coperti, R-FLU-23 (la pagina)
scoperto; le due funzioni fra gli orfani fino a P-21. **Trovato:** `salvaCart()`
scrive tutte le righe di un salvataggio con un solo `ts` dalla 0.5.0, quindi il
carteggio si ricostruisce per istante e modalità e non con le regole dei quiz,
che avrebbero fuso due giri salvati a un minuto l'uno dall'altro; la quantità
proposta di una prova vecchia sta nel `total` della sua `_t:'s'`; l'ordine
delle righe vecchie è «non registrato». Lo schema della `variante` di P-32 non
cambia. Controllato dalla regia: motore 177/179, server 60/60, dati 242,
specifica 654, guardiano verde, interfaccia 1.442 in 150 s.

### P-34 — Claude: la bozza del carteggio, e la promessa «a ogni tasto»

**Stato:** **fermato dall'autore il 26 settembre 2026, da rilanciare in Claude
dopo P-33**; **chiuso il 30 settembre 2026**, commit `4c0fbb7` su `main`, lanciato dalla regia (punto 8). Era partito fuori ordine in ChatGPT, nella cartella principale.
Il suo lavoro non committato — un controllo rosso del difetto, un raccordo
IndexedDB di riferimento, un banco che guida Chrome headless senza dipendenze,
e il raccordo documentale per il progetto del client — l'ha spostato la regia
in `~/Software/rotta-giusta-quarantena/p34-2026-09-26/`, con un `LEGGIMI.md`.
Niente di lì è verificato. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** P-20, §10.1 di `docs/area-4-progetto.md`.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-34, su main. Leggi il §3.3 e il §10.1, voce D-03, di
docs/area-4-progetto.md, e il §9 di docs/account-client-progetto.md.
Un primo tentativo, fatto dall'agente sbagliato e fermato, ha lasciato
lavoro in ~/Software/rotta-giusta-quarantena/p34-2026-09-26/: leggi
il suo LEGGIMI.md, e prendi quello che regge dopo averlo verificato —
niente entra nel repo solo perché esiste.

La specifica, §7.6, dice che il testo del carteggio è salvato a ogni
tasto. Non è vero: annotaCart() scrive solo in memoria, e una ricarica
durante la prova perde tutto. La regia l'ha verificato nel codice.
Prima un controllo che fallisce e lo dimostra — dichiarato come
difetto aperto finché non si chiude, perché main resta verde —, poi il
contratto della bozza che D-03 descrive: legata all'account, separata
dalle righe valutate, esclusa da ripiega(), dai conteggi e dagli invii,
cancellata solo a conclusione confermata o scarto esplicito; con
ricarica, scadenza, errore di scrittura, uscita e cambio d'account fra
schede esercitati. Senza account nessun salvataggio, come vuole
l'ADR-004. Il raccordo si scrive nel progetto del client senza
ridisegnarlo. La regia ha già corretto il §7.6, che dichiara il
difetto: quando la bozza c'è, il §7.6 dice che cosa promette adesso, la
riga fra i «Difetti noti» di AGENTS.md si toglie, e l'avviso e la
conferma di P-36 si rivedono nel raccordo.

Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `4c0fbb7`, voce nel CHANGELOG. **Prima il difetto**, dimostrato
in un browser vero: `C-19:ricarica` scrive due testi con l'account, ricarica, e
il lavoro è perso; la verifica è rossa sulla pagina di oggi ed è dichiarata
nella tabella nuova «Difetti aperti dichiarati» di
`docs/eccezioni-interfaccia.md`, che diventa rossa lei il giorno in cui la
verifica passa. **Poi il contratto**, puro, nel motore — `nuovaBozza`,
`validaBozza`, `modificaBozza`, `sostituisciBozza`, `riprendiBozza`,
`concludiBozza`, `BOZZA_CARTEGGIO` —, e il raccordo nel §9.4 del progetto del
client: la bozza sta in `meta` della copia dell'account, chiave
`bozza-carteggio:<id>`, senza versione nuova del database e **senza niente sul
server**; «salvato» solo a transazione completa; ripresa proposta, mai
automatica; conclusione e cancellazione della bozza in una transazione. La
pagina di riferimento passa C-19 intero, quattordici rotture rosse. Specifica
§7.6 al futuro, §3.2, nuovo §9.11 con R-BOZZA-01…07. La riga fra i «Difetti
noti» di `AGENTS.md` resta, con i puntatori nuovi: la tolgono P-21 e la
dichiarazione nello stesso commit. **La quarantena è stata letta e non presa**,
per tre motivi scritti nel CHANGELOG — il suo controllo rosso sarebbe passato
con una scrittura in `localStorage`, cioè violando l'ADR-004. **Trovato:** un
verde falso del banco (il tempo della ripresa, ora letto con l'orologio dieci
minuti avanti), una regola del motore che stava in due posti, e il limite di
cinque registrazioni l'ora che fermava C-19. **Per l'autore**, nel §4: una
scelta presa su delega di D-03 e tre testi nuovi. La suite cresce di circa 24
s (Q-SUITE). Controllato dalla regia: motore 185/187, server 60/60, dati 242,
specifica 682, guardiano verde, interfaccia 1.517 in 171 s; la quarantena è
intatta.

### P-35 — Claude: i controlli del carteggio, allineati all'area 4

**Stato:** **chiuso il 30 settembre 2026**, commit `11d9f27` su `main`; lanciato dalla regia (punto 8). **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** P-20, §10.1 di `docs/area-4-progetto.md`.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-35, su main. Leggi il §10.1 di docs/area-4-progetto.md,
voce D-04, e gli esiti di P-06, P-31, P-32, P-33 e P-34 nel §6 di
docs/prossime-sessioni.md: P-06 e P-31 sono il modello.

I controlli del carteggio in due regimi, con il raccordo estraibile e
il riconoscimento del regime scritti nel repo prima del codice della
pagina, una pagina di riferimento e rotture deliberate, ognuna rossa.
Nella specifica: R-UX-03 prima dell'avvio, Q-CART4, Q-AMBITO, §7.6 e
R-FLU-01 per carta e tecniche; i controlli del riepilogo distinti da
quelli della riprova, che resta solo dei quiz. Il raccordo del client
§4.1 e §9.2 con D-03. Main resta verde con la pagina di oggi.

Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `11d9f27`, voce nel CHANGELOG. I controlli del carteggio in due
regimi, riconosciuti dal raccordo, con il contratto delle cinque funzioni —
`preparaCarteggio`, `avviaCarteggio`, `concludiCarteggio`, `rispostaTecnica`,
`riepilogoCarteggio` — scritto nel §10.1 dell'area 4 (D-04) prima della pagina.
Il banco `tests/ciclo_carteggio.mjs` esegue preparazione → avvio → conclusione →
riepilogo con le banche vere e i dati che cambiano fra un clic e l'altro; la
pagina di riferimento ha 39 rotture, e il banco è provato contro sé stesso.
R-UX-03 «prima dell'avvio» si controlla ora nel browser, in C-01. R-SEL-17 e
R-FLU-23 coperti; nuovi R-FLU-24…26 e R-UX-07 (la pagina non carica
`carteggio_e12.json`). **Trovato:** un rosso falso del banco del client in
C-10, sotto carico, due giri su quattro — il pulsante «Scarica le righe non
importate» compare dopo il riepilogo e il banco lo guardava una volta —,
corretto e scritto; due difetti del banco nuovo alla prima stesura. **Per
l'autore**, nel §4: una scelta su delega di D-04. **Per la coda:** alla merge di
P-21 si toglie il regime attuale del Carteggio, la frase di oggi in
`GIUDIZIO_CARTEGGIO` e, se non si ritira da solo, il test che confronta
`componiProva()` con `provaCarteggio()` — segnaposto P-50. Controllato dalla
regia: motore 185/187, server 60/60, dati 242, specifica 704, guardiano verde,
interfaccia 1.666 **in due corse di fila**, 173 s ciascuna, per il rosso falso
che la sessione aveva visto sotto carico.

### P-36 — ChatGPT: l'avviso e la conferma del browser nel carteggio, finché il testo non si salva

**Stato:** **chiuso il 26 settembre 2026**, merge `88ea980`. **Dove:** app di ChatGPT, progetto `~/Software/rotta-giusta-ui`,
ramo `ui/main`. **Nasce da:** P-20, e dalle due decisioni dell'autore del 26
settembre (§4): l'avviso, e la conferma del browser.

```
Sessione P-36. Il testo che si scrive nel carteggio sta solo in
memoria: annotaCart() non lo salva, e una ricarica durante la prova di
un'ora perde tutto (docs/area-4-progetto.md §3.3). La correzione vera
arriva con l'area 4 e gli account. Nel frattempo l'autore ha deciso che
la pagina lo dica.

Un avviso, dove chi studia lo legge prima che serva: all'ingresso della
prova e degli allenamenti su carta, e nel runner finché c'è testo
scritto. Dice che cosa succede — il testo resta finché la pagina è
aperta — e che cosa fare: non ricaricare e non chiudere la scheda fino
alla consegna. Il tono è quello di docs/filosofia.md: un'informazione
con la via d'uscita, non un allarme. E la conferma del browser prima
di lasciare la pagina — beforeunload — quando c'è testo scritto e la
prova non è consegnata: protegge dal gesto accidentale, il testo del
browser non si sceglie, e non è il confirm() nativo che il §7.6 vieta
per la consegna. Si toglie a consegna fatta, e a runner chiuso. Nessun
salvataggio nuovo, in nessuno storage: l'ADR-004 vuole che senza
account non resti niente, e la bozza vera è il lavoro di P-34.

È un lavoro piccolo, e resta piccolo: niente ridisegno del Carteggio,
che è l'area 4. Non toccare docs/prossime-sessioni.md. Quattro suite
verdi, collaudo guardato a 375 e 1280 px, voce in fondo a
[Unreleased], un commit con il trailer, versione non toccata. Chiudi
con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `2a74d2c`, merge `88ea980`. Gli avvisi prima della prova e
degli allenamenti su carta e nel runner con testo scritto, e `beforeunload`
fino alla consegna o alla chiusura; nessuno storage nuovo. Collaudo in Chromium
a 375 e 1280 px, con sei ricariche annullate e il testo rimasto. Trovato e
corretto un commento del codice che prometteva ancora il salvataggio a ogni
tasto. Controllato dalla regia: territori puliti, merge chiusa da sola, suite
verdi sullo stato fuso — interfaccia compresa, in quel giro.

### P-37 — Claude: chiudere il regime vecchio dei controlli del ciclo

**Stato:** **chiuso il 30 settembre 2026**, commit `237de28` su `main`, lanciato dalla regia (punto 8). Prima era: pronto quando la cartella principale è libera: P-19 è fuso. **Dove:**
Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:**
il resoconto di P-31 — è per il ciclo quello che P-12 è per i quiz.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-37, su main. P-19 ha realizzato l'area 3 e la regia l'ha
fusa: leggi i suoi esiti e quello di P-31 nel §6 di
docs/prossime-sessioni.md, e il §10.1 di docs/area-3-progetto.md.

Chiudi il regime vecchio del ciclo come P-31 ha lasciato scritto: in
tests/test_interfaccia.py resta solo il regime con le tre funzioni di
raccordo, e la pagina di prima, con fine() e rivediQuiz() senza
raccordo, ora dev'essere rossa. Decidi che cosa resta di
tests/pagina-ciclo-quiz.html. Nella specifica, R-FLU e R-UX-06 dicono
coperto quello che adesso la pagina fa davvero.

Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `237de28`, voce nel CHANGELOG. Il ciclo dei quiz ha un regime
solo: via `regime_ciclo()`, il ramo «attuale» e `RACCORDO_CICLO`; il banco gira
su ogni pagina e `conteggio_ciclo()` pretende dalla pagina vera le verifiche
della pagina di riferimento, gruppo per gruppo. Provato con `RG_PAGINA` sulla
pagina di `4129dfc^1`: prima 3 verifiche e zero rossi, ora 6 rossi. La pagina di
riferimento resta per le 27 rotture. Specifica: R-FLU-01, R-FLU-11, §7.5, «Un
regime solo per il ciclo» nel §9.6; nota nel §10.1 dell'area 3. **Non fatto:**
R-UX-06, le frasi del riepilogo, resta scoperto — il banco del ciclo non ha DOM
e quello del client non legge quei testi —: segnaposto P-53. **Trovato:** il
sito pubblicato è anteriore a P-19, e il §7.5 ora lo dice. Quiz, ciclo, mappa e
client hanno un regime solo; restano in due il Carteggio, fino a P-21, e gli
stati d'accesso dell'area 6. Controllato dalla regia: motore 185/187, server
60/60, dati 242, specifica 758, guardiano verde, interfaccia 1.873 in 187 s.

### P-38 — Claude: il banco del browser, stabile

**Stato:** **chiuso il 29 settembre 2026**, commit `0c1b079` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** la
verifica della regia su P-29.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-38, su main. Il banco del browser di P-29 è instabile: la
regia ha fatto girare tests/test_interfaccia.py quattro volte sullo
stesso albero, e due sono state rosse — ogni volta su un controllo
diverso della pagina di riferimento, «Inizia non apre un quesito con le
sue risposte» o «troppo poche verifiche: il giro non è arrivato in
fondo» —, due verdi. Una suite che a volte è rossa senza motivo insegna
a ignorare il rosso, che per questo progetto è il danno peggiore.

Prima misura: venti giri almeno, contando i rossi e dove cadono, sul
Mac dell'autore e sotto carico. Poi trova la causa invece di alzare le
attese: che cosa aspetta il banco, e che cosa dovrebbe aspettare — un
evento, uno stato della pagina, non un tempo. Se un'attesa a tempo
resta, dichiarala con il perché. Il criterio di fine è un numero: zero
rossi su venti giri, e le rotture deliberate tutte rosse per il loro
motivo. Scrivi le misure nel §12 del progetto del client, «Il banco».

Non toccare docs/prossime-sessioni.md. Suite verdi, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `0c1b079`, voce nel CHANGELOG. Prima la misura: 40 giri, metà
sotto carico, 3 rossi. **Due cause, e nessuna era il tempo.** La prima: il banco
voleva più di dieci caratteri nel testo del quesito, e 8 quesiti base su 1.472
sono più corti — la pagina di riferimento ne pescava uno nello 0,5 % degli
avvii. Ora il quesito si riconosce dalla banca, non dalla lunghezza. La seconda,
trovata dai giri dopo la prima correzione, era peggio: **un verde falso sotto
carico** — C-02 guardava lo storage dopo 500 ms, e una scrittura arrivava fino a
592 ms dopo. Ora c'è una finestra d'osservazione di 3 s che si chiude alla prima
scrittura, l'unica attesa a tempo rimasta, dichiarata. Entrambe provate in modo
deterministico sul banco di prima. Aggiunti una variante che deve restare verde,
una rottura che scrive in ritardo, e due controlli che prima non dicevano
niente. Risultato: 0 rossi su 20 giri senza carico e su 40 sotto carico, le
rotture rosse ognuna per il suo motivo. Controllato dalla regia: tre giri di
fila dell'interfaccia, 576 su 576 tutte e tre le volte, in 55 s; le altre suite
invariate.

### P-39 — Claude: i controlli del client che mancano

**Stato:** **chiuso il 29 settembre 2026**, commit `ae022f6` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** il resoconto di P-29.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-39, su main. Leggi il §12 di
docs/account-client-progetto.md, «Il banco» compreso, e gli esiti di
P-28, P-29 e P-38 nel §6 di docs/prossime-sessioni.md.

Sullo stesso banco, stabile dopo P-38: il resto di C-01 — Quiz,
simulazioni, Carteggio, tecniche e Segnali, così R-ACC-04 si può dire
coperto —, poi C-03, C-04 e C-06…C-18, con il meccanismo dei due regimi
e le rotture deliberate. C-06, C-11 e C-15 esercitano la corsa fra
schede di «da verificare» (§9.3), leggendo il database del server.
Le due lezioni di P-38 valgono per ogni controllo nuovo: un'assenza si
dimostra con la finestra OSSERVAZIONE, e un quesito si riconosce dalla
banca, non dalla lunghezza del suo testo (§12, «Il banco stabile»). Se
il banco non regge un controllo, dillo e lascialo dichiarato scoperto
con il motivo: meglio un buco scritto che un verde che non misura. Se è
troppo per un commit, fermati a un confine pulito e dillo. Il tempo
della suite resta un numero da dire nel resoconto.

Non toccare docs/prossime-sessioni.md. Suite verdi — più giri, non uno —,
voce in fondo a [Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `ae022f6`, voce nel CHANGELOG. C-01 completo — Quiz,
simulazione, tecniche, prova di carteggio, Segnali, senza account —, e C-03,
C-04, C-06, C-11, C-15 in due regimi; C-06, C-11 e C-15 esercitano la corsa fra
schede leggendo il database del server. La pagina di riferimento è ora un client
minimo. 57 rotture in tutto, ognuna rossa per il suo motivo; R-ACC-03 e 04
coperti, R-ACC-43…46 nuovi. **Due difetti di progetto trovati costruendo il
client minimo**: una richiesta trattenuta e lasciata andare dopo un cambio
d'account partiva con il cookie nuovo, cioè una riga di A finiva in B (ora
annullata con `AbortController`); e una risposta di registrazione persa lascia
comunque il cookie. E un verde falso dipendente dal tempo, sostituito. Non
fatti, per dimensione: C-07…C-10, C-12…C-14, C-16…C-18, scritti nel §12 con che
cosa chiedono al banco — diventano P-43. La suite ora avvia quattro server ed è
intorno al minuto: 20 giri senza carico e 10 sotto carico tutti verdi.
Controllato dalla regia: interfaccia 722 in 63 s, specifica 500, le altre
invariate.

### P-41 — Claude: il motore della mappa di Progressi

**Stato:** **chiuso il 29 settembre 2026**, commit `95c7a18` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`,
ramo **`main`**, a mano. **Nasce da:** Q-DUE, chiusa il 29 settembre 2026.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-41, su main. Leggi Q-DUE fra le questioni chiuse del §10
di docs/specifica.md: i sette punti sono la decisione, e i due fatti
sotto sono il lavoro. Leggi anche il §4.2 e il §4.3.

Quattro cose nel motore, ognuna con i test scritti prima e provati al
contrario:
- un filtro esplicito «solo gli errori la cui ultima risposta è
  sbagliata», con il numero e la lista dalla stessa fonte: oggi
  coda({ soloSbagliate }) include anche quelli già ripresi, e «Rifai
  N errori» deve aprire gli N per contratto, non per ordinamento;
- il quadro per tema e per voce a tre stati disgiunti — giusti, da
  rifare, mai visti — che sommano al totale, con visti ed esatte alla
  prima risposta esatti; la vela per voce, senza un peso inventato;
- la regola della frase in cima: una sola indicazione con il suo
  motivo e le selezioni dei suoi pulsanti, oppure niente, con una
  soglia dichiarata nel §4.3;
- il destino di peggiori() e consigli(), che non hanno più una lista
  in pagina: prima elenca i chiamanti e che cosa cambia per ciascuno,
  poi decidi se servono alla regola della frase, se restano orfane
  dichiarate o se escono, e scrivilo.

I requisiti nel §9 della specifica con il loro controllo. Niente
minuti: il punto 7 lo esclude. Non toccare docs/prossime-sessioni.md.
Suite verdi, voce in fondo a [Unreleased], un commit. Chiudi con il
resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `95c7a18`, voce nel CHANGELOG. **Il contratto sta nel §4.3 della
specifica**, ed è quello che P-22 deve leggere:
- `coda({ soloDaRifare })` — solo gli errori la cui ultima risposta è sbagliata,
  contati con `classifica()` come la barra; `soloSbagliate` resta il «Ripasso
  degli errori» dei Quiz;
- `quadro()` — una riga per tema nell'ordine di `diagnosi().temi`, le voci in
  ordine di banca, `giusti`/`daRifare`/`maiVisti` che sommano a `n`, «X su Y»
  come `primo: {esatte, su}` o `null` sotto `PRIMA_MIN_VISTI = 5`, e `rifai`,
  la selezione di «Rifai N errori», con `n: 0`; la vela per voce, con peso
  `null`;
- `dovePesa()` — un tema solo, con motivo e pulsanti, oppure niente con il
  perché: senza pesi, sotto soglia (`FRASE_MIN_VISTI = 20`), niente da fare,
  pari;
- `peggiori()` è uscita dal motore; `consigli()` esce in due tempi.

R-MAPPA-01…14 nel nuovo §9.10, tredici coperti e la pagina scoperta.
`quadro` e `dovePesa` fra gli orfani dichiarati. Tre rotture passate verdi alla
prima stesura, ora ciascuna con il suo test; e una trovata provando: senza
`n: 0` il tetto predefinito di `coda()` avrebbe aperto 20 errori su 35 senza
dirlo. Tre scelte da confermare dall'autore, nel §4. Controllato dalla regia:
motore 167 + 2 skip, server 59, dati 242, interfaccia 579, specifica 480.

### P-22 — ChatGPT: il progetto dell'area 5, Progressi

**Stato:** **chiuso il 29 settembre 2026**, merge `fc5cfe3`. **Dove:** app di
ChatGPT, progetto `~/Software/rotta-giusta-ui`, ramo `ui/main`.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main. Se sei un altro agente o sei in un'altra cartella,
fermati e dillo, senza scrivere niente.

Sessione P-22. Progetta l'area 5 di docs/prossima-versione.md §5.1,
Progressi, in docs/area-5-progetto.md, sul modello dei progetti delle
aree 1–4. La forma è decisa: è Q-DUE, fra le questioni chiuse del §10
di docs/specifica.md, sette punti con la data — una mappa per tema,
non un bilancio e non una classifica. Il progetto la realizza, non la
rimette in discussione; se un punto non regge, dillo nel resoconto.

Il motore è pronto: il contratto è nel §4.3 della specifica e nel
§9.10 (R-MAPPA), e l'esito di P-41 nel §6 di docs/prossime-sessioni.md
lo riassume. La pagina chiama quadro(), dovePesa() e
coda({ soloDaRifare }), e non rifà i conti; peggiori() non c'è più, e
consigli() esce dalla pagina. Le soglie del §4.3 non si abbassano. Progressi è dei soli
registrati (ADR-004): il progetto dice che cosa vede chi non ha un
account, e il progetto del client è la fonte per gli stati di accesso.
Le tabelle che sforano a 375 px, difetto aperto dalla 0.3.0, qui si
chiudono. Dove serve un controllo, scrivi la dipendenza come il §10.1
delle aree 2, 3 e 4.

Solo il documento e la voce di CHANGELOG: niente site/. Non toccare
docs/prossime-sessioni.md. Un commit con il trailer, versione non
toccata. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `e8f019f`, merge `fc5cfe3`: `docs/area-5-progetto.md` e la sua
voce. La mappa per tema sui sette punti di Q-DUE, senza rimetterli in
discussione; il caso senza pesi d'esame resta leggibile senza peso e senza frase.
**Una dipendenza per Claude prima di P-23**, nel §10.1: i controlli della
pagina in due regimi, con un raccordo estraibile che chiama davvero
`E.quadro()` e `E.dovePesa()` e le rotture già elencate — diventa P-44.
Controllato dalla regia: territori puliti, merge chiusa da sola.

### P-43 — Claude: i dieci gruppi di controlli del client che restano

**Stato:** **chiuso il 29 settembre 2026**, commit `f218935` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano.
**Nasce da:** il resoconto di P-39.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-43, su main. Leggi il §12 di
docs/account-client-progetto.md — «Il contratto», «Il banco stabile» e
«Il resto dei controlli» — e gli esiti di P-38 e P-39 nel §6 di
docs/prossime-sessioni.md.

Sullo stesso banco, i gruppi che P-39 ha lasciato scritti con che cosa
chiedono al banco: C-07…C-10, C-12…C-14, C-16…C-18, in due regimi, con
le rotture deliberate e il banco provato contro sé stesso. Poi quello
che P-39 ha dichiarato scoperto: R-ACC-05, il 401 all'uscita, «Esci da
tutti i dispositivi». P-18 lavora intanto sulla pagina: i tuoi
controlli nuovi riconoscono il regime, e main resta verde. Se è troppo
per un commit, fermati a un confine pulito e dillo; se un gruppo il
banco non lo vede, resta scoperto con il motivo.

Non toccare docs/prossime-sessioni.md. Suite verdi su più giri, voce in
fondo a [Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `f218935`, voce nel CHANGELOG. Tutti e diciotto i gruppi del
§12 esistono: C-07…C-10, C-12…C-14, C-16, C-17, il resto di C-15, e C-18 come
ricerca di frasi senza browser; R-ACC-05 coperto, R-ACC-47…57 nuovi; 110
rotture in tutto. **Un difetto del server trovato misurando**: il CORS non
esponeva `Retry-After`, quindi nessuna pagina poteva dire quanto aspettare dopo
un `429` — corretto, R-ACC-49. Due difetti della pagina di riferimento che
valevano anche per P-18, tre verdi falsi del banco, un banco che si appendeva,
e uno caduto una volta su diciassette, con il meccanismo riprodotto. **Q-SUITE
peggiora**: circa 85 s, e le suite di due worktree si contendono la porta 8620.
Controllato dalla regia: interfaccia 928 in 86 s, specifica 546, server 60.

### P-44 — Claude: i controlli della mappa di Progressi

**Stato:** **chiuso il 30 settembre 2026**, commit `df037e0` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce
da:** P-22, §10.1 di `docs/area-5-progetto.md`.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-44, su main. Leggi il §10.1 di docs/area-5-progetto.md, il
§4.3 e il §9.10 della specifica, e gli esiti di P-06, P-31 e P-41 nel
§6 di docs/prossime-sessioni.md.

I controlli della pagina di Progressi in due regimi, come il §10.1
chiede: il regime della diagnosi di oggi e quello della mappa. Il
raccordo estraibile — da { banca, progress, oggi, kind, pesi } alle
righe e alle selezioni, chiamando davvero E.quadro() ed E.dovePesa() —
scritto nel repo prima del codice della pagina, con la pagina di
riferimento e le rotture che il §10.1 elenca. R-MAPPA-14 nella
specifica con la copertura che il banco dà davvero. Main resta verde
con la pagina di oggi.

Non toccare docs/prossime-sessioni.md. Suite verdi su più giri, voce in
fondo a [Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `df037e0`, voce nel CHANGELOG. I controlli di Progressi in
due regimi, riconosciuti dal raccordo — `mappaProgressi()`,
`anteprimaProgressi()`, `avviaProgressi()` —, il cui contratto è scritto nel
§10.1 di `docs/area-5-progetto.md` prima della pagina. Nel regime progettato
`tests/mappa_progressi.mjs` esegue il raccordo con motore e banca veri e conta
le chiamate; la pagina di riferimento `tests/pagina-mappa-progressi.html` ha 23
rotture, tutte rosse per il loro motivo, e il banco è stato provato contro sé
stesso. R-MAPPA-14 coperto per quello che il banco esegue, R-MAPPA-15 e 16
nuovi, R-MAPPA-17 scoperto (testi e disegno, al collaudo di P-23). **Trovato:**
con i pesi del decreto, chi ha visto 20 quesiti o più senza toccare né
Navigazione né Manovra non ha la frase — `dovePesa()` risponde `pari`
(4 × 322/322 = 4 × 155/155) —; è la regola confermata il 29 settembre che fa il
suo lavoro, scritta nel §4.3 della specifica, e non chiede una decisione. Due
indicazioni per P-23 nel §10.1 del progetto: la riga `diagnosi` delle chiamate
protette esce con la vecchia diagnosi, `serieGruppi` resta solo se l'andamento
la chiama. Controllato dalla regia sullo stato fuso con P-08: motore 167/169,
server 60/60, dati 242, specifica 572, guardiano verde, interfaccia 1.181 in 122 s;
i luoghi del «Trovato» esistono. La regia **non** ha ripetuto i giri sotto
carico né quello con la LTS: valgono quelli della sessione.

### P-40 — Claude: chiudere il regime vecchio dei controlli del client

**Stato:** **chiuso il 30 settembre 2026**, commit `4f36846` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-40, su main. P-18 ha portato il client degli account nella
pagina vera, e la regia l'ha fuso: leggi gli esiti di P-18 e P-43 nel
§6 di docs/prossime-sessioni.md, e il §12 di
docs/account-client-progetto.md.

Chiudi il regime vecchio come hanno fatto P-12 e P-37: in
tests/test_interfaccia.py resta solo il regime del client per C-01…C-18,
e la pagina di prima, senza indirizzoApi(), ora dev'essere rossa.
Decidi che cosa resta di tests/pagina-client-account.html: se serve
ancora alle rotture, resta. Nella specifica i requisiti R-ACC dicono
coperto quello che la pagina fa davvero, e scoperto — con il motivo —
quello che il banco non vede. Prima di lanciare la suite dell'interfaccia guarda che la porta 8620
sia libera (AGENTS.md): la suite di un altro worktree la contende.

Non toccare docs/prossime-sessioni.md. Suite verdi su più giri, voce in
fondo a [Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `4f36846`, voce nel CHANGELOG. Un regime solo: la pagina senza
`indirizzoApi()` è rossa (R-ACC-58, provato sulla pagina di prima: 16 gruppi su
17 rossi, e C-01 verde come deve, perché le attività senza account le faceva
già). La pagina di riferimento resta, con le 110 rotture. R-ACC-59…63 scoperti
con il motivo. **Due rossi falsi del banco trovati facendolo girare**, entrambi
corretti e misurati: C-13 che azzerava l'account a invio in corso, 1 giro su
14; e l'accesso dato per finito prima che la pagina chiudesse la finestra, 4
su 176 sotto carico — ora 0 su 240. Suggerisce un prompt per le tre scelte che
nessun controllo preme: diventa P-46. Controllato dalla regia: interfaccia 1.096
in 117 s, specifica 560, le altre invariate.

### P-26 — Claude: i testi fuori da `site/`, nella versione con gli account

**Stato:** **chiuso il 30 settembre 2026**, commit `c053e03` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-26, su main. Il client degli account è nella pagina (P-18),
e con lui i testi di site/. Restano quelli fuori da site/ che gli
account rendono falsi, elencati nel §1 di docs/prossime-sessioni.md e
nel §18 di docs/account-progetto.md: README.md («niente account, niente
registrazione», «Come funziona»), la skill .claude/skills/rotta-giusta
(«nessun server»), AGENTS.md («site/ è l'unica cosa pubblicata», il
server che gira altrove). Nella specifica le sezioni che il §2.5 elenca
come vere solo senza account si riscrivono per i due stati, e il §2.5
dice che cosa è cambiato; in docs/filosofia.md la nota in testa, che
dice che descrive il sito deciso e non quello pubblicato, resta finché
il rilascio non c'è — scrivilo così.

Il sito con gli account non è ancora pubblicato: ogni testo dice il
vero nel giorno del rilascio, e fino ad allora main non si pusha (§4 di
docs/prossime-sessioni.md). Non toccare docs/prossime-sessioni.md.
Suite verdi, voce in fondo a [Unreleased], un commit. Chiudi con il
resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `c053e03`, voce nel CHANGELOG. README, la skill e
`AGENTS.md` descrivono i due stati e il server su `api.rottagiusta.it`, con la
chiusura di un rilascio che aggiorna anche il server. Nella specifica il §2.5
dice ora che cosa è cambiato, e §3, §4.6, §5.3, §5.4, §7.1, §7.4, §7.8 e
l'appendice A sono riscritti per i due stati; **trovati falsi anche §4.5 e §8**,
fuori dall'elenco, e corretti. La nota in testa a `docs/filosofia.md` resta e
dice che si toglie nel commit del rilascio: è in P-27. Le righe del §5 sulle sei
modalità restano a P-12. **Trovato** nella pagina: l'avviso «archivio
alternativo» (`ARCH.lettura` `ripiego_*`) non può più comparire, perché nessuno
assegna quei valori — scritto nella voce di CHANGELOG, e va a P-48.

### P-24 — ChatGPT: il progetto dell'area 6, la rifinitura trasversale

**Stato:** **chiuso il 30 settembre 2026**, merge `625878f`.
**Dove:** app di ChatGPT, progetto `~/Software/rotta-giusta-ui`, ramo `ui/main`.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main. Se sei un altro agente o sei in un'altra cartella,
fermati e dillo, senza scrivere niente.

Sessione P-24. Progetta l'area 6 di docs/prossima-versione.md §5.1, la
rifinitura trasversale — linguaggio, componenti, responsive,
accessibilità, stati: i capitoli 17–22 della Specifica UX/UI —, in
docs/area-6-progetto.md, sul modello dei progetti delle aree 1–5.

Parti da quello che c'è già: le misure dell'appendice A della specifica
da rifare sul tema chiaro, lo zoom nativo al 200 % che P-05 non ha
potuto verificare, il lettore di schermo mai provato, e i limiti che i
collaudi delle aree 1–4 e del client hanno dichiarato. Il sito ha ora
due stati, con e senza account: la rifinitura li copre tutti e due. Non
ridisegnare le aree: dove una scelta di un'area va cambiata, scrivilo
come proposta per l'autore. Le dipendenze da test e specifica le
scrivi come il §10.1 delle altre aree: le chiude Claude su main.

Solo il documento e la voce di CHANGELOG: niente site/. Non toccare
docs/prossime-sessioni.md. Un commit con il trailer, versione non
toccata. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `a8665cb`, merge `625878f`: `docs/area-6-progetto.md` e la sua
voce. La rifinitura nei due stati, con i limiti dichiarati — zoom nativo al
200 % e lettore di schermo ancora senza prova. Quattro proposte per l'autore nel
§8 del progetto, da decidere prima di P-25 (§4 qui). Le dipendenze del §10.1
diventano P-45. Controllato dalla regia: territori puliti, merge chiusa da sola.

### P-45 — Claude: i controlli e la specifica dell'area 6

**Stato:** **chiuso il 30 settembre 2026**, commit `cb4cea1` su `main`; lanciato dalla regia (punto 8). **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** P-24, §10.1 di `docs/area-6-progetto.md`.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-45, su main. Leggi il §10.1 e il §9 di
docs/area-6-progetto.md, l'appendice A e il §9 della specifica, e gli
esiti di P-06, P-31 e P-40 nel §6 di docs/prossime-sessioni.md.

I controlli della rifinitura trasversale che il §10.1 chiede, in due
regimi e con le rotture deliberate che elenca: lo stato senza account
che dice «salvato», l'account offline che dice «sul server», l'errore
di scrittura che spegne Info, il 401 che mostra righe dell'identità
precedente, un conteggio senza fonte, un pannello che perde il fuoco,
un avviso nel DOM ma nascosto, una tabella che sborda a 320 e 375 px.
Dove serve la geometria, il fuoco o l'annuncio, il banco del browser
misura invece di cercare stringhe. Nella specifica, requisiti per
contrasto del tema chiaro, reflow e zoom, target e fuoco, stati nei due
regimi, lettore di schermo: coperti dove il banco li misura, scoperti
con il motivo e la prova manuale che servirà dove no. L'appendice A con
le misure osservate, senza dichiarare «conforme AA» e senza dare per
fatta una prova non eseguita. Prima di lanciare la suite dell'interfaccia guarda che la porta 8620
sia libera (AGENTS.md).

Non toccare docs/prossime-sessioni.md. Suite verdi su più giri, voce in
fondo a [Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `cb4cea1`, voce nel CHANGELOG. Nove gruppi nuovi nel banco del
client, T-01…T-09 (`test_rifinitura_*`), nei due regimi d'accesso: il banco
misura nel browser — larghezza emulata, tasti veri, colori e rettangoli
calcolati, albero di accessibilità — invece di cercare stringhe;
`tests/browser.mjs` ha `dimensioni()`, `tasto()`, `accessibile()`,
`schermata()`. La pagina di riferimento ha 31 rotture nuove, e il banco è provato
contro sé stesso. Contratto nel §10.3 dell'area 6; nella specifica il §9.11 con
R-RIF-01…16, undici coperti e cinque scoperti con la prova manuale scritta —
zoom e testo al 200 %, contrasto non testuale, percorsi solo da tastiera,
lettore di schermo, e gli stati con l'account —; R-A11Y-03 coperto; appendice A
con le misure del 30 settembre, senza «conforme AA». **Trovati sette difetti
della pagina vera**, dichiarati con la verifica che li dimostra fra i «Difetti
aperti dichiarati» di `docs/eccezioni-interfaccia.md` (righe T-*): lo stato
dell'invio che dice «confermate sul server» con righe in coda (T-02, due righe),
il fuoco sotto la barra fissa a 375 px (T-05), lo scorrimento laterale a 320 px
(T-07, due righe), un grigio a 4,26:1 (T-08), i tag N/L/C a 31×29 px (T-09).
Tengono già, e ora sono protetti: il guasto annunciato su Info, il 401 senza le
righe di A per B, il fuoco della finestra «Accedi», nessuno sbordo a 375 px. Un
buco del banco chiuso: la pagina di riferimento senza meta viewport misurava a
980 px. **Per la coda:** T-02 va a P-52, prima del traguardo; gli altri sei a
P-25, che toglie le righe T-* nello stesso commit. La suite dura ~186 s
(Q-SUITE). Controllato dalla regia: motore 185/187, server 60/60, dati 242,
specifica 758, guardiano verde, interfaccia 1.863 in 189 s. Il resoconto dice
«erano 703» per la specifica, la regia ne aveva misurati 704 dopo P-35: la
differenza non cambia niente, e non è stata indagata.

### P-46 — Claude: le tre scelte del client che nessun controllo preme

**Stato:** **chiuso il 30 settembre 2026**, commit `9af5200` su `main`. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** il resoconto di
P-40, R-ACC-63.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-46, su main. Leggi R-ACC-63 nel §9.9 della specifica, il
§12 di docs/account-client-progetto.md, e l'esito di P-40 nel §6 di
docs/prossime-sessioni.md.

Tre scelte della pagina che nessun gruppo di controlli preme, e che il
banco reggerebbe: «Scarica e passa al nuovo archivio» dopo un
azzeramento fatto altrove, «Cancella queste risposte» dopo il recupero
della password, e l'uscita con punteggi dei Segnali non ancora accolti
dal server. Un controllo per ciascuna sulla pagina vera, con le sue
rotture deliberate della pagina di riferimento, rosse per il loro
motivo. Se una delle tre non fa quello che dice, è un difetto della
pagina: scrivilo, con la riproduzione, e lascia il requisito scoperto
per quella parte — la correzione è di ChatGPT su ui/main. R-ACC-63
dice coperto quello che lo è. Prima di lanciare la suite dell'interfaccia guarda che la porta 8620
sia libera (AGENTS.md).

Non toccare docs/prossime-sessioni.md. Suite verdi su più giri, voce in
fondo a [Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `9af5200`, voce nel CHANGELOG. Le tre scelte hanno una parte
ciascuna nel loro gruppo — `C-13:scarica`, `C-08:cancella`, `C-15:segnali` — e
un controllo sulla pagina vera; fanno tutte e tre quello che dicono. R-ACC-63,
che le raccoglieva, è diviso in **R-ACC-63, 64 e 65**, coperti: il «R-ACC-63»
del prompt qui sopra ora indica solo la prima. La pagina di riferimento fa le
tre scelte come la pagina vera, con 13 rotture nuove, e prima perdeva i
punteggi dei Segnali uscendo. **Trovato:** un difetto della pagina vera — i
pulsanti «Carica il nuovo archivio» e «Cancella queste risposte», premuti
senza la loro spunta, non fanno e non dicono niente — scritto come **R-ACC-66**,
scoperto, con la riproduzione nel §12 di `account-client-progetto.md`, «Le tre
scelte»: diventa P-48 per ChatGPT e P-49 per il controllo. Un verde del banco
che non misurava niente, corretto; una frase goffa dell'uscita con soli
punteggi (§12); la suite più lunga di 33 s, in Q-SUITE. Controllato dalla
regia sullo stato fuso con P-26 e P-23: vedi il registro del 30 settembre.

### P-23 — ChatGPT: la realizzazione dell'area 5

**Stato:** **chiuso il 30 settembre 2026**, merge `ee54b69`. **Dove:** app di
ChatGPT, progetto `~/Software/rotta-giusta-ui`, ramo `ui/main`, modalità Local.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main. Se sei un altro agente o sei in un'altra cartella,
fermati e dillo, senza scrivere niente.

Sessione P-23. Realizza docs/area-5-progetto.md in site/app.html:
Progressi come mappa per tema. Prima leggi gli esiti di P-41, P-22 e
P-44 nel §6 di docs/prossime-sessioni.md, il §4.3 e il §9.10 della
specifica, e per intero il §10.1 del progetto: è il contratto che la
pagina deve rispettare — le tre funzioni di raccordo mappaProgressi(),
anteprimaProgressi(), avviaProgressi() — e che la suite ora esegue.
Nello stesso §10.1 ci sono le due indicazioni di P-44 sulle chiamate
protette (diagnosi, serieGruppi) e «Che cosa il controllo non vede»,
che è il tuo collaudo.

Nello stesso commit, in docs/eccezioni-interfaccia.md: consigli() passa
dalle chiamate protette agli orfani, con il motivo «esce»; quadro e
dovePesa escono dagli orfani ed entrano fra le chiamate protette. Dove
dovePesa() non dà la frase — sotto soglia, a pari merito, senza pesi —
al suo posto non va niente: il caso `pari` che P-44 ha trovato è la
regola che fa il suo lavoro. La suite dell'interfaccia vuole Chrome e
la porta 8620 libera (lsof -iTCP:8620 -sTCP:LISTEN), che la cartella
principale può tenere occupata; se non gira, fermati e dillo, non
saltarla. Se un contratto o un controllo ti sta stretto, fermati e
dillo: cambiarlo tocca main.

Non toccare docs/prossime-sessioni.md. Tutte le suite verdi, collaudo
guardato a 375 e 1280 px nei due stati d'accesso — le tabelle che dalla
0.3.0 sforano di 89 px non devono più sforare —, voce in fondo a
[Unreleased], un commit con il trailer, versione non toccata. Chiudi
con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `530e5b5` su `ui/main`, merge `ee54b69`. Progressi è la
mappa per tema, con azioni e anteprima dal raccordo di P-44; prove, andamento e
sessioni stanno separati; «Cosa studiare adesso» e le due tabelle escono. In
`docs/eccezioni-interfaccia.md` `consigli()` passa agli orfani con il motivo
«esce», `quadro()` e `dovePesa()` entrano fra le chiamate protette,
`diagnosi()` esce e `serieGruppi()` resta. Collaudo della sessione, scritto
nella voce di CHANGELOG: a 375 px nessuno sbordamento della pagina né delle 52
schede, e nel caso `pari` gli otto temi restano senza frase. Controllato dalla
regia: territori puliti, trailer, merge chiusa da sola, `git log main..ui/main`
vuoto, la riga vuota mancante nel CHANGELOG aggiunta. Il collaudo nel browser
**non** l'ha ripetuto la regia.

### P-47 — Claude: dopo P-23 — il regime vecchio di Progressi, e `consigli()` fuori dal motore

**Stato:** **chiuso il 30 settembre 2026**, commit `d579bb6` su `main`. Assorbe P-42. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** i resoconti
di P-41, P-44 e P-23.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-47, su main. P-23 ha portato la mappa di Progressi nella
pagina vera, e la regia l'ha fusa: leggi gli esiti di P-41, P-44 e P-23
nel §6 di docs/prossime-sessioni.md, il §4.3 e il §9.10 della
specifica, e il §10.1 di docs/area-5-progetto.md.

Due lavori, in quest'ordine.
1. Chiudi il regime vecchio di Progressi come P-40 ha fatto per il
   client: in tests/test_interfaccia.py resta solo il regime della
   mappa, e la pagina con la diagnosi a due tabelle ora dev'essere
   rossa — provato su quella di prima di P-23. Decidi che cosa resta
   di tests/pagina-mappa-progressi.html: se serve alle rotture, resta.
   R-MAPPA-14…17 dicono coperto quello che la pagina vera fa, e
   scoperto con il motivo quello che il banco non vede.
2. consigli() esce dal motore, il secondo tempo che P-41 ha scritto
   nel §4.3: prima elenca chi la chiama ancora — non dev'essere
   nessuno —, poi togli la funzione, CONSIGLIO_MIN_VISTI e i loro
   test, e la riga fra gli orfani di docs/eccezioni-interfaccia.md.
   La specifica lo dice dove oggi dice «esce in due tempi».

Prima di lanciare la suite dell'interfaccia guarda che la porta 8620
sia libera (AGENTS.md): ChatGPT può averla. Non toccare
docs/prossime-sessioni.md. Suite verdi su più giri, voce in fondo a
[Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `d579bb6`, voce nel CHANGELOG. Progressi ha un regime solo:
una pagina senza il raccordo è rossa e nomina la funzione che manca, e lo è
anche una pagina che tiene le tabelle `d-temi`/`d-voci` o chiama
`E.diagnosi()` accanto alla mappa (ventiquattresima rottura); la pagina vera
deve fare tante verifiche quante quella di riferimento, gruppo per gruppo.
Provato sulla pagina di prima di P-23: otto rossi della mappa. La pagina di
riferimento resta per le rotture, come quella del client. `consigli()` è uscita
dal motore con `CONSIGLIO_MIN_VISTI` e i suoi sette test, dopo aver visto che
non la chiamava più nessuno; specifica §4.3, §5.4 e registro, nota di chiusura
nel §10.1 dell'area 5. Lo sbordamento a 375 px non l'ha rimisurato: lo chiude
il collaudo di P-23, e nessun controllo lo tiene (R-MAPPA-17). **Trovato:** il
CSS di `.cons` in `app.html` non lo usa più nessuno — scritto nella voce di
CHANGELOG, e va a P-21. Controllato dalla regia sullo stato fuso con P-48: vedi
il registro del 30 settembre.

### P-48 — ChatGPT: i pulsanti di conferma che non dicono niente

**Stato:** **chiuso il 30 settembre 2026**, merge `b430cdb`. **Dove:** app di ChatGPT, progetto
`~/Software/rotta-giusta-ui`, ramo `ui/main`, modalità Local. **Nasce da:** i
resoconti di P-46 e P-26.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main. Se sei un altro agente o sei in un'altra cartella,
fermati e dillo, senza scrivere niente.

Sessione P-48. Leggi gli esiti di P-46 e P-26 nel §6 di
docs/prossime-sessioni.md, R-ACC-66 nel §9.9 della specifica, e nel
§12 di docs/account-client-progetto.md la sezione «Le tre scelte».

Il difetto è R-ACC-66: «Carica il nuovo archivio» senza «Ho conservato
il file» e «Cancella queste risposte» senza «Confermo la
cancellazione» non fanno niente e non dicono niente — il primo scrive
in un #account-esito che il suo pannello non ha. Premuti senza la
spunta, devono dire che cosa manca, dove chi studia lo vede, e non fare
altro. La riproduzione è nel §12. Nella stessa sezione c'è la frase
dell'uscita con soli punteggi dei Segnali, «0 risposte non sono sul
server…»: rendila giusta. E l'avviso «archivio alternativo»
(ARCH.lettura ripiego_*) che P-26 ha trovato impossibile da accendere,
nella sua voce di CHANGELOG: toglilo, o scrivi perché resta.

Il controllo di R-ACC-66 sulla pagina vera lo aggiunge Claude su main
dopo la merge (P-49): non toccare tests/. La suite dell'interfaccia
vuole Chrome e la porta 8620 libera (lsof -iTCP:8620 -sTCP:LISTEN), che
la cartella principale può tenere occupata; se non gira, fermati e
dillo. Non toccare docs/prossime-sessioni.md. Tutte le suite verdi,
collaudo guardato a 375 e 1280 px, voce in fondo a [Unreleased], un
commit con il trailer, versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `5f75abf` su `ui/main`, merge `b430cdb`, voce nel CHANGELOG.
I due pulsanti, premuti senza la spunta, dicono quale casella manca nel loro
pannello e non fanno altro; la frase dell'uscita con soli punteggi dei Segnali
non parla più di «0 risposte»; l'avviso «archivio alternativo», che non poteva
comparire, è tolto. Collaudo della sessione in Chrome a 375 e 1280 px. **Il
resoconto non era nella forma fissa**: le informazioni c'erano tutte, e la
regia le ha lette nella voce di CHANGELOG. Controllato dalla regia: territori
puliti, trailer, `git log main..ui/main` vuoto, riga vuota aggiunta nel
CHANGELOG; il controllo di R-ACC-66 sulla pagina vera è P-49.

### P-49 — Claude: il controllo di R-ACC-66 sulla pagina vera

**Stato:** **chiuso il 30 settembre 2026**, commit `b9face5` su `main`; lanciato dalla regia (punto 8). **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** i resoconti
di P-46 e P-48.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-49, su main. Leggi gli esiti di P-46 e P-48 nel §6 di
docs/prossime-sessioni.md, R-ACC-66 nel §9.9 della specifica, e «Le tre
scelte» nel §12 di docs/account-client-progetto.md.

P-48 ha corretto i due pulsanti di conferma che, premuti senza la
spunta, non facevano e non dicevano niente. Aggiungi il controllo di
R-ACC-66 alle parti C-13:scarica e C-08:cancella: sulla pagina vera il
clic senza spunta dice che cosa manca, in quello che si vede, e non
cambia né la copia né il server; con le rotture della pagina di
riferimento — il silenzio di prima, il messaggio in un elemento che non
c'è o nascosto, l'azione fatta lo stesso — rosse per il loro motivo.
Provalo anche sulla pagina di prima di P-48, site/app.html di
9ae8359: dev'essere rossa. R-ACC-66
passa a coperto per quello che il banco vede.

Prima di lanciare la suite dell'interfaccia guarda che la porta 8620
sia libera (AGENTS.md). Non toccare docs/prossime-sessioni.md. Suite
verdi su più giri, voce in fondo a [Unreleased], un commit. Chiudi con
il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `b9face5`, voce nel CHANGELOG. In `C-13:scarica` e
`C-08:cancella`, dopo il clic senza spunta il banco guarda per 1,5 s che copia
e server non cambino, poi che la finestra `aria-modal` nomini la casella che
manca in quello che si vede — nell'`innerText`, più volte che nella sola
etichetta. Undici rotture nuove della pagina di riferimento, ognuna rossa per il
suo motivo; nuovo `test_client_conferma_mancante`; R-ACC-66 coperto. La pagina di
prima di P-48 è rossa sulle due verifiche del messaggio, e solo lì. Il banco è
stato provato contro sé stesso: con `textContent` passano le rotture nascoste,
e la difesa «dentro la finestra» non la esercitava nessuna rottura finché non
ne è entrata una apposta. Non vede la vicinanza alla casella, l'annuncio, il
contrasto, un testo reso invisibile con `opacity` o col colore del fondo:
restano a R-ACC-60 e R-A11Y-03 (§12 del progetto del client). Controllato dalla
regia: motore 160/162, server 60/60, dati 242, specifica 586, guardiano verde,
interfaccia 1.433 in 149 s; nessun `yes` rimasto vivo.

### P-21 — ChatGPT: la realizzazione dell'area 4

**Stato:** **chiuso il 30 settembre 2026**, merge `1bb916a`. Si era fermato una volta, sul controllo che P-51 ha corretto, e ha ripreso con il blocco «Ripresa». Prima era: fermato. Lanciato
dall'autore; la sessione si è fermata da sé, come il prompt chiede, perché
`test_carteggio_ambito` pretende che `app.html` sia nel regime attuale — un
difetto del controllo di P-35, non della pagina, che chiude P-51. La modifica di
`app.html` resta **non committata** nel worktree `ui`: il raccordo D-04 passava
le 240 verifiche del banco del carteggio, la suite del browser non è stata
completata, e al primo avvio i server locali hanno risposto `EPERM` dalla
sandbox di ChatGPT — come per P-13 e P-48, si rilancia dando all'app il
permesso per le connessioni locali. La dichiarazione di C-19 è stata rimessa
com'era. Il worktree `ui` **non si allinea** finché la bozza non è committata,
salvo un avanzamento veloce che non tocca `app.html`. **Dove:** app di ChatGPT, progetto `~/Software/rotta-giusta-ui`, ramo
`ui/main`, modalità Local.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main. Se sei un altro agente o sei in un'altra cartella,
fermati e dillo, senza scrivere niente.

Sessione P-21. Realizza docs/area-4-progetto.md in site/app.html: il
Carteggio con le tre porte, i materiali, il confronto, il giudizio di
chi studia e il ciclo completo. Prima leggi gli esiti di P-20, P-32,
P-33, P-34 e P-35 nel §6 di docs/prossime-sessioni.md, e le tre cose
di P-34 e P-35 che l'autore ha confermato nel §4. Il contratto che la pagina deve
rispettare è il §10.1 del progetto, D-01…D-04 — il raccordo delle
cinque funzioni che la suite ora esegue —, più il §9.4 di
docs/account-client-progetto.md per la bozza con l'account: la pagina
chiama il motore, non rifà i conti. Escono dalla pagina componiProva(),
argomentiSenzaNuovi(), le costanti PROVA_* e ARGOMENTI; le righe si
scrivono solo da concludiCarteggio() e rispostaTecnica(); la frase
«Sei tu a giudicare» resta visibile prima di Inizia.

Nello stesso commit, in docs/eccezioni-interfaccia.md: le funzioni del
motore che la pagina comincia a chiamare escono dagli orfani ed entrano
fra le chiamate protette, e quelle che smette di chiamare escono dalle
protette; e la riga di C-19 fra i «Difetti aperti dichiarati» si
toglie, perché la bozza ora c'è. La riga gemella fra i «Difetti noti»
di AGENTS.md è delle regole: non toccarla, la toglie Claude su main.
Togli anche il CSS di .cons che nessuno usa (voce P-47 del CHANGELOG).

La suite dell'interfaccia vuole Chrome e la porta 8620 libera
(lsof -iTCP:8620 -sTCP:LISTEN), e dura circa tre minuti; se non gira,
fermati e dillo, non saltarla. Se un contratto o un controllo ti sta
stretto, fermati e dillo: cambiarlo tocca main.

Non toccare docs/prossime-sessioni.md. Tutte le suite verdi, collaudo
guardato a 375 e 1280 px nei due stati d'accesso, compresa una ricarica
a metà prova con l'account, voce in fondo a [Unreleased], un commit con
il trailer, versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Ripresa** — da incollare nella stessa sessione di ChatGPT se è ancora aperta,
altrimenti dopo il prompt qui sopra in una nuova. Prima, nell'app di ChatGPT, il
permesso per le connessioni locali: senza, la suite dell'interfaccia non parte.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main. Se sei un altro agente o sei in un'altra cartella,
fermati e dillo, senza scrivere niente.

Ripresa di P-21. Il controllo che ti aveva fermato è corretto su main
(P-51) e ui/main è stato allineato senza toccare la tua bozza di
site/app.html: leggi l'esito di P-51 nel §6 di
docs/prossime-sessioni.md. P-51 ha fatto girare la suite sulla tua
bozza: 21 rossi, nessuno di regime. Dodici sono le righe di
docs/eccezioni-interfaccia.md che il prompt già ti chiede di
aggiornare. Gli altri nove hanno una causa sola: «Che tecnica serve?»
si apre da data-cporta="tecniche" e nessun elemento ha più
data-v="tec", quindi #v-tec risulta senza ingresso e il banco del
client non ci entra. La regia ha deciso: la vista resta, e la porta
del Carteggio che la apre porta anche data-v="tec". Se questo non si
può fare senza cambiare il disegno del progetto, fermati e dillo.

Prima di dire che la suite è verde, guarda che C-01 faccia tutte le sue
verifiche e che T-07, T-08 e T-09 entrino davvero nella vista delle
tecniche: sulla bozza di prima T-09 risultava «chiuso» per un verde
falso, perché non misurava i tag. Il resto del prompt di P-21 vale
com'era.
```

**Esito:** commit `129649a` su `ui/main`, merge `1bb916a`, voce nel CHANGELOG. Il
Carteggio nella pagina: tre porte, preparazioni, guida ed esempio, confronto e
giudizio, riepilogo e revisione, con il raccordo del motore; la bozza
dell'account riprende testo, posizione e scadenza dopo una ricarica. In
`docs/eccezioni-interfaccia.md` le chiamate aggiornate e la riga di C-19 tolta;
tolto il CSS di `.cons`. La porta del Carteggio porta `data-v="tec"`. **Trovato**,
dalla sessione: C-01 fa 34 verifiche su 34, C-19 è verde in tutte e sette le
parti, T-07, T-08 e T-09 entrano nella vista delle tecniche. Controllato dalla
regia: territori puliti, trailer, `git log main..ui/main` vuoto, CHANGELOG già
con la sua riga vuota; sullo stato fuso motore 194/197 — il terzo test saltato
è il confronto con `componiProva()`, che si è ritirato da solo come previsto —,
server 60/60, dati 242, specifica 782, guardiano verde, interfaccia 2.138 in 246
s. La regia **non** ha ripetuto il collaudo nel browser. `tagPerTentativo()` è
ancora la copia della pagina: resta a P-52. Il resoconto dice «3 skip previsti»,
ed è esatto.

### P-51 — Claude: il controllo del Carteggio che fissa il regime della pagina vera

**Stato:** **chiuso il 30 settembre 2026**, commit `14b194d` su `main`; lanciato dalla regia (punto 8). **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** P-21, fermato.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-51, su main. P-21 si è fermato: leggi il suo stato e
l'esito di P-35 nel §6 di docs/prossime-sessioni.md. In
tests/test_interfaccia.py, test_carteggio_ambito prova «al contrario»
che una pagina che carica carteggio_e12.json è rossa, e per farlo
etichetta app.html come regime 'attuale' e pretende regime == nome: il
giorno che la pagina vera passa al regime progettato, il controllo è
rosso anche se la pagina è giusta. È l'unico punto che fissa il regime
della pagina vera invece di riconoscerlo, e va corretto così: la pagina
vera si riconosce, in qualunque regime, e una sua copia che carica il
file è rossa lo stesso; la pagina di riferimento resta 'progettato'.

Prima il test che lo dimostra: una copia di app.html con il raccordo di
tests/pagina-ciclo-carteggio.html, o la pagina di riferimento al posto
della vera, dev'essere verde su quel controllo, e oggi non lo è. Poi
cerca nei banchi dei quattro regimi — quiz, ciclo, mappa, carteggio —
ogni altro punto che dia per scontato il regime della pagina vera invece
di leggerlo, e dillo anche se non ne trovi. Main resta verde con la
pagina di oggi.

Prima di lanciare la suite dell'interfaccia guarda che la porta 8620
sia libera (AGENTS.md). Non toccare docs/prossime-sessioni.md né
site/app.html. Suite verdi, voce in fondo a [Unreleased], un commit.
Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `14b194d`, voce nel CHANGELOG. `test_carteggio_ambito`
riconosce il regime della pagina vera con `riconosci_carteggio()` — la regola di
`regime_carteggio()` estratta, non cambiata —, e la pagina di riferimento resta
fissata a «progettato». Il test prima rosso gira su due pagine nel regime
progettato, fra cui una copia di `app.html` con il raccordo innestato: 2 rossi
con la regola di prima, 0 dopo. Nessun altro punto dei banchi fissa il regime
della pagina vera. **Nuovo `RG_PAGINA=<file>`**: tutta la suite dell'interfaccia
su una copia della palestra, e la riga finale lo dice; in `AGENTS.md`, nel §9.6
della specifica e nel CHANGELOG. **Trovato**, facendo girare la suite sulla bozza
di P-21 copiata nello scratchpad: 21 rossi su 2.110, nessuno di regime — 12 sono
le righe di `docs/eccezioni-interfaccia.md` che P-21 deve già aggiornare, 9 hanno
una causa sola: nella bozza «Che tecnica serve?» si apre da
`data-cporta="tecniche"` e nessun elemento ha più `data-v="tec"`, quindi `#v-tec`
risulta senza ingresso (R-NAV-01), il banco del client non ci entra, e il
difetto T-09 risulterebbe chiuso per un verde falso. **Deciso dalla regia**: la
vista resta, e la porta del Carteggio porta l'aggancio `data-v="tec"` — scritto
nel blocco «Ripresa» di P-21. Controllato dalla regia: motore 185/187, server
60/60, dati 242, specifica 758, guardiano verde, interfaccia 1.872 in 190 s.

### P-52 — ChatGPT: lo stato dell'invio che dice «sul server» con righe in coda, e il codice morto

**Stato:** **chiuso il 1° ottobre 2026**, merge `bd57daf`. **Dove:** app di ChatGPT, progetto `~/Software/rotta-giusta-ui`,
ramo `ui/main`, modalità Local. **Nasce da:** P-45, T-02.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main. Se sei un altro agente o sei in un'altra cartella,
fermati e dillo, senza scrivere niente.

Sessione P-52. Leggi l'esito di P-45 nel §6 di
docs/prossime-sessioni.md e le due righe T-02 fra i «Difetti aperti
dichiarati» di docs/eccezioni-interfaccia.md. Con due risposte in coda
la pagina dice ancora «Le risposte di questo dispositivo sono
confermate sul server»: lo stato dell'invio si ridipinge solo quando un
tentativo d'invio finisce, quindi per un secondo offline, e fino ai 15 s
del timeout con una rete che non risponde, la pagina afferma una cosa
falsa. Il numero da inviare deve essere quello della coda dal momento
in cui una risposta ci entra. P-45 indica una causa — archivia() non
chiama dipingiContoStato() —: verificala prima di fidarti.

Nello stesso commit togli le due righe T-02 da
docs/eccezioni-interfaccia.md: da lì i controlli T-02 girano verdi
sulla pagina vera, e la suite lo pretende. Le altre righe T-* sono di
P-25: non toccarle. La suite dell'interfaccia vuole Chrome, la porta
8620 libera e il permesso per le connessioni locali; se non gira,
fermati e dillo. Se un controllo ti sta stretto, fermati e dillo:
cambiarlo tocca main.

Nello stesso lavoro, se P-21 non l'ha già fatto, togli il codice morto
che P-12 e P-47 hanno trovato: il selettore globale «solo mai fatte»
non ha più un interruttore, quindi S.prep è sempre falso, e sono morti
dipingiPrep(), quotaPrep(), #c-prep, i rami «S.prep ?» e il CSS .prep
(voce «Test — P-12» del CHANGELOG); e il
filtro sulle righe con ts prima di E.ritmo() nell'anteprima dei Quiz,
superfluo da quando il motore se ne difende da sé (voce P-16). E
sostituisci la copia di tagPerTentativo() con E.tagPerTentativo(S.archivio):
nello stesso commit la sua riga esce dagli orfani ed entra fra le chiamate
protette di docs/eccezioni-interfaccia.md (voce P-17).

Non toccare docs/prossime-sessioni.md. Tutte le suite verdi, collaudo
guardato con la rete spenta e con una rete lenta, voce in fondo a
[Unreleased], un commit con il trailer, versione non toccata. Chiudi
con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `0ed6e3a` su `ui/main`, merge `bd57daf`, voce nel CHANGELOG.
T-02 riprodotto prima della correzione; ora `archivia()` ridipinge lo stato
appena la transazione locale accoda, e con la rete che non risponde e offline
la pagina dice «2 risposte da inviare» (schermate della sessione, fuori dal
repo). Tolte le due righe T-02 da `docs/eccezioni-interfaccia.md`, il codice
morto del selettore globale e il filtro superfluo prima di `E.ritmo()`; la
revisione chiama `E.tagPerTentativo(S.archivio)`. `#c-prep` resta, perché P-21
lo usa nella preparazione del Carteggio. **Il resoconto non era nella forma
fissa**: c'era tutto, e la regia l'ha letto contro il diff. Controllato dalla
regia: territori puliti, trailer, `git log main..ui/main` vuoto, riga vuota
aggiunta nel CHANGELOG; sullo stato fuso con P-53 motore 193/197 — il quarto
test saltato è il confronto con la copia di `tagPerTentativo()`, ritirato da
solo —, server 60/60, dati 242, specifica 784, guardiano verde, interfaccia
2.168 in 243 s, compreso il controllo nuovo delle frasi del riepilogo.

### P-50 — Claude: chiudere il regime vecchio dei controlli del Carteggio

**Stato:** **chiuso il 1° ottobre 2026**, commit `4e601a0` su `main`; lanciato dalla regia (punto 8). **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** i resoconti
di P-35 e P-21.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-50, su main. P-21 ha portato il Carteggio nella pagina vera
e la regia l'ha fuso: leggi gli esiti di P-35, P-51 e P-21 nel §6 di
docs/prossime-sessioni.md, e il §10.1 di docs/area-4-progetto.md.

Chiudi il regime vecchio del Carteggio come P-12 e P-37 hanno fatto per
quiz e ciclo: in tests/test_interfaccia.py resta solo il regime del
raccordo, la pagina vera fa tante verifiche quante quella di
riferimento, gruppo per gruppo, e la pagina di prima di P-21 — provata
con RG_PAGINA — ora è rossa. Decidi che cosa resta di
tests/pagina-ciclo-carteggio.html. Togli la frase di oggi «dici quali
avevi preso» da GIUDIZIO_CARTEGGIO in tests/client_account.mjs. La
bozza c'è: la riga del carteggio fra i «Difetti noti» di AGENTS.md si
toglie, e R-BOZZA-06, il §7.6 e le righe del Carteggio nella specifica
dicono il presente.

Prima di lanciare la suite dell'interfaccia guarda che la porta 8620
sia libera (AGENTS.md). Non toccare docs/prossime-sessioni.md né
site/. Suite verdi su più giri, voce in fondo a [Unreleased], un
commit. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `4e601a0`, voce nel CHANGELOG. Il Carteggio ha un regime
solo: tolti il ramo «attuale», `regime_carteggio()`, `riconosci_carteggio()` e
l'innesto di P-51; la pagina vera fa, gruppo per gruppo, le verifiche della
pagina di riferimento. La pagina di prima di P-21, con `RG_PAGINA`: prima 8
verifiche e zero rossi, ora 11 rossi nel Carteggio. La pagina di riferimento
resta per le 39 rotture. Tolta da `GIUDIZIO_CARTEGGIO` la frase di prima e da
`AGENTS.md` la riga fra i «Difetti noti»; la specifica dice il presente di
`main` — §3.2, §5.3, §7.3, §7.6, R-SEL-17, R-FLU-23/24/26, R-UX-03/07, §9.6,
§9.11, R-BOZZA-06 —, e che il sito pubblicato lo prende al traguardo. **Nessun
banco riconosce più un regime di pagina.** **Trovato:** la v0.28.0 pubblicata non
ha nemmeno l'avviso e la conferma del browser di P-36 — il testo del carteggio
si perde con una ricarica senza che la pagina lo dica —; la regia l'ha
verificato sul tag, e sta nel §4 come decisione dell'autore. E un errore della
sessione sulla porta, senza danni: un lancio con la 8620 occupata dalla suite di
P-52, che il banco ha rifiutato da solo; poi ogni giro ha aspettato 90 s di
quiete. Controllato dalla regia: motore 194/197, server 60/60, dati 242,
specifica 782, guardiano verde, interfaccia 2.121 in 242 s — meno di 2.138
perché con il regime vecchio sono uscite anche le sue verifiche.

### P-53 — Claude: le frasi del riepilogo dei quiz, nel banco del client

**Stato:** **chiuso il 1° ottobre 2026**, commit `616d048` su `main`; lanciato dalla regia (punto 8). **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** l'esito di
P-37.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-53, su main. Leggi l'esito di P-37 nel §6 di
docs/prossime-sessioni.md, R-UX-06 nel §9.8 della specifica, e il
§4 di docs/area-3-progetto.md sui testi del riepilogo.

R-UX-06 è scoperto: i numeri del riepilogo di una breve attività li
tiene R-FLU-01, le frasi no. Aggiungi al banco del client un gruppo che
legge nel testo che si vede del riepilogo dei quiz le tre affermazioni
— che cosa è successo, quali rivedere, che cosa non hai toccato — e
nessun voto sulla preparazione, sulla pagina vera e sulla pagina di
riferimento del client allineata, con le rotture: una quarta
affermazione, un voto, un numero che non viene dal raccordo, una frase
nascosta. R-UX-06 dice coperto quello che il banco vede.

Prima di lanciare la suite dell'interfaccia guarda che la porta 8620
sia libera (AGENTS.md). Non toccare docs/prossime-sessioni.md né
site/. Suite verdi su più giri, voce in fondo a [Unreleased], un
commit. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `616d048`, voce nel CHANGELOG. Nuovo gruppo F-01 nel banco del
client (`test_riepilogo_frasi`): sulla pagina vera senza account, due attività
di fila, e in ciascun riepilogo l'`innerText` di `#r-fine` deve portare le tre
affermazioni del §4.2 dell'area 3 con i numeri di quello che il banco ha fatto,
nessuna quarta affermazione (elenco chiuso) e nessun voto (elenco di parole).
La pagina di riferimento del client ha ora il suo `riepilogoQuiz()`; nove
rotture nuove, rosse per il loro motivo, e il banco provato contro sé stesso
cinque volte. R-UX-06 coperto per quello che il banco vede; non vede l'ordine
delle frasi, un testo reso invisibile con `opacity`, il riepilogo di una
simulazione e quello con l'account (§10.4 dell'area 3). **Trovato:** otto coppie
di quesiti base con testo e risposte identici e l'esatta diversa — cambia solo
la figura —, che davano al banco un rosso falso una volta ogni ~200 quesiti:
ora l'esito si legge dal riscontro, e una variante pesca quei gemelli per primi.
**Per chi tocca i testi** del riepilogo su `ui/*` (P-52, P-25): una frase nuova è
rossa finché non entra in `FRASI_RIEPILOGO` / `USCITE_RIEPILOGO`, e quell'elenco
è di `main`. Controllato dalla regia: motore 194/197, server 60/60, dati 242,
specifica 784, guardiano verde, interfaccia 2.173 in 240 s.

### P-25 — ChatGPT: la realizzazione dell'area 6, la rifinitura

**Stato:** **chiuso il 1° ottobre 2026**, merge `511aa6d`. **Dove:** app di ChatGPT, progetto
`~/Software/rotta-giusta-ui`, ramo `ui/main`, modalità Local. **Nasce da:**
P-24 e P-45; il testo viene da una proposta che la regia ha verificato — le
righe T-* aperte sono cinque, non sei come diceva il segnaposto.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main. Se sei un altro agente o sei in un'altra cartella,
fermati e dillo, senza scrivere niente.

Sessione P-25: la realizzazione di docs/area-6-progetto.md. Leggi il
progetto, il §9.11 e l'appendice A della specifica, il §10.3 del
progetto (il contratto dei controlli, consegnato da P-45) e gli esiti
di P-45, P-21 e P-52 nel §6 di docs/prossime-sessioni.md.

Le quattro proposte del §8 sono decise dall'autore il 1° ottobre 2026,
tutte e quattro «no, per ora»: nessun cambio di gerarchia nelle viste,
nessun ingresso rinominato o spostato prima di prove con persone, le
figure tengono l'alt di oggi con il limite dichiarato, il tema scuro è
un'opzione futura e non un requisito. Questa sessione è quindi
rifinitura, non ridisegno: nessuna selezione, conteggio, giudizio,
ritorno o persistenza cambia (§9, «Regressioni»).

Il §7 del progetto è più vecchio della pagina: la bozza del Carteggio
con l'account c'è da P-21. Verificala, non rifarla.

Chiudi i cinque difetti dichiarati in docs/eccezioni-interfaccia.md —
T-05:arresti, T-07:prova, T-07:conto, T-08, T-09 — e togli le loro
righe nello stesso commit: da lì i controlli girano sulla pagina vera e
la suite pretende che siano verdi. Prima di correggerne uno riproducilo
e guardalo; dopo, rimisura sui valori calcolati e guarda la schermata.
Se una superficie nuova o una frase nuova del riepilogo dei quiz serve
davvero, fermati e dillo: entra nel banco da main (VISTE_RIF,
FRASI_RIEPILOGO). Se un controllo ti sta stretto, fermati e dillo.

Zoom nativo al 200 % e lettore di schermo reale non li puoi fare dal
browser integrato: scrivi nel resoconto «non fatto», con il requisito
che li aspetta (R-RIF-10, 13, 14, 15). Non darli per fatti con il
reflow equivalente.

La suite dell'interfaccia vuole Chrome, la porta 8620 libera e il
permesso per le connessioni locali; guarda la porta prima di lanciarla.
Non toccare docs/prossime-sessioni.md. Tutte le suite verdi, collaudo
guardato a 320, 375 e 1280 px nei due stati d'accesso, voce in fondo a
[Unreleased], un commit con il trailer, versione non toccata. Chiudi
con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `85f3022` su `ui/main`, merge `511aa6d`, voce nel CHANGELOG e
`docs/area-6-collaudo-ux.md`. I cinque difetti — T-05, le due righe di T-07,
T-08, T-09 — riprodotti, guardati, corretti e rimisurati, e le loro righe tolte:
nessuna riga T-* resta fra i «Difetti aperti dichiarati». A 320, 375 e 1280 px
nei due regimi d'accesso nessuno sbordo, contrasto almeno 4,65:1 sui fondi
interessati, tag a 44 × 44 px; la bozza del Carteggio verificata dopo una
ricarica. **Non fatto**, come deciso: zoom e testo al 200 %, il controllo dei
contrasti non testuali, i percorsi interi da tastiera e un lettore di schermo
vero (R-RIF-10, 13, 14, 15) — prove dell'autore. Controllato dalla regia:
territori puliti, trailer, `git log main..ui/main` vuoto, CHANGELOG con la sua
riga vuota; sullo stato fuso motore 193/197, server 62/62, dati 242,
specifica 784, guardiano verde, interfaccia **2.158** — dieci verifiche in meno,
quelle delle cinque dichiarazioni uscite.

### P-54 — Claude: l'esclusione dalle statistiche, sul server

**Stato:** **chiuso il 1° ottobre 2026**, commit `a0f0c01` su `main`, in una sessione aperta dall'autore.
Non blocca il traguardo, perché oggi nessuna statistica si calcola (§15.2 di
`account-progetto.md`), ma va fatto **prima della prima query**: da quel giorno
la promessa dell'informativa diventerebbe falsa. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano. **Nasce da:** §15.4, punto 8,
scritto dalla sessione degli adempimenti.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-54, su main. Leggi il §15 di docs/account-progetto.md per
intero — il §15.2 sulle statistiche e il punto 8 del §15.4 —, il
paragrafo dei diritti in site/privacy.html, e gli esiti di P-09, P-10,
P-11 e P-15 nel §6 di docs/prossime-sessioni.md.

Chi si oppone al trattamento per le statistiche dev'essere escluso da
ogni conteggio. Sul server: un segno sull'account, con una migrazione
solo additiva come le altre (§2.7: il codice di prima deve girare sul
database di dopo); il modo in cui il titolare lo mette e lo toglie,
annotato nel registro; e un posto solo da cui passa ogni statistica,
che lo rispetta — non una regola che ogni query futura deve ricordare,
ma una funzione che le query usano e un controllo che fallisce se una
query aggregata sulle righe nasce fuori di lì. Prima il test che
fallisce: un account con il segno, le sue righe, e un conteggio che le
conterebbe. Un requisito nuovo nel §9.9 della specifica, con il suo
controllo. L'export e la cancellazione non cambiano; se il segno debba
viaggiare nell'export, decidilo e scrivi perché.

Il server in esercizio gira da v0.28.0 e main non si pusha: questo
codice arriva sulla macchina con il traguardo (P-27), che lo installa
con rg-aggiorna. Non toccare la macchina. Non toccare
docs/prossime-sessioni.md né site/. Suite verdi, con quella del server
anche con la LTS 24, voce in fondo a [Unreleased], un commit. Chiudi
con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `a0f0c01`, voce nel CHANGELOG, §15.2 e §15.4 di
`account-progetto.md`. Schema 4, solo additivo: `account.fuori_statistiche_dal`.
Il titolare mette e toglie il segno con `server/opposizione.mjs`, a servizio
acceso, con una riga nel registro e un motivo obbligatorio senza email.
`server/statistiche.mjs` è il posto solo: tre fonti già filtrate — iscritti,
risposte, punteggi —, e una query che nomina una tabella vera è rifiutata;
`server/statistica.mjs` la lancia in sola lettura. Un controllo è rosso se in
`server/` o `strumenti/macchina/` una riga aggrega o legge le righe di tutti
fuori di lì senza essere dichiarata (11 dichiarate, ciascuna con il motivo).
R-ACC-67…70. Prima 7 test rossi, poi 43 rotture, tutte rosse. Il segno **non**
viaggia nell'export né in `GET /v1/io` (§15.2, scelta 1). **Trovato:** una copia
di prima avrebbe rimesso nei conteggi chi si era opposto dopo — il segno va
anche nel file delle cancellazioni, e il ripristino lo rilegge —; il
`ripristina.mjs` di `v0.28.0` perde quel segno, quindi il server lo rilegge dal
file a ogni avvio; il server di `v0.28.0` gira sul database a schema 4; la copia
di sicurezza conta anche chi si è opposto, ed è dichiarata come
non-statistica. **Per l'autore**, nel §20: l'opposizione vale per l'account, e
chi si riscrive la chiede di nuovo — punto per il parere —; se la pagina debba
dire «sei fuori dalle statistiche»; e nella procedura del titolare, fuori dal
repo, il comando di `opposizione.mjs` e la regola «le statistiche si lanciano
con `statistica.mjs`, mai con `sqlite3`». **Non provato sulla macchina**: i due
comandi come utente `rg`, con i permessi di `/var/lib/rg` — al traguardo.
Controllato dalla regia: motore 193/197, server 68/68, `ripristina --prova` 22
controlli, dati 263, specifica 800, guardiano verde, interfaccia 2.158.

### P-55 — Claude: lo strumento che annota le letture del titolare

**Stato:** **chiuso il 2 ottobre 2026**, commit `18322ef` su `main`; lanciato
dalla regia (punto 8), con il sì dell'autore: lo strumento, non togliere le due
frasi dall'informativa. **Dove:**
Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano o lanciato dalla
regia (punto 8). **Nasce da:** il controllo del 2 ottobre (§4).

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-55, su main. Leggi il §15.1 e il §15.3 di
docs/account-progetto.md, in site/privacy.html le due frasi sulle
letture del titolare — «ogni lettura è annotata nel registro di
sicurezza», e l'elenco di quello che il server annota —, e l'esito di
P-54 nel §6 di docs/prossime-sessioni.md: server/opposizione.mjs è il
modello.

L'informativa promette che ogni lettura di un account da parte del
titolare è annotata. Lo strumento del §15.1 non è mai stato scritto:
oggi il titolare potrebbe leggere solo con sqlite3, senza traccia.
Scrivilo: uno strumento a riga di comando, a servizio acceso, che dato
un'email e un motivo obbligatorio mostra l'account e le sue attività
con le funzioni del motore, non cambia niente dell'account, e scrive
nel registro quando, quale account e perché — il motivo senza email,
come per l'opposizione. Un database o un account che non ci sono non
producono un database vuoto né un «fatto», e senza motivo non si legge.
Prima il test che fallisce: una lettura, e la sua riga nel registro.
Un requisito nuovo nel §9.9 della specifica con il suo controllo, e che
cosa il controllo non vede: una lettura fatta con sqlite3 resta fuori,
ed è della procedura del titolare. Il §15.1 passa da «Proposto» a
quello che c'è; quanto vive quella riga lo dice il §15.3, o scrivi
perché no. Se lo strumento legge le righe di un account fuori da
server/statistiche.mjs, il controllo di R-ACC-69 lo vede: dichiaralo
con il motivo, non aggirarlo.

Il server in esercizio gira da v0.28.0: questo codice arriva sulla
macchina con il traguardo. Non toccare la macchina,
docs/prossime-sessioni.md né site/. Prima di lanciare la suite
dell'interfaccia guarda che la porta 8620 sia libera: ChatGPT può
averla (P-56). Suite verdi, quella del server anche con la LTS 24, voce
in fondo a [Unreleased], un commit. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `18322ef`, voce nel CHANGELOG. `server/leggi.mjs`, dalla
macchina e a servizio acceso: con `--email` e un `--motivo` obbligatorio mostra
l'account — senza password, chiave locale né impronte — e le sue attività con
le funzioni del motore; `server/letture.mjs` scrive la riga «lettura del
titolare» nella stessa transazione della lettura, e per prima: se il registro
non si può scrivere non si legge. Non cambia niente dell'account, nemmeno
«ultimo accesso»; non crea e non migra un database; nessuna rotta, nessuna
migrazione. La riga vive un anno, senza IP, anche oltre la cancellazione
dell'account (§15.3). R-ACC-71…74 nel §9.9; il §15.1 di `account-progetto.md`
passa da «Proposto» a quello che c'è. Quattro test scritti prima, quaranta
rotture rosse. **Trovato:** il controllo di R-ACC-69 non vede la lettura di un
account, quindi R-ACC-74 ha un elenco suo di chi legge le righe
(`CHI_LEGGE_LE_RIGHE`); un ripristino perde le letture annotate dopo la copia,
come ogni evento del registro; `opposizione.mjs` su un file vuoto ne faceva un
database, corretto con il test prima rosso; una rottura passata verde alla
prima stesura, e il test corretto. **Per l'autore**, nel §20 di
`account-progetto.md`: gli account si leggono con `leggi.mjs`, mai con
`sqlite3`, da scrivere nella procedura del titolare; e se le letture debbano
sopravvivere a un ripristino — proposta: tenerla così. **Per la coda:**
`leggi.mjs` entra fra le prove sulla macchina del passo 5 di P-27.
Controllato dalla regia sullo stato di P-55: motore 193/197, server 72/72 anche
con la 24.21.0 LTS, dati 263, specifica 816, `ripristina --prova` 22 controlli,
guardiano verde; la coda non toccata; i luoghi del «Trovato» esistono.

### P-56 — ChatGPT: le condizioni per l'account e i 18 anni, nel modulo di registrazione

**Stato:** **chiuso il 2 ottobre 2026**, merge `1540158`. La forma — una frase
con il link, non una casella — è quella consigliata dalla regia, che l'autore
non ha cambiato. **Dove:** app di ChatGPT,
progetto `~/Software/rotta-giusta-ui`, ramo `ui/main`, modalità Local. **Nasce
da:** il controllo del 2 ottobre (§4).

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main. Se sei un altro agente o sei in un'altra cartella,
fermati e dillo, senza scrivere niente.

Sessione P-56. Leggi in site/avvertenza.html la sezione «Le condizioni
per l'account» (id condizioni), in site/privacy.html il paragrafo «Con
un account: quali dati e perché», e in site/app.html
moduloRegistrazione() e invitoAccount().

L'informativa poggia il salvataggio sull'esecuzione del contratto, cioè
sulle condizioni per l'account, e dice che l'account è per chi ha
compiuto 18 anni. Il modulo di registrazione non nomina né le une né
gli altri: rimanda solo a /privacy, e chi si registra non le incontra.
Nel modulo, prima di «Crea l'account e salva», una frase che si vede:
creando l'account accetti le condizioni per l'account, con il link a
/avvertenza#condizioni — l'indirizzo pulito, senza .html —, e l'account
è per chi ha compiuto 18 anni. Una frase, nel tono di
docs/filosofia.md: niente casella da spuntare, niente finestra in più,
niente blocco del pulsante. Il resto del flusso — registrazione,
accesso, invito, riepiloghi, testi — resta com'era.

Il controllo di questa frase sulla pagina vera lo aggiunge Claude su
main dopo la merge (P-57): non toccare tests/. La suite
dell'interfaccia vuole Chrome, la porta 8620 libera
(lsof -iTCP:8620 -sTCP:LISTEN) e il permesso per le connessioni locali,
e dura circa quattro minuti; la cartella principale può tenere la porta
(P-55): se non gira, fermati e dillo, non saltarla. Se un controllo ti
sta stretto — un elenco chiuso di frasi, una misura di T-08 o T-09 sul
pannello —, fermati e dillo: cambiarlo tocca main.

Non toccare docs/prossime-sessioni.md. Tutte le suite verdi, collaudo
guardato a 320, 375 e 1280 px, voce in fondo a [Unreleased], un commit
con il trailer, versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `bfc3191` su `ui/main`, merge `1540158`, voce nel CHANGELOG.
Nel modulo «Crea un account», sopra il pulsante: «Creando l'account accetti le
condizioni per l'account; l'account è per chi ha compiuto 18 anni.», con il
link a `/avvertenza#condizioni`. Nessuna casella, nessun'altra modifica al
flusso. Collaudo della sessione a 320, 375 e 1280 px. Controllato dalla regia:
territori puliti, trailer, il diff tocca una riga di `site/app.html` e il
CHANGELOG, `git log main..ui/main` vuoto, la riga vuota mancante nel CHANGELOG
aggiunta; **sullo stato fuso con P-55** motore 193/197, server 72/72 anche con
la 24.21.0 LTS, dati 263, specifica 816, interfaccia 2.158. La regia **non** ha
ripetuto il collaudo nel browser. Il controllo permanente della frase è P-57.

### P-57 — Claude: il controllo delle condizioni nel modulo di registrazione

**Stato:** **chiuso il 2 ottobre 2026**, commit `dcced58` su `main`; lanciato
dalla regia (punto 8) su delega dell'autore, dopo la merge di P-56. Si è
interrotto una volta a metà, per il limite d'uso dell'account, ed è stato
ripreso con il suo contesto: le modifiche non committate erano rimaste
com'erano. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**. **Nasce da:** P-56 — è per lei quello che P-49 è stato per P-48.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-57, su main. Leggi gli esiti di P-56 e di P-49 nel §6 di
docs/prossime-sessioni.md, e il §12 di docs/account-client-progetto.md.

P-56 ha messo nel modulo di registrazione la frase sulle condizioni per
l'account e sui 18 anni. Aggiungi il suo controllo al banco del client:
sulla pagina vera, nel modulo «Crea un account» e in testo che si vede,
prima del pulsante che crea l'account, ci sono il link a
/avvertenza#condizioni e i 18 anni; e in site/avvertenza.html l'ancora
esiste. Con le rotture della pagina di riferimento — la frase che
manca, nascosta, il link all'indirizzo sbagliato o a un'ancora che non
c'è — rosse per il loro motivo, e la pagina di prima di P-56 rossa. Un
requisito nuovo nel §9.9 della specifica, coperto per quello che il
banco vede.

Prima di lanciare la suite dell'interfaccia guarda che la porta 8620
sia libera (AGENTS.md). Non toccare docs/prossime-sessioni.md né site/.
Suite verdi su più giri, voce in fondo a [Unreleased], un commit.
Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `dcced58`, voce nel CHANGELOG. Gruppo nuovo C-20 nel banco
del client: dal riepilogo apre «Crea un account» e cerca nella finestra, in
quello che si vede e prima del pulsante, il link a `/avvertenza#condizioni` e i
18 anni; poi segue il link fino all'ancora. `test_client_condizioni`
(R-ACC-75), con l'ancora controllata anche nel file, e
`test_client_modulo_visto` (R-ACC-76). 21 rotture rosse per il loro motivo, il
banco provato contro sé stesso; la pagina di prima di P-56 è rossa in quattro
verifiche, tutte di C-20. **Trovato, e conta più del controllo: un difetto
della pagina vera, da P-18.** «Crea un account e salva», nel riepilogo di
un'attività, apre il modulo **sotto** il riepilogo: `.account-panel` ha
`z-index:30`, i runner 80, `#rivedi` 82, `.fine` 84. Riprodotto dalla sessione
a 375 e 1280 px: la schermata prima e dopo il clic è identica, il fuoco va su
un titolo che non si vede. Dall'intestazione il modulo si vede, ed è quello che
i collaudi di P-18 e P-56 hanno guardato; il banco preme con `element.click()`
e registrava dentro una finestra coperta. È la strada dell'ADR-004 — registrarsi
alla fine di un'attività. Dichiarato fra i «Difetti aperti dichiarati» di
`docs/eccezioni-interfaccia.md` (riga C-20), con la quinta verifica di C-20 che
la suite pretende rossa finché il difetto c'è: lo chiude P-58. Secondo
trovato: il link alle condizioni, e «Come trattiamo i dati», si aprono nella
stessa scheda, e tornando con «← torna alla palestra» la pagina si ricarica e
le risposte da salvare sono perse (§12 del progetto del client, «E una cosa da
decidere»). **Non fatto:** le altre due porte del modulo sulla pagina vera, che
la pagina di riferimento non ha. Controllato dalla regia: i valori di
`z-index` riletti nel sorgente; la coda non toccata; motore 193/197, server
72/72 anche con la 24.21.0 LTS, dati 263, specifica 824, interfaccia 2.248.

### P-58 — ChatGPT: il modulo dell'account sopra il riepilogo

**Stato:** **chiuso il 2 ottobre 2026**, merge `ce86d3f`. **Dove:** app di ChatGPT, progetto
`~/Software/rotta-giusta-ui`, ramo `ui/main`, modalità Local. **Nasce da:**
P-57. Il traguardo lo aspettava: la registrazione dal riepilogo è la strada
dell'ADR-004. L'ultimo capoverso sui link in una scheda nuova è la proposta
della regia: se l'autore decide altrimenti, lo dice prima di lanciarlo.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main. Se sei un altro agente o sei in un'altra cartella,
fermati e dillo, senza scrivere niente.

Sessione P-58. Leggi l'esito di P-57 nel §6 di
docs/prossime-sessioni.md, la riga C-20 fra i «Difetti aperti
dichiarati» di docs/eccezioni-interfaccia.md, R-ACC-76 nel §9.9 della
specifica, e nel §12 di docs/account-client-progetto.md «Le condizioni
nel modulo».

Il difetto: nel riepilogo di un'attività, «Crea un account e salva»
apre il modulo sotto il riepilogo, e chi vuole salvare non vede
cambiare niente. È la strada dell'ADR-004, e c'è da P-18. P-57 indica
una causa — .account-panel a z-index 30 contro i runner a 80, #rivedi
a 82 e .fine a 84 —: riproducila nel browser e guardala prima di
fidarti. Poi ogni finestra dell'account si vede sopra qualunque runner,
revisione e riepilogo: la registrazione, l'accesso, la data d'esame e
le altre che si aprono da lì, dal riepilogo dei quiz, del carteggio e
dei Segnali. Il fuoco va dove si vede; Esc e «Torna al riepilogo»
riportano al riepilogo com'era, con le risposte ancora lì.

Nello stesso commit togli la riga C-20 da
docs/eccezioni-interfaccia.md: da lì la verifica gira verde sulla
pagina vera, e la suite lo pretende.

E i link dentro le finestre dell'account — le condizioni e «Come
trattiamo i dati» — si aprono in una scheda nuova: oggi si aprono nella
stessa, e chi torna dall'avvertenza con «torna alla palestra» ricarica
la pagina e perde le risposte che stava per salvare.

La suite dell'interfaccia vuole Chrome, la porta 8620 libera
(lsof -iTCP:8620 -sTCP:LISTEN) e il permesso per le connessioni locali,
e dura circa quattro minuti; se non gira, fermati e dillo. Non toccare
tests/ né docs/prossime-sessioni.md. Se un controllo ti sta stretto,
fermati e dillo: cambiarlo tocca main.

Tutte le suite verdi, collaudo guardato a 320, 375 e 1280 px aprendo il
modulo dal riepilogo di un quiz, di una prova di carteggio e di una
partita dei Segnali, senza account, voce in fondo a [Unreleased], un
commit con il trailer, versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `abb6b4f` su `ui/main`, merge `ce86d3f`, voce nel CHANGELOG.
`.account-panel` passa da `z-index` 30 a 110, sopra runner (80), revisione (82)
e riepilogo (84): la causa indicata da P-57, riprodotta dalla sessione prima di
correggerla. I link delle finestre dell'account — le condizioni, «Come
trattiamo i dati», e `rottagiusta.it/app` nel pannello «Account non
disponibile qui» — si aprono in una scheda nuova, con `rel="noopener"`. Tolta la
riga C-20 dai «Difetti aperti dichiarati»: nessun difetto dichiarato resta.
Collaudo della sessione a 320, 375 e 1280 px dai riepiloghi di quiz, carteggio
e Segnali. Controllato dalla regia: territori puliti, trailer, il diff tocca
`site/app.html` (cinque righe), le eccezioni e il CHANGELOG, `git log
main..ui/main` vuoto, CHANGELOG con la sua riga vuota e nessuna riga del ramo
persa; **sullo stato fuso** motore 193/197, server 72/72 anche con la 24.21.0
LTS, dati 263, specifica 824, interfaccia **2.245** — tre in meno, quelle della
dichiarazione uscita —, `ripristina --prova` 22 controlli. La regia **non** ha
ripetuto il collaudo nel browser. Nello stesso commit della coda la regia ha
aggiornato R-ACC-76 e il suo paragrafo nel §9.9 della specifica, e «E una cosa
da decidere» nel §12 del progetto del client: i link in una scheda nuova erano
la sua proposta, che l'autore non ha cambiato prima di lanciare.

### P-27 — la regia, con l'autore: il traguardo, la 0.29.0

**Stato:** **chiuso il 3 ottobre 2026, ai passi 1–5; il passo 6 è della regia,
e l'ha fatto per la parte che non chiede un sì** (esito in fondo a questa
sezione). Lo stato com'era alle 07:40, prima della sessione, resta qui sotto.

**Lo stato prima della sessione:** cominciato il 3 ottobre 2026, fermo a metà
del passo 1. I tre cancelli sono chiusi dal 2 ottobre. Che cosa c'è e che cosa
manca, misurato il 3 ottobre alle 07:40:

- **Il commit di rilascio c'è**: `9c7afe8`, «release: v0.29.0 — la versione
  con gli account», lanciato dall'autore con `TERRITORI_OK=1` il 3 ottobre alle
  07:29. Sette file: i tre numeri a 0.29.0, la testa `[0.29.0]` del CHANGELOG,
  la privacy senza «Bozza» e senza il commento «Gate dell'autore»,
  `filosofia.md` senza la nota, la specifica al presente. Suite sull'albero del
  rilascio, il 2 ottobre: motore 193/197, server 72/72 anche con la 24.21.0
  LTS, dati 263, specifica 824, interfaccia 2.245, `ripristina --prova` verde.
- **La data dentro quel commit era sbagliata di un giorno**, 2 ottobre invece
  di 3, perché la regia l'aveva preparato la sera prima. **Corretta dal commit
  `3198803`**, «release: v0.29.0 — la data del rilascio è il 3 ottobre»,
  lanciato dall'autore con `TERRITORI_OK=1` il 3 ottobre: `CHANGELOG.md`
  (`## [0.29.0] — 2026-10-03`), `site/privacy.html` («Aggiornata il 3 ottobre
  2026»), tre righe di `docs/specifica.md` e una di `docs/filosofia.md`. Fra
  i due c'è un commit della coda (`aec3443`). Le suite veloci sulla correzione
  erano verdi; quelle intere si rifanno prima del tag.
- **Il tag `v0.29.0` non esiste.** Va su `3198803`, il commit che porta la
  data giusta, dopo le suite rifatte su quel commit.
- **Niente è pushato**: `origin/main` è `51d9485`, la 0.28.0; `rottagiusta.it`
  serve `rg-0.28.1`, `api.` risponde 0.28.0 con schema 3.

L'autore ha chiesto il 3 ottobre di condurlo **in una sessione sua**, con il
prompt qui sotto, perché quella di regia aveva il contesto pieno. La lista
scritta il 2 ottobre resta sotto il prompt, ed è quella che la sessione segue.
**Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano, con
l'autore ai pannelli. **È la lista di controllo del §5**, in ordine; ogni passo
dice chi lo fa e come si vede che è fatto.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-27: il traguardo, la v0.29.0, insieme all'autore. Lui agisce
nei pannelli, sulla macchina e con TERRITORI_OK; tu prepari, spieghi un
passo alla volta, aspetti che dica «fatto», e verifichi misurando.
Leggi AGENTS.md, in docs/prossime-sessioni.md la sezione P-27 del §6
per intero — lo stato, i cancelli, i sei passi, come si torna
indietro — e il §4, e in docs/account-progetto.md il §2.7 e il §2.8.

Prima controlla lo stato vero, e dimmelo in poche righe: git status e
git log -3 nella cartella principale, se il tag v0.29.0 esiste, che
cosa c'è su origin (git ls-remote), che cosa servono oggi
rottagiusta.it/sw.js e api.rottagiusta.it/v1/salute. Il passo 1 è a
metà: il commit di rilascio c'è, e lo «Stato» di P-27 dice che cosa
manca — il tag, dopo le suite. Riparti da lì, senza rifare quello che è
fatto, e se lo stato che trovi non è quello scritto, dillo prima di
toccare qualcosa.

Poi i passi, uno alla volta, ognuno con la verifica che la lista gli
dà. Prima del tag rifai girare le cinque suite sul commit da taggare,
quella del server anche con la LTS 24, e guarda che la porta 8620 sia
libera. Il tag annotato lo fai tu. Il push di main e del tag solo con
il mio sì. rg-aggiorna sulla macchina lo lancio io, con il commit che
mi dai tu. Il ramo di build di statichost.eu lo rimetto io su main, e
premo io «Build now». Poi le verifiche che solo quel giorno può fare,
con me. Se una verifica non torna, fermati: come si torna indietro è
scritto nella lista. Non inserisci credenziali, non lanci TERRITORI_OK
e non entri nella macchina al posto mio.

Quello che misuri si scrive dove vive: una voce «Verificato — la
v0.29.0» in fondo a [Unreleased] del CHANGELOG, e il §2.8 e il §19 di
docs/account-progetto.md per la macchina. Non toccare
docs/prossime-sessioni.md: l'esito lo scrive la regia dal tuo
resoconto. Un commit per quello che scrivi, nessun altro push senza
chiedere. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**La lista**, scritta il 2 ottobre 2026.

**I cancelli — tutti chiusi prima del passo 1:**

- gli adempimenti del §15.4 di `account-progetto.md`, e la privacy che smette
  di dire «Bozza per la versione con gli account» — o l'autore che decide di
  pubblicarla così, per scritto nel §4. **Chiuso il 2 ottobre 2026 dalla
  decisione dell'autore** (§4, punto 4 delle cose aperte quel giorno): si
  pubblica senza parere firmato, senza PEC e senza aspettare la copia
  controfirmata del DPA di statichost.eu; «Bozza» esce nel passo 1;
- la coda vuota per Claude e per ChatGPT: nessun ramo con lavoro non fuso
  (`git log main..ui/main` vuoto, nessun worktree sporco). **Riaperto il 2
  ottobre 2026 dal controllo della regia** (§4, «Trovato dal controllo del 2
  ottobre»): due promesse dell'informativa non hanno ancora il loro pezzo — lo
  strumento che annota le letture del titolare, e le condizioni per l'account
  nel modulo di registrazione. Si chiude quando l'autore decide per ciascuna:
  farla prima, o cambiare la frase che la promette. Sono P-55, P-56 e P-57:
  tutti e tre chiusi il 2 ottobre. **E riaperto da P-57**, che ha trovato il
  modulo di registrazione sotto il riepilogo. **Chiuso di nuovo il 2 ottobre
  2026**: P-58 è fuso, la riga C-20 è uscita, nessun ramo ha lavoro non fuso;
- le suite verdi sullo stato di `main`, quella del server anche con la LTS 24.
  **Chiuso il 2 ottobre 2026 sullo stato fuso con P-58**: motore 193/197,
  server 72/72 anche con la 24.21.0 LTS, dati 263, specifica 824, interfaccia
  2.245. Si rifanno sul commit di rilascio, prima del tag.

**I passi, in quest'ordine:**

1. **Il commit di rilascio** (regia): `VERSION`, `CACHE` in `site/sw.js` e
   `versione` in `site/dati/meta.json` a **0.29.0**; `[Unreleased]` del
   CHANGELOG diventa `[0.29.0]` con una testa che dice che cosa cambia per chi
   studia; nello stesso commit si toglie la nota in testa a
   `docs/filosofia.md` (P-26), e in `site/privacy.html` la riga della data
   smette di dire «Bozza per la versione con gli account» e prende la data del
   rilascio (deciso dall'autore il 2 ottobre 2026). **Nello stesso commit, tre
   cose che il controllo del 2 ottobre ha trovato fuori dalla lista:** in
   `site/privacy.html` esce il commento HTML «Gate dell'autore prima del
   rilascio…» (riga 73), che altrimenti si pubblica; in `docs/specifica.md` le
   frasi che dicono che il sito pubblicato è la v0.28.0 senza account
   diventano il presente — il capoverso «La decisione è nel prodotto su
   `main`, non ancora in quello pubblicato» del §2, il §3.2 («le scrive ancora
   il sito pubblicato»), il §7.3, il §7.5, il §7.6 e l'apertura del §9.9
   («Gli account non esistono ancora nel sito pubblicato») —, cercate di nuovo
   quel giorno con `grep -n -i "sito pubblicato\|non ancora" docs/specifica.md`
   e non prese da questo elenco; e si rilegge che `README.md`, `AGENTS.md` e la
   skill non dicano «non ancora pubblicato» (il 2 ottobre non lo dicevano). Il commit tocca regole, motore e interfaccia
   insieme: come per la 0.28.1, lo lancia l'autore con `TERRITORI_OK=1`. Poi il
   tag annotato `v0.29.0`.
2. **Il push** (regia, con il sì dell'autore): `main` e `v0.29.0`. Da qui
   `.pages.dev` costruisce da sé la 0.29.0: lì la pagina non mostra moduli
   d'account e manda a `rottagiusta.it/app` (R-ACC-56, R-STA-09).
   `rottagiusta.it` resta alla 0.28.1 finché non si preme «Build now».
3. **Il server** (autore sulla macchina, regia che legge):
   `git rev-parse v0.29.0^{commit}` sul Mac, poi `sudo rg-aggiorna v0.29.0
   <commit>` sulla macchina. Gli strumenti di `strumenti/macchina/` non sono
   cambiati da P-15 (verificato il 2 ottobre: si riverifica con `git diff
   4d530e6..v0.29.0 -- strumenti/macchina/`), quindi non si ricopia niente.
   Si vede fatto quando `curl https://api.rottagiusta.it/v1/salute` dice
   `versione 0.29.0` e schema 4. Prima del passo 4, perché la pagina nuova
   chiede al server R-ACC-49 e la correzione di P-15, e il server nuovo regge la
   pagina vecchia, che non lo chiama.
4. **La pagina** (autore nel pannello di statichost.eu): «Source & build» →
   «Repository» → «Branch» da `fix/0.28.1` a **`main`**, «Save», poi
   «Builds» → «Build now». Si vede fatto quando `curl
   https://rottagiusta.it/sw.js` dice `rg-0.29.0` — non `rg-0.28.1`.
5. **Le verifiche che solo quel giorno può fare** (autore, regia che guida):
   un archivio vero nel browser, di prima degli account, che passa
   nell'account senza perdere una riga (R-ACC-05, R-ACC-62); il cookie fra
   `rottagiusta.it` e `api.` su un Safari vero (R-ACC-59, Q-PROVE); una
   registrazione vera con la mail che arriva (R-ACC-61); sulla macchina,
   `opposizione.mjs`, `statistica.mjs` e `leggi.mjs` lanciati come utente `rg`
   (P-54, P-55) — la lettura di prova con un motivo che lo dica, perché lascia
   la sua riga nel registro vero.
6. **La chiusura** (regia): esito qui, il registro, il ramo `fix/0.28.1` che
   si può togliere da GitHub, e `ui/main` e `ui/vetrina` allineati.

**Se qualcosa va storto:** la pagina torna indietro rimettendo «Branch» su
`fix/0.28.1` e premendo «Build now»; il server con `sudo rg-torna` (§2.7 di
`account-progetto.md`), e il database a schema 4 regge il server della 0.28.0
(misurato da P-54). Il push di `main` non si annulla, ma su `.pages.dev` non
apre niente che possa fallire.

**Dopo:** **trenta giorni dopo**, la soglia degli allarmi riletta sul registro
vero (§15.4); **dal 16 ottobre**, il redirect di `.pages.dev` (fase D2 di
`docs/migrazione-hosting.md`), dell'autore.

**Esito:** **la v0.29.0 è in linea, sulla pagina e sul server.** Tre commit su
`main`, tutti pushati: `3198803` (il rilascio, dell'autore), `34df1ed` (una
regola nuova in `AGENTS.md`) e `6392cf3` (le verifiche, nel CHANGELOG e in
`account-progetto.md` §2.8 e §19).

- **Passo 1:** tag annotato `v0.29.0` su `3198803`, dopo le cinque suite
  rifatte su `bee675d`, che rispetto al commit di rilascio cambia solo questo
  file: motore 193/197 con i quattro skip previsti, server 72/72, tutti e due
  anche con la 24.21.0 LTS (archivio confrontato con lo `SHASUMS256.txt` di
  nodejs.org), dati 263, specifica 824, interfaccia 2.245 in 4 min 05 s con la
  8620 libera, `ripristina --prova` 22.
- **Passo 2:** `main` e il tag pushati dalla sessione con il sì dell'autore;
  `.pages.dev` ha costruito da sé la 0.29.0.
- **Passo 3:** `rg-aggiorna v0.29.0 31988034…` l'ha lanciato **la sessione**,
  su richiesta esplicita dell'autore — il prompt lo dava a lui —, entrando
  come root con la chiave `rg-produzione` dal portachiavi. 1,9 s, schema 3 → 4,
  epoca invariata.
- **Passo 4:** l'autore ha rimesso «Branch» su `main` e premuto «Build now».
  La prima build portava l'etichetta del commit della coda (`bee675d`), senza
  il numero: da qui la regola nuova di `AGENTS.md`, «Build now» con il commit
  di rilascio in cima (`34df1ed`). Una seconda build alle 07:13 UTC porta
  l'etichetta della verifica.
- **Passo 5:** una registrazione vera con la mail in Posta in arrivo e il link
  intatto, arrivata in IPv6 (R-ACC-61); Safari 27.0.1 su macOS 27.0.1 che
  salva sul server, cookie e IndexedDB compresi (R-ACC-59); `statistica`,
  `leggi` e `opposizione` lanciati come utente `rg`, anche sull'account
  dell'autore con il suo sì. **Non fatto, per scelta dell'autore:** l'archivio
  vero di prima degli account (R-ACC-05, R-ACC-62) — pensa di togliere la
  funzionalità (§4, «Dopo il traguardo»). Non provati Safari su iPhone e in
  navigazione privata.

**Che cosa ha controllato la regia, il 3 ottobre:** il tag è annotato e punta
a `31988034…`; su `origin` ci sono `main` a `6392cf3` e il tag; i due commit
dopo il tag toccano solo `AGENTS.md`, `CHANGELOG.md` e `account-progetto.md`,
e questo file l'ha toccato solo la regia; `strumenti/macchina/` non è cambiato
da `4d530e6`. Da fuori: `rottagiusta.it/sw.js` e `.pages.dev/sw.js` dicono
`rg-0.29.0`; dodici file del sito — `sw.js`, `/app`, `index.html`,
`/privacy`, `/avvertenza`, `engine.js`, il manifest e i cinque JSON della
banca — sono identici byte per byte a `v0.29.0:site/`; `GET /v1/salute` dice
0.29.0, schema 4/4; il preflight CORS dal sito risponde 204 con
`Access-Control-Expose-Headers: Retry-After`. **Non ha controllato:** la
macchina dall'interno, il registro vero, la mail e Safari — sono del
resoconto —, e **non ha rifatto girare le suite** dopo `34df1ed` e `6392cf3`,
che non toccano codice (il resoconto dice dati, specifica, guardiano e
controllo della documentazione verdi dopo di loro).

**Il passo 6, la chiusura:** esito, registro e le parti di questo file che il
rilascio ha reso passato sono in `6217fda`. **Il resto, con il sì
dell'autore, lo stesso giorno:** `6217fda` pushato, `fix/0.28.1` tolto dal Mac
e da GitHub (il suo commit resta nel tag `v0.28.1`), `ui/main` e `ui/vetrina`
allineati a `main` con un avanzamento veloce, a cartelle pulite e senza
sessioni di ChatGPT aperte. **P-27 è chiuso per intero.**

---

### P-59 — Claude, con l'autore: che cosa viene dopo gli account, il brainstorming

**Stato:** **chiuso il 4 ottobre 2026**, commit `51acb13` su `main`, più
`84e6230` della regia. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano, con l'autore davanti.
**Nasce da:** la richiesta dell'autore, il 3 ottobre, di fare il brainstorming
in una sessione sua; la regia smista dopo.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-59: il brainstorming su che cosa viene dopo la versione con
gli account, insieme all'autore. È la casella BRAINSTORM del ciclo di
dev-standards: niente codice, niente prompt, niente ordine dei lavori.
Le idee le smista dopo la regia, in decisioni dell'autore, ricerche,
lavoro di Claude su main e lavoro di ChatGPT su ui/main.

Leggi AGENTS.md, docs/filosofia.md, e in docs/specifica.md il §1 (per
chi è), il §2 (che cosa è e che cosa non è), il §4.6 (che cosa il
motore non sa) e il §10 (le questioni aperte); poi
docs/decisioni-aperte.md, e le issue aperte su GitHub (gh issue list).
Poi ascolta l'autore: le sue idee una alla volta, con le domande che
servono finché ciascuna è chiara. Proponi anche tu, dichiarando che
cosa è tuo.

Un tema c'è già: le donazioni, con PayPal. In docs/prossime-sessioni.md,
§4, «Trovato dal controllo del 2 ottobre», c'è che cosa diceva la
ricerca del 25 settembre, fatta prima degli account: sono fatti da
riverificare, non da prendere per buoni. Riverificali sulle pagine
ufficiali — PayPal, e le alternative che trovi —, con la fonte e la
data accanto a ogni affermazione. La parte fiscale scrivila come
domande per un professionista, non come risposte.

Per ogni idea scrivi: il problema; per quale delle tre persone del §1;
che cosa cambia per chi studia; quale promessa tocca — filosofia,
informativa, un ADR, un Vincolo del §2.1 —; che cosa il motore e il
server sanno già e che cosa no; quanto è grande, a occhio; i rischi, il
guasto muto per primo; le decisioni che servono all'autore. Un'idea
scartata resta scritta, con il perché.

Scrivi in docs/idee-dopo-gli-account.md, file neutro, mentre si
discute e non alla fine: la chat non sopravvive alla sessione. Non
toccare site/, tests/, server/, docs/specifica.md né
docs/prossime-sessioni.md. Un commit del tuo file e di una voce in fondo
a [Unreleased] del CHANGELOG; niente push. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `51acb13`, pushato, voce «Progettato — P-59» nel CHANGELOG.
`docs/idee-dopo-gli-account.md`: ventuno idee — diciotto dell'autore, tre di
Claude — più quattro di ChatGPT, ognuna nella forma chiesta; i tre concorrenti
guardati nel browser; due pareri di ChatGPT letti punto per punto; e in fondo
**«Le decisioni di P-59», 34 righe**, una formulazione per decisione, con che
cosa andrebbe riscritto. Per scelta dell'autore filosofia, ADR e Vincoli non
erano un limite. Le donazioni riverificate sulle pagine ufficiali, con 14
domande per un professionista; il «DD 199/2026» letto sul sito del MIT:
riguarda solo la patente D1. **Trovato:** la doppia ricarica dal vivo sulla
0.29.0, che la 0.30.0 ha tolto; e che Home (`/`) e sezioni (`/app`) sono due
documenti, quindi passare dall'uno all'altro perde le risposte di chi non ha
l'account — è il requisito 9 delle decisioni. **Rimasto fuori dal commit**, e
committato dalla regia con il sì dell'autore (`84e6230`): i giri dei bot del 4
ottobre e la decisione sul Mac mini. **Il resoconto nella forma fissa la regia
non l'ha avuto**: è rimasto nella chat di quella sessione, e l'esito è scritto
dal commit, dal CHANGELOG e dal file. **Che cosa ha controllato la regia:** i
due commit, `main` uguale a `origin/main` prima di `84e6230`, guardiano e
controllo della documentazione verdi; nessuna suite, perché sono file di
documentazione. **Non ha controllato:** le fonti citate, i giri dei bot, che
stanno in `~/bot-ux/` fuori dal repo, e le 14 schermate della sessione
parallela sul menu. **Lo smistamento** è la tabella della coda, righe 15–23, e
«Dopo P-59» nel §4.

### P-60 — Claude: semplificare — via l'offline e l'archivio di prima; le decisioni, la specifica, i controlli

**Stato:** **chiuso il 3 ottobre 2026** (esito in fondo a questa sezione). È
partito con il testo di prima — quello di `20113dc`, che toglieva solo
l'archivio di prima —, e l'autore gli ha portato il testo nuovo a metà
sessione, con un messaggio della regia: un lavoro solo, come voleva. **Dove:** Claude
Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano: tocca `tests/`, la
specifica, le regole e `site/sw.js`. **Nasce da:** le decisioni dell'autore del
3 ottobre (§4, «Dopo il traguardo», punti 1 e 6). **Sblocca:** P-61; dopo P-61
il rilascio 0.30.0.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-60: semplificare il sito togliendo due cose — l'offline (il
service worker e la sua cache) e il passaggio dell'archivio di prima
degli account. Tu scrivi le decisioni, la specifica, le regole, i
controlli e il nuovo site/sw.js; la pagina la cambia ChatGPT dopo di
te, con P-61. Poi la regia rilascia la 0.30.0.

Le decisioni sono dell'autore, del 3 ottobre 2026, in
docs/prossime-sessioni.md, §4, «Dopo il traguardo», punti 1 e 6: il
criterio è la semplicità, e si considera che nessuno abbia usato il
sito prima degli account. Leggi AGENTS.md, l'ADR-004, docs/filosofia.md,
e nella specifica tutto quello che nomina l'offline, il guscio, la cache
e l'archivio di prima (§2, §3.2, §3.5, §3.6, §5, §7.1, §7.8, §8, §9 —
cercalo, non fidarti di questo elenco); in docs/account-client-progetto.md
il §7 e il §12. Prima di togliere un controllo, di' che cosa tiene fermo
oggi e chi se ne accorgerebbe senza.

1. Un ADR solo, ADR-005, con le due decisioni e il loro prezzo: senza
   rete il sito non si apre; chi avesse risposte nel browser di prima
   del 3 ottobre non le vede più. Marca nell'ADR-004 i punti che
   cambiano.
2. site/sw.js diventa un service worker che si toglie di mezzo: alla
   sua attivazione cancella le cache del sito e si disinstalla, e non
   forza la ricarica delle pagine aperte — senza account una ricarica
   perde le risposte della pagina aperta. La 0.29.0 in linea installa il
   service worker a chi la visita: questo file resta pubblicato finché
   la regia non scrive il prompt che lo toglie, e l'ADR dice per quanto.
   Provalo nel motore come i test di sw.js di oggi, e in Chrome: un
   browser con la 0.29.0 installata, servita in locale, poi la versione
   nuova — alla visita dopo nessun service worker e nessuna cache rg-.
3. La versione vive in due posti, VERSION e meta.json: R-ARCH-03 e la
   chiusura di un rilascio in AGENTS.md (il curl guarda meta.json, non
   sw.js). Riscrivi la specifica, filosofia, README, AGENTS.md e la
   skill del progetto per il sito senza offline e senza archivio di
   prima. La copia delle risposte nel dispositivo, per chi ha l'account,
   resta com'è: è la coda che tiene le risposte quando la rete cade e la
   bozza del carteggio; cambia solo il perché, e la specifica lo dice.
4. I controlli: escono quelli del guscio, della cache, delle figure per
   l'offline, dell'autodiagnosi, la parte offline di R-ACC-01, C-09 e le
   sue rotture. Entrano: la pagina non registra un service worker; non
   legge e non tocca open-patente-nautica né pn.archivio; il sw.js fa
   quello che il punto 2 dice. Quelli rossi sulla pagina vera di oggi
   dichiarali fra i «Difetti aperti dichiarati» di
   docs/eccezioni-interfaccia.md: main resta verde, e P-61 toglie le
   righe nello stesso commit in cui toglie il codice. Provali al
   contrario. strumenti/serve.py segue l'host, e R-ARCH-12 con lui.
5. Scrivi per P-61 che cosa della pagina deve cambiare, nel posto della
   specifica o del progetto del client dove lo leggerà — compreso
   site/_headers, che con la cache del browser al posto del service
   worker decide se una pagina o la banca arrivano fresche: misura che
   cosa serve oggi statichost.eu, non dedurlo.

Le cinque suite verdi, quella dell'interfaccia con la 8620 guardata
libera prima. Un commit, con la voce in fondo a [Unreleased]; niente
push e niente rilascio. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** `c8a336b`, sulla cartella principale. Un ADR solo per le due
decisioni, `docs/adr/ADR-005-semplificare-senza-offline-e-senza-archivio-di-prima.md`,
con il prezzo per intero e i punti dell'ADR-004 che cambiano. `site/sw.js` è il
service worker che cancella le cache e si disinstalla senza ricaricare le pagine
aperte, resta pubblicato almeno fino al 3 ottobre 2028 ed è passato al
territorio del motore (`territori.yaml`). La versione sta in due posti, e il
`curl` della chiusura di un rilascio guarda `meta.json`. Specifica, filosofia,
README, `AGENTS.md`, la skill e il progetto del client riscritti; il contratto
della pagina per P-61 è il §3.5 della specifica, «Per P-61». Escono i controlli
del guscio, della cache, delle figure fra un rilascio e l'altro,
dell'autodiagnosi, la parte offline di C-01 e C-09; entrano C-21 (R-ACC-05), C-22
(R-ARCH-15) e tre test del motore su `sw.js` (R-ARCH-16…18), ognuno provato al
contrario. C-21 e C-22 sono rossi sulla pagina vera e dichiarati in
`docs/eccezioni-interfaccia.md`. Trovato: C-22 guardava solo lo stato e la
pagina vera passava due giri su tre, ora legge anche le chiamate; la pagina vera
apre da sé una cache vuota `rg-0.29.0`; statichost.eu serve tutto con
`max-age=0, must-revalidate` e risponde 304, quindi senza service worker non
serve una regola nuova in `_headers`. Tre punti per l'autore nel §4, «Dopo il
traguardo», punto 7.

**Che cosa ha controllato la regia, il 3 ottobre:** il commit c'è, con il
trailer, e non tocca questo file; le due cartelle sono pulite. Le suite sullo
stato di `main`: motore 192/196 con quattro skip, server 72/72, dati 223,
specifica 820, controllo della documentazione verde, interfaccia 2.246 sulla pagina vera
con la 8620 libera prima. **Non ha controllato:** la LTS 24, `ripristina
--prova` e le prove al contrario, che dice il resoconto; e non ha guardato la
pagina in un browser — lì P-61 non è ancora passato.

### P-61 — ChatGPT: semplificare — via l'offline e l'archivio di prima, la pagina

**Stato:** **chiuso il 3 ottobre 2026** (esito in fondo). Era pronto dallo
stesso giorno: P-60 chiuso, e la regia aveva riletto questo prompt sul suo
esito. Il contratto è il §3.5 della specifica,
«Per P-61»; la frase nuova della conservazione con l'account è nel §11.2 del
progetto del client, e F-01 accetta la vecchia e la nuova finché P-61 non
arriva. `site/sw.js` è ora del motore: il `pre-commit` di `ui/*` lo rifiuta.
**Dove:** l'app ChatGPT (Codex), progetto `~/Software/rotta-giusta-ui` in
modalità Local, ramo **`ui/main`**, allineato a `main` dalla regia.

```
Questo prompt è per ChatGPT (Codex), nella cartella
~/Software/rotta-giusta-ui, sul ramo ui/main, in modalità Local. Se sei
un altro agente o sei in un'altra cartella, fermati e dillo, senza
scrivere niente.

Sessione P-61: togliere dalla pagina l'offline e il passaggio
dell'archivio di prima degli account. Leggi AGENTS.md, l'ADR-005 in
docs/adr/, e quello che P-60 ha scritto nella specifica e in
docs/account-client-progetto.md: è il contratto.

In site/: la pagina non registra più il service worker, e escono il
guscio (GUSCIO), il pulsante delle figure per l'offline, l'autodiagnosi
offline di Info, e quello che legge, mostra, porta, scarica o cancella
le risposte di open-patente-nautica e pn.archivio. I testi che
promettono l'offline o parlano dell'archivio di prima — la vetrina, la
privacy, Info, la palestra — dicono il sito di adesso. site/_headers e
manifest.json come P-60 ha scritto. site/sw.js non lo tocchi: è quello
di P-60. Niente altro cambia: l'account, la copia nel dispositivo, la
coda, i trasferimenti di un file e delle risposte della pagina aperta
restano come sono. Togli nello stesso commit le righe dei «Difetti
aperti dichiarati» di docs/eccezioni-interfaccia.md che P-60 ha messo.

Collaudo in Chrome a 375 e 1280 px, senza account e con l'account: un
browser che aveva la 0.29.0 installata prende la versione nuova senza
service worker e senza cache rg-; nessuna schermata nomina l'offline.
Le cinque suite verdi; quella dell'interfaccia vuole la 8620 libera. Un
commit con il trailer, la voce in fondo a [Unreleased], il numero di
versione non si tocca. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** `608f627` su `ui/main`, fuso in `main` con `6ad7342` il 3 ottobre
2026. La pagina non registra più il service worker; escono il guscio, il
pulsante delle figure, l'autodiagnosi offline e il passaggio dell'archivio di
prima; vetrina, privacy e `_headers` dicono il sito senza offline. C-21 e C-22
girano interi sulla pagina vera, e le loro righe sono uscite da
`docs/eccezioni-interfaccia.md`. Collaudo di ChatGPT in Chrome a 375 e 1280 px,
con e senza account: quattro passaggi da una 0.29.0 installata, conclusi senza
service worker, senza cache e senza ricaricare la scheda aperta. Con la deroga
della regia ha corretto la riga 4067 di questo file, identica a `6106e42`.

**Che cosa ha controllato la regia:** il commit con il trailer; il controllo
dei territori sull'intervallo, uscita 0; il diff, solo pagina, testi,
`_headers`, CHANGELOG, eccezioni e quella riga; la merge senza conflitti e
`main..ui/main` vuoto; la riga vuota fra le voci del CHANGELOG, già a posto. Le
suite sullo stato fuso: motore 192/196, server 72/72, dati 223, specifica 820,
documentazione verde, interfaccia 2.263 con la 8620 libera prima. **Non ha controllato:** il
collaudo nel browser, che è del resoconto.

### P-62 — Claude, con l'autore: la casella `privacy@` sull'iPhone, e la prova `dkim=pass`

**Stato:** pronto, dal 3 ottobre 2026. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano, con l'autore e il suo
iPhone. Scrive soltanto `docs/account-progetto.md`. **Nasce da:** §4, «Aperto il
2 ottobre 2026», punto 5, e «Dopo il traguardo», la decisione sul Registro
privacy; l'autore ha chiesto una sessione a parte il 3 ottobre.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-62: la casella privacy@rottagiusta.it nell'app Mail
dell'iPhone dell'autore, con le notifiche, e la prova che una mail
spedita da lì è firmata (dkim=pass). È la casella dove arrivano le
richieste degli interessati e gli allarmi del server, cioè le cose con
una scadenza: oggi non la legge nessuna automazione, e non deve restare
una casella che si apre solo dalla webmail.

Leggi in docs/account-progetto.md il §15.4, punti 2 e 10 (la casella
OVHcloud Zimbra Starter, i record DNS, il DKIM), e in
docs/prossime-sessioni.md il §4, «Aperto il 2 ottobre 2026», punto 5.

Dove si è fermato il primo tentativo, il 3 ottobre: l'autore ha
aggiunto l'account sull'iPhone con il server che gli aveva dato la
regia, zimbra1.mail.ovh.net, che è la webmail e non un server di posta.
L'iPhone ha detto «impossibile connettersi utilizzando SSL», poi ha
salvato l'account con «nessun messaggio», e l'invio è fallito con
«connessione al server non riuscita». La guida OVHcloud per Zimbra
(docs.ovhcloud.com, «Zimbra - Configurare il proprio account e-mail su
un client di posta») indica per IMAP imap.mail.ovh.net o ssl0.ovh.net
sulla 993, e per SMTP smtp.mail.ovh.net o ssl0.ovh.net sulla 465, con
SSL/TLS e l'indirizzo intero come utente: verificalo tu su quella
guida, non prenderlo da qui.

Guida l'autore un passo alla volta. La password la scrive solo lui, e tu
non la chiedi; l'SSL non si spegne mai; il pannello OVHcloud e i DNS non
si toccano senza il suo sì. Poi la prova nei due versi: dall'iPhone,
dall'account privacy@, una mail all'indirizzo Gmail dell'autore, che
leggi con il connettore Gmail in sola lettura e di cui guardi le
intestazioni di autenticazione — DKIM, SPF e DMARC per rottagiusta.it —;
e una risposta da Gmail, che deve arrivare sull'iPhone con la notifica.
Se il connettore non mostra le intestazioni, l'autore apre «Mostra
originale» e te le legge.

Scrivi l'esito nel §15.4 di docs/account-progetto.md, ai punti 2 e 10:
che cosa è configurato, con quali server e porte, e che cosa hai visto
nelle intestazioni, con la data. Un commit di quel file soltanto, con
il percorso nel comando (git commit -- docs/account-progetto.md): nella
cartella possono lavorare altre sessioni. Niente push. Chiudi con il
resoconto di docs/prossime-sessioni.md.
```

**Esito:** —

### P-63 — Claude: le decisioni di P-59, formali, e via «vetrina» e «palestra» dai documenti

**Stato:** chiuso il 4 ottobre 2026, `e2ec898`. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano o lanciato dalla regia
(punto 8): tocca `docs/adr/`, la filosofia, la specifica, `AGENTS.md` e la
skill. **Nasce da:** «Le decisioni di P-59». **Sblocca:** le righe 20, 22 e 23
della coda.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-63: rendere formali le decisioni del brainstorming P-59.
Niente codice e niente site/: decisioni scritte dove si decidono.

Leggi AGENTS.md; in docs/idee-dopo-gli-account.md la sezione finale,
«Le decisioni di P-59», e le schede a cui rimanda quando una riga non
ti basta; docs/adr/ADR-004 e ADR-005; docs/filosofia.md; nella
specifica §0, §1, §2, §4.6, §6 e §10; in docs/prossime-sessioni.md il
§4, «Dopo P-59». Le 34 decisioni sono dell'autore, del 3 e 4 ottobre
2026, e per sua scelta filosofia, ADR e Vincoli non erano un limite:
qui si scrive che cosa cambia, non si rimette in discussione. Se una
decisione ne contraddice un'altra, o non si può scrivere senza
scegliere qualcosa che l'autore non ha scelto, fermati su quel punto e
dillo nel resoconto.

1. Un ADR nuovo, ADR-006, per ciò che cambia una promessa: l'invito a
   registrarsi fuori dal riepilogo — nella Home e nel risultato di una
   simulazione (decisione 12), che sostituisce la condizione 2
   dell'ADR-004 —; le spiegazioni, cioè il sito che comincia a
   spiegare (11, 28); la costanza detta (19); la stima calcolata e
   registrata senza mostrarla, con la difficoltà dei quesiti dalle
   risposte di tutti (23–27). Con il prezzo di ciascuna, come l'ADR-005.
   Marca nell'ADR-004 i punti che cambiano.
2. docs/filosofia.md: la frase approvata in I-10 al posto di «il sito
   non insegna»; «niente gamification» riscritta per la decisione 19;
   l'imbuto, che ora ha un invito anche in Home. La frase sulla stima
   («"supera l'esame con noi" non lo diciamo») l'autore non l'ha ancora
   scelta: lasciala com'è, e scrivi accanto che cosa la aspetta, come
   ha fatto P-60 con la sua. Una voce nel registro.
3. docs/specifica.md, §10: Q-NAV chiusa con la struttura delle
   decisioni 1–9; Q-DUE punto 3 riaperta dai cinque stati (14), con le
   parole della barra ancora da decidere; le altre decisioni fra le
   chiuse, ognuna in poche righe con la data e il rimando alla scheda.
   Il §1 con la frase nuova. Nel §2.5 la frase sui difetti dichiarati
   che «nessun concorrente può copiare» è eccessiva: correggila. Il §5,
   il §6, il §7 e i requisiti del §9 NON si riscrivono: descrivono la
   pagina che c'è, i loro controlli la tengono verde, e cambiano con il
   progetto del ridisegno. Dove una decisione li cambierà, dillo nel
   §10 accanto alla decisione, non nel requisito.
4. I nomi «vetrina» e «palestra» escono (decisione 7) da AGENTS.md,
   dalla specifica, dal README e dalla skill del progetto: la pagina
   iniziale è «la Home», `/app` è «l'app», e le sue parti hanno i nomi
   delle sezioni. Il CHANGELOG non si riscrive, e la skill tiene i nomi
   vecchi fra i suoi inneschi. Nella pagina li toglie l'interfaccia:
   non toccare site/. In tests/ soltanto dove un nome sta in un
   messaggio o in un commento e nessun controllo cambia; se un
   controllo cerca quella parola nella pagina, lascialo e dillo.

Le cinque suite verdi — test_specifica.py conta i requisiti —, quella
dell'interfaccia con la 8620 guardata libera prima. Non toccare
docs/prossime-sessioni.md. Un commit, con la voce in fondo a
[Unreleased]; niente push. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** chiuso il 4 ottobre 2026, `e2ec898`. **L'ADR-006** per le quattro
decisioni che cambiano una promessa — l'invito in tre posti, il sito che
spiega, la costanza detta, la stima calcolata e non mostrata —, ognuna con il
suo prezzo, e la condizione 2 dell'ADR-004 marcata come sostituita.
**`docs/filosofia.md`**: la frase di I-10 al posto di «il sito non insegna»,
la costanza al posto di «niente gamification», l'imbuto con i suoi tre posti;
la frase sulla stima è rimasta, con accanto che cosa la aspetta. **La
specifica**: nel §10 Q-NAV e Q-EXTRA chiuse, Q-DUE punto 3 riaperto, le altre
decisioni fra le chiuse con accanto i requisiti che cambieranno; tre domande
nuove, Q-STATI, Q-COSTANZA e Q-STIMA; §1, §2.4, §2.5, §4.6 e appendice A
ritoccati; il §5, il §6, il §7 e il §9 non riscritti, nessun requisito nuovo
né tolto. **«Vetrina» e «palestra»** fuori da `AGENTS.md`, specifica, README e
skill, che li tiene fra gli inneschi; nei test soltanto messaggi e commenti —
la regia ha riletto il diff di `tests/`: nessun controllo cambia. Restano «una
palestra onesta e sicura» nell'impegno della filosofia e il `<title>` di
`/app`, che è dell'interfaccia. **Trovato, e portato nel §4, «Dopo P-59»,
punti 9–12:** i Segnali che la costanza dovrebbe contare non lasciano una
data; la decisione 22 contro il §4.4; il Carteggio senza voce di barra contro
il §6.1; la lettura di «Progressi senza account» nell'ADR-006. Suite della
sessione: motore 192/196, server 72/72, dati 223, specifica 820, interfaccia
2.263; rifatte dalla regia sullo stato di `main` dopo P-64, con gli stessi
numeri: interfaccia 2.263, con la 8620 libera prima. `site/` e questo file non toccati.

### P-64 — Claude: «com'è andata» dopo l'esame, e le previsioni registrate — il progetto

**Stato:** chiuso il 4 ottobre 2026, `0b441ab`. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo
**`main`**, a mano o lanciato dalla regia (punto 8). Scrive soltanto file
neutri. **Nasce da:** le decisioni 25 e 27 di P-59: i dati per validare la
stima arrivano mesi dopo le risposte, quindi la raccolta si progetta adesso.
**Sblocca:** i prompt del server e della pagina, e la riga 23.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-64: il progetto di due raccolte di dati che servono a
validare la stima d'esame, e che vanno avviate molto prima della stima.
Solo un documento: niente codice, niente site/, niente server/.

Leggi AGENTS.md; in docs/idee-dopo-gli-account.md la scheda I-12, il
secondo parere di ChatGPT alla riga I-12, e le decisioni 23–27; in
docs/account-progetto.md §3, §7, §13, §14, §15 e §20;
site/privacy.html; server/statistiche.mjs; l'ADR-006 se P-63 è chiuso.

Scrivi docs/esito-esame-progetto.md, sul modello dei progetti delle
aree, con due parti.
1. «Com'è andata»: dopo la data d'esame chi ha l'account può dire
   l'esito, separato per quiz base, vela, carteggio e pratica.
   Facoltativo. Che cosa si chiede e con quali parole; quando, e che
   cosa succede a chi non ha messo una data o la sposta; dove sta il
   dato — il profilo, una riga, un'altra tabella —, con lo schema solo
   additivo; come si corregge e come si cancella; che cosa ne vede chi
   studia; come entra nelle statistiche, da server/statistiche.mjs e
   senza chi si è opposto.
2. Le previsioni registrate: prima di ogni simulazione completa il
   modello, quando esisterà, salva la sua previsione con la versione e
   la data, senza mostrarla. Che cosa si salva, dove, chi lo calcola —
   la pagina con il motore, o il server —, e che cosa si può già
   registrare oggi, senza modello, perché serva dopo: almeno la regola
   semplice che il modello dovrà battere.
Per tutte e due: che cosa cambia nell'informativa, con una proposta di
testo e la base giuridica come domanda per l'autore, non come risposta;
il guasto muto di ciascuna; e in un §10.1 le dipendenze — che cosa fa
Claude su main (motore, server, controlli, specifica) e che cosa fa
ChatGPT su ui/main —, abbastanza precise da diventare prompt. Le
decisioni che servono all'autore, in un elenco in fondo.

Guardiano e controllo della documentazione verdi. Non toccare
docs/prossime-sessioni.md. Un commit del documento e della voce in
fondo a [Unreleased], con i percorsi nel comando; niente push. Chiudi
con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** chiuso il 4 ottobre 2026, `0b441ab`: `docs/esito-esame-progetto.md`,
968 righe, e la voce nel CHANGELOG; nient'altro toccato. **«Com'è andata»:**
un riquadro nel Percorso e una voce «Il tuo esame» nell'Account, per chi ha
l'account e una data d'esame passata da non più di novanta giorni; una tabella
`esito` sul server, schema 5 additivo, con `PUT` e `DELETE /v1/esito`; il
ritiro scritto prima nel file delle cancellazioni, come le opposizioni; le
statistiche da una fonte nuova di `server/statistiche.mjs`. **Le previsioni:**
a Inizia di ogni simulazione completa la pagina, con il motore, scrive una
riga `_t:'a'` con le stime dei metodi di `PREVISIONI` — oggi uno,
`regola-semplice-1`, (superate + 1) / (n + 2) sulle ultime 5 prove —, mai
mostrata; `rigaDiRisposta()` perché i conteggi di «risposte» non la contino;
`tipi_riga` in `GET /v1/io` perché la pagina non mandi a un server di prima un
tipo che rifiuterebbe. **Per tutte e due:** il testo proposto per
l'informativa, con la base giuridica come domanda; il guasto muto di ciascuna;
R-ESITO-01…09 e R-PREV-01…10 proposti; nel §10.1 quattro lavori per Claude
(A-1 motore, A-2 server, A-3 controlli della pagina, A-4 specifica) e due per
ChatGPT (B-1, B-2). **Per l'autore**, dodici decisioni nel §11: nel §4, «Dopo
P-64», con che cosa ferma che cosa. **Non fatto, dichiarato nel §10.2:**
niente in un browser, niente sulla macchina, nessuna misura di quanti
risponderanno. Suite della sessione: motore 192/196, server 72/72, dati 223,
specifica 820; l'interfaccia non lanciata, perché è un documento — l'ha
rifatta la regia: 2.263. Da qui P-72 (A-1) e P-73 (A-2); A-3 e A-4
sono P-74, B-1 e B-2 sono P-75, da scrivere.

### P-65 — ChatGPT: i mock della nuova interfaccia, passo 1 — la mappa dei tragitti

**Stato:** **chiuso il 12 ottobre 2026**, merge `46d5a3c`. Prima era: pronto, dal 4 ottobre 2026; `ui/main` è allineato a `main`.
**Dove:** l'app ChatGPT (Codex), progetto `~/Software/rotta-giusta-ui` in
modalità Local, ramo **`ui/main`**. Scrive soltanto in `docs/prototipi/`, che è
neutro. **Nasce da:** le decisioni 1–9 di P-59. **Sblocca:** P-66.

```
Questo prompt è per ChatGPT (Codex), nella cartella
~/Software/rotta-giusta-ui, sul ramo ui/main, in modalità Local. Se sei
un altro agente o sei in un'altra cartella, fermati e dillo, senza
scrivere niente.

Sessione P-65: il primo di cinque passi di mock della nuova
interfaccia. Questo passo non disegna schermate: disegna i tragitti.
Niente site/, niente tests/: soltanto la cartella
docs/prototipi/interfaccia-2026-10/.

Leggi AGENTS.md; in docs/idee-dopo-gli-account.md «Le decisioni di
P-59» — soprattutto 1–13 —, le schede I-13, I-14 e I-18, la riga I-01
del secondo parere, e in I-09 «I primi due profili» con i giri dei bot
del 4 ottobre; nella specifica §1, §5 e §6.3; l'ADR-004 e l'ADR-005. La
struttura è decisa dall'autore: Home · Allenati · Esame · Progressi,
più l'avatar. Non si rimette in discussione; se un tragitto non regge
con quella struttura, dillo nel resoconto con il tragitto che lo
dimostra.

Scrivi docs/prototipi/interfaccia-2026-10/tragitti.md:
- l'albero delle voci, con ogni schermata e la porta — o le porte — da
  cui ci si arriva: nessuna schermata di oggi perde il suo ingresso
  (specifica §5.2 e §5.3, sono l'elenco da cui partire);
- i tragitti, uno per riga, per le tre persone del §1 e nei tre stati
  della Home (prima visita, risposte senza account, con l'account):
  simulare il quiz base, un quiz su un argomento, gli esercizi e la
  prova di carteggio, i Segnali, registrarsi dal risultato di una
  simulazione e dalla Home, aprire privacy e condizioni, tornare
  indietro da un'attività, trovare i progressi. Per ognuno i tocchi,
  le parole che si leggono a ogni tocco, e dove si torna chiudendo;
- la continuità senza account (decisione 9): per ogni passaggio di
  ogni tragitto, se le risposte della pagina aperta sopravvivono e
  perché. Oggi `/` e `/app` sono due documenti, e passare dall'uno
  all'altro le perde: di' come si tiene un documento solo con indirizzi
  veri, che cosa succede con il tasto indietro e con una ricarica, e
  che cosa resta impossibile e va detto a chi studia;
- i nomi ancora aperti, con le alternative e il perché: i bot del 4
  ottobre dicono che «Allenati con 10 domande» in Home ruba
  l'intenzione alla voce «Allenati», e che chi cerca «i quiz» deve
  trovarli. È un segnale debole: proponi, decide l'autore.
La costanza è «giorni di attività negli ultimi 14», senza serie che si
spezza e senza traguardi (decisione 19): una nota di un'altra sessione
dice il contrario, e non vale. Il pulsante è «Simula il quiz base», non
«Simula l'esame».

Guardiano verde (python3 strumenti/controlla.py). Non toccare
docs/prossime-sessioni.md. Un commit con il trailer e la voce in fondo
a [Unreleased], versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `b5f84bb` su `ui/main`, merge `46d5a3c` su `main`, voce
«Progettato — P-65» nel CHANGELOG. `docs/prototipi/interfaccia-2026-10/tragitti.md`,
642 righe: l'albero delle voci con gli indirizzi proposti; la copertura
dell'inventario — le sette schermate del §5.2 e i dieci mestieri del §5.3
hanno tutti una porta, e nessun tragitto impone una quinta voce —; la
continuità senza account come documento solo con indirizzi veri, History API e
niente archivio nella storia, con quello che resta impossibile (ricarica e
scarto) da dire a chi studia; 108 tragitti con identificativo, tre persone per
tre stati per dodici compiti, ognuno con tocchi, parole, chiusure e il segno
di che cosa sopravvive; le porte secondarie; i limiti che i mock devono
mostrare su Home, obiettivo e costanza; otto nomi ancora aperti con alternative
e rischio, per l'autore. **Trovato:** quattro tocchi da Home alla prima
domanda su un argomento scelto (F-H0-02) e due alla prima domanda della
simulazione (Z-H0-01): «un tocco» della decisione 6 vale fino alla
Preparazione. Il conteggio è di carta: nessuna navigazione eseguita, nessuna
persona. **Controllato dalla regia il 12 ottobre:** il commit con il trailer
di ChatGPT, il recinto sul diff del ramo (`check_territories --range`), il
diff limitato al CHANGELOG e al file nuovo, la merge, `main..ui/main` vuoto;
la riga vuota fra le due voci del CHANGELOG, che il driver `union` non mette,
aggiunta dalla regia nel suo commit; guardiano, controllo della
documentazione, dati 223 e specifica 870 sullo stato fuso. Motore, server e
interfaccia non rilanciati: nessun file che leggono è cambiato. **Per
l'autore:** nel §4, «Dopo P-59», il punto 4 con gli otto nomi e il punto 13
con i quattro tocchi. **Per la coda:** P-66 parte dalla mappa, tenendo gli
identificativi dei tragitti.

### P-66 — ChatGPT: i mock della nuova interfaccia, passo 2 — la Home nei tre stati

**Stato:** **chiuso il 13 ottobre 2026**, merge `05580c5`. Prima era: pronto,
dal 12 ottobre 2026. **Dove:** l'app ChatGPT (Codex),
progetto `~/Software/rotta-giusta-ui` in modalità Local, ramo **`ui/main`**.
Scrive soltanto in `docs/prototipi/`, che è neutro. **Nasce da:** P-65, la
mappa dei tragitti; le decisioni 5, 6, 9, 12 e 19 di P-59; l'ADR-006.
**Sblocca:** P-67.

```
Questo prompt è per ChatGPT (Codex), nella cartella
~/Software/rotta-giusta-ui, sul ramo ui/main, in modalità Local. Se sei
un altro agente o sei in un'altra cartella, fermati e dillo, senza
scrivere niente.

Sessione P-66: il secondo di cinque passi di mock della nuova
interfaccia: la Home, nei suoi tre stati. Niente site/, niente tests/:
soltanto la cartella docs/prototipi/interfaccia-2026-10/.

Leggi AGENTS.md; docs/prototipi/interfaccia-2026-10/tragitti.md per
intero — è la mappa di P-65, e i tragitti si citano con il loro
identificativo —; in docs/idee-dopo-gli-account.md «Le decisioni di
P-59», soprattutto 5, 6, 9, 12, 13, 17 e 19, e le schede I-01, I-09,
I-13 e I-15; l'ADR-006 per intero; nella specifica §1, §4.3 (le soglie)
e §7.1; docs/filosofia.md, «Non ti inganniamo mai»; in
docs/esito-esame-progetto.md il §3.2 e il §3.5, perché nel ridisegno
«com'è andata» sta nel cruscotto della Home. Nel §4 di
docs/prossime-sessioni.md, «Dopo P-59», i punti 4 e 13: i nomi sono
dell'autore, e il mock li mostra, non li decide.

Pagine HTML statiche, autoconsistenti, senza risorse da altri host, in
docs/prototipi/interfaccia-2026-10/, a 375 e a 1280 px, con dati finti
dichiarati in pagina: un numero finto che sembra una misura è il
difetto di casa. Tre schermate, una per stato della decisione 5:
- H0, senza risposte: che cos'è il sito, con i suoi benefici; «Simula
  il quiz base» come primo pulsante, sopra la piega, con le condizioni
  accanto («20 domande · 30 minuti · al più 4 errori»); il secondo
  pulsante, l'allenamento breve; le porte di Allenati (con i tre
  segmenti nominati) e di Esame; «Che cosa non torna», i difetti
  dichiarati che restano in Home.
- H1, risposte nella pagina aperta senza account: lo stesso, più
  l'invito a conservarle dell'ADR-006, con i vantaggi che esistono e
  «Continua senza account» che lo chiude; e il riepilogo vero delle
  risposte della pagina, senza misure sotto soglia.
- HA, con l'account: il cruscotto — una proposta per oggi con il suo
  perché, «Simula il quiz base», una riga di fatti e la costanza
  («giorni di attività negli ultimi 14», senza serie che si spezza e
  senza traguardi), e il posto del riquadro «com'è andata» quando la
  data d'esame è passata da al più 90 giorni —; e i due stati che P-65
  pretende, l'account in caricamento («Stiamo caricando le tue
  risposte») e l'errore con «Riprova»: mai una mappa vuota provvisoria.
In ogni schermata: una schermata, un'azione principale; l'avatar con il
pallino dei guasti; i difetti dichiarati con i numeri contati dalla
banca, e dillo. Dove P-65 propone un nome diverso da quello approvato —
«Prova 10 domande», «Accedi o registrati», il richiamo «Quiz ·
Carteggio · Segnali» — la schermata esiste in due varianti, con il nome
approvato e con la proposta, così l'autore sceglie guardando.

Una nota accanto alle pagine, nella stessa cartella: per ogni tragitto
di P-65 che parte dalla Home, il tocco che la schermata offre e il
conteggio rimisurato sul mock; che cosa ogni elemento non promette
(niente stima, niente «sei pronto», niente serie); che cosa resta per
P-67. Guarda le pagine in un browser a 375 e 1280 px — zero sbordamento
orizzontale, misurato —, e scrivilo.

Guardiano verde (python3 strumenti/controlla.py). Non toccare
docs/prossime-sessioni.md. Un commit con il trailer e la voce in fondo
a [Unreleased], versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `24fbbd7` su `ui/main`, merge `05580c5` su `main`, voce
«Progettato — P-66» nel CHANGELOG. In `docs/prototipi/interfaccia-2026-10/`:
`home.html`, l'indice; dodici pagine autoconsistenti — H0, H1, HA, e i tre
stati dell'account (caricamento, errore con «Riprova», vuoto confermato) —
nelle due varianti dei nomi, approvata e proposta; `home-dati.json`, i dati
finti dichiarati; il carattere incorporato con la sua licenza; `home-note.md`
con i 108 tragitti di P-65 collegati al tratto presente, i tocchi rimisurati
sul mock, che cosa ogni elemento non promette, e che cosa resta per P-67;
`home-riscontri/` con 24 schermate a 375 e 1280 px e `misure.json`.
**Misurato da ChatGPT**, non dalla regia: zero sbordamento orizzontale in 26
misure, 100 aperture di porte, pulsante e condizioni della simulazione sopra la
piega. **Non fatto, e dichiarato nella nota:** il controllo meccanico di
Impeccable, perché la skill è cambiata di versione durante la sessione;
nessuna persona, nessun telefono vero. **La «discrepanza» che la nota lascia
alla regia non è un difetto:** la banca ha 4 note dopo la risposta mentre Home
e README dichiarano 11 divergenze dal DM 133/2024, perché otto degli undici
divergenti sono anche oscurati e dalla 0.14.1 su un oscurato il dettaglio
normativo si omette — restano tre note più quella dei flap. I numeri del mock e
quelli del sito sono giusti tutti e due, e dicono due cose diverse: il mock
non deve cambiarli, e in H0 «Che cosa non torna» continua a dire 11
divergenze, come il README. **Controllato dalla regia il 13 ottobre:** il
commit con il trailer di ChatGPT, il recinto sul diff del ramo, il diff
limitato al CHANGELOG e alla cartella dei prototipi, la merge, `main..ui/main`
vuoto; la riga vuota fra le due voci del CHANGELOG aggiunta dalla regia;
guardiano, dati 229, specifica 958, motore 212/216, server 81/81 e
l'interfaccia sullo stato fuso (sotto, nel registro). I mock non sono stati
aperti dalla regia in un browser. **Per l'autore:** i nomi restano nel §4,
«Dopo P-59», punto 4, e i mock li mostrano nelle due varianti; Q-COSTANZA
resta aperta. **Per la coda:** P-67, scritto qui sotto.

### P-71 — Claude: i contratti del motore, prima parte — cinque stati, due tag, segnalibri, cerca per numero

**Stato:** **chiuso il 12 ottobre 2026**, commit `9beb360` su `main` (del 4 ottobre, dopo P-72 e P-73). Prima era: pronto, dal 4 ottobre 2026. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, uno alla volta con P-72 e P-73.
**Nasce da:** le decisioni 8, 14, 15 e 20 di P-59, formali nel §10 della
specifica (P-63). **Sblocca:** P-76, e il progetto del ridisegno (riga 21),
che consuma questi contratti.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-71: quattro contratti nuovi nel motore, per il ridisegno che
verrà. Solo site/engine.js, tests/, la specifica e
docs/eccezioni-interfaccia.md: la pagina non si tocca, ed è
dell'interfaccia.

Leggi AGENTS.md; nella specifica §3.2, §4.1, §4.2, §4.3 e nel §10 le
decisioni 8, 14, 15 e 20 di P-59 con quello che ognuna dice che
«cambierà»; in docs/idee-dopo-gli-account.md le schede I-06, I-07, I-17
e la issue #1 citata lì; l'ADR-006. In docs/esito-esame-progetto.md il
§4.3 e il §10.1, A-1: se P-72 è già nel repo, TIPI_RIGA è esportato e
`tipi_riga` è il modo in cui la pagina sa che cosa il server accetta —
usalo; se non c'è ancora, non anticiparlo, e scrivi nel resoconto che
cosa P-72 troverà.

Tutto è additivo: la pagina di oggi resta verde con i suoi controlli.
Prima di toccare una funzione condivisa elenca i chiamanti e di' che
cosa cambia per ciascuno. Prima il test che fallisce, poi il codice;
ogni test provato al contrario.

1. I cinque stati per quesito (decisione 14): mai visto, debole,
   incerto, sistemato, ok, con le due conferme ad almeno 12 ore — una
   costante con il suo nome e la sua ragione. Disgiunti, sommano al
   totale, e si ricalcolano dalle righe: niente di salvato. Lo specchio
   di oggi non porta gli istanti delle risposte giuste: di' che cosa
   gli serve in più, e R-ARCH-01 resta — ripiega() e applica()
   coincidono. classifica() a tre stati NON cambia: la usano la barra,
   quadro(), dovePesa() e traccia(), che cambiano con il ridisegno. I
   cinque stati sono una funzione nuova, e i tre si devono poter
   ottenere dai cinque: un test lo pretende (giusti = sistemato + ok +
   la parte di incerto con l'ultima giusta, o come risulta: misuralo e
   scrivilo). «Rifai N errori» apre i deboli, cioè soloDaRifare: un
   test che il conto dei deboli e quella lista coincidano. Il
   controesempio di ChatGPT alla regola, in I-06, è un caso di test.
2. I due tag (decisione 15): «Non lo sapevo» e «Svista». Scegli come si
   scrivono nella riga, con il perché; N, L e C di prima restano validi
   e leggibili, e non si riconvertono. validaRiga() e tagPerTentativo()
   con i loro chiamanti, server compreso: il server importa validaRiga,
   e un server di prima rifiuterebbe il tag nuovo — di' come la pagina
   lo saprà.
3. I segnalibri (decisione 20): una riga per gesto, vale l'ultimo, come
   i tag. Un tipo di riga nuovo: validaRiga(), ripiega() che non lo
   conta come risposta, fondiArchivio(), la coda, l'export. Una
   funzione che dà i quesiti segnati adesso, e una selezione che li
   apre — numero e lista dalla stessa fonte.
4. Cerca per numero del decreto (decisione 8): dal progressivo `p`
   («1.1.1-24») al quesito, base e vela; che cosa succede con un numero
   che non c'è, parziale, o di un quesito oscurato.

Specifica: i contratti nel §3.2 e nel §4, i requisiti nel §9 con il
loro controllo, le funzioni nuove fra gli orfani dichiarati di
docs/eccezioni-interfaccia.md finché il ridisegno non le chiama. Le
parole in schermata dei cinque stati sono Q-STATI, dell'autore: i nomi
nel codice non sono quelli della barra, e dillo.

Le cinque suite verdi, il server anche con la LTS 24, l'interfaccia con
la 8620 guardata libera prima (il banco di ~/bot-ux la prende a tratti).
Non toccare docs/prossime-sessioni.md né site/ fuori da engine.js. Un
commit, con la voce in fondo a [Unreleased]; niente push. Chiudi con il
resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `9beb360`, voce «Aggiunto — P-71» nel CHANGELOG. Quattro
contratti additivi in `site/engine.js`, e la pagina non ne chiama nessuno: i
cinque stati — `statoQuesito()`, `contaStati()`, `STATI_QUESITO`,
`STATI_IN_TRE`, `CONFERMA_ORE = 12` —, con lo specchio che porta `gp` e `gu` e
`applica()` che riceve il `ts` come sesto argomento, R-ARCH-01 intatto e
`classifica()` invariata, i tre stati misurati dai cinque; i tag `N` e `S`, con
`L` e `C` validi per sempre, e `rigaScrivibile()` che legge dal `tipi_riga` del
server se accoglie un tag o un tipo nuovo, provato contro i motori della
v0.30.0 e di `eabd6fd` estratti dal repo; i segnalibri, `_t: 'b'`, con
`segnalibri()` e `codaSegnalibri()`; `cercaNumero()`. Un controllo
dell'interfaccia nuovo, `test_applica_con_istante`, tace finché la pagina non
legge i cinque stati e da quel giorno pretende il `ts` in ogni `E.applica()`.
Specifica: §3.2, §3.3, §4.1, §4.2, il nuovo §9.12 con dodici requisiti coperti
e uno scoperto (R-STATI-06, le parole: Q-STATI), le note accanto alle
decisioni 8, 14, 15 e 20 del §10. Trentotto rotture del motore, tutte rosse;
due passate verdi alla prima corsa, e i casi che le prendono aggiunti.
**Controllato dalla regia il 12 ottobre:** il commit, i sei file nel territorio
del motore, i sei orfani dichiarati in `docs/eccezioni-interfaccia.md`, i nomi
dei test del §9.12 che `test_specifica` risolve; le cinque suite rifatte sullo
stato di `main` a `9beb360`: motore 210/214 con i quattro skip previsti, server
80/80, dati 223, specifica 870, interfaccia 2.288 con la 8620 guardata libera
per 90 s; guardiano e controllo della documentazione verdi. Non rifatte le
trentotto rotture né la LTS. **Trovato, e smistato:** la banca ha quattro
progressivi illeggibili e undici ripetuti, misurati e non corretti — P-77;
`server/letture.mjs` non conta `'b'` e la fonte `risposte` comprende segnalibri
e tag — P-78; R-PREV-02 non nomina i contratti di P-71, misurato dalla regia —
P-74, punto 1. Per l'autore niente di nuovo: le parole dei cinque stati restano
Q-STATI.

### P-72 — Claude: esito e previsioni, il motore (A-1)

**Stato:** **chiuso il 12 ottobre 2026**, commit `847d290` su `main` (del 4 ottobre). Prima era: pronto dal 4 ottobre 2026; l'autore ha **confermato** quel giorno le proposte
8, 9 e 10 del §11 di `docs/esito-esame-progetto.md` (§4, «Dopo P-64», punto
2): la regola si fissa prima della prima riga. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**. **Nasce da:** P-64, §10.1, A-1.
**Sblocca:** P-74, e la riga 23.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-72: la parte del motore delle previsioni registrate. Solo
site/engine.js, tests/test_engine.mjs e docs/eccezioni-interfaccia.md.

Leggi AGENTS.md; docs/esito-esame-progetto.md per intero, e poi di
nuovo il §4, il §7, il §9 e nel §10.1 il lavoro A-1, che è il tuo
contratto; l'ADR-006, «La stima»; nella specifica §3.2 e §4.4.
L'autore ha confermato le proposte 8, 9 e 10 del §11: la regola
`regola-semplice-1` sulle ultime 5 prove, (superate + 1) / (n + 2);
«senza aiuti» non si chiede; la vela si registra come il base, la prova
di carteggio no. Se nel §4 di docs/prossime-sessioni.md, «Dopo P-64»,
trovi scritto che ha deciso diversamente, vale quello.

Fai A-1 com'è scritto: TIPI_RIGA esportato con 'a'; validaRiga() per la
riga d'avvio; PREVISIONI congelata, con la definizione della regola
accanto; previsioniProva(), con ogni metodo nel suo try;
rigaAvvio(); rigaDiRisposta(). Prima di rigaDiRisposta() elenca i
chiamanti della pagina che contano «risposte» (§7 del progetto) e
scrivili nel resoconto e nel §10.1 del progetto: sono il lavoro della
pagina. La pagina non si tocca. Se trovi nel motore i contratti di P-71
(cinque stati, segnalibri), la riga d'avvio non è una risposta nemmeno
per loro: un test.

I test di R-PREV-01…04 e 08, scritti prima e provati al contrario; per
R-PREV-02 le funzioni del §7 eseguite con e senza una riga d'avvio, con
un confronto profondo. Se un testo del progetto non regge, fermati su
quello, correggilo lì e dillo. I requisiti nella specifica li porta
P-74: tu non toccarla.

Le cinque suite verdi — il server importa validaRiga(): 72/72 anche con
la LTS 24 —, l'interfaccia con la 8620 guardata libera prima. Non
toccare docs/prossime-sessioni.md. Un commit, con la voce in fondo a
[Unreleased]; niente push. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `847d290`, voce «Aggiunto — P-72» nel CHANGELOG. A-1 com'è
scritto, con le proposte 8, 9 e 10 confermate: `TIPI_RIGA` esportato e
congelato con `'a'`; `validaRiga()` accoglie la riga d'avvio con le sue regole
e rifiuta il resto con «avvio non valido»; `PREVISIONI` congelata con
`regola-semplice-1` e la definizione accanto; `previsioniProva()` con ogni
metodo nel suo `try`; `rigaAvvio()`, che lancia se gli argomenti non fanno una
riga valida; `rigaDiRisposta()`. Precisazioni scritte nel §10.1: una prova per
`uid`, solo righe con una data e strettamente prima dell'avvio, `passed` 1 o
`true`. Sette test scritti prima — R-PREV-01…04 e 08, più `rigaDiRisposta` e
`previsioniProva` —, trentadue rotture tutte rosse, due prese solo dalla
riga-spia di R-PREV-08. Nel §10.1 del progetto l'elenco dei chiamanti della
pagina che contano «risposte», riga per riga, per B-2. **Controllato dalla
regia il 12 ottobre:** il commit, i cinque file nel territorio del motore, i
due orfani dichiarati, i nomi dei test di R-PREV-01…04 e 08 in
`tests/test_engine.mjs` uguali a quelli proposti nel §9 del progetto; le cinque
suite come per P-71. Non rifatte le rotture. **Trovato, e smistato:** due numeri
arrivano alla pagina già contati — `confermate` e `nonSalvate` — e servono
`confermateRisposte` e `nonSalvateRisposte` nel motore prima di B-2: P-74,
punto 1; i tag N/L/C contano oggi come risposte, e `rigaDiRisposta()` li toglie:
B-2 lo dice nel collaudo; il §7 del progetto corretto lì. Per l'autore niente di
nuovo.

### P-73 — Claude: esito e previsioni, il server (A-2)

**Stato:** **chiuso il 12 ottobre 2026**, commit `eabd6fd` su `main` (del 4 ottobre). Prima era: pronto dal 4 ottobre 2026; l'autore ha **confermato** quel giorno le proposte
4, 7 e 11 del §11 di `docs/esito-esame-progetto.md` (§4, «Dopo P-64», punto
3). **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**. **Nasce
da:** P-64, §10.1, A-2. **Sblocca:** P-74.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-73: la parte del server di «com'è andata» e delle previsioni.
Solo server/, tests/test_server.mjs, strumenti/macchina/ se serve, e
docs/account-progetto.md. La macchina in esercizio non si tocca.

Leggi AGENTS.md; docs/esito-esame-progetto.md per intero, e poi di
nuovo §3.3, §3.4, §3.6, §4.3, §6 e nel §10.1 il lavoro A-2, che è il
tuo contratto; in docs/account-progetto.md §2.7, §3, §7.1, §14, §15.2;
gli esiti di P-54 e P-55 in docs/prossime-sessioni.md, perché il
ritiro di un esito segue la strada delle opposizioni e la lettura del
titolare deve mostrare gli esiti. L'autore ha confermato le proposte
4, 7 e 11 del §11: gli errori si chiedono, facoltativi; l'azzeramento
non tocca l'esito; sotto 20 persone un conteggio sugli esiti non esce.
Se nel §4 di docs/prossime-sessioni.md, «Dopo P-64», trovi scritto che
ha deciso diversamente, vale quello.

Fai A-2 com'è scritto: lo schema 5 con la tabella `esito`, additivo;
PUT e DELETE /v1/esito; il ritiro scritto prima nel file delle
cancellazioni, e riletto da ripristina.mjs e dall'avvio; `esiti` e
`tipi_riga` in GET /v1/io, `esiti` nell'export; la fonte `esiti` in
server/statistiche.mjs con il controllo statico di R-ACC-69 esteso;
server/leggi.mjs che mostra gli esiti, e R-ACC-74 che dichiara la
tabella; la cancellazione dell'account che porta via gli esiti anche
dai byte (R-ACC-19). `tipi_riga` viene dal motore: se P-72 è nel repo
è TIPI_RIGA esportato; se non c'è, di' nel resoconto come li hai
ricavati e che cosa cambia quando arriva.

I test di R-ESITO-01 e 05…09, scritti prima e provati al contrario.
R-ESITO-06 — il rilascio di prima gira sul database di dopo — si prova
con il codice del tag v0.30.0 estratto in una cartella, come P-54 per
lo schema 4. Un ripristino da una copia di prima dello schema 5.
docs/account-progetto.md aggiornato dove A-2 dice. I requisiti nella
specifica li porta P-74: tu non toccarla.

Le cinque suite verdi, il server anche con la LTS 24 dal pacchetto
verificato, `node server/ripristina.mjs --prova`, l'interfaccia con la
8620 guardata libera prima. Non toccare docs/prossime-sessioni.md né
site/. Un commit, con la voce in fondo a [Unreleased]; niente push.
Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `eabd6fd`, voce «Aggiunto — P-73» nel CHANGELOG. A-2 com'è
scritto, con le proposte 4, 7 e 11 confermate: lo schema 5 con la tabella
`esito`, additivo; `PUT` e `DELETE /v1/esito` in `server/esiti.mjs`, con il
`422 {errore: 'esito', campo, messaggio}` e il `409 {errore: 'troppi_giorni'}`;
il ritiro scritto prima nel file delle cancellazioni, riletto dal ripristino e
dall'avvio del server; `esiti` e `tipi_riga` in `GET /v1/io`, `esiti`
nell'export; la fonte `esiti` delle statistiche, con la colonna `risultato` e
non `esito`; `leggi.mjs` che mostra gli esiti. Sette test scritti prima —
R-ESITO-01 e 05…09, il ripristino da una copia di prima dello schema 5 — e
otto estesi, trentaquattro rotture tutte rosse; R-ESITO-06 e il ripristino
provati con il codice di `v0.30.0` estratto dal tag. **Trovato e corretto:** una
data con il mese 13 faceva rispondere `500` invece di `422` anche a `PUT
/v1/profilo`, in esercizio dalla v0.28.0 — la correzione arriva alla macchina
con il prossimo rilascio. **Controllato dalla regia il 12 ottobre:** il commit,
i quattordici file in `server/`, `tests/`, `docs/account-progetto.md` e il
CHANGELOG; i nomi dei test di R-ESITO in `tests/test_server.mjs` uguali a quelli
proposti nel §9 del progetto; server 80/80 con `ripristina --prova` dentro, e
le altre suite come per P-71. Non rifatte le rotture né la LTS. **Per
l'autore,** nel §4 «Dopo P-64» ai punti 6 e 7: la procedura del titolare sulla
soglia delle 20 persone, e gli esiti dopo una copia che un ripristino perde.
**Per la coda:** il §10.1 di `docs/esito-esame-progetto.md` non dice che A-2 è
fatto, perché il prompt limitava la sessione a `account-progetto.md`: lo
annota P-74, punto 4, con gli scostamenti.

### P-74 — Claude: esito e previsioni, i controlli della pagina e la specifica (A-3, A-4)

**Stato:** **chiuso il 13 ottobre 2026**, commit `f6c18a2` su `main`. Prima
era: pronto dal 12 ottobre 2026. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo **`main`**,
uno alla volta con P-77 e P-78. **Nasce da:** P-64, §10.1, A-3 e A-4; i
resoconti di P-72 e P-73 (gli esiti qui sopra). **Sblocca:** P-75, cioè la
pagina e l'informativa, che aspetta anche la base giuridica.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-74: i controlli della pagina e la specifica per «com'è
andata» e per le previsioni registrate, più due conti nel motore che la
pagina non può fare da sé. Solo tests/, site/engine.js per i due conti,
docs/specifica.md, docs/esito-esame-progetto.md (il §10.1),
docs/account-client-progetto.md (il §12), docs/eccezioni-interfaccia.md.
La pagina non si tocca: site/app.html è dell'interfaccia, e B-1 e B-2
la faranno dopo di te.

Leggi AGENTS.md; docs/esito-esame-progetto.md per intero, e poi di
nuovo il §3.1, §3.2, §3.5, §4.1, §4.6, §7, §8, §9 e nel §10.1 i lavori
A-3 e A-4, che sono il tuo contratto, con le note «A-1 fatto da P-72» e
l'elenco dei chiamanti che contano «risposte»; in
docs/account-progetto.md il §7.1 di P-73 (la forma di PUT e DELETE
/v1/esito, il 422 e il 409, esiti e tipi_riga in GET /v1/io); la voce
di P-72 e di P-73 nel CHANGELOG; nella specifica §9.9 «Un regime solo
(P-40)» e il §9.6 «Un regime solo per il Carteggio», che sono la storia
del meccanismo che userai; in docs/account-client-progetto.md il §12,
«Il banco».

Quattro lavori, in quest'ordine.

1. Due conti nel motore, prima di tutto, perché B-2 non li può fare
   (§10.1, «Due cose da sapere prima di B-2»): riepilogoTrasferimento()
   dà anche confermateRisposte accanto a confermate, e il conflitto
   (conflittoDa() via dopoInvio()) dà nonSalvateRisposte accanto a
   nonSalvate, tutti e due con rigaDiRisposta() sulle righe che le due
   funzioni hanno già in mano. Elenca prima i chiamanti e di' che cosa
   cambia per ciascuno: i campi di oggi restano com'erano. Un test per
   ognuno, con un file esportato da un account che porta righe d'avvio
   e tag. E allunga R-PREV-02 con i contratti di P-71 — contaStati(),
   codaSegnalibri(), cercaNumero() — che P-72 non aveva nel motore:
   misurato il 12 ottobre, il test non li nomina.

2. I controlli della pagina: due gruppi nuovi del banco del client
   (tests/client_account.mjs), E-01 per l'esito — R-ESITO-02…04 — e
   P-01 per l'avvio — R-PREV-05…07, 09, 10 —, con il server vero sulla
   8620 e, per il caso del server di prima, una risposta di GET /v1/io
   sostituita dal banco senza esiti e senza tipi_riga (tests/browser.mjs
   sa farlo). I numeri, non i testi: una riga d'avvio letta dal
   database del server, con il suo uid; i conteggi di «risposte» letti
   dalla copia dell'account; l'elenco dell'esito confrontato con la
   risposta del 200. Il testo dell'esito (§3.1) si cerca nel testo che
   si vede, come fa C-20, non nel DOM.

   La pagina di oggi non ha né il riquadro né la riga d'avvio, e deve
   restare verde: usa il meccanismo delle aree 2–5, con la lezione di
   P-51. Scrivi nel §10.1 del progetto, prima del codice, il contratto
   di un raccordo che B-1 e B-2 dovranno dichiarare — poche funzioni di
   primo livello, come riepilogoQuiz() per il ciclo —, e il banco
   riconosce il regime da quello: senza raccordo pretende che la pagina
   non chiami /v1/esito, non scriva righe _t:'a' e non mostri un
   riquadro; con il raccordo esegue i due gruppi per intero. La pagina
   di riferimento del client realizza il raccordo con i testi del §3.1
   e porta le rotture dell'A-3: il riquadro senza data, dopo 90 giorni,
   con un esito già detto, in un riepilogo, in una finestra modale;
   «Salvato» prima del 200; la riga d'avvio scritta alla consegna, senza
   account, due volte con due uid, con il server di prima; una
   percentuale nel riepilogo; «1 risposte da inviare» per una riga
   d'avvio; un metodo che lancia e ferma la prova. Ogni rottura rossa
   per il suo motivo, e il banco provato contro sé stesso. Il regime
   senza raccordo ha una scadenza, la merge di P-75: scrivilo nel §10.1
   e in questo file no — lo scrive la regia.

3. La specifica (A-4): §3.2 la riga d'avvio, e perché non è uno
   specchio; §3.7 il server conserva gli esiti; §4.6 la nota sulla
   stima diventa «si registra»; §5.4 le due voci; i requisiti del §9 del
   progetto nel §9 della specifica — R-ESITO-01 e 05…09 con i nomi dei
   test che P-73 ha scritto, R-PREV-01…04 e 08 con quelli di P-72:
   leggili in tests/, non copiarli dal §9 del progetto, che li
   proponeva —, R-ESITO-02…04 e R-PREV-05…07, 09, 10 con i tuoi; una
   riga per i due conti del punto 1; Q-STIMA nel §10 aggiornato: la
   strada in pagina c'è, resta l'email; il registro. Quello che il banco
   non vede va nel §12 del progetto del client e nel paragrafo sotto la
   tabella, come per gli altri gruppi.

4. Nel §10.1 di docs/esito-esame-progetto.md annota A-2 come fatto da
   P-73, con gli scostamenti che P-73 ha scritto in account-progetto.md
   (§7.1, §14.4, §15.2: il 422 per un campo sconosciuto, la colonna
   risultato, gli esiti dopo una copia), e A-3 e A-4 come fatti da te.

Prima il test che fallisce, poi il codice; ogni test provato al
contrario. Se un testo del progetto non regge, fermati su quello,
correggilo lì e dillo. Le cinque suite verdi, il server anche con la
LTS 24, l'interfaccia con la 8620 guardata libera prima. Non toccare
docs/prossime-sessioni.md né site/ fuori da engine.js. Un commit, con
la voce in fondo a [Unreleased]; niente push. Chiudi con il resoconto
di docs/prossime-sessioni.md.
```

**Esito:** commit `f6c18a2`, voce «Test — P-74» nel CHANGELOG. **I due conti
nel motore:** `riepilogoTrasferimento()` dà `confermateRisposte` accanto a
`confermate`, e il conflitto di `dopoInvio()` e `dopoRicezione()` dà
`nonSalvateRisposte` accanto a `nonSalvate`; i campi di prima restano, i
chiamanti elencati prima. Quattro test rossi prima, sette rotture provate al
contrario: sei rosse, una verde — la guardia «annullato ? 0» non serviva,
perché con la generazione cambiata le conferme sono già vuote — e la guardia è
uscita. R-PREV-02 conta anche i contratti di P-71, e la spia di R-PREV-08
guarda i segnalibri. **I controlli della pagina:** il raccordo in quattro
funzioni — `domandaEsito()`, `salvaEsito()`, `avvioProva()`, `daInviare()` —
scritto nel §10.1 del progetto prima del banco; i gruppi E-01 e P-01 in
`tests/client_account.mjs` con il server vero, e il «server di prima» imitato
togliendo `esiti` e `tipi_riga` a `GET /v1/io`; la pagina di riferimento del
client realizza il raccordo, «Base e vela» in due fasi e la riga `_t:'s'` della
consegna, che non scriveva; ventinove rotture rosse per il loro motivo, il
banco provato contro sé stesso; sei rotture vecchie riscritte sulle righe nuove
e una ristretta. Sulla pagina vera girano `E-01:spento` e `P-01:spento`,
verdi; il regime senza raccordo ha la scadenza alla merge di P-75, scritta nel
§10.1. **La specifica:** §3.2, §3.7, §4.6, §5.4, il nuovo §9.13 con
R-ESITO-01…09 e R-PREV-01…12, Q-STIMA, il registro; nel §10.1 del progetto A-2
annotato come fatto da P-73 con gli scostamenti, A-3 e A-4 come fatti.
**Controllato dalla regia il 13 ottobre:** il commit, i file nel territorio
del motore e nei neutri, gli otto `test_esito_*` e `test_avvio_*` registrati
in `test_interfaccia.py`, i gruppi nel banco, la scadenza nel §10.1; le
cinque suite rifatte sullo stato di `main` dopo P-78 e la merge di P-66 (nel
registro). Non rifatte le rotture né la LTS. **Trovato, e dove sta:** la
guardia tolta e le sei rotture riscritte, nel CHANGELOG. **Per l'autore:**
niente di nuovo; Q-STIMA dice che resta solo l'email. **Per la coda:** B-1 e
B-2 partono sul contratto del §10.1, e B-2 usa `confermateRisposte` e
`nonSalvateRisposte` dove scrive «risposte»; alla merge di P-75 la regia toglie
il regime senza raccordo.

### P-77 — Claude: la banca, i quattro progressivi illeggibili e gli undici ripetuti

**Stato:** **chiuso il 13 ottobre 2026**, commit `40736e2` su `main`. Prima
era: pronto dal 12 ottobre 2026. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, uno alla volta con P-74 e P-78.
**Nasce da:** il resoconto di P-71, che ha misurato la banca scrivendo
`cercaNumero()`. **Sblocca:** niente; il ridisegno (riga 21) trova una ricerca
per numero che trova tutto.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-77: la banca ha quattro progressivi `p` che non si leggono —
base-8 («zzetto1 d.1i. 1p-o8ppa.»), base-385, base-943, base-1326 — e
undici numeri portati da due quesiti diversi, sette fra 1.2.2-2 e
1.2.2-8 fra «Irregolarità» e «Calcolo dell'autonomia», più altri
quattro. Li ha misurati P-71 (CHANGELOG, specifica §4.2 e R-NUM-02, un
commento in engine.js), e un test li fissa com'erano. Solo site/dati/,
fonte/, tests/test_dati.py, tests/test_engine.mjs per R-NUM-02,
README.md e la specifica §4.2 e R-NUM-02.

Leggi AGENTS.md — «Non toccare site/dati/ se non con una correzione
motivata, fissata da un test in tests/test_dati.py e dichiarata nel
README» — e il README, «I difetti dichiarati»; nella specifica §3.1,
§4.2 e R-NUM-02; la voce di P-71 nel CHANGELOG.

La regola: la banca si corregge solo dove il PDF del decreto in fonte/
la smentisce, e si guarda il PDF, non si deduce dal contesto — le
figure della 0.12.0 sono state riabbinate guardandole una per una, e la
tabella del DM 133/2024 letta come immagine perché il testo estratto
collassava le colonne. Per i quattro illeggibili: apri la pagina del
decreto e leggi il progressivo vero; se il PDF stesso non lo dà, resta
illeggibile e lo dichiari. Per gli undici ripetuti: per ciascuno, il
PDF ha due quesiti con lo stesso numero, oppure uno dei due è un errore
di estrazione? Correggi solo i secondi; i primi restano, dichiarati, e
cercaNumero() continua ad aprirli tutti e due. Nessun altro campo si
tocca: né testo, né risposte, né figure.

Prima il test che fallisce, in tests/test_dati.py, con il valore
atteso letto dal PDF e il motivo scritto accanto, come le dieci figure
e base-226; poi la correzione; poi R-NUM-02 nel motore con la misura
nuova — zero illeggibili se il PDF li dà tutti, e i ripetuti che il
decreto ha davvero —, e la specifica §4.2 e R-NUM-02 riscritti sul
nuovo stato; il README con la correzione fra i difetti dichiarati, con
la fonte e la pagina. fonte/verifica.py resta verde se lo lanci (serve
pypdf); se la correzione tocca qualcosa che lui confronta, dillo.

Le cinque suite verdi, l'interfaccia con la 8620 guardata libera prima.
Non toccare docs/prossime-sessioni.md né site/ fuori da site/dati/. Un
commit, con la voce in fondo a [Unreleased]; niente push. Chiudi con il
resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `40736e2`, voce «Corretto — P-77» nel CHANGELOG. Ogni
progressivo anomalo guardato sull'immagine della sua pagina del PDF in
`fonte/`, a 300 dpi. **Uno era l'estrazione:** base-8, che il decreto numera
1.1.1-8 (pagina 2), ora corretto — l'unico campo cambiato in tutto
`quiz.json`, verificato con un confronto strutturale. **Tre sono del decreto**,
con un punto dove gli altri hanno il trattino: base-385 «1.3.2.113» (pag. 65),
base-943 «1.6.1.97» (pag. 158), base-1326 «1.8.1.38» (pag. 222); restano, e non
si ricostruiscono dal contesto. **Gli undici ripetuti sono tutti ripetuti nel
decreto** (pagine 25–29, 111–112, 154, 155, 199): nessuno si corregge, e
`cercaNumero()` li apre tutti e due. Prima il test, `test_progressivi`, rosso
sulla banca di prima; due rotture provate al contrario; R-NUM-02 riscritto nel
motore, la specifica §4.2 e R-NUM-02, il README fra i difetti dichiarati, il
commento sopra `cercaNumero()`, che diceva il falso. `fonte/verifica.py` resta
135/135 e 134/135. **Controllato dalla regia il 13 ottobre:** il commit, il diff
di `site/dati/quiz.json` di due righe, R-NUM-02 nella specifica con il suo test;
le cinque suite rifatte sullo stato di `main` (registro). Non rilette le pagine
del PDF. **Per l'autore,** nel §4, «Dopo P-59», punto 14: se `cercaNumero()`
debba accettare il punto come trattino per trovare anche quei tre; non è
scritto altrove nel repo, e non ferma niente. **Per la coda:** la riga 28 è
uscita.

### P-78 — Claude: il server che conta i tipi di riga nuovi

**Stato:** **chiuso il 13 ottobre 2026**, commit `b6b7462` su `main`. Prima
era: pronto dal 12 ottobre 2026. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, uno alla volta con P-74 e P-77.
**Nasce da:** il resoconto di P-71, «Trovato» 4, e il §9.12 della specifica,
«Che cosa non vedono». **Sblocca:** niente; va in esercizio con il prossimo
rilascio del server.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-78: il server accoglie già le righe d'avvio (_t:'a', P-72) e
i segnalibri (_t:'b', P-71), perché importa validaRiga(); ma
server/letture.mjs non le conta fra le righe dell'account, e la fonte
`risposte` di server/statistiche.mjs le comprende insieme ai tag,
quindi una statistica «sulle risposte» che non filtra per tipo conta
anche quello che risposta non è. Solo server/, tests/test_server.mjs,
docs/account-progetto.md §15.1 e §15.2, e la specifica §9.9 e §9.12.

Leggi AGENTS.md; la specifica §3.2, §3.7, §9.12 «Che cosa non vedono»;
in docs/account-progetto.md §15.1 e §15.2; gli esiti di P-54 e P-55 in
docs/prossime-sessioni.md; le voci di P-71, P-72 e P-73 nel CHANGELOG.

1. server/leggi.mjs e letture.mjs: le risposte si contano con
   rigaDiRisposta() del motore, e accanto, a parte e con il loro nome,
   le prove avviate (le righe 'a', con motore e stime com'erano), i
   segnalibri (le righe 'b', con l'ultimo gesto per quesito da
   segnalibri() del motore) e i tag. Chi aiuta vede quello che vede chi
   chiede aiuto, con le stesse funzioni della pagina: niente seconda
   contabilità. R-ACC-71 e R-ACC-74 nella specifica dicono che cosa
   cambia, e il controllo di R-ACC-74 resta verde senza eccezioni nuove.

2. server/statistiche.mjs: la fonte `risposte` dice il tipo di ogni
   riga, e una statistica che conta risposte deve poterle distinguere
   dagli avvii, dai segnalibri e dai tag senza ricordarsi di filtrare:
   decidi la forma — una colonna `tipo` che c'è già e si documenta, o
   una fonte `risposte` ristretta alle righe di rigaDiRisposta() e una
   `righe` con tutto —, con il perché scritto nel §15.2, e un test che
   una statistica sulle risposte non conti una riga d'avvio né un
   segnalibro. Il controllo statico di R-ACC-69 resta com'è.

Prima il test che fallisce, poi il codice; ogni test provato al
contrario. Le cinque suite verdi, il server anche con la LTS 24 dal
pacchetto verificato, node server/ripristina.mjs --prova, l'interfaccia
con la 8620 guardata libera prima. La macchina in esercizio non si
tocca. Non toccare docs/prossime-sessioni.md né site/. Un commit, con
la voce in fondo a [Unreleased]; niente push. Chiudi con il resoconto
di docs/prossime-sessioni.md.
```

**Esito:** commit `b6b7462`, voce «Corretto — P-78» nel CHANGELOG.
`server/letture.mjs` conta le risposte con `rigaDiRisposta()` del motore e
nomina a parte le prove avviate, i segnalibri (l'ultimo gesto per quesito, da
`segnalibri()`) e i tag; `leggi.mjs` li mostra in due sezioni nuove; nessuna
query nuova, R-ACC-74 senza dichiarazioni nuove. `server/statistiche.mjs` ha
cinque fonti: `risposte` ristretta alle righe di `rigaDiRisposta()`, con il
filtro costruito da `TIPI_RIGA`, e `righe` con tutto, filtrata dagli iscritti;
una query su `risposte` che cerca un tipo assente è rifiutata e rimanda a
`righe`, una guardia che legge il testo e non un parametro (scritto in
`account-progetto.md` §15.2 e nel §9.9 della specifica). R-ACC-77 nuovo,
R-ACC-71 e 74 aggiornati; tre test rossi prima, dieci rotture rosse.
**Controllato dalla regia il 13 ottobre:** il commit, i file in `server/`,
`tests/` e nei documenti, R-ACC-77 nella specifica con il suo test; server
81/81 e le altre suite sullo stato di `main` (registro); non la LTS né
`ripristina --prova`. **Trovato dalla sessione, e dove sta:** la statistica
di validazione delle previsioni nel §4.7 di `esito-esame-progetto.md` leggeva
gli avvii da `risposte`, e con la fonte ristretta la guardia la fermava; la
regia l'ha riscritta su `righe a LEFT JOIN risposte s` nel suo commit, la
forma che il test di R-ACC-77 esegue. L'interfaccia, in quella sessione, è
stata instabile: quattro giri, due verdi, uno rosso su `E-01:spento`, uno con
quattordici rossi del browser che non rispondeva; è scritto nel CHANGELOG, e la
regia l'ha rifatta una volta, verde. **Per l'autore:** niente. **Per la
coda:** la riga 29 è uscita; B-2, quando conterà gli avvii in Info, ha la
stessa distinzione sul server.

### P-67 — ChatGPT: i mock della nuova interfaccia, passo 3 — Allenati ed Esame

**Stato:** **chiuso il 13 ottobre 2026**, merge `228aa7d`. Prima era: pronto,
dal 13 ottobre 2026; l'autore l'ha lanciato prima dell'allineamento di
`ui/main`, e la merge l'ha preso com'era. **Dove:** l'app ChatGPT (Codex),
progetto `~/Software/rotta-giusta-ui` in modalità Local, ramo **`ui/main`**.
Scrive soltanto in `docs/prototipi/`, che è neutro. **Nasce da:** P-65 e P-66;
le decisioni 2, 3, 6, 8, 13 e 31 di P-59; il §4, «Dopo P-59», punto 13.
**Sblocca:** P-68.

```
Questo prompt è per ChatGPT (Codex), nella cartella
~/Software/rotta-giusta-ui, sul ramo ui/main, in modalità Local. Se sei
un altro agente o sei in un'altra cartella, fermati e dillo, senza
scrivere niente.

Sessione P-67: il terzo di cinque passi di mock della nuova
interfaccia: Allenati ed Esame, con le loro Preparazioni. Niente site/,
niente tests/: soltanto la cartella docs/prototipi/interfaccia-2026-10/.

Leggi AGENTS.md; docs/prototipi/interfaccia-2026-10/tragitti.md per
intero, e home-note.md, «che cosa resta per P-67»; in
docs/idee-dopo-gli-account.md «Le decisioni di P-59», soprattutto 2, 3,
6, 8, 13 e 31, e le schede I-18, C-01, C-02; nella specifica §1, §4.2
(la tabella del catalogo), §5.3, §7.2, §7.3 e Q-CART4 nel §10;
docs/area-2-progetto.md e docs/area-4-progetto.md per i testi delle
preparazioni di oggi, che il mock non deve peggiorare. Nel §4 di
docs/prossime-sessioni.md, «Dopo P-59», il punto 13: quattro tocchi da
Home a un quiz su un argomento scelto, tre con i temi direttamente nel
segmento Quiz. I nomi sono dell'autore, e il mock li mostra, non li
decide; la struttura è decisa.

Pagine HTML statiche, autoconsistenti, senza risorse da altri host,
nella forma di P-66 — a 375 e a 1280 px, dati finti dichiarati in
pagina, un numero finto che sembra una misura è il difetto di casa.
- Allenati (decisione 2): i tre segmenti Quiz · Carteggio · Segnali, con
  il segmento aperto che dipende da dove si arriva. Nel segmento Quiz le
  cinque intenzioni di oggi (specifica §5.3) e, in due varianti, i temi
  direttamente nel segmento — così «un quiz su un argomento» costa tre
  tocchi dalla Home invece di quattro — e i temi dentro la Preparazione.
  La ricerca per numero del decreto (decisione 8), con un numero che non
  c'è e uno di un oscurato. Nel segmento Carteggio le tre porte di oggi
  (§7.3), con i materiali dichiarati prima e «Sei tu a giudicare» prima
  di Inizia. Nel segmento Segnali le quattro modalità, dichiarate extra
  banca e fuori dalla copertura.
- Esame (decisione 3): le prove nell'ordine in cui si sostengono —
  carteggio, quiz base, quiz vela —, ognuna con le condizioni del decreto
  come le dà il motore (PROVA_CARTEGGIO, meta.prove), la data d'esame e
  le prove fatte, con dati finti; le prove che servono all'obiettivo
  scelto nell'onboarding (decisione 13), nei suoi quattro casi; «Simula
  il quiz base» che apre la stessa Preparazione della Home (decisione
  6); «Com'è fatto l'esame» (decisione 31) come porta, con la sintesi e
  dove sta l'approfondimento. L'assunzione di Q-CART4 scritta nella
  Preparazione del carteggio com'è oggi.
- Le Preparazioni: una schermata per ogni attività che la apre, con il
  numero che il motore promette, le condizioni, e Inizia; i ritorni, che
  ripristinano origine, segmento e posizione (decisione 2).
In ogni schermata: una schermata, un'azione principale; l'avatar con il
pallino dei guasti; gli stati di errore e di selezione vuota (specifica
§8), mai un pulsante che non produce niente.

Una nota accanto alle pagine: per ogni tragitto di P-65 che passa da
Allenati o da Esame, il tocco che la schermata offre e il conteggio
rimisurato sul mock, con il costo tre contro quattro per l'argomento
scelto; che cosa ogni elemento non promette; che cosa resta per P-68 e
P-69. Guarda le pagine in un browser a 375 e 1280 px — zero sbordamento
orizzontale, misurato —, e scrivilo.

Guardiano verde (python3 strumenti/controlla.py). Non toccare
docs/prossime-sessioni.md. Un commit con il trailer e la voce in fondo
a [Unreleased], versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `02a01fc` su `ui/main`, merge `228aa7d` su `main`, voce
«Progettato — P-67» nel CHANGELOG. In `docs/prototipi/interfaccia-2026-10/`:
`attivita.html`, il confronto, e le due varianti — i temi direttamente nel
segmento Quiz, i temi nella Preparazione —; i tre segmenti con le cinque
intenzioni, la ricerca per numero con un numero assente e uno oscurato, le
tre porte del Carteggio con materiali, giudizio e Q-CART4 prima di Inizia, i
quattro giochi dei Segnali extra banca; Esame nell'ordine delle prove con i
quattro obiettivi; le Preparazioni comuni alle due porte e i ritorni;
`attivita-note.md` con i 108 tragitti e la consegna a P-68 e P-69; 125 file,
schermate comprese. **Il numero annunciato viene da uno snapshot del motore**,
con le impronte delle fonti, non ricalcolato nelle pagine. **Misurato da
ChatGPT**, non dalla regia: tre tocchi contro quattro per un argomento scelto
(Allenati → tema → Inizia), 144 percorsi con ritorno, 110 misure a 375 e 1280
px con zero sbordamento, 37 controlli puntuali. **Non fatto, dichiarato:**
«Inizia» apre una schermata illustrativa; runner, timer, Risultato e Revisione
sono di P-69; niente persone, telefono vero, Safari. **Trovato:** a 375 px i
temi nel segmento Quiz richiedono scorrimento, quindi tre tocchi non provano
che si trovino — lo prova P-70; nel §4, «Dopo P-59», punto 13. **Controllato
dalla regia il 13 ottobre:** il commit con il trailer, recinto verde sul diff
del ramo, diff limitato al CHANGELOG e ai prototipi, merge, `main..ui/main`
vuoto, la riga vuota nel CHANGELOG già al suo posto; guardiano, controllo
della documentazione, dati 229 e specifica 958 sullo stato fuso; motore,
server e interfaccia non rilanciati, per un mock che non tocca niente che
leggano. I mock non aperti dalla regia in un browser. **Per l'autore:** i nomi
e la posizione dei temi restano nel §4, punti 4 e 13. **Per la coda:** P-68,
scritto qui sotto dopo che l'autore ha delegato Q-STATI alla regia.

### P-68 — ChatGPT: i mock della nuova interfaccia, passo 4 — Progressi

**Stato:** **chiuso il 13 ottobre 2026**, merge `fb7a32a`. Prima era: pronto,
dal 13 ottobre 2026. **Dove:** l'app ChatGPT (Codex), progetto
`~/Software/rotta-giusta-ui` in modalità Local, ramo **`ui/main`**. Scrive
soltanto in `docs/prototipi/`, che è neutro. **Nasce da:** P-65…P-67; le
decisioni 4, 10, 14, 16, 19 e 22 di P-59; Q-STATI nel §10 della specifica;
il §4, «Dopo P-59», punti 10 e 12. **Sblocca:** P-69, e il progetto di P-76.

```
Questo prompt è per ChatGPT (Codex), nella cartella
~/Software/rotta-giusta-ui, sul ramo ui/main, in modalità Local. Se sei
un altro agente o sei in un'altra cartella, fermati e dillo, senza
scrivere niente.

Sessione P-68: il quarto di cinque passi di mock della nuova
interfaccia: Progressi, che unisce il Percorso e i Progressi di oggi.
Niente site/, niente tests/: soltanto la cartella
docs/prototipi/interfaccia-2026-10/.

Leggi AGENTS.md; docs/prototipi/interfaccia-2026-10/tragitti.md,
home-note.md e attivita-note.md, per i tragitti con l'ID 12 e per la
consegna a P-68; in docs/idee-dopo-gli-account.md «Le decisioni di
P-59», soprattutto 4, 10, 14, 16, 19 e 22, e le schede I-05, I-06, I-13
e I-15; nella specifica §4.1 (i cinque stati e i tre), §4.3 (le soglie),
§7.4, §9.10 e §9.12, e nel §10 Q-STATI fra le chiuse: le parole dei
cinque stati sono decise — «mai visti · da rifare · da confermare ·
recuperati · acquisiti», nell'ordine dei cinque stati del motore —, e il
mock le scrive così, senza varianti. L'ADR-004 per i Progressi dei soli
registrati, e l'ADR-006, §1 ultimo punto. Nel §4 di
docs/prossime-sessioni.md, «Dopo P-59», i punti 10 e 12.

Pagine HTML statiche, autoconsistenti, senza risorse da altri host,
nella forma di P-66 e P-67 — a 375 e a 1280 px, dati finti dichiarati
in pagina, i numeri della mappa da uno snapshot del motore
(E.quadro(), E.contaStati(), E.dovePesa()) e non ricalcolati nelle
pagine. Due stati d'accesso, e per l'account i due stati di P-66,
caricamento ed errore con «Riprova».
- Con l'account: in alto il «sei qui» (decisione 16) — una mappa con
  delle fasi che orientano e non chiudono porte, ricalcolata dalle
  risposte; le fasi non sono decise, quindi le proponi, le dichiari
  come proposta in pagina, e scrivi nella nota su quali numeri del
  motore ciascuna si regge, perché P-76 le progetterà da lì —; poi la
  mappa per tema di oggi (§7.4, §9.10) con la barra a cinque stati e la
  legenda con le parole di Q-STATI, «in base alle ultime risposte», il
  `?` che spiega le 12 ore, «Rifai N errori» che apre i «da rifare», «X
  su Y giusti al primo tentativo» solo sopra soglia; sotto, separati, le
  prove, l'andamento, le sessioni riapribili. La costanza sta nella Home
  (P-66): qui al più «N quesiti da confermare oggi», con il perché.
  Niente stima, niente «sei pronto», niente voto sulla preparazione:
  copertura e risultati non si presentano come padronanza (§7.4).
- Senza account: il riepilogo vero delle risposte della pagina aperta
  (decisione 4) — quante, quali temi, gli errori da rivedere —, senza
  misure sotto le soglie del §4.3, e che cosa l'account aggiunge, detto
  come spiegazione di quello che manca e non come un quarto posto per
  l'invito (§4, punto 12): l'invito sta nella Home e nei riepiloghi.
- «Hai concluso quello che ti avevamo proposto» (decisione 22, §4 punto
  10): mostralo come lo vorresti, e scrivi nella nota se per farlo basta
  leggere le righe o serve uno stato salvato, perché è una decisione
  dell'autore e il §4.4 della specifica oggi lo vieta.
In ogni schermata: una schermata, un'azione principale; l'avatar con il
pallino dei guasti; gli stati vuoto, parziale ed errore del §8 della
specifica.

Una nota accanto alle pagine: per ogni tragitto di P-65 con l'ID 12, e
per quelli che da Progressi aprono un'attività, il tocco offerto e il
conteggio rimisurato; che cosa ogni elemento non promette; le fasi
proposte con i numeri su cui si reggono; che cosa resta per P-69.
Guarda le pagine in un browser a 375 e 1280 px — zero sbordamento
orizzontale, misurato, con la legenda da cinque voci che sta nello
schermo —, e scrivilo.

Guardiano verde (python3 strumenti/controlla.py). Non toccare
docs/prossime-sessioni.md. Un commit con il trailer e la voce in fondo
a [Unreleased], versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `4ccf74f` su `ui/main`, merge `fb7a32a` su `main`, voce
«Progettato — P-68» nel CHANGELOG. In `docs/prototipi/interfaccia-2026-10/`:
`progressi.html` e il confronto, dieci casi — account caricato, caricamento,
errore con «Riprova», vuoto, poche risposte, ricezione incompleta, selezione
cambiata, riepilogo senza account, proposta conclusa —; `progressi-note.md`;
`progressi-riscontri/` con le schermate e `misure.json`. Il «sei qui» con tre
fasi **dichiarate proposte** e le parole di Q-STATI nell'ordine, con la legenda
e il `?` delle 12 ore; la mappa, le prove, l'andamento e le sessioni
separati; numeri e liste dallo stesso snapshot del motore — `quadro()`, i
cinque stati, `dovePesa()`, `sessioni()` —, «Rifai» che apre i da rifare della
riga senza tetto; senza account il riepilogo delle dieci righe della pagina,
con la spiegazione dello storico che manca e nessun quarto invito.
**Misurato da ChatGPT**, non dalla regia: 220 misure a 375 e 1280 px con zero
sbordamento, 198 controlli, undici percorsi con ritorno. **Non fatto,
dichiarato:** runner, Risultato e Revisione sono di P-69; niente persone.
**Trovato:** a telefono l'azione principale con l'account richiede
scorrimento, da provare in P-70. **Controllato dalla regia il 13 ottobre:**
il commit con il trailer, recinto verde, diff limitato ai prototipi e al
CHANGELOG, merge, `main..ui/main` vuoto, la riga vuota nel CHANGELOG al suo
posto; guardiano, controllo della documentazione, dati 229 e specifica 958
sullo stato fuso; motore, server e interfaccia non rilanciati. I mock non
aperti dalla regia in un browser. **Per l'autore,** nel §4, «Dopo P-59»: il
punto 10 con i due ambiti della conclusione, e il punto 15 nuovo con le fasi
proposte e i loro criteri. Nessuna decisione presa dal mock su Q-COSTANZA né
sugli inviti. **Per la coda:** P-69, scritto qui sotto; P-76 parte dalla
nota di P-68 e dalle decisioni dei punti 10 e 15.

### P-69 — ChatGPT: i mock della nuova interfaccia, passo 5 — il giro di un'attività

**Stato:** **chiuso il 14 ottobre 2026**, merge `4428d1b`. Prima era: pronto,
dal 13 ottobre 2026. **Dove:** l'app ChatGPT (Codex), progetto
`~/Software/rotta-giusta-ui` in modalità Local, ramo **`ui/main`**. Scrive
soltanto in `docs/prototipi/`, che è neutro. **Nasce da:** P-65…P-68; le
decisioni 9, 12, 15, 20, 21, 28 e 30 di P-59; l'ADR-006. **Sblocca:** P-70,
la prova con le persone, e da lì il progetto del ridisegno (riga 21).

```
Questo prompt è per ChatGPT (Codex), nella cartella
~/Software/rotta-giusta-ui, sul ramo ui/main, in modalità Local. Se sei
un altro agente o sei in un'altra cartella, fermati e dillo, senza
scrivere niente.

Sessione P-69: l'ultimo di cinque passi di mock della nuova
interfaccia: il giro di un'attività, dalla Preparazione al ritorno.
Niente site/, niente tests/: soltanto la cartella
docs/prototipi/interfaccia-2026-10/.

Leggi AGENTS.md; in docs/prototipi/interfaccia-2026-10/ tragitti.md e
le tre note (home, attivita, progressi), per la consegna a P-69 e gli
ID dei tragitti; in docs/idee-dopo-gli-account.md «Le decisioni di
P-59», soprattutto 9, 12, 15, 20, 21, 28 e 30, e le schede I-07, I-10,
I-14, I-16, I-17, N-01, C-03; l'ADR-006 per intero; nella specifica
§4.4, §4.5, §7.5, §7.6, §7.7, §8 e §9.6 (il ciclo che si chiude);
docs/area-3-progetto.md e docs/area-4-progetto.md per i testi del
riepilogo e del Carteggio di oggi, che il mock non deve peggiorare;
docs/filosofia.md, «Accompagniamo la preparazione» e «Non ti inganniamo
mai».

Pagine HTML statiche, autoconsistenti, senza risorse da altri host,
nella forma dei passi precedenti — a 375 e a 1280 px, dati finti
dichiarati in pagina, numeri e liste da uno snapshot del motore e mai
ricalcolati nelle pagine. Un giro per ciascuno dei tre mestieri, nei
due stati d'accesso:
- I quiz: il runner — numero del decreto, domanda, risposte sotto il
  pollice, le note prima e dopo, i tasti dichiarati —, la simulazione
  senza correzione durante la prova e con il timer, «Base e vela» in
  due fasi; la consegna, anche parziale; il Risultato con le tre
  affermazioni del §4.2 dell'area 3 e nessun voto; la Revisione con la
  tua risposta e quella esatta; «Riprova questi N»; i due tag «Non lo
  sapevo» e «Svista» (decisione 15), il segnalibro (20), «Ero sicuro /
  avevo un dubbio» dopo una giusta (21), «Segnala un problema» con
  l'indirizzo come segnaposto dichiarato perché l'autore non l'ha
  scelto (30); la spiegazione (28) con la struttura fissa e il segno
  «verificata il …», mostrata dopo la risposta negli allenamenti e dopo
  la consegna nella simulazione, con un testo finto dichiarato tale.
- Il Carteggio: la prova a tempo con il giudizio di chi studia, il
  giudizio rinviato, la bozza con l'account e l'avviso senza; il
  riepilogo senza esito per un allenamento.
- I Segnali: una partita e il suo riepilogo, extra banca e fuori dalla
  copertura.
L'invito a registrarsi (decisione 12, ADR-006) sta nel Risultato di una
simulazione e nei riepiloghi, con i vantaggi che esistono e «Continua
senza account» che lo chiude; risultato e revisione restano a chi non
si registra. Il ritorno effettivo — alla voce di Progressi, al segmento
di Allenati, alla Home — con segmento, posizione e fuoco ripristinati.
Un documento solo per il giro intero (decisione 9): le risposte della
pagina aperta senza account devono sopravvivere a ogni passaggio, e il
mock lo prova sul suo stato in memoria, non con salti fra file.

Una nota accanto alle pagine: per ogni tragitto di P-65 che qui si
completa — i 01, 02, 07 e 11, e quelli che P-66…P-68 hanno lasciato a
P-69 —, il conteggio rimisurato fino alla prima domanda e fino al
ritorno; che cosa ogni elemento non promette (niente stima, niente «sei
pronto», la spiegazione finta dichiarata); che cosa resta per P-70 e
per la realizzazione. Guarda le pagine in un browser a 375 e 1280 px —
zero sbordamento orizzontale, misurato —, e scrivilo.

Guardiano verde (python3 strumenti/controlla.py). Non toccare
docs/prossime-sessioni.md. Un commit con il trailer e la voce in fondo
a [Unreleased], versione non toccata. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** commit `ee15c9d` su `ui/main`, merge `4428d1b` su `main`, voce
«Progettato — P-69» nel CHANGELOG. In `docs/prototipi/interfaccia-2026-10/`:
`giro.html`, **un documento solo** nei due stati d'accesso, con quiz —
runner, simulazione con timer e senza correzione in corsa, «Base e vela» in
due fasi, consegna anche parziale, Risultato con le tre affermazioni e senza
voto, Revisione, riprova, i tag «Non lo sapevo» e «Svista», il segnalibro,
«Ero sicuro / avevo un dubbio», «Segnala un problema» con l'indirizzo come
segnaposto dichiarato, la spiegazione con la struttura fissa e un testo
dichiarato finto —, Carteggio — prova a tempo con il giudizio di chi studia,
giudizio rinviato, bozza simulata con l'account, avviso senza —, Segnali con
il riepilogo; l'invito a registrarsi nel Risultato e nei riepiloghi, con
«Continua senza account»; i ritorni con stato e fuoco conservati;
`giro-note.md`; `giro-riscontri/`. **Misurato da ChatGPT**, non dalla
regia: 534 geometrie a 375 e 1280 px con zero sbordamento, 219 controlli; i
tragitti 01, 02, 05 e 06 a 2, 3, 3 e 3 tocchi fino alla prima domanda, e
«un quiz su un argomento» non è sceso a due. **Trovato e corretto nel mock:**
la domanda spinta sotto le risposte sul telefono. **Non fatto, dichiarato:**
niente servizi né persistenza vera, niente persone né telefono; i quesiti
lunghi e la spiegazione possono chiedere scorrimento, da provare in P-70.
**Controllato dalla regia il 14 ottobre:** il commit con il trailer, recinto
verde, diff limitato ai prototipi e al CHANGELOG, merge, `main..ui/main`
vuoto, la riga vuota nel CHANGELOG al suo posto; guardiano, controllo della
documentazione, dati 229 e specifica 958 sullo stato fuso; motore, server e
interfaccia non rilanciati. I mock non aperti dalla regia in un browser.
**Per l'autore:** niente di nuovo — l'indirizzo delle segnalazioni e la
licenza delle spiegazioni sono i punti 2 e 6 del §4, «Dopo P-59», e fermano
le spiegazioni, non il ridisegno. **Per la coda:** la riga 17 esce; P-70,
scritto qui sotto, è con l'autore.

### P-70 — Claude, con l'autore: la prova dei mock, con le persone e con i bot

**Stato:** **fatto a metà il 14 ottobre 2026**, commit `1e98f9e` su `main`: i
bot sì, le persone no; il prompt resta valido per la parte con le persone,
quando l'autore le ha. Prima era: pronto, dal 14 ottobre 2026. **Dove:**
Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano e con
l'autore davanti, perché le persone e i dispositivi li porta lui; scrive solo
in `docs/prototipi/`, che è neutro, e il §4 lo aggiorna la regia dal
resoconto. **Nasce da:** la decisione 33 di P-59 e la scheda I-09; le quattro
note dei mock, che elencano che cosa P-70 deve provare. **Sblocca:** i nomi
definitivi (§4, «Dopo P-59», 4 e 13), Q-STATI se le parole non reggono, e il
progetto del ridisegno (riga 21).

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main, con l'autore davanti. Se sei un
altro agente o sei in un'altra cartella, fermati e dillo, senza
scrivere niente.

Sessione P-70: la prova dei cinque mock della nuova interfaccia con
tre-cinque persone vere, e con i bot sulle varianti. Niente site/,
niente tests/: si scrive soltanto
docs/prototipi/interfaccia-2026-10/prova-persone.md e, se servono, le
schermate accanto.

Leggi AGENTS.md; in docs/idee-dopo-gli-account.md la scheda I-09 — i
due profili, i compiti, e «I primi due profili» con i giri dei bot del
4 ottobre — e la decisione 33; nel §4 di docs/prossime-sessioni.md,
«Dopo P-59», i punti 4, 13 e 15; nella specifica §1 e Q-STATI fra le
chiuse del §10; le quattro note dei mock (home-note.md,
attivita-note.md, progressi-note.md, giro-note.md), ciascuna con la sua
parte «P-70»: è l'elenco di che cosa provare, e non lo si riscrive.

Con l'autore, prima di cominciare: chi sono le persone (per ognuna il
profilo del §1 — comincia da zero, in formazione, sotto esame — e se
cerca «i quiz»), su quale dispositivo, e in quale ordine vedono le
varianti dei nomi — l'ordine si alterna fra le persone, così nessuna
variante è sempre la prima. I compiti sono quelli di I-09 più uno per
chi cerca «i quiz», dati con le parole della persona e non con i nomi
delle voci. Per ogni persona e compito: che cosa ha toccato, in quanti
tocchi, dove si è fermata, che cosa ha detto, e le cinque parole di
Q-STATI spiegate con parole sue dopo averle viste. Niente aiuto durante
il compito; le domande si annotano e si rispondono dopo. Le persone non
si nominano: un numero e il profilo.

I bot girano sulle stesse varianti, con il banco di ~/bot-ux/ che il 4
ottobre ha fatto i primi giri: l'autore lo lancia, tu leggi l'esito, e
lo scrivi come segnale debole accanto a quello delle persone, mai al
posto loro; un nome non si promuove per il solo esito dei bot.

In prova-persone.md: il protocollo com'è stato fatto davvero, le
osservazioni persona per persona, i conteggi contro quelli delle note
dei mock, e in fondo — separati, senza decidere — che cosa l'esito dice
su ogni nome ancora aperto del §4 punto 4, sui tre tocchi del punto 13,
sulle parole di Q-STATI, sullo scorrimento che i mock dichiarano; e che
cosa nessuno ha capito. Con meno di tre persone la prova non è fatta, e
lo scrivi: non si inventa un campione.

Guardiano verde (python3 strumenti/controlla.py). Non toccare
docs/prossime-sessioni.md né la specifica: le decisioni le prende
l'autore e le scrive la regia. Un commit, con la voce in fondo a
[Unreleased]; niente push. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Chiuso così il 14 ottobre 2026:** l'autore non ha le persone, e ha deciso
di non aspettarle (§4, «Dopo P-59», 4). La seconda metà passa a dopo il
rilascio del ridisegno, sul sito vero: riga 18 della coda, con un prompt da
riscrivere allora sulla ricetta del verbale.

**Esito, della prima metà:** commit `1e98f9e`, voce «Progettato — P-70» nel
CHANGELOG, `docs/prototipi/interfaccia-2026-10/prova-persone.md`, 318 righe.
**Le persone: zero.** L'autore non le aveva, e con meno di tre la prova non è
fatta: le sezioni «Osservazioni persona per persona» e «I conteggi contro le
note» sono vuote e dichiarate tali; Q-STATI, lo scorrimento e «che cosa
nessuno ha capito» restano senza risposta. **I bot: fatti.** Cinque prototipi
di carta trascritti dai mock — Home approvata e proposta, per temi in Quiz e
in Preparazione, più una rotta fatta apposta peggiore —, venti profili come
compiti, 300 giri con Haiku, 0,24 $, nessun errore; il protocollo con le
persone scritto com'è pensato, e la ricetta per rifarla in fondo. **Trovato:**
la rotta apposta esce peggiore (37/60 contro 46–54), quindi lo strumento
distingue; il richiamo accanto ad Allenati porta chi cerca il carteggio su
Quiz; «Prova 10 domande» non ruba nessuno alla simulazione; il primo lancio
dei bot è uscito tutto in errore per la sessione scaduta della CLI, a costo
zero, e il banco era segnato a consumo e non ad abbonamento; un profilo a 0/15
era un artefatto del traguardo scelto, non dei mock. **Controllato dalla regia
il 14 ottobre:** il commit con il trailer, i due soli file toccati, guardiano
e controllo della documentazione verdi, la coda intatta; i 300 giri non
rifatti, il file delle varianti e l'uscita stanno fuori dal repo in
`~/bot-ux/rotta-giusta/menu/`, come la lettura del 4 ottobre. **Per
l'autore,** nel §4, «Dopo P-59», punti 4 e 13: nessun nome promosso, un
segnale contro il richiamo, i tre tocchi confermati come conteggio; e la
scelta fra aspettare le persone e chiudere i nomi sui bot. **Per la coda:** la
riga 18 resta, per la parte con le persone; la riga 21 aspetta i nomi.

### P-79 — ChatGPT: il progetto del ridisegno

**Stato:** **chiuso il 15 ottobre 2026**, merge `328c7cf`. Prima era: pronto,
dal 14 ottobre 2026. **Dove:** l'app ChatGPT
(Codex), progetto `~/Software/rotta-giusta-ui` in modalità Local, ramo
**`ui/main`**. Scrive soltanto `docs/ridisegno-progetto.md`, neutro, e la voce
nel CHANGELOG. **Nasce da:** le decisioni 1–13, 15, 20, 28 e 30 di P-59
(formali in `docs/specifica.md` §10 e nell'ADR-006), i cinque mock, P-70, i
contratti del motore di P-71 (§9.12). **Sblocca:** P-80 (Claude: i controlli
e la specifica) e P-81 (ChatGPT: la realizzazione).

```
Questo prompt è per ChatGPT (Codex), nella cartella
~/Software/rotta-giusta-ui, sul ramo ui/main, in modalità Local. Se sei
un altro agente o sei in un'altra cartella, fermati e dillo, senza
scrivere niente.

Sessione P-79: il progetto del ridisegno dell'interfaccia, sul modello
dei progetti delle aree (docs/area-2-progetto.md … area-6-progetto.md),
con un §10.1 che diventa prompt. Un documento solo,
docs/ridisegno-progetto.md: niente site/, niente tests/.

Leggi AGENTS.md; nella specifica §0, §1, §2, §4.1, §4.2, §4.7, §5, §6,
§7, §8, §9.4, §9.9, §9.12, §10 (Q-NAV chiusa con le decisioni 1–9,
Q-STATI, «I nomi chiusi provvisori» accanto a Q-NAV); l'ADR-004,
l'ADR-005 e l'ADR-006; docs/filosofia.md; i cinque mock in
docs/prototipi/interfaccia-2026-10/ con tragitti.md, le quattro note e
prova-persone.md; docs/eccezioni-interfaccia.md, gli orfani di P-71;
docs/account-client-progetto.md §3, §4 e §12 (il banco del client e i
suoi agganci); nel §4 di docs/prossime-sessioni.md, «Dopo P-59», i
punti 4, 9, 10, 12, 13 e 15.

Che cosa entra: la struttura delle decisioni 1–9 con i nomi chiusi il
14 ottobre — Home · Allenati · Esame · Progressi, l'avatar, «Simula il
quiz base», «Allenati con 10 domande», «Accedi», senza il richiamo
accanto ad Allenati —; il sito come documento solo (decisione 9), con
la Home su `/` e la continuità senza account; l'invito nei tre posti
dell'ADR-006; l'onboarding con data e «che cosa stai preparando?» (13);
i cinque stati con le parole di Q-STATI, i tag «Non lo sapevo» e
«Svista», i segnalibri, la ricerca per numero, tutti con i contratti
che il motore ha già (§9.12: statoQuesito, contaStati, rigaScrivibile,
codaSegnalibri, cercaNumero) e con E.applica() che riceve il ts
(R-STATI-05); «Segnala un problema» con l'indirizzo come segnaposto
finché l'autore non lo sceglie; «Com'è fatto l'esame» (31). Che cosa
NON entra, e il progetto lo dice con il posto in cui si aggancerà: il
«sei qui» con le fasi, la costanza, l'obiettivo e «hai concluso quello
che ti avevamo proposto», che aspettano P-76 (Progressi parte con la
mappa a cinque stati e senza fasi); le spiegazioni (riga 22); «com'è
andata» e la riga d'avvio (P-75, che ha già il suo raccordo nel §10.1
di docs/esito-esame-progetto.md: il progetto non lo ridisegna); la
stima. Niente build step, niente dipendenze, engine.js non si tocca:
se serve un numero che il motore non espone, lo chiedi nel §10.1.

Il progetto dice, per ogni schermata, che cosa si vede, stati, azioni,
testi per esteso nei due stati d'accesso, e per ogni tragitto di P-65
dove si arriva e con quanti tocchi; e dice, prima del codice, quattro
cose che oggi non sono decise e che il progetto decide o lascia
all'autore nominandolo: (a) come un documento solo con indirizzi veri
regge su statichost.eu, che serve file statici e risponde `/x` con
`x.html` — misuralo con strumenti/serve.py, che riproduce l'host, e
di' che cosa succede a una ricarica su `/allenati` e al tasto
indietro; (b) che cosa fanno `/app`, `start_url` del manifest e i
link esistenti (R-ARCH-06, 09); (c) come il banco del client e i
banchi dei quiz, del ciclo, della mappa e del Carteggio continuano a
guidare la pagina — i loro agganci (data-v, #c-start, i raccordi
riepilogoQuiz, mappaProgressi, preparaCarteggio, selezioneQuiz …) si
tengono o cambiano, e se cambiano il §10.1 lo dice a Claude per P-80;
(d) il controllo sui tragitti della decisione 9, che cosa deve
misurare. Il §5.2 della specifica elenca sette viste con i loro id, e
R-NAV-06 pretende esattamente quell'elenco: il progetto dice la lista
nuova, e R-NAV-01…07 cambiano in P-80. Come le aree 2–5: la pagina di
oggi resta verde mentre si realizza, con un raccordo riconoscibile e
una scadenza alla merge della realizzazione.

Nel §10.1: le dipendenze per Claude su main (P-80: i controlli dei
tragitti e delle viste, la specifica §5, §6, §7 e R-NAV riscritti, gli
export che mancano) e per ChatGPT su ui/main (P-81: la realizzazione,
in quanti passi se non sta in uno), abbastanza precise da diventare
prompt; in fondo le decisioni che servono all'autore. Dove un mock e
una decisione non reggono insieme, fermati su quello e dillo nel
documento e nel resoconto: non scegliere al posto dell'autore.

Guardiano verde (python3 strumenti/controlla.py). Non toccare
docs/prossime-sessioni.md né la specifica. Un commit con il trailer e
la voce in fondo a [Unreleased], versione non toccata. Chiudi con il
resoconto di docs/prossime-sessioni.md.
```

**Esito:** commit `8609787` su `ui/main`, merge `328c7cf` su `main`, voce
«Progettato — P-79» nel CHANGELOG. `docs/ridisegno-progetto.md`, 1.317
righe: l'inventario nuovo con le quattro viste e le porte (§2); **il
documento solo, misurato** con `strumenti/serve.py` — le sezioni in query
su `/` rispondono 200, `/allenati` 404, quindi le rotte sono query su `/`,
il canonico è `index.html`, `/app` diventa una porta di compatibilità che
rimanda al canonico, il manifest passa a `start_url: '/'`, i legali restano
file propri aperti sopra l'origine, e i gettoni di verifica e password
passano dal frammento senza finire in query, storage o cronologia (§3) —;
stati e testi comuni (§4), Home, Allenati ed Esame (§5), avatar, Profilo,
onboarding e dati (§6), runner, fine attività e i tre posti dell'invito
(§7), Progressi con i cinque stati, tag, segnalibri, ricerca e
segnalazione (§8), i 108 tragitti con destinazione, tocchi e continuità
(§9); nel §10.1 i contratti per P-80 e P-81 — il raccordo
`navigazioneSito()` e `VISTE_RIDISEGNO` da cui il banco riconosce il
regime, la specifica da riscrivere con la scadenza alla merge di P-81, la
tabella degli agganci dei banchi da tenere o tradurre, gli export che
mancano (`riepilogoPagina()`, i due campi del profilo), cinque raccordi
puri nuovi, il banco dei tragitti con le sue rotture, e P-81 in tre passi
su una copia e un commit solo, perché un cambio di documento a metà
perderebbe le risposte —; nel §11 sei punti per l'autore, tre dei quali
nuovi. Che cosa non entra, dichiarato: fasi, costanza, obiettivo e
conclusione (P-76), spiegazioni, stima, P-75 con il suo raccordo.
**Controllato dalla regia il 15 ottobre:** il commit con il trailer, recinto
verde, diff limitato al progetto e al CHANGELOG, merge, `main..ui/main`
vuoto, la riga vuota nel CHANGELOG al suo posto; guardiano, documentazione,
dati 229 e specifica 958 sullo stato fuso; motore, server e interfaccia non
rilanciati, per un documento solo, ma la sessione li ha dati con i numeri
di `main`. Letti dalla regia i §3, §10 e §11; non riletti i 108 tragitti.
**Per l'autore,** nel §4, «Dopo P-59», punti 16–18: A-1, A-5, A-6, con la
proposta della regia; A-2, A-3 e A-4 sono punti già aperti. **Per la coda:**
il §10.1 smistato in P-80 (raccordi, export, due regimi, specifica), P-82
(il banco dei tragitti), P-83 (i due campi del profilo, se A-5) e P-81 (la
realizzazione); P-80 scritto qui sotto.

### P-80 — Claude: il ridisegno, prima parte — i raccordi, gli export, i due regimi e la specifica

**Stato:** pronto, dal 15 ottobre 2026: P-79 è fuso. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano: tocca `site/engine.js`,
`tests/`, la specifica, `docs/ridisegno-progetto.md` (il §10.1) e
`docs/eccezioni-interfaccia.md`. **Nasce da:** il §10.1 di
`docs/ridisegno-progetto.md`, P-80 punti A, B, C, D.1–2 e F. **Sblocca:**
P-82 e, con A-5, P-83; P-81 li aspetta tutti.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-80: la prima parte di quello che il ridisegno chiede a main
prima della pagina — i raccordi di primo livello, gli export del motore
che mancano, i due regimi dei banchi e la specifica. Il banco dei
tragitti in Chrome è P-82, dopo di te; i due campi del profilo sul
server sono P-83, se l'autore dice sì. Non toccare site/ fuori da
engine.js, né server/, né docs/prossime-sessioni.md.

Leggi AGENTS.md; docs/ridisegno-progetto.md per intero, e poi di nuovo
§2, §3, §10.1 — il tuo contratto sono i punti A (fonte e regime), B
(specifica e scadenza), C (gli agganci), D.1 e D.2 (gli export) e F
(chiusura); E è P-82 e D.3 è P-83 — e §11; nella specifica §5, §6, §7,
§9.4, §9.9 «Un regime solo», §9.6 «Un regime solo per il Carteggio» e
§9.12; docs/eccezioni-interfaccia.md; nel §4 di docs/prossime-sessioni.md,
«Dopo P-59», i punti 16, 17 e 18: se A-1 e A-5 non sono ancora decisi lì,
fai come il §10.1 dice — i raccordi e i controlli per tutte e due le
posizioni dei temi, il contratto del profilo proposto e non realizzato,
nominando il gate — e non scegliere per l'autore.

Prima di scrivere una riga: elenca nel §10.1 i chiamanti di ogni
funzione del motore che tocchi e che cosa cambia per ciascuno; fissa la
firma finale di navigazioneSito() e dei cinque raccordi della tabella
«Raccordi aggiuntivi» (preparaBreve, preparaSegnalibri,
avviaSegnalibri, ricercaNumero, permessoGesto) nel §10.1, prima del
codice, come i progetti delle aree. Prima il test che fallisce, poi il
codice; ogni test provato al contrario.

1. Gli export del motore (D.1, D.2): riepilogoPagina(righe, banca) —
   o una composizione pura degli export che ci sono, se dà esattamente
   quei campi, senza una seconda copia di sessioni() —, e la verifica
   che confermateRisposte e nonSalvateRisposte di P-74 escludano anche
   tag e segnalibri oltre agli avvii; se mancano, prima il motore.
   Niente export per fasi, costanza, «oggi», durata o stima.
2. I banchi (A, C): il regime nuovo si riconosce da navigazioneSito()
   e VISTE_RIDISEGNO insieme, mai da un nome di pulsante; senza, la
   pagina di oggi passa i suoi controlli interi; con, il canonico è
   index.html con esattamente le quattro viste, e i banchi di quiz,
   ciclo, mappa, Carteggio, client e rifinitura guidano il grafo nuovo
   con gli agganci della tabella C — tenuti, o tradotti come lì è
   scritto —; RG_PAGINA vale anche per la copia canonica; app.html come
   porta ha controlli suoi. Ogni controllo che oggi legge app.html per
   nome prova il canonico nel regime nuovo (F). I raccordi nuovi si
   eseguono contro il motore vero con una spia sulle chiamate, come
   selezioneQuiz(); la pagina di riferimento di ciascun banco realizza
   il raccordo nuovo e porta le rotture del §10.1, ognuna rossa per il
   suo motivo, e il banco provato contro sé stesso.
3. La specifica (B): §5, §6, §7 e R-NAV-01…07 riscritti sul progetto,
   con il regime di oggi conservato in un raccordo di transizione datato
   e la scadenza alla merge di P-81; R-ACC-03/04, R-ACC-55, R-STATI-06,
   R-ARCH-06/09 come il §10.1 dice; test_specifica.py verde con i nomi
   veri. Il regime di oggi non è «scoperto»: continua a passare.
4. docs/eccezioni-interfaccia.md: gli orfani di P-71 restano orfani fino
   a P-81; i raccordi nuovi che la pagina di oggi non ha stanno dove
   stavano quelli delle aree prima della realizzazione.

Le cinque suite verdi — il server non lo tocchi, ma gira anche lui —,
l'interfaccia con la 8620 guardata libera per 90 s prima; se la suite
cresce oltre i 240 s di Q-SUITE, scrivilo con la misura. Nel §10.1 il
contratto consegnato dove differisce dalla proposta, e che cosa resta a
P-82 e P-83. Un commit, con la voce in fondo a [Unreleased]; niente
push. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** fatto il 15 ottobre 2026, `6604dde` su `main`. Il contratto
consegnato nel §10.1 del progetto prima del codice; `riepilogoPagina()` nel
motore come composizione, orfana fino a P-81; il regime letto da due
dichiarazioni in `tests/regime_pagina.py`, e la pagina di oggi che passa
intera; `tests/ridisegno.mjs` con la pagina di riferimento e trenta rotture; la
mappa con i cinque stati e Allena, dieci rotture; il banco del client sul
canonico; la specifica §5, §6, §7 e §9.4 con R-NAV-08…13, R-MAPPA-18 e
R-ARCH-19. **Trovato:** R-PREV-08 ha fermato la prima `riepilogoPagina()`,
che contava gli avvii come la proposta diceva — il contratto corretto è nel
§10.1 —; il lettore dei raccordi prende le costanti in maiuscolo e non lo
stato `S`; una sostituzione meccanica nel banco del client ha dato 200 rossi
al primo giro. Suite: motore 215/219, server 81/81, dati 230, specifica 988,
interfaccia 2.604 in 4 min 16 s. La regia ha letto il commit, i file nel
territorio del motore e le cinque suite sullo stato con P-83 sopra. Resta a
P-82 il banco dei tragitti, con R-NAV-08 scoperto fino ad allora.

### P-83 — Claude: i due campi del profilo sul server

**Stato:** pronto, dal 15 ottobre 2026: l'autore ha deciso A-5. **Dove:**
Claude Code, `~/Software/rotta-giusta`, ramo **`main`**, uno alla volta con
P-80: tocca `server/`, `tests/test_server.mjs`, `docs/account-progetto.md`,
`docs/account-client-progetto.md`, e il §10.1 di `docs/ridisegno-progetto.md`
per dire che D.3 è fatto. La macchina in esercizio non si tocca. **Nasce da:**
il punto D.3 del §10.1 di `docs/ridisegno-progetto.md`, e la decisione A-5
(§4, «Dopo P-59», 17; §20 di `account-progetto.md`). **Sblocca:** P-81, con
P-80 e P-82.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-83: due campi facoltativi nel profilo sul server, perché
l'onboarding del ridisegno possa chiedere «che cosa stai preparando?»
e dire «salvato» solo quando lo è. Solo server/, tests/test_server.mjs,
docs/account-progetto.md, docs/account-client-progetto.md e, nel §10.1
di docs/ridisegno-progetto.md, la nota che D.3 è fatto. Niente site/,
niente engine.js, niente docs/prossime-sessioni.md.

Leggi AGENTS.md; in docs/ridisegno-progetto.md il §6.1 e nel §10.1 il
punto D.3, che è il tuo contratto, e la decisione A-5 nel §11; in
docs/account-progetto.md §2.7 (schema solo additivo, il codice di prima
sul database di dopo), §7.1 (il profilo, e il 422 di P-73 per un campo
sconosciuto), §13 (export e import), §14.4, §15 e il §20 con la
decisione; gli esiti di P-11 e P-73 in docs/prossime-sessioni.md, che
hanno fatto il profilo e la tabella esito con lo stesso metodo.

Fai D.3 com'è scritto: `abilitazione` ('motore' | 'vela' | null) e
`conseguimento` ('prima' | 'estensione_e12' | null), separati dalla
data d'esame; assente non modifica, null azzera; validazione atomica,
un valore estraneo è 422 con il campo e non lascia scritti gli altri,
e nessun 200 che ignora un valore mandato; in GET /v1/io, nella
risposta del profilo e nell'export; l'import non li carica da un file
in un altro account, come gli esiti; la capability `campi_profilo`
dichiarata nella descrizione, non dedotta dalla versione; migrazione
additiva allo schema 6; ripristino da una copia dello schema 5 e
cancellazione dell'account provati, anche dai byte (R-ACC-19); il
rilascio di prima sul database di dopo, con il codice di v0.30.0
estratto dal tag, come P-73. Niente fasi, niente obiettivo
prospettico, niente «oggi». Lo strumento del titolare li mostra.

Prima il test che fallisce, poi il codice; ogni test provato al
contrario. Scrivi in account-progetto.md (§7.1, §13, §15.2 se le
statistiche li vedono) e nel progetto del client (§6, il contratto che
la pagina consumerà) che cosa c'è; se un testo del progetto non regge,
fermati su quello, correggilo lì e dillo. L'informativa è di P-81: di'
nel resoconto la riga che dovrà aggiungere.

Le cinque suite verdi, il server anche con la LTS 24 dal pacchetto
verificato, node server/ripristina.mjs --prova, l'interfaccia con la
8620 guardata libera prima. Un commit, con la voce in fondo a
[Unreleased]; niente push. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** fatto il 15 ottobre 2026, `cd0faf0` su `main`. D.3 com'era
scritto: schema 6, `abilitazione` e `conseguimento` facoltativi e nulli,
validazione atomica con il `422` che porta il campo, `campi_profilo` nella
descrizione, l'export che li porta e l'import che non li carica altrove,
ripristino e cancellazione sui byte provati, il rilascio di prima sul database
di dopo misurato con il codice del tag. R-ACC-78…81 proposti nel §17 del
progetto degli account; **la specifica non era fra i file del prompt, e li ha
portati la regia** nel §9.9, con il §3.7, il §5.4, il §7.8 e R-ACC-55.
**Trovato, e corretto per traverso:** fino a ieri il profilo ignorava con un
`200` un campo sconosciuto; ora è un `422`. **Per l'autore, portati nel §20 di
`account-progetto.md` dalla regia:** se le statistiche devono vedere le scelte,
e se l'export debba portare anche la data d'esame, che oggi non porta. La riga
dell'informativa per P-81 è nel §11.2 del progetto del client. Suite: server
85/85 anche con la LTS 24 riscaricata e verificata, motore 215/219, dati 230,
specifica 988, interfaccia 2.604. Alla macchina lo schema 6 arriva con il
prossimo rilascio: `rg-aggiorna` fa la copia allo schema 5, provata.

### P-82 — Claude: il banco dei tragitti in Chrome

**Stato:** pronto, dal 15 ottobre 2026: P-80 e P-83 sono fusi. **Dove:** Claude
Code, `~/Software/rotta-giusta`, ramo **`main`**, a mano: tocca `tests/`, la
specifica, il §10.1 di `docs/ridisegno-progetto.md`, il §12 di
`docs/account-client-progetto.md` e `docs/eccezioni-interfaccia.md`. **Nasce
da:** il punto E del §10.1 di `docs/ridisegno-progetto.md`, e «Che cosa resta a
P-82 e P-83» in fondo al contratto consegnato da P-80. **Sblocca:** P-81.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-82: il banco dei tragitti del ridisegno, in Chrome, prima
della pagina. È il punto E del §10.1 di docs/ridisegno-progetto.md,
l'ultima cosa che main deve a P-81. Non toccare site/, né server/, né
docs/prossime-sessioni.md.

Leggi AGENTS.md; docs/ridisegno-progetto.md §3, §9 (i 108 tragitti e i
loro ID), §7.4, §8 e il §10.1 — il tuo contratto è il punto E, e «Che
cosa resta a P-82 e P-83» in fondo al contratto consegnato da P-80, che
dice che cosa il banco sotto Node non vede e quali rotture vanno
provate da browser —; nella specifica §6.2, §9.4 (R-NAV-08 e «Due
regimi per il ridisegno»), R-ACC-03, R-ACC-04, R-ACC-55 e R-STATI-06;
il §12 di docs/account-client-progetto.md, «Il banco», e il §11.1 per
le scelte di preparazione che P-83 ha messo sul server
(campi_profilo); tests/client_account.mjs, tests/browser.mjs,
tests/regime_pagina.py, tests/ridisegno.mjs e tests/pagina-ridisegno.html
di P-80; gli esiti di P-29, P-39, P-43, P-74 e P-80 qui, che hanno
costruito il banco con lo stesso metodo.

Che cosa fai:
1. La pagina di riferimento del client nel regime nuovo, in Chrome:
   un documento solo su /, le quattro sezioni, i segmenti, il Profilo,
   i raccordi di P-80 collegati ai gesti, la porta /app, con il client
   degli account che la pagina di riferimento ha già. Realizza il
   raccordo per intero, come le pagine di riferimento delle aree; non è
   la pagina di P-81, è il metro con cui P-81 si misura.
2. Il gruppo dei tragitti, riconoscibile dal regime letto da
   regime_pagina.py, con tutte le misure del punto E: il documento che
   resta lo stesso — Document e loader identici, zero richieste di
   documento dopo il primo ingresso —, uid, righe e bozza identici
   attraverso le sezioni e i legali; Indietro, Avanti e Chiudi che
   riportano allo stesso punto con filtri, scorrimento e fuoco; il
   timer che continua sopra Profilo e legali; ricarica e ingresso
   diretto delle query a 200, /allenati a 404 dichiarato, /app e i
   frammenti puliti; lo storage da fuori per tutta OSSERVAZIONE e
   niente di chi studia in history.state o nell'indirizzo; i tre posti
   dell'invito e nessun quarto, con la rinuncia che tiene la memoria; la
   registrazione da Home e dal risultato con l'insieme degli uid prima,
   nella copia e sul server; i cinque stati con le parole di Q-STATI,
   nell'ordine, che sommano, con il ts in ogni applica() e la seconda
   giusta a 12 ore visibile senza ricarica; i tag N/S e L/C storici, il
   segnalibro senza effetti sulle risposte, permessoGesto con i server
   di oggi, di P-73 e della v0.30.0 imitati dal banco; la ricerca per
   numero nei suoi casi; l'onboarding con «Scelte salvate» solo con i
   valori riletti dal server e nessuna promessa quando GET /v1/io non
   dichiara i due campi in campi_profilo; C-19 e tutte le attività di
   C-01 ancora intere nel regime nuovo. Per ogni tragitto del §9: ID,
   stato, destinazione, tocchi attesi e osservati, ritorno — un giro
   condiviso dove il percorso è lo stesso, mai un conteggio di tocchi
   senza il titolo di arrivo.
3. Le rotture della pagina di riferimento, quelle del punto E e quelle
   di «Che cosa resta a P-82»: ognuna rossa per il suo motivo, nominato,
   e il banco provato contro sé stesso, una difesa alla volta. Sulla
   pagina di oggi il gruppo dice che non si applica, come la mappa di
   P-80, invece di tacere; una pagina con le due dichiarazioni e senza
   il grafo è rossa.
4. La specifica: R-NAV-08 e R-STATI-06 da scoperti a coperti con il
   nome del test; R-ACC-03 con i tre posti provati, R-ACC-55 con le
   scelte; il §9.4 «Due regimi per il ridisegno» e il §6.2 dicono che
   cosa il banco vede e che cosa resta al collaudo di P-81 a 375 e
   1280 px; registro. Nel §10.1 del progetto E annotato come fatto, con
   gli scostamenti; nel §12 del progetto del client il gruppo nuovo e
   che cosa non vede.

Prima il test che fallisce, poi il codice; ogni rottura provata. Non
scegliere per l'autore: i nomi sono quelli chiusi provvisori il 14
ottobre, e le fasi, la costanza e la seconda metà della frase del
risultato sono di P-76 — il banco non le chiede. Le cinque suite verdi,
l'interfaccia con la 8620 guardata libera per 90 s prima; il banco in
Chrome costa tempo: misura quanto, scrivilo con Q-SUITE, e se un gruppo
si può far girare su una corsia libera fallo. Un commit, con la voce in
fondo a [Unreleased]; niente push. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** fatto il 16 ottobre 2026, `f805649` su `main`, chiuso dalla regia
il 17. Il gruppo N-01 del banco del client in tredici parti, acceso dal
regime di `tests/regime_pagina.py`; i 108 ID del §9 come dodici compiti per
tre stati, ognuno con l'arrivo — titolo, tocchi attesi e osservati — e il
ritorno; la pagina di riferimento del client nel regime nuovo,
`tests/pagina-client-ridisegno.html` con la porta `tests/pagina-porta-app.html`,
che passa tutti i gruppi del client e N-01 ed è il metro di P-81; ventisette
rotture rosse per il loro motivo, e la pagina con le due dichiarazioni senza il
grafo rossa. Specifica: R-NAV-08 e R-STATI-06 coperti, R-NAV-14 nuovo, R-ACC-03
e R-ACC-55 con le parti del ridisegno. **Scostamenti, nel §10.1 del progetto
sotto «E, consegnato da P-82»:** AC è di quattro tocchi, non cinque; sei
rotture della proposta non ci sono perché un altro controllo le vede o il
gruppo non le può vedere; le varianti giuste girano solo sulla pagina di
oggi; il `?` della legenda resta al collaudo. **Trovato:** tre rotture
passavano verdi e il banco è stato rinforzato invece di toglierle;
`tests/pagina_js.mjs` leggeva dipendenze anche in stringhe e commenti; tre
difetti che P-81 può ripetere, scritti nel §10.1; tre giri rossi sotto un
altro programma al 270 % di CPU, con il banco fino a 1.119 s, e il tetto di
Q-SUITE portato a 1.800 s. Suite: motore 215/219, server 85/85, dati 230,
specifica 1.012, interfaccia 2.938 in due giri da 4 min 07–08 s. La regia ha
letto il commit, i file nel territorio del motore e le cinque suite.

### P-81 — ChatGPT: la realizzazione del ridisegno

**Stato:** chiuso il 20 ottobre 2026 (`03cfefd`, fuso in `main` con
`ebe2e47`). Prima era: **pronto per l'ottava volta, dal 20 ottobre 2026: il ritorno a
Esame del riferimento è stabile su `main`.** Dalla base `4d8c324` la copia,
con i singolari corretti, ha dato **3.457/3.459**: i due rossi erano del
riferimento, N-01:cronologia, il ritorno a Esame con il fuoco su «Accedi» — 1
giro su 24 (§10.1 del progetto, «P-81 — fermo sul ritorno alla porta di Esame
nel riferimento», con la nota della regia sotto). Nessuna sostituzione,
nessun commit. Riparte con lo stesso prompt.
Prima era: **pronto per la settima volta, dal 20 ottobre 2026: il confronto
di P-01:visto è stabile su `main`.** La mattina del 20, dalla base `410b11c`,
la copia ha dato **3.457/3.458**: l'unico rosso era della pagina di
riferimento del ridisegno, P-01:visto, che lasciava nel testo confrontato la
nota di un quesito oscurato — 5 rossi su 24 giri (§10.1 del progetto, «P-81 —
fermo sul confronto del runner nella pagina di riferimento», con la nota della
regia sotto). Nessuna sostituzione, nessun commit. Riparte con lo stesso
prompt: una suite intera sulla copia, poi la sostituzione, le cinque suite, il
CHANGELOG e il commit.
Prima era: **pronto per la sesta volta, dal 20 ottobre 2026: la controprova
sulla porta è tolta dalla regia su `main`.** Il 20 la copia ha passato
**3.458/3.458**, il collaudo visivo con e senza account a 375 e 1280 px è
fatto, e i due rossi della ricerca sono chiusi; dopo la sostituzione dei
cinque file la suite ha dato 3.456/3.458, con due rossi della controprova di
P-84, che prendeva `site/app.html` come «app di prima» (§10.1 del progetto,
«P-81 — blocco della controprova RG_SITO dopo la sostituzione», con la nota
della regia sotto). Ha rimesso `site/` com'era, senza commit. Riparte con lo
stesso prompt: la sostituzione, le cinque suite, il CHANGELOG e il commit.
Prima era: **pronto per la quinta volta, dal 19 ottobre 2026: il blocco C-03
è tolto dalla regia su `main`.** Il 19 ha lavorato sulla copia fino a
**3.454/3.457** con la suite intera dal suo worktree, e si è fermato senza
commit su un buco del controllo: l'aggregatore di C-03 cercava il solo nome
del regime di oggi (§10.1 del progetto, «P-81 — nuovo blocco C-03
nell'aggregatore», con la nota della regia sotto). Restano suoi i due rossi
della ricerca — gli agganci `#r-numero` e `#r-nbp` sui contenuti veri del
runner —, il collaudo visivo con l'account a 375 e 1280 px, la sostituzione
e il commit. Le sue modifiche a `docs/eccezioni-interfaccia.md` restano non
committate nel worktree, come il prompt vuole; la nota del progetto è su
`main`. Riparte con lo stesso prompt. Prima era: **pronto per la quarta
volta, dal 18 ottobre 2026: P-88 è fuso (`d6fec52`).** Riparte dalla copia in `/private/tmp/rg-p81/sito`, con il prompt
aggiornato il 18 ottobre e `fermo-18.md`: N-01:scelte, l'onboarding e C-16 sono
verdi sulla copia con il server com'è nel codice, e restano 50 rossi di N-01,
tutti suoi, elencati nel §10.1 del progetto e nella voce P-88 del CHANGELOG.
Prima era: **fermo una terza volta, dal 18 ottobre 2026: aspetta P-88.**
Ripartito dalla copia, l'ha portata da 121 rossi a un banco mirato con 65
rossi su 347 e i raccordi a 801/801, e si è fermato senza commit su tre punti
del contratto dei controlli, scritti nel §10.1 del progetto, «P-81 — collaudo e
fermo sulle dichiarazioni delle chiamate», con le decisioni sotto, «I tre
punti, decisi il 18 ottobre 2026». La nota l'ha portata la regia su `main`,
byte per byte, e ha ripulito il worktree. Lo stato della copia è in
`/private/tmp/rg-p81/lavoro/fermo-18.md`: **gli script di costruzione non sono
idempotenti, e i file HTML sono lo stato**. Riparte con P-88 fuso, con questo
prompt, aggiornato il 18 ottobre sui tre punti: la suite si lancia dal suo
worktree, `classifica` esce dalle protette, la privacy prende anche la frase
sui segnalibri, che arriva con lui. Prima era: **pronto per la terza volta, dal 17 ottobre 2026:
P-85 è fuso (`bb846ad`).** Riparte dalla copia in `/private/tmp/rg-p81/sito`, con lo
stesso prompt; la barra a link è verde, e i 119 rossi che la copia aveva il 17
ottobre sono il suo lavoro, elencati per gruppo nella voce P-85 del CHANGELOG.
Può lavorare mentre Claude fa P-86 e P-87 su `main`: i file sono diversi, ma la
suite dell'interfaccia dei due worktree si esclude per la porta 8620. La sua
merge viene **dopo** il rilascio v0.31.0, e il suo rilascio accende le scelte
di preparazione sul server (`account-progetto.md` §2.7-bis). Prima era:
**fermo una seconda volta, dal 17 ottobre 2026: aspetta P-85.**
Ripartito dopo P-84, si è fermato di nuovo prima di sostituire `site/`: il
§3.3 del progetto vuole nella barra link con `href` reale, e i controlli
(`test_voci_barra()`, `statica()` in `tests/ridisegno.mjs`) censiscono solo
`<button data-v>`; sulla copia 798 verifiche su 799, l'unico rosso è la barra
(§10.1 del progetto, «P-81 — contratto della barra da chiarire»). La copia
intera è in `/private/tmp/rg-p81/sito`, con la nota di ripresa in
`/private/tmp/rg-p81/lavoro/fermo.md`: **si riparte da quella**, non da capo.
Riparte con P-85 fuso, con questo stesso prompt. Prima era: pronto di nuovo,
dal 17 ottobre 2026, con P-84 fuso (`2554a36`) e il passo 1 che dice
`RG_SITO`; e prima ancora: fermo, dal 17 ottobre 2026, in attesa di P-84.
Lanciato il 17, si è
fermato prima di scrivere una riga, come il prompt chiede quando un contratto
non regge: il passo 1 vuole il verde sulla copia con `RG_PAGINA`, ma
`RG_PAGINA` sostituisce il solo canonico e `site/app.html` resta la pagina di
oggi, non una porta — misurato con `test_porta_app()` sulla copia della pagina
di riferimento, 6 su 7, e scritto nel §10.1 del progetto, «P-81 — blocco del
collaudo sulla copia». Riparte con P-84 fuso, con questo stesso prompt e la
riga su `RG_SITO` qui sotto. Prima era: pronto, dal 17 ottobre 2026: P-80,
P-82 e P-83 sono su `main`, e `ui/main` è allineato. **Dove:** l'app ChatGPT (Codex), progetto
`~/Software/rotta-giusta-ui` in modalità Local, ramo **`ui/main`**, un solo
thread scrivente. Tocca `site/` fuori dal motore — `index.html`, `app.html`,
`manifest.json`, `privacy.html`, `_headers` se serve —,
`docs/eccezioni-interfaccia.md` e il CHANGELOG; niente altro. **Nasce da:** il
§10.1 di `docs/ridisegno-progetto.md`, blocco P-81, con i contratti consegnati
da P-80 ed E da P-82; il §6.2 della specifica. **Sblocca:** la chiusura del
regime di oggi, il rilascio, la riga 18.

```
Questo prompt è per ChatGPT (Codex), nella cartella
~/Software/rotta-giusta-ui, sul ramo ui/main, in modalità Local. Se sei
un altro agente o sei in un'altra cartella, fermati e dillo, senza
scrivere niente. Un solo thread scrive in questa cartella.

Sessione P-81: la realizzazione del ridisegno — Home · Allenati · Esame ·
Progressi, un documento solo su /, l'avatar con il Profilo, /app ridotto
a porta. I controlli esistono già e la pagina si misura su di loro: non
toccare site/engine.js, site/sw.js, site/dati/, site/figure/, server/,
tests/, docs/specifica.md, docs/prossime-sessioni.md, VERSION né
meta.json. Niente push, tag o «Build now».

Leggi AGENTS.md; docs/ridisegno-progetto.md per intero, e poi di nuovo il
§10.1 — il blocco P-81 è il tuo contratto, e sopra di lui i contratti
consegnati da P-80 (la firma di navigazioneSito(), i cinque raccordi, i
due di Allena, riepilogoPagina(), il regime letto da due dichiarazioni)
e da P-82 («E, consegnato da P-82»: gli scostamenti, e «Trovato
costruendo la pagina, per P-81», tre difetti che una realizzazione può
ripetere) — e il §11 con A-1, A-5 e A-6 decise; nella specifica §5, §6,
§7, §9.4 e §9.9 (R-ACC-03, R-ACC-04, R-ACC-55, R-ACC-78…81); in
docs/account-client-progetto.md il §11.1 (le scelte di preparazione da
campi_profilo) e la riga di §11.2 sulla privacy; tests/regime_pagina.py,
tests/pagina-ridisegno.html e tests/pagina-client-ridisegno.html, che sono
il metro: fanno quello che la tua pagina deve fare, senza essere la tua
pagina; docs/eccezioni-interfaccia.md.
Se riparti dalla copia in /private/tmp/rg-p81, la voce P-85 del CHANGELOG
elenca per gruppo i 119 rossi che la copia aveva il 17 ottobre.

Lavora come il §10.1 dice, in tre passi su una copia fuori da site/ e con
un commit solo alla fine, perché un cambio di documento a metà perderebbe
le risposte di chi non ha l'account:
1. Nella copia: il canonico index.html con le quattro viste e
   VISTE_RIDISEGNO, navigazioneSito() e i raccordi, i segmenti, il
   Profilo e i legali sopra il lavoro, la porta /app, il manifest con
   start_url su /. La copia è una cartella intera, come site/: il
   canonico, la porta, il manifest, le pagine legali, e per il resto i
   file di site/ com'erano. Prima di misurarla sposta nel tuo
   docs/eccezioni-interfaccia.md le sei dichiarazioni del passo 3 e
   togli la riga di classifica dalle chiamate protette, con il motivo
   (§10.1, «I tre punti, decisi il 18 ottobre 2026»). Misurala con
   RG_SITO=<cartella> python3 tests/test_interfaccia.py da questo
   worktree — così la suite legge le dichiarazioni che accompagnano la
   copia —, con ui/main allineato a main, git diff main -- tests/
   server/ site/engine.js vuoto, e la 8620 libera da 90 s — RG_SITO è
   di P-84: la suite,
   il banco in Chrome e test_dati.py leggono e servono quella cartella
   al posto di site/, e la riga finale lo dice —: il regime deve leggersi «ridisegno»,
   e tutti i gruppi — quiz, ciclo, mappa con i cinque stati e Allena,
   Carteggio, client, rifinitura, N-01 dei tragitti — devono passare
   come passano sulla pagina di riferimento.
2. Nella stessa copia i contratti di P-71: i cinque stati con le parole
   di Q-STATI e il ts in ogni applica(), i tag N e S con L e C storici,
   il segnalibro, la ricerca per numero, permessoGesto() prima di ogni
   gesto nuovo; l'onboarding con «che cosa stai preparando?» che dice
   «Scelte salvate» solo con i valori riletti dal server e solo se
   GET /v1/io dichiara i due campi in campi_profilo; il riepilogo
   anonimo da riepilogoPagina(); i tre posti dell'invito e nessun
   altro, con la frase del risultato a metà (A-6). Tutte le attività e
   il client con i suoi guasti restano interi. P-75 non è fuso: il
   raccordo dell'esito e della riga d'avvio non c'è, e E-01 e P-01
   restano «spento». Fasi, costanza, obiettivo e stima sono P-76: non
   c'è niente da mostrare.
3. Il collaudo sulla copia, guardato e non dedotto: i tragitti del §9 a
   375 e 1280 px, i due accessi, gli stati di errore, il ? della
   legenda dei cinque stati, la tastiera; screenshot e stili calcolati.
   Poi la sostituzione, tutta insieme: index.html, app.html come porta,
   manifest, i link legali; in privacy.html le tre frasi del §11.2 sulle
   scelte di preparazione e quella sulle classificazioni degli errori e
   i segnalibri, e niente altro; in docs/eccezioni-interfaccia.md
   contaStati, rigaScrivibile, codaSegnalibri, cercaNumero,
   estraiNuoviPrima e riepilogoPagina dagli orfani alle chiamate
   protette, classifica fuori dalle protette con il suo motivo, e
   nessun'altra riga toccata.

Se un contratto non regge sulla pagina vera — un aggancio che i banchi
chiedono e che il grafo nuovo non può avere, una frase del progetto che
si contraddice — fermati su quello, scrivilo nel §10.1 del progetto con
il motivo e dillo nel resoconto: non adattare un test, non cambiare il
contratto da solo. Se il lavoro non chiude in una sessione, non fondere
un frammento: lascia la copia dov'è, scrivi nel resoconto a che punto
sei e che cosa resta, e la regia conserva lo stato.

Prima del commit: le cinque suite da questo worktree sulla pagina
sostituita, con git diff main -- tests/ server/ site/engine.js vuoto,
con la 8620 libera da 90 s e il tempo scritto
(Q-SUITE: il tetto è 1.800 s, la misura attesa intorno ai 4 minuti);
guardiano e controllo della documentazione; git status e git diff
--cached guardati, stage per nome, mai git add -A. Un commit solo, con
la voce in fondo a [Unreleased] che dice i numeri misurati e il trailer
Co-authored-by: ChatGPT <noreply@openai.com>. Niente push. Chiudi con il
resoconto di docs/prossime-sessioni.md.
```

**Esito:** fatto il 20 ottobre 2026 all'ottavo avvio, `03cfefd` su `ui/main`,
fuso in `main` con `ebe2e47`. Home · Allenati · Esame · Progressi in
`index.html` su `/`, Profilo e legali sopra il lavoro, `/app` porta di
compatibilità, `start_url` `/`, i legali che tornano a `/`; i cinque file
sostituiti insieme. Le sei chiamate reali al motore passano alle protette,
`classifica` ne esce come deciso il 18 ottobre. Interfaccia **3.462/3.462** sulla
copia e su `site/`, regime **ridisegno**; collaudo a 375 e 1280 px con e senza
account, e 36 tragitti desktop fuori dal banco (§10.1 del progetto, la nota di
P-81 e quella della regia sotto). **Trovato, e per la regia:** le due
regressioni dei conti — P-89. **Che cosa ha controllato la regia:** albero del
worktree pulito, il trailer, `check_territories --range main...ui/main` verde,
il diff di CHANGELOG, eccezioni, manifest e legali letto; merge senza
conflitti; sulla merge motore 215/219 con i quattro skip previsti, server 89/89,
dati **225** — erano 230: nel ridisegno il controllo delle icone guarda la sola
`index.html`, e cinque verifiche di `app.html` escono —, specifica 1.032,
interfaccia **3.462** in 325 s con la 8620 libera da 90 s alle 14:32:59,
guardiano e documentazione verdi; e a vista nel browser della sessione (la nota della regia nel §10.1).
**Trovato dalla regia, e passato a P-90:** la privacy e l'avvertenza parlano
ancora di «schermata Info» e di «palestra», e la privacy, cambiata, porta la
data del 3 ottobre; una preparazione aperta dalla Home lascia visibile il solo
piè di pagina sopra di sé.

### P-84 — Claude: `RG_SITO`, la copia intera del sito sotto i controlli

**Stato:** chiuso il 17 ottobre 2026 (`2554a36`). **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**: tocca `tests/`, `AGENTS.md` (la
riga dei comandi) e la specifica dove nomina `RG_PAGINA` (§6.2, §9.6). **Nasce
da:** il blocco di P-81 nel §10.1 di `docs/ridisegno-progetto.md`, «P-81 —
blocco del collaudo sulla copia». **Sblocca:** P-81.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-84: una copia intera del sito misurabile dai controlli,
RG_SITO=<cartella>. Serve a P-81, che deve costruire il ridisegno in
una copia fuori da site/ e avere il verde prima di sostituire, e si è
fermato perché RG_PAGINA sostituisce il solo canonico: la porta /app,
il manifest e le pagine legali restano quelli di site/. Non toccare
site/, server/, docs/prossime-sessioni.md.

Leggi AGENTS.md; in docs/ridisegno-progetto.md il §10.1 da «Contratto
consegnato da P-80» in giù, e in particolare «P-81 — blocco del
collaudo sulla copia», con la riproduzione; tests/test_interfaccia.py
da RG_PAGINA e canonico() in giù, leggi() e banco_client();
tests/regime_pagina.py; tests/client_account.mjs dove SITE e la
radice del server del sito stanno (C-22 serve già una cartella intera
con `radice`); tests/test_dati.py dove legge SITE (test_indirizzi, il
manifest, i titoli); l'esito di P-51 qui, che ha messo RG_PAGINA.

Che cosa fai: RG_SITO=<cartella> fa leggere e servire quella cartella
al posto di site/ — canonico, porta, manifest, pagine legali, dati,
figure, tutto — in tests/test_interfaccia.py, nel banco del client in
Chrome (la radice del server del sito, e ogni lettura di file del
sito dal banco: la banca per riconoscere i quesiti, i file che il
banco confronta) e in tests/test_dati.py, perché anche test_indirizzi
e la versione nel manifest si misurino sulla copia. Il regime si legge
dalla copia con regime_pagina.py com'è oggi. RG_PAGINA resta com'è, e
le due variabili insieme sono un errore detto, non una precedenza
muta. La riga finale di ogni suite dice che ha misurato una copia e
quale, verde o rossa: un verde su una copia non è un verde di main. Una
cartella che non esiste, o senza index.html, è un rosso che lo dice,
non un ripiego su site/.

Prima il test che fallisce: riproduci il blocco di P-81 com'è scritto
— la pagina di riferimento del client del ridisegno e la sua porta in
una cartella copia di site/, RG_SITO su quella cartella —, e pretendi
che test_porta_app, test_indirizzi, il banco del client con N-01 e la
suite intera leggano la copia: con il codice di oggi è rosso. Provalo
al contrario: una copia con la porta rotta è rossa per la porta, e una
con site/app.html di oggi al posto della porta è rossa come lo era per
P-81. Poi la suite dell'interfaccia intera con RG_SITO sulla copia
della pagina di riferimento, e senza niente sulla pagina vera: tutte e
due verdi, con i loro numeri. Niente altro: non una riga del ridisegno,
non un controllo nuovo sulla pagina.

AGENTS.md prende la riga del comando accanto a RG_PAGINA; la specifica
dice RG_SITO dove dice RG_PAGINA (§6.2, §9.6), e il registro. Le cinque
suite verdi — server non toccato, gira lo stesso —, l'interfaccia con la
8620 guardata libera per 90 s prima, due volte: una sulla pagina vera,
una con RG_SITO. Un commit, con la voce in fondo a [Unreleased]; niente
push. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** fatto il 17 ottobre 2026, `2554a36` su `main`. `RG_SITO` in
`test_interfaccia.py`, nel banco in Chrome, nei cinque banchi sotto Node con
una regola sola (`tests/sito.mjs`) e in `test_dati.py`, dove `serve.py` prende
la cartella come argomento; il regime letto dalla copia; le due variabili
insieme, una cartella che manca o senza `index.html` un rosso detto; la riga
finale che dice la copia. `test_copia_del_sito` rosso prima in 20 su 22, e le
rotture rosse: la porta senza «Apri Allenati», `site/app.html` di oggi al posto
della porta, il meccanismo rotto in due modi; N-01:indirizzi sulla copia rosso
con il banco di prima e verde con questo. **Non fatto, e detto:** la suite
intera verde con `RG_SITO` sulla pagina di riferimento del client non si
ottiene senza toccare la pagina — 86 rossi, gli stessi di `RG_PAGINA` meno i
due che avevano fermato P-81, e sono la pagina di riferimento, non un
canonico intero —: il metro della copia è la pagina di P-81, scritto nel §10.1
del progetto. **Trovato:** la prima stesura del test lanciava le suite in
sottoprocesso e con il codice di prima si richiamava all'infinito, dieci
processi fermati a mano; ora le sonde provano la guardia (`RG_SONDA`) e a
tempo scaduto fermano il gruppo. Suite: motore 215/219, server 85/85, dati
230, specifica 1.012, interfaccia 2.960 in 4 min 16 s sulla pagina vera. La
regia ha letto il commit, i file nel territorio del motore e le cinque suite.

### P-85 — Claude: la barra a link del §3.3, nei banchi

**Stato:** chiuso il 17 ottobre 2026 (`bb846ad`). Prima era: pronto, dal 17 ottobre 2026. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**: tocca `tests/` e la specifica
(R-NAV-03, R-NAV-10, §6.2). **Nasce da:** il secondo fermo di P-81 nel §10.1
di `docs/ridisegno-progetto.md`, «P-81 — contratto della barra da chiarire».
**Sblocca:** P-81. **Deciso dalla regia il 17 ottobre 2026:** il §3.3 del
progetto è il contratto — link con `href` reale, così nuova scheda e
modificatori restano una visita nuova senza una riga di codice —, e sono i
banchi a dover riconoscere la barra com'è progettata, non la pagina a
tornare ai pulsanti per farli contenti. È lo stesso verso di P-84.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-85: i banchi del ridisegno riconoscono la barra a link.
Il §3.3 di docs/ridisegno-progetto.md prescrive nella barra link con
href reale — <a data-v="allenati" href="/?sezione=allenati"> —, e
P-81 l'ha costruita così; test_voci_barra() in tests/test_interfaccia.py
e statica() in tests/ridisegno.mjs censiscono soltanto <button data-v>,
quindi la barra giusta è rossa («voci:» vuoto) e una barra di pulsanti,
che il §3.3 non vuole, è verde. Non toccare site/, server/,
docs/prossime-sessioni.md, né la copia di P-81 in /private/tmp/rg-p81,
che è di ChatGPT: leggila soltanto.

Leggi AGENTS.md; in docs/ridisegno-progetto.md il §3.3, il §3 sugli
indirizzi delle sezioni e nel §10.1 «P-81 — contratto della barra da
chiarire», con la riproduzione; test_voci_barra() e viste_attese() in
tests/test_interfaccia.py, statica() e ROTTURE in tests/ridisegno.mjs
con tests/pagina-ridisegno.html, la barra di
tests/pagina-client-ridisegno.html e, in tests/client_account.mjs,
apriPorta() e ogni lettura di [data-v] (la porta si preme con un clic
generico, quindi un link dovrebbe già andare; verificalo, non darlo
per fatto); R-NAV-03 e R-NAV-10 nella specifica.

Che cosa fai. Nel regime del ridisegno le quattro voci della barra sono
<a data-v> con href uguale all'indirizzo canonico della sezione — `/`
per home, `/?sezione=allenati`, `/?sezione=esame`, `/?sezione=progressi`
—, con l'etichetta di testo, nell'ordine di VISTE_RIDISEGNO; il
censimento prende sia <a> sia <button> con data-v, e nel ridisegno un
pulsante al posto di un link è rosso con il motivo, come un href diverso
dal canonico, un href con l'estensione o verso una rotta che il server
non serve (/allenati), o un link senza href. Nel regime di oggi
app.html ha i pulsanti e resta verde com'è. Le due pagine di riferimento
del ridisegno passano ai link, perché la pagina di riferimento è il
contratto e non un'eccezione a sé; le rotture di oggi che toccano la
barra seguono le righe nuove senza cambiare che cosa rompono. Il banco
del client in Chrome: prova sulla pagina di riferimento del client, con
i link, i gruppi che toccano la barra — l'ingresso nelle sezioni, N-01,
il segnale su Info/avatar —, e correggi quello che legge il tag invece
del data-v. Niente altro: non un controllo nuovo sui tragitti, che è
N-01, e non una riga sul contenuto della barra oltre a quello che R-NAV-03
dice già.

Prima il test che fallisce: la barra della copia di P-81 — copia la
sola <nav> com'è nel §10.1, o costruiscila uguale — su una copia della
pagina di riferimento, e pretendi il verde di test_voci_barra() e di
statica(): con il codice di oggi è rosso per «voci:» vuoto. Provalo al
contrario con le rotture dette sopra, ognuna rossa per il suo motivo e
nominata; e una barra di pulsanti nel ridisegno deve essere rossa, non
verde come oggi. Poi la suite dell'interfaccia intera sulla pagina vera e,
con RG_SITO=/private/tmp/rg-p81/sito, sulla copia di P-81, letta e non
toccata: lì la barra deve essere verde, e i rossi che restano sono di
P-81 — contali e nominali nel resoconto, perché ChatGPT riparte da quella
copia e deve sapere che cosa lo aspetta, senza che tu corregga niente.

La specifica: R-NAV-03 dice i link con l'href canonico nel ridisegno,
R-NAV-10 e il §6.2 dove nominano le porte; il registro. Nel §10.1 del
progetto, sotto la nota di P-81, una riga che dice che il banco li
riconosce da questo commit. Le cinque suite verdi — server non toccato,
gira lo stesso —, l'interfaccia con la 8620 guardata libera per 90 s
prima, due volte come detto. Un commit, con la voce in fondo a
[Unreleased]; niente push. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** fatto il 17 ottobre 2026, `bb846ad` su `main`. `test_voci_barra()`
e la statica di `tests/ridisegno.mjs` censiscono link e pulsanti con `data-v`;
nel ridisegno vogliono quattro link con l'`href` canonico, nell'ordine di
`VISTE_RIDISEGNO`, e un pulsante, un link senza `href`, un `href` diverso, con
l'estensione o verso `/allenati` sono rossi con il motivo; la barra di pulsanti
di `app.html` di oggi resta verde. Prima il rosso, «voci:» vuoto in Python e in
Node; otto rotture della barra, rosse ognuna per il suo motivo nei due banchi.
Le due pagine di riferimento del ridisegno hanno i link; il banco del client
in Chrome non leggeva il tag e non aveva niente da correggere — misurato, 636
verifiche e zero rossi sulla pagina di riferimento del client. R-NAV-03,
R-NAV-10, §6.2 e la nota nel §10.1 del progetto. **Sulla copia di P-81**, letta
e non toccata, la barra è verde e restano **119 rossi, tutti di P-81**, elencati
per gruppo nella voce P-85 del CHANGELOG. **Trovato:** un rosso falso del banco
da P-74 — `P-01:visto` toglie le risposte dal testo del runner con `split`, e
base-993 ha «in basso.» dentro «in alto e in basso.»: esce solo quando base-993
apre la simulazione; è P-87. **Che cosa ha controllato la regia:** il commit con
il trailer, sette file nel territorio del motore e nei neutri, la coda non
toccata; motore 215/219, server 85/85, dati 230, specifica 1.012, guardiano
verde, e l'interfaccia sulla pagina vera con la 8620 guardata libera per 90 s
(numeri nel registro). **Non ha rifatto** il giro con `RG_SITO` sulla copia
di P-81.


### P-86 — Claude: le raccolte nuove spente sul server, fino alla loro decisione

**Stato:** chiuso il 18 ottobre 2026 (`fb739fe`). Prima era: pronto, dal 17 ottobre 2026. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano: tocca `server/`, `tests/`,
`docs/account-progetto.md` (§2.7-bis, §7, §17), la specifica (§3.7, §9.9,
§9.13) e, se serve, `docs/account-client-progetto.md`. La macchina non si
tocca. **Nasce da:** la decisione dell'autore del 17 ottobre 2026, dopo un
parere di ChatGPT (`account-progetto.md` §2.7-bis e §20). **Sblocca:** il
rilascio v0.31.0, prima di P-81.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-86: tre raccolte nuove dalla v0.30.0 restano spente sul
server finché non si decidono — le righe d'avvio con la previsione
(_t:'a', P-72), gli esiti dell'esame (PUT /v1/esito, P-73), le scelte di
preparazione nel profilo (abilitazione, conseguimento, P-83). Oggi
nessuna pagina le usa, ma una riga 'a' passa da fondiArchivio() e arriva
sul server con l'import di un file, e le due rotte rispondono a
chiunque abbia una sessione: base giuridica e informativa vengono prima
del trattamento. Poi la regia rilascia la v0.31.0. Non toccare site/,
né docs/prossime-sessioni.md; la macchina in esercizio nemmeno.

Leggi AGENTS.md; in docs/account-progetto.md il §2.7-bis — è il tuo
contratto, con la decisione dell'autore —, §2.7, §7.1, §13, §14, §15 e
§20; in docs/esito-esame-progetto.md il §3, il §4 e il §10.1, con la
nota sulle raccolte spente; in docs/ridisegno-progetto.md la nota sulle
scelte di preparazione in fondo al §10.1; nella specifica §3.2, §3.7,
R-ACC-55, R-ACC-78…81, §9.13 (R-ESITO e R-PREV); gli esiti di P-72,
P-73, P-78 e P-83 in docs/prossime-sessioni.md; site/privacy.html.

Che cosa fai:
1. Due attivazioni separate, «esiti e previsioni» (si accendono con
   P-75) e «scelte di preparazione» (si accendono con il rilascio di
   P-81). Proposta della regia, da confermare o correggere con il
   perché: l'interruttore sta nel codice del server, non in una
   variabile d'ambiente della macchina, così un tag dice che cosa è
   acceso e l'accensione è un commit che si guarda; i test lo cambiano
   con un'opzione di avvio. GET /v1/salute dice quali raccolte sono
   accese, perché dopo rg-aggiorna lo si veda da fuori.
2. Spente vuol dire scritture impedite, non funzioni taciute: PUT
   /v1/esito, una riga 'a' in POST /v1/righe — quindi anche in un
   import —, PUT /v1/profilo con i due campi sono rifiutati con un
   motivo che si legge e non scrivono niente; nessun 200 che butta un
   valore. La descrizione dell'account non dichiara la capability spenta
   (esiti, 'a' in tipi_riga, campi_profilo): la pagina fa come con il
   server di prima, la strada che R-PREV-09, R-ESITO-03 e R-ACC-55
   provano già. Di' che cosa vede chi importa un file con righe 'a': un
   rifiuto per riga con il suo motivo, contato fra gli scarti.
3. Spegnere dopo aver acceso non toglie niente: quello che c'è resta
   accessibile, esportabile e cancellabile — l'export lo porta,
   server/leggi.mjs lo mostra, DELETE /v1/esito e la cancellazione
   dell'account funzionano anche a raccolta spenta. Scrivi dove e
   come ciascuno è accessibile.
4. Prove nei due versi e nel terzo: i rifiuti con tutto spento; il
   funzionamento di oggi con tutto acceso — i test di P-72, P-73, P-78 e
   P-83 restano verdi così —; lo spegnimento dopo l'accensione, con i dati
   ancora lì. Il banco del client accende sul suo server quello che i
   suoi gruppi usano (N-01:scelte, E-01, P-01 sulla pagina di
   riferimento), e la pagina vera di oggi resta verde con tutto spento.
   Ogni test provato al contrario.
5. Leggi site/privacy.html e di' nel resoconto se il segnalibro (_t:'b')
   e il tag «Svista» (S), anche loro nuovi dalla v0.30.0, sono coperti
   da quello che l'informativa dice sulle risposte; se no, non spegnerli
   da solo: scrivilo nel §20 come domanda per l'autore.

Prima il test che fallisce, poi il codice. Specifica: i requisiti nuovi
nel §9.9 con il loro controllo, e il §3.7 e il §9.13 che dicono che le
raccolte sono spente fino alla loro decisione. Le cinque suite verdi, il
server anche con la LTS 24 dal pacchetto verificato, node
server/ripristina.mjs --prova, l'interfaccia con la 8620 guardata libera
per 90 s prima — in ../rotta-giusta-ui può lavorare P-81. Un commit,
con la voce in fondo a [Unreleased]; niente push, niente numero di
versione, niente rilascio. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito:** fatto il 18 ottobre 2026, `fb739fe` su `main`. `RACCOLTE` in
`server/raccolte.mjs`, nel codice: la proposta della regia, confermata, e
`rg-torna` riporta anche l'interruttore. Due voci, `esiti_e_previsioni` (con
P-75) e `scelte_di_preparazione` (con il rilascio di P-81); `GET /v1/salute`
dice `raccolte`, e il log d'avvio «raccolte accese: nessuna». Spente: `PUT
/v1/esito` è un `403 raccolta_spenta`; una riga `'a'` in `POST /v1/righe`,
quindi anche da un import, è scartata con «riga d'avvio non raccolta» e le
altre entrano; le due scelte sono un `422` con il campo, niente scritto. La
descrizione non le dichiara. Togliere resta possibile, e i dati già raccolti
restano nell'export, nella ricezione e in `leggi.mjs`. R-ACC-82…86; C-10:avvio
misura in Chrome che cosa vede chi importa un file con una riga `'a'`.
**Trovato:** ventidue rotture del server, tutte rosse, e una che appendeva la
suite, ora chiusa; quattordici test di P-72, P-73, P-78 e P-83 rossi a raccolte
spente, ognuno per la ragione giusta, che le accendono con un'opzione.
**Per l'autore:** il segnalibro e il tag «Svista» — deciso il 18 ottobre (§20
di `account-progetto.md`): il segnalibro terza voce spenta, «Svista» acceso.
**Un buco del contratto, della regia e non della sessione:** il banco accende
le raccolte per pagina, e la pagina del ridisegno non può passare N-01:scelte —
l'ha trovato P-81; lo chiude P-88. **Che cosa ha controllato la regia:** il
commit con il trailer, quattordici file nel territorio del motore e nei
neutri, la coda non toccata; sullo stato con P-87 sopra, motore 215/219, server
89/89, dati 230, specifica 1.032, `ripristina --prova` 24 controlli, guardiano
verde, e l'interfaccia (registro). Non rifatte la LTS 24 né le rotture.


### P-87 — Claude: due rossi falsi del banco, base-993 e la lettura di C-22

**Stato:** chiuso il 18 ottobre 2026 (`ab1bb95`). Prima era: pronto, dal 17 ottobre 2026; **dopo P-86**, uno alla volta nella
cartella principale. **Dove:** Claude Code, `~/Software/rotta-giusta`, ramo
**`main`**: tocca soltanto `tests/`. **Nasce da:** il «Trovato» di P-85
(base-993) e il registro del 17 ottobre (C-22). **Sblocca:** niente; toglie due
rossi che oggi si rilanciano e si dicono.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-87: due rossi falsi del banco del client, che escono a volte
e non dicono niente della pagina. Solo tests/; non toccare site/,
server/, docs/prossime-sessioni.md.

Leggi AGENTS.md; in CHANGELOG.md la voce P-85, «Trovato», punto 2; in
docs/prossime-sessioni.md il registro del 17 ottobre, «Un rosso a volte,
nel banco e non nel codice»; gli esiti di P-38 e P-53, che hanno chiuso
rossi della stessa famiglia; in tests/client_account.mjs TESTI_SIM e
P-01:visto, C-22 e finche().

1. base-993: P-01:visto toglie dal testo del runner domanda e risposte
   con split, e «in basso.» è contenuto in «in alto e in basso.»: tolta
   la prima, dalla seconda resta «in alto e», e la verifica è rossa.
   Togli le risposte dalla più lunga alla più corta, o in un modo che
   non dipenda dall'ordine; cerca nella banca le altre coppie di risposte
   contenute una nell'altra e dillo con il numero. Prima il rosso: una
   variante della pagina di riferimento che apre la simulazione con
   base-993, come quella dei gemelli di P-53, rossa con il codice di oggi
   e verde dopo, e che resta fra le varianti.
2. C-22: la rottura «il sw.js che ricarica le pagine aperte» a volte è
   rossa per «Inspected target navigated or closed» invece che per il suo
   motivo, perché ricarica la scheda mentre finche() la interroga. Metti
   quella lettura dentro una guardia come quella che la segue, così la
   rottura è rossa sempre per il suo motivo. Provalo ripetendo quella
   rottura almeno venti volte, prima e dopo, e scrivi i conti.

Le cinque suite verdi, l'interfaccia con la 8620 guardata libera per 90
s prima, due volte. Un commit, con la voce in fondo a [Unreleased];
niente push. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** fatto il 18 ottobre 2026, `ab1bb95` su `main`. `P-01:visto` toglie
domanda e risposte dalla più lunga alla più corta; una variante della pagina
di riferimento apre la simulazione con base-993 — rossa 2 su 2 prima, verde 3
su 3 dopo — e resta. Nella banca 20 quesiti hanno una risposta contenuta in
un'altra, 9 rotti dall'ordine di prima. In C-22 la lettura dentro `finche()`
ha la guardia della lettura che segue. **Trovato misurando:** un banco
appeso — `server.close()` del sito aspettava una connessione lasciata aperta da
una scheda chiusa mentre navigava —, ora `servi()` chiude le connessioni; sulla
sola rottura di C-22, prima 16 su 20 per il suo motivo, 3 eccezioni e 1 appeso,
dopo 40 su 40. **Da qui un rosso «Inspected target navigated or closed» in C-22
non si rilancia: è un difetto vero.** Il segnaposto di P-81 chiedeva questa
guardia alla chiusura del regime di oggi: è fatta. **Che cosa ha controllato
la regia:** il commit con il trailer, tre file, la coda non toccata, e le
suite con P-86 (sopra).


### P-88 — Claude: il banco che accende le raccolte per parte, non per pagina

**Stato:** chiuso il 18 ottobre 2026 (`d6fec52`). Prima era: pronto, dal 18 ottobre 2026. Ridotto lo stesso giorno: la prima
versione spegneva anche i segnalibri, e l'autore ha deciso di lasciarli accesi
(`account-progetto.md` §2.7-bis). **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano: tocca `tests/`, la
specifica dove serve e il §10.1 di `docs/ridisegno-progetto.md` per dire che il
punto 3 è fatto. **Nasce da:** il terzo fermo di P-81 (§10.1 del progetto, «I
tre punti, decisi il 18 ottobre 2026», punto 3). **Sblocca:** la ripresa di
P-81. La v0.31.0 non lo aspetta.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-88: il banco del client accende le raccolte per la parte che
le prova, non per la pagina. Oggi corsia().esegui() in
tests/client_account.mjs dà alla pagina chiamata «app» il server com'è
nel codice — con le raccolte spente da P-86 — e le accende soltanto per
le pagine di riferimento. Ma la pagina del ridisegno è la pagina vera, e
deve passare N-01:scelte prima che il rilascio di P-81 accenda le scelte
sul server vero: oggi non può. Solo tests/, e la specifica se un
requisito lo nomina; non toccare site/, server/,
docs/prossime-sessioni.md, né la copia di P-81 in /private/tmp/rg-p81,
che è di ChatGPT: leggila soltanto.

Leggi AGENTS.md; in docs/account-progetto.md il §2.7-bis; l'esito di
P-86 in docs/prossime-sessioni.md; server/raccolte.mjs; in fondo al
§10.1 di docs/ridisegno-progetto.md la nota del fermo di P-81 del 18
ottobre e «I tre punti»; in tests/client_account.mjs corsia().esegui()
e le parti di N-01 (scelte, registrazione), E-01, P-01 e C-10:avvio;
nella specifica R-ACC-55 e R-ACC-82…86.

1. La parte che prova una raccolta accesa — N-01:scelte e l'onboarding
   di N-01:registrazione per le scelte di preparazione, E-01 e P-01 per
   esiti e previsioni dove girano per intero — la accende sul suo
   server, su qualunque pagina; il caso spento si prova con il server
   spento davvero, non con un GET /v1/io a cui si tolgono campi. Il resto
   della pagina vera gira con il server com'è nel codice. Elenca nel
   resoconto, parte per parte, che cosa accendi e perché. La pagina vera
   di oggi resta verde, e E-01 e P-01 restano «spento» su di lei.
2. Prima il rosso: con il codice di oggi, N-01:scelte sulla pagina di
   riferimento del client trattata come pagina vera è rosso per il
   server; poi verde. Il banco contro sé stesso: tolta l'accensione per
   parte, la rottura che lo dimostra è rossa. Poi N-01 sulla copia di
   P-81 con RG_SITO, letta e non toccata: di' quali rossi di N-01:scelte
   e registrazione spariscono e quali restano, che sono di P-81.

Le cinque suite verdi, l'interfaccia con la 8620 guardata libera per 90
s prima. Un commit, con la voce in fondo a [Unreleased]; niente push.
Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** fatto il 18 ottobre 2026, `d6fec52` su `main`. Ogni gruppo del banco
del client parte dal server com'è nel codice; la parte che prova una raccolta
la accende, o la spegne davvero, con `ctx.conRaccolte()`, e `perParte()`
controlla che il server l'abbia. N-01:scelte, l'onboarding di
N-01:registrazione e — trovato, non nel prompt — C-16 nel ridisegno accendono
le scelte; E-01, P-01 e C-10:avvio provano i due versi, e `serverDiPrima`, il
`GET /v1/io` con i campi tolti, è uscito. Prima il rosso: la pagina di
riferimento del ridisegno data come pagina vera aveva 3 rossi, dopo 0. Il banco
contro sé stesso: senza accensione per parte, rossi N-01:scelte, l'onboarding,
E-01 e P-01; tre parti che passavano verdi provando un verso solo ora sono
rosse anche loro; una rottura nuova, le scelte mandate a un server che non le
raccoglie, rossa per il suo motivo. **Trovato:** le due pagine di riferimento
del client non dicevano il motivo di uno scarto dopo un import, corretto; un
`422` lasciava il database vuoto anche a una pagina che mandava le scelte, e
ora il banco guarda le richieste (`tests/browser.mjs` registra i corpi). **Sulla
copia di P-81** restano 50 rossi di N-01, tutti della pagina (§10.1 del
progetto). La nota nel §10.1 l'ha scritta la regia, come il resoconto chiedeva.
**Che cosa ha controllato la regia:** il commit con il trailer, sette file nel
territorio del motore, la coda non toccata; motore 215/219, server 89/89, dati
230, specifica 1.032, guardiano verde, e l'interfaccia (registro).

### P-89 — Claude: il regime di oggi esce dai controlli, e i due conti di P-81

**Stato:** chiuso il 20 ottobre 2026 (`46c8583`). Prima era: pronto, dal 20 ottobre 2026. **Dove:** Claude Code,
`~/Software/rotta-giusta`, ramo **`main`**, a mano: tocca `tests/`, la
specifica e il §10.1 di `docs/ridisegno-progetto.md`. **Nasce da:** la merge di
P-81 (`ebe2e47`), e la «scadenza» del §6.2 della specifica. **Sblocca:** il
rilascio del ridisegno. Si può fare insieme a P-90, che è di ChatGPT su
`ui/main`: le due suite dell'interfaccia si alternano sulla 8620.

```
Questo prompt è per Claude Code, nella cartella principale
~/Software/rotta-giusta, sul ramo main. Se sei un altro agente o sei in
un'altra cartella, fermati e dillo, senza scrivere niente.

Sessione P-89: il ridisegno è fuso su main (P-81, merge ebe2e47), e il
regime di oggi dei controlli ha finito il suo lavoro: dalla merge di
P-81 una pagina nel regime di oggi è rossa (specifica §6.2, «La
scadenza»). Toglilo, come P-12, P-37, P-47 e P-50 hanno fatto per le
aree, e scrivi le regressioni dei due conti che P-81 ha trovato e
corretto nella pagina. Solo tests/, la specifica e il §10.1 di
docs/ridisegno-progetto.md per dire che è fatto; non toccare site/,
server/, docs/prossime-sessioni.md.

Leggi AGENTS.md; in docs/ridisegno-progetto.md il §3 e il §10.1 fino
alle note di P-81 e della regia del 20 ottobre; nella specifica il §5,
il §6.2, il §7 e il §9.4, con i paragrafi «Nel regime di transizione»;
tests/regime_pagina.py e chi lo importa; nel CHANGELOG le voci «un
regime solo» di P-12, P-37, P-47 e P-50.

1. Il regime di oggi esce: una pagina senza le due dichiarazioni è
   rossa, con il motivo, in test_interfaccia.py e in test_dati.py, e i
   rami che la tenevano verde escono — fra gli altri la barra a
   pulsanti, app.html come app, start_url /app, i legali che tornano a
   /app, il canonico servito su /app, i gruppi che «non si applicano»
   sulla pagina di oggi. Prima di togliere, misura: la suite intera con
   RG_SITO su una copia di site/ con l'app e la Home di v0.31.0 dice
   quante verifiche passava la pagina di prima; dopo, quanti rossi, ognuno
   con il suo difetto. Le pagine di riferimento e le rotture restano,
   perché tengono onesto il banco; per ogni pagina di riferimento del
   regime di oggi (fra le altre tests/pagina-client-account.html) di' se
   serve ancora e, se esce, dove sono andate le sue rotture: nessuna
   sparisce in silenzio. Il regime senza raccordo di E-01 e P-01 è un
   altro: scade con la merge di P-75, e resta.
2. Le due regressioni, prima rosse e poi verdi, sulla pagina vera: una
   risposta senza account si applica una volta sola allo specchio — dopo
   una risposta lo specchio della pagina è quello di E.ripiega() sulle
   sue righe, misurato da quello che si vede o, se nessun numero visibile
   lo dice, da un aggancio scritto nel contratto —; e con l'account una
   coda con una risposta e un segnalibro si dice «1 risposta da inviare»,
   non due. Per ognuna una rottura della pagina di riferimento del
   client nel ridisegno, rossa per il suo motivo.
3. La specifica: il §5, il §6 e il §7 senza i paragrafi «Nel regime di
   transizione», il §6.2 che dice che il regime è uno, i requisiti che
   dicono due regimi riscritti per uno, le regressioni con il loro
   controllo, il registro.

Le cinque suite verdi, l'interfaccia con la 8620 guardata libera per 90
s prima. Un commit, con la voce in fondo a [Unreleased]; niente push.
Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** fatto il 20 ottobre 2026, `46c8583` su `main`. Il regime di prima
del ridisegno è uscito dai controlli: una pagina senza le due dichiarazioni è
«di prima» e rossa con il motivo in tutte e due le suite, misurato sul sito di
v0.31.0 prima (3.002 su 3.015, 230 su 230) e dopo (320 rossi su 2.177, 6 su
225), e `test_copia_del_sito` lo ripete a ogni esecuzione. La pagina di
riferimento del client di prima è uscita, con le sue 235 rotture e 3 varianti
portate su quella del ridisegno, nessuna tolta; sedici colpivano il punto
sbagliato, e due passavano per un verde falso del banco in P-01:conti,
corretto. C-23 fissa i due conti di P-81 (R-ARCH-20, R-SEGNO-04), rossi con il
difetto rimesso. Suite: motore 215/219, server 89/89, dati 225, specifica
**1.040**, interfaccia **3.488** in 5 min 29 s. **Che cosa ha controllato la
regia:** il commit — solo `tests/`, la specifica, il §10.1 del progetto e il
CHANGELOG, niente `site/` né `server/` —, e le cinque suite rifatte sulla
merge di P-90 (sotto). **Per la coda**, da P-89: tre puntatori a
`pagina-client-account.html` e la riga di `RG_PAGINA` in `AGENTS.md`, corretti
dalla regia nel commit della coda.

### P-90 — ChatGPT: i testi legali dopo il ridisegno

**Stato:** chiuso il 20 ottobre 2026 (`d4b8ebf`, fuso in `main` con
`44c70b3`). Prima era: pronto, dal 20 ottobre 2026. **Dove:** il worktree
`~/Software/rotta-giusta-ui`, ramo **`ui/main`**, allineato a `main` dopo la
merge di P-81. **Nasce da:** la lettura della regia alla merge di P-81: la
privacy e l'avvertenza parlano ancora della «schermata Info» e della
«palestra», e la privacy, cambiata il 20 ottobre, dice «Aggiornata il 3 ottobre
2026». **Sblocca:** il rilascio del ridisegno, che pubblica l'informativa nuova.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main, aperto in modalità Local. Se sei in un'altra cartella o
su un altro ramo, fermati e dillo, senza scrivere niente.

Sessione P-90: i testi legali dopo il ridisegno. Allinea ui/main a main
(git merge --ff-only main) e leggi AGENTS.md. Dopo P-81 la pagina non ha
più una schermata Info né una «palestra»: Info e i dati stanno nel
Profilo. site/privacy.html dice ancora «dalla schermata Info» (due volte)
e «nella palestra» o «dalla palestra» (tre volte); site/avvertenza.html
dice «cancelli l'account dalla palestra». E la privacy è cambiata il 20
ottobre con le frasi di P-81, ma dice «Aggiornata il 3 ottobre 2026».

Guarda nella pagina dove sono davvero lo scarico dei progressi e la
cancellazione dell'account, e scrivi quello. Cambia soltanto queste
frasi e la data della privacy, che diventa il giorno del rilascio:
scrivila «20 ottobre 2026» e la regia la sposta se il rilascio è un altro
giorno. «Questa palestra ti prepara a quell'esame», nell'avvertenza,
resta: è una parola dell'impegno, non il nome di una pagina. Nessun'altra
frase dell'informativa cambia.

Una cosa in più, vista dalla regia alla merge: quando una preparazione si
apre dalla Home — «Allenati con 10 domande» —, sopra di lei resta visibile
soltanto il piè di pagina, in alto, con una banda vuota fino al pannello
(a 375 e a 1280 px; main.preparazione-sopra nasconde la sezione e lascia
il footer). Guardala, e se è un difetto toglilo solo con il CSS o
l'ordine degli elementi, senza cambiare ritorni, fuoco o comportamento;
se è voluto, scrivi perché nel §10.1 del progetto.

Le cinque suite verdi, l'interfaccia con la 8620 guardata libera per 90
s prima (la suite di main e questa si escludono); le due pagine legali e
la preparazione guardate a 375 e 1280 px. Voce in fondo a [Unreleased], un commit con il
trailer, la versione non si tocca, niente push. Chiudi con il resoconto
di docs/prossime-sessioni.md.
```

**Esito:** fatto il 20 ottobre 2026, `d4b8ebf` su `ui/main`, fuso con
`44c70b3`. Privacy e condizioni rimandano al Profilo → Dati e al Profilo, la
scadenza dell'account non confermato alla Home; la privacy dice «Aggiornata il
20 ottobre 2026», da allineare al giorno del rilascio se diverso. Una regola
CSS nasconde tutto `main.preparazione-sopra`: il pannello comincia a 90 e 108
px invece di 319 e 247. Suite di P-90: interfaccia 3.462 in 330 s. **Che cosa
ha controllato la regia:** worktree pulito, il trailer, `check_territories
--range main...ui/main` verde, il diff di `site/` letto riga per riga — quattro
file, nessun JavaScript —, «questa palestra ti prepara» rimasta
nell'avvertenza come deciso; merge senza conflitti. Sulla merge: motore
215/219 con i quattro skip previsti, server 89/89, dati 225, specifica 1.040,
interfaccia **3.488** in 328 s, con la 8620 libera da 90 s alle 16:12:39, guardiano e documentazione verdi. A vista nel browser
della sessione: dalla Home a 375 px «Allenati con 10 domande» apre il pannello
a 90 px con il `main` nascosto e il fuoco sul titolo, «Torna alla Home» la
rimette; privacy e avvertenza a 1280 px senza «schermata Info» né «palestra»
fuori dalla frase decisa, zero sbordamento.


### P-91 — ChatGPT: il runner dei quiz, «Avanti» raggiungibile e la figura in vista

**Stato:** fuso su `main` il 23 ottobre 2026 (merge `c4080f9`), con la
specifica allineata (R-RIF-17 e 18 senza difetto aperto, §7.5); rilasciato
nella v0.33.0 il 23 ottobre 2026.
Realizzato e verificato su `ui/main` il 23 ottobre 2026. Misure, verifiche e limiti in
[runner-quiz-ux.md](runner-quiz-ux.md); cinque dichiarazioni T-10/T-11 tolte,
controlli verdi sulla pagina vera. La regia aggiorna dopo la merge il testo
di R-RIF-17 e R-RIF-18 nella specifica, ancora dichiarati aperti: la penna
di quel documento resta su `main`. Versione invariata, nessun push.
**Dove:** il worktree
`~/Software/rotta-giusta-ui`, ramo **`ui/main`**, allineato a `main`.
**Nasce da:** I-23 e I-24 (le due letture da fuori, Claude e ChatGPT) e
dall'audit delle schermate principali in I-27 di
`docs/idee-dopo-gli-account.md`, punti 1 e 2; l'autore ha deciso il 21 ottobre
che questi due si correggono per primi. Il controllo del punto 1, T-10
(R-RIF-17), è su `main` dallo stesso giorno, con il difetto dichiarato;
quello del punto 2, T-11 (R-RIF-18), dal 23 ottobre. **Sblocca:** il resto dell'audit, nell'ordine
di I-27 (l'avviso detto una volta, Esame che apre sulle prove, «Inizia» in
vista).

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main, aperto in modalità Local. Se sei in un'altra cartella o
su un altro ramo, fermati e dillo, senza scrivere niente.

Sessione P-91: il runner dei quiz, due difetti di funzionamento. Allinea
ui/main a main (git merge --ff-only main) e leggi AGENTS.md, poi in
docs/idee-dopo-gli-account.md le schede I-23, I-24 e I-27 (in fondo:
«L'audit delle schermate principali», punti 1 e 2, e le regole D-01,
D-02, D-14, D-28, D-29).

1. Dopo una risposta sbagliata «Avanti» non si raggiunge. Il runner
   (#quizrun) è position:fixed alto quanto lo schermo; .qbody, la
   domanda con la figura, scorre e si restringe; .qfoot (verdetto, tag,
   risposte, «Avanti») no. Dopo un errore il verdetto e i tag allungano
   .qfoot, la domanda si schiaccia fino a poche decine di px, e «Avanti»
   finisce sotto il bordo: misurato a 375×667 fra 757 e 809 px, e niente
   scorre. Con risposte lunghe succede anche a 375×812. Due lettori su
   cinque ne sono usciti con «Termina l'attività».
   Che cosa deve essere vero dopo (D-29): in ogni stato del runner —
   prima della risposta, dopo una giusta, dopo una sbagliata con i tag,
   nella simulazione, con la nota prima e dopo la risposta — «Avanti» (o
   «Consegna la prova») sta nel primo schermo, oppure ci si arriva
   scorrendo con il gesto normale della pagina, senza dover indovinare
   un'area interna; e la domanda resta leggibile, non ridotta a una
   riga. Scegli tu come: lo scorrimento dell'intero runner invece di due
   aree, «Avanti» fisso in fondo, o altro. Restano com'erano: le
   risposte sotto il pollice prima di rispondere, i 200 ms di sordità
   dopo un cambio di schermata, i tasti 1 2 3 / A B C, la modalità auto,
   la simulazione senza correzione in corsa, il timer.
   Tieni d'occhio anche il secondo difetto di I-24: la domanda
   successiva non deve aprirsi già scorsa a metà.
   C'è un controllo che lo misura: T-10 nel banco del client
   (tests/client_account.mjs, R-RIF-17 della specifica). Oggi è rosso
   in quattro casi, anche dopo una risposta GIUSTA a 375×812 con
   base-1293 — la domanda si schiaccia a 22 px e «Vedi il riepilogo»
   sta a 804–856 px —, e i quattro casi sono dichiarati in
   docs/eccezioni-interfaccia.md, «Difetti aperti dichiarati», righe
   T-10. Quando il difetto è chiuso la suite diventa rossa finché
   quelle righe ci sono: toglile nello stesso commit, e T-10 deve
   girare verde sulla pagina vera.

2. Nella domanda con figura la figura non si vede. strumentiQuesito()
   mette «Metti un segnalibro» e «Segnala un problema», due pulsanti a
   tutta larghezza, dentro .qtext, cioè fra il testo e .qfig; l'area
   della domanda si taglia a metà del secondo pulsante, e a 375×812 chi
   legge «il segnale rappresentato in figura» non vede la figura
   (base-828, n. 1.5.3-102). Che cosa deve essere vero dopo (D-01, D-02,
   D-14): prima di rispondere, nel primo schermo a 375×812, ci sono la
   domanda, la figura intera e l'inizio delle risposte; i due gesti di
   servizio restano raggiungibili da ogni quesito — runner e revisione —
   ma non prendono il posto né l'evidenza di quello che serve per
   rispondere (per esempio dopo la figura, o dopo le risposte, come
   link o pulsanti secondari). Restano com'erano: il permesso dei gesti
   (permessoGesto / rigaScrivibile), aria-pressed del segnalibro, il
   pannello «Segnala un problema».
   C'è un controllo che lo misura: T-11 nel banco del client
   (R-RIF-18 della specifica). A 375×812, prima di rispondere, con
   base-828 e base-829 aperti per numero, pretende la figura intera
   nell'area che si vede — la finestra tagliata da ogni contenitore con
   overflow —, niente sopra di lei, l'inizio della domanda e il centro
   della prima risposta. Oggi è rosso: con base-828 la figura sta a
   448–724 px e .qbody si taglia a 415; con base-829 .qbody va da 193 a
   226 px, e non si vede nemmeno l'inizio della domanda. È dichiarato in
   docs/eccezioni-interfaccia.md, riga T-11: toglila nello stesso commit
   della correzione, e T-11 deve girare verde sulla pagina vera. Attento
   al punto 1: con base-829 le tre risposte lunghe occupano molto, e
   tenerle tutte fisse sotto il pollice può non lasciare posto alla
   figura; il controllo chiede soltanto il centro della prima risposta.

Dove i bersagli che tocchi stanno vicini, tienili ad almeno 8 px (D-28):
oggi «Non lo sapevo» e «Svista» sono a 6 px e «Ingrandisci la figura» a
2 px dalla terza risposta.

Per riprodurre e guardare: i quesiti si aprono da Allenati → Quiz →
Cerca un quesito per numero. Prima e dopo, a 375×667, 375×812 e
1280×800, con schermate guardate e i rettangoli letti dalla pagina:
base-400 (n. 1.3.8-10) risposto sbagliato; base-1293 (n. 1.8.1-5, il
quesito più lungo della banca) risposto giusto e sbagliato; base-829
(n. 1.5.3-103, il più lungo con figura) e base-828 prima di rispondere;
una simulazione del quiz base con un errore; la revisione di
un'attività. Per ogni caso scrivi dove stanno «Avanti» e la figura, in
px, prima e dopo. Le figure si vedono nella pagina servita da
strumenti/serve.py.

Nessun file del motore, dei test o dei dati. Se per fare una delle due
cose serve un controllo nuovo o un contratto del motore, fermati e
scrivilo nel §10.1 di docs/ridisegno-progetto.md invece di aggirarlo.
Le cinque suite verdi, l'interfaccia con la 8620 guardata libera per 90
s prima (la suite di main e questa si escludono). Voce in fondo a
[Unreleased] con le misure prima e dopo, un commit con il trailer, la
versione non si tocca, niente push. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

### P-93 — ChatGPT: le regole di disegno, giro 1 — l'avviso una volta, Esame sulle prove, «Inizia» in vista

**Dove:** il worktree `~/Software/rotta-giusta-ui`, ramo **`ui/main`**,
allineato a `main`.
**Nasce da:** il piano dei passi 2–4 di I-27 (`docs/regole-disegno-progetto.md`,
commit `8c4d3d5`), le decisioni A e B dell'autore del 24 ottobre 2026 (§11 del
piano), e P-92, che lo stesso giorno ha messo su `main` il controllo T-12 con
i suoi difetti dichiarati e la pagina di riferimento del client nella forma
del giro 1. **Sblocca:** il giro 2, la scala (decisione C).

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main, aperto in modalità Local. Se sei in un'altra cartella o
su un altro ramo, fermati e dillo, senza scrivere niente.

Sessione P-93: l'avviso detto una volta, Esame che apre sulle prove,
«Inizia» in vista. Allinea ui/main a main (git merge --ff-only main) e
leggi AGENTS.md, docs/regole-disegno-progetto.md (§4, §10.1 «Giro 1» e le
decisioni del §11), e in docs/idee-dopo-gli-account.md la scheda I-27.

Che cosa deve essere vero dopo, senza account, a 375×812 e a 375×667:
- l'avviso «Senza account le risposte valgono solo finché…» sta in ogni
  preparazione accanto all'azione principale, senza un altro bersaglio in
  mezzo, come testo e non come riquadro bordato; non sta in testa alla
  Home, al segmento Carteggio, ai Segnali, a «Che tecnica serve?». Per i
  Segnali, la frase dei punteggi accanto a «Inizia». La Home dice il
  fatto una volta, con la frase dell'introduzione.
- Esame apre sulle prove; «Che cosa stai preparando?» e la data come ha
  deciso l'autore (§11, B).
- in ogni superficie del §10.1 l'azione principale è nel primo schermo, ed
  è l'unica con il fondo pieno, anche nel riepilogo con un errore.
- gli agganci data-ruolo="principale" e data-ruolo="avviso" del §10.1;
  il ritorno di ogni preparazione porta data-prep="chiudi" — nella
  preparazione dei quiz «Cambia attività» oggi non lo porta, e T-12:scelte
  lo conta fra i bersagli.
- nella Home esce «Tutte le attività sono disponibili. Senza account non
  conserviamo risposte o preferenze.» (decisione F del §11): tolto l'avviso,
  la direbbe due volte; C-18 non la pretende più dal P-92.

I controlli sono T-12, C-02 e T-06 nel banco del client. C-02 e T-06
sono verdi sulla pagina vera; T-12 e' rosso in undici verifiche, dichiarate
in docs/eccezioni-interfaccia.md (le righe T-12:*), e T-12:principale e'
verde gia' oggi. Togli le righe nello stesso
commit della correzione; i gruppi devono girare verdi per intero sulla
pagina vera. Restano com'erano: R-ACC-02 (la frase prima di cominciare e
alla fine), R-UX-03 («Sei tu a giudicare» prima di Inizia nel Carteggio),
i tre posti dell'invito, la porta della simulazione in un tocco dalla Home,
i tragitti di N-01.

Prima e dopo, con schermate guardate e rettangoli letti dalla pagina, a
375×667, 375×812 e 1280×800: Home, Esame, Carteggio, Segnali e le
preparazioni del §10.1. Scrivi in px dove stanno l'avviso e l'azione
principale.

Nessun file del motore, dei test o dei dati. Se serve un controllo nuovo o
un aggancio diverso, fermati e scrivilo nel §10 di
docs/regole-disegno-progetto.md. Le cinque suite verdi, l'interfaccia con
la 8620 guardata libera per 90 s. Voce in fondo a [Unreleased], un commit
con il trailer, versione invariata, niente push. Chiudi con il resoconto
di docs/prossime-sessioni.md.
```

**Esito:** fatto il 24 ottobre 2026, `e5d79f9` su `ui/main`, fuso con
`d147e66`. L'avviso «senza account» sta accanto a «Inizia» in ogni
preparazione, come testo, ed è uscito dalla Home, dal segmento Carteggio e
dalla testa dei Segnali e di «Che tecnica serve?»; Esame apre su «Le prove»,
con il modulo in un `details` chiuso; le azioni principali stanno nel primo
schermo e portano `data-ruolo`; nel riepilogo «Crea un account e salva» è
diventato secondario. Home H0 da 99 a 78 parole. Le undici righe `T-12:*`
sono uscite da `docs/eccezioni-interfaccia.md` nello stesso commit. Misure in
`docs/regole-disegno-ux.md`. **Che cosa ha controllato la regia:** il diff
letto — quattro file, `site/index.html` solo HTML, CSS e la disposizione delle
preparazioni —, `check_territories --range main...ui/main` verde, merge senza
conflitti. A vista nel browser, servito dal worktree: la Home a 375×812 senza
avviso in testa, Esame che apre su «Le prove», i Segnali a 375×667 con avviso
e «Inizia» sopra la barra, il Carteggio con le tre porte in testa, la
preparazione della simulazione con l'avviso accanto a «Inizia la prova». Sulla
merge: motore 215/219 con i quattro skip previsti, server 89/89, dati 225,
specifica 1.064, interfaccia **3.612** in 5 min 32 s con la 8620 libera da 90 s,
guardiano verde. Rilasciato nella v0.34.0 il 24 ottobre 2026. **Visto e non corretto**, per il giro 3: il sommario del
modulo di Esame dice soltanto «Non l'hai detto», e chi non l'apre non sa che
cosa; nelle schede di Esame il quiz vela va su tre colonne strette a 375 px.

### P-94 — Claude: le regole di disegno, giro 2 — la scala nel contratto, `test_scala_css` e T-13

**Dove:** il checkout principale, `main`.
**Nasce da:** il piano dei passi 2–4 di I-27 (`docs/regole-disegno-progetto.md`
§5, §10.1 «Giro 2»), la decisione C dell'autore del 24 ottobre 2026 (§11 del
piano, con i numeri di partenza), e il giro 1 chiuso e rilasciato nella
v0.34.0. **Sblocca:** P-95, la pagina del giro 2, per ChatGPT su `ui/main`.

```
Questo prompt è per Claude, nel checkout principale ~/Software/rotta-giusta,
sul ramo main. Se sei ChatGPT o Codex, o sei in un'altra cartella, fermati e
dillo, senza scrivere niente.

Sessione P-94, su main, nel checkout principale. Leggi AGENTS.md,
docs/regole-disegno-progetto.md (§3, §5, §7 per il tempo della suite, §9,
§10.1 «Giro 2», §12, e le decisioni C ed E del §11, con i numeri), e in
docs/idee-dopo-gli-account.md la
scheda I-27 (le regole D-15…D-23, D-25, D-28 e «L'audit delle schermate
principali», punti 7, 8, 10, 11, 12). Guarda come P-92 ha fatto T-12 nel
banco del client: il metodo è lo stesso.

1. Il contratto della scala nel §10.1 del piano, con i numeri della
   decisione C: corpi 12 · 14 · 16 · 19 · 24 · 30, e 40 per il solo titolo
   della Home sopra i 900 px; spazi 4 · 8 · 12 · 16 · 24 · 32 · 48; pesi
   400 · 600 · 700; interlinea 1,45 il testo e 1,2 i titoli; la larghezza
   massima del testo corrente, misurata perché con Manrope a 1280 px dia al
   più 75 caratteri per riga; i nomi dei token in :root (--t-*, --s-*) e i
   ruoli dei colori (D-25). I valori stanno nel controllo, non nella pagina.
2. test_scala_css in tests/test_interfaccia.py, statico: i blocchi <style>,
   gli attributi style= e le stringhe degli script che scrivono stili, con
   la tabella «Valori fuori scala» in docs/eccezioni-interfaccia.md (la
   testata e il margine di 90 px sotto la barra, con il motivo). Provato al
   contrario su frammenti di CSS scritti nel test.
3. T-13 nel banco del client, con le parti del §10.1: corpi, titoli, testo,
   spazi, pesi, distanze, righe, colori, sui valori calcolati, a 375×812 e
   1280×800. Una soglia nostra si dice nel nome della verifica. Più una
   parte per la decisione E: nella Home senza risposte, a 375×812, al più
   78 parole nel primo schermo, con il criterio di P-93
   (docs/regole-disegno-ux.md); la scala dei corpi cambia quante ne stanno.
4. La pagina di riferimento del client con la scala, verde per intero; le
   rotture del §10.1 e le difese tolte una alla volta, ognuna rossa per il
   suo motivo.
5. Misura la pagina vera. Quello che è rosso per il motivo giusto va nei
   «Difetti aperti dichiarati», una riga per verifica e non per valore, con
   i numeri misurati nel perché; quello che è verde si scrive e non si
   dichiara. Se un numero della decisione C, misurato, non regge (per
   esempio la larghezza massima), fermati e scrivilo nel §11 del piano per
   l'autore, invece di cambiarlo.
6. Nella specifica, §9.11: R-RIF-23…30 (proposti nel §9 del piano), con il
   nome dei test letti in tests/, e «difetto aperto» dove lo è.

Niente in site/. Le cinque suite verdi, l'interfaccia con la 8620 guardata
libera per 90 s; misura il tempo di T-13 con RG_TEMPI=1 e scrivilo. Voce in
fondo a [Unreleased], un commit con i soli file toccati, niente push.
Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Esito:** fatto il 24 ottobre 2026, `d3172d7` su `main` — **da ChatGPT, non
da Claude**: l'autore ha incollato il prompt nell'app sbagliata, e il prompt
non aveva la riga d'ingresso della regola 7 del «Come si usa» (l'ha scritto la
regia ricalcando P-92 del piano, che non l'aveva; ora ce l'ha). ChatGPT ha
lavorato nel checkout principale mentre la regia era ferma: nessuna seconda
penna in contemporanea, nessun worktree o ramo nuovo, il trailer
`Co-authored-by: ChatGPT` c'è. Il contratto `SCALA_CSS` in
`tests/test_interfaccia.py` con i numeri della decisione C, più
`--testo-max: 480px`, misurato (520 px davano 76 caratteri, 480 al più 72) e
da mostrare all'autore con la pagina; `test_scala_css`; T-13 con dieci parti,
fra cui `T-13:home`, il tetto di 78 parole della decisione E, verde; la tabella
«Valori fuori scala»; venti rotture e tre difese tolte; quattordici difetti
dichiarati; R-RIF-23…30. **Che cosa ha controllato la regia**, perché chi ha
scritto il metro sarà anche chi corregge la pagina (P-95): il diff letto, il
contratto che sta nel test e arriva al banco da Python — il banco non legge i
valori attesi dalla pagina —, i numeri di C uno per uno, le righe dichiarate
una per verifica con le misure; le cinque suite rifatte sullo stato vero:
motore 215/219 con i quattro skip previsti, server 89/89, dati 225, specifica
1.096, interfaccia **3.863** in 5 min 30 s con la 8620 libera da 90 s,
guardiano verde. **Non controllato:** le difese tolte, rifatte una per una;
la regia si fida del collaudo scritto nel §10.1 del piano.

### P-95 — ChatGPT: le regole di disegno, giro 2 — la scala nella pagina

**Dove:** il worktree `~/Software/rotta-giusta-ui`, ramo **`ui/main`**,
allineato a `main`.
**Nasce da:** P-94, che il 24 ottobre 2026 ha messo su `main` il contratto della
scala (`SCALA_CSS`), `test_scala_css` e T-13, con quattordici difetti dichiarati;
la decisione C dell'autore (§11 del piano). **Sblocca:** il giro 3, le parole.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main, aperto in modalità Local. Se sei Claude, o sei nella
cartella principale ~/Software/rotta-giusta, o su un altro ramo, fermati e
dillo, senza scrivere niente.

Sessione P-95: la scala di corpi, spazi e pesi nella pagina. Allinea
ui/main a main (git merge --ff-only main) e leggi AGENTS.md,
docs/regole-disegno-progetto.md (§5, §10.1 «Giro 2» con il «Contratto
consegnato da P-94», §11 C ed E, §12) e in docs/idee-dopo-gli-account.md la
scheda I-27.

Che cosa deve essere vero dopo, in site/index.html:
- un solo :root con i token del contratto (--t-*, --s-*, --w-*, --lh-testo,
  --lh-titoli, --testo-max, i colori di ruolo), e una passata sul CSS
  perché corpi, spazi e pesi vengano dalla scala, con l'arrotondamento
  della decisione C; le risposte del runner a 16 px; il 40 solo per il
  titolo della Home sopra i 900 px.
- gli h2 che oggi sono occhielli a 13 px diventano titoli veri o smettono
  di essere titoli (§5, «I titoli»).
- a 1280 px nessuna riga di testo corrente oltre i 75 caratteri; fra due
  bersagli almeno 8 px; l'accento solo su ciò che si tocca (D-25).
- la Home senza risposte resta entro 78 parole nel primo schermo, e tutto
  quello che il giro 1 ha portato resta: T-12, T-10, T-11, C-02, T-06, N-01.

I controlli sono test_scala_css e T-13. Sulla pagina vera sono rossi in
quattordici verifiche, dichiarate in docs/eccezioni-interfaccia.md: togli
le righe nello stesso commit della correzione; i gruppi devono girare verdi
per intero. La tabella «Valori fuori scala» resta com'è, salvo una riga
che non serve più.

La larghezza di 480 px l'ha proposta P-94, non l'autore. Se a 1280 px la
colonna del testo sembra sbagliata, fermati e scrivilo nel §11 del piano
con le schermate, invece di cambiare il numero: i numeri stanno nel
controllo, su main.

Prima e dopo, con schermate guardate, a 375×812 e 1280×800: Home, Allenati,
Esame, il runner con una risposta, il riepilogo e una preparazione. Mettile
in una cartella del repo accanto al collaudo e citale una per una: l'autore
approva guardando quelle (decisione C).

Nessun file del motore, dei test o dei dati. Se serve un controllo nuovo o
un valore diverso, fermati e scrivilo nel §10 del piano. Le cinque suite
verdi, l'interfaccia con la 8620 guardata libera per 90 s. Voce in fondo a
[Unreleased], un commit con il trailer, versione invariata, niente push.
Chiudi con il resoconto di docs/prossime-sessioni.md.
```

**Fermato il 24 ottobre 2026, e il controllo corretto su `main`.** ChatGPT si
è fermato prima di consegnare, com'era scritto: `T-13:distanze` segnalava
0 px fra «Home» della barra fissa e la porta «Allenati» della Home, a
375×812, perché confrontava i rettangoli interi anche dove la barra copre la
porta (`elementFromPoint(55, 810)` dà «Home»). Riprodotto dalla regia sulla
sua candidata (`/private/tmp/rg-p95/index-candidata.html`, SHA-256
`9f224f8c…ef9a5f`). **La risposta, nel banco:** due bersagli si confrontano
solo nello stesso strato — la pagina che scorre, o lo stesso contenitore
`position:fixed` —, e con un dialogo modale aperto solo dentro il dialogo.
Non porzioni visibili campionate: il confronto dipenderebbe dalla piega di
ogni viewport. Provato al contrario: due varianti della pagina di
riferimento che devono restare verdi (una barra fissa sopra il contenuto che
scorre, il dialogo «Accedi» steso sopra la pagina) e due rotture che devono
restare rosse (due voci della barra fissa a 2 px, i pulsanti del dialogo
senza margine), e ognuna delle due difese, tolta, fa rossa la sua variante.
R-RIF-28 lo dice, e dice che cosa non vede. **Sulla candidata**, con il
controllo nuovo, la coppia barra/porta non c'è più; restano distanze vere a
0 px fra «Inizia» e le modalità dei Segnali e fra «Chiudi» e «Vedi i
progressi» in Info, che sono lavoro della pagina. Lo sfondo trasparente dei
dialoghi della candidata non serve più al controllo: se resta, ha bisogno di
un motivo suo. Sulla pagina vera la riga dichiarata `T-13:distanze` ha il
nome nuovo della verifica, e resta vera.

**Per riprendere**, la stessa sessione o una nuova:

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main, aperto in modalità Local. Se sei Claude, o sei nella
cartella principale ~/Software/rotta-giusta, o su un altro ramo, fermati e
dillo, senza scrivere niente.

Riprendi P-95. Su main T-13:distanze confronta ora i bersagli solo nello
stesso strato (la pagina che scorre, o lo stesso contenitore position:fixed)
e, con un dialogo modale aperto, solo nel dialogo: leggi la nota «Fermato il
24 ottobre» sotto P-95 in docs/prossime-sessioni.md e R-RIF-28 in
docs/specifica.md. Allinea ui/main a main (git merge --ff-only main; la tua
nota nel §10.1 del piano e docs/collaudo-p95/ restano, non sono toccati da
main). Riparti dalla candidata in /private/tmp/rg-p95/ se c'è ancora e ha lo
SHA-256 del collaudo, altrimenti dal canonico. Togli l'esperimento dello
sfondo trasparente dei dialoghi, se non ha un motivo suo. Il resto è il
prompt di P-95 com'è, compresi prima e dopo con le schermate e le cinque
suite. Se una distanza rossa che resta ti sembra ancora del controllo e non
della pagina, fermati di nuovo, con la misura.
```

**Esito, 24 ottobre 2026.** Ripreso dopo la correzione del controllo, P-95
ha consegnato `f65311c` su `ui/main`: un solo `:root` con i token del
contratto, corpi, spazi e pesi dalla scala, titoli di sezione a 24 px, gli h1
nelle preparazioni e nel runner, risposte a 16 px, testo a 480 px, l'accento
sui soli controlli, il riepilogo dei quiz come superficie fissa, via lo sfondo
trasparente dei dialoghi; le quattordici righe dichiarate escono nello stesso
commit. Trovata e corretta da ChatGPT una regressione di N-01 (42 rossi al
primo giro: la regola che nasconde i controlli del runner concluso non valeva
per il Carteggio). **Che cosa ha controllato la regia:** il controllo dei
territori sul diff (uscita 0), le righe tolte da `eccezioni-interfaccia.md` —
soltanto le quattordici, «Valori fuori scala» identica —, e otto schermate
del collaudo guardate (Home a 375 e 1280 prima e dopo, runner e Esame a 375,
riepilogo a 1280). Fuso in `2fe7041`. **Visto e non corretto, per il giro
3:** a 375 px le schede di Esame mettono «Simula il quiz vela» e «Quiz base e
vela» su tre colonne strette, una parola per riga; il riepilogo dice «1
domanda su 1 proposte». **Resta all'autore** l'approvazione delle 24
schermate prima/dopo citate in `docs/collaudo-p95/README.md`, con i 480 px:
fino ad allora il giro 2 non si rilascia.

### P-96 — ChatGPT: ripensare il disegno da capo

**Dove:** il worktree `~/Software/rotta-giusta-ui`, ramo **`ui/main`**,
allineato a `main`.
**Nasce da:** l'autore, il 24 ottobre 2026, dopo il giro 2: «il sito è
davvero brutto, non riesco a spiegarmi perché». Lo stesso lavoro lo fa in
parallelo una sessione Claude (`redesign-claude`, in un suo worktree): le due
proposte nascono indipendenti, e la regia le confronta. **Sblocca:** la
decisione dell'autore sulla direzione, poi il giro 3 e il ridisegno.

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main, aperto in modalità Local. Se sei Claude, o sei nella
cartella principale ~/Software/rotta-giusta, o su un altro ramo, fermati e
dillo, senza scrivere niente.

Sessione P-96: ripensare il disegno dell'app da capo. È un brainstorm:
nessun file di site/ cambia. Allinea ui/main a main (git merge --ff-only
main) e leggi AGENTS.md, docs/specifica.md (§1 per chi è, §2.1 i vincoli,
§5–§7 l'app), docs/filosofia.md, docs/regole-disegno-progetto.md e la
scheda I-27 in docs/idee-dopo-gli-account.md.

L'autore, dopo tre giri di regole di disegno, dice che il sito è davvero
brutto e non sa spiegare perché. Il pubblico è una classe tipica: per lo più
uomini sotto i 30 anni, quattro donne su venti, e i 50–60enni che fanno il
carteggio sul serio. Si usa al telefono in verticale con una mano; il
carteggio si fa al tavolo, con la carta.

1. Guarda l'app com'è, servita con python3 strumenti/serve.py: Home,
   Allenati (Quiz, Carteggio, Segnali), Esame, Progressi, una preparazione,
   il runner dopo una risposta, il riepilogo e Accedi, a 375×812 e
   1280×800, con schermate guardate. Le schermate dell'ultimo giro sono in
   docs/collaudo-p95/.
2. Diagnosi: perché è brutto, in termini concreti — identità, gerarchia,
   densità, ritmo, illustrazioni, colore, tipografia, componenti che
   sembrano moduli. Di' quali regole D-01…D-35 aiutano, e quali possono aver
   prodotto una pagina corretta ma senza vita.
3. Tre direzioni diverse fra loro, ognuna con un nome, i riferimenti e che
   cosa cambia per chi studia. Per OGNUNA mock HTML statici autoconsistenti
   di almeno Home, Allenati/Quiz, runner e riepilogo, a 375×812 e 1280×800.
   Poi quale raccomandi, e perché.
4. Tutto in docs/prototipi/redesign-2026-10-chatgpt/: un README con la
   diagnosi, le tre direzioni, le schermate citate una per una e in fondo le
   decisioni da chiedere all'autore; una sottocartella per direzione.

Restano fermi i vincoli di prodotto: niente build step, bundler o
dipendenze nella pagina, nessuna risorsa da altri host (il carattere è
servito dal sito), WCAG AA, i difetti dichiarati, niente gamification che
punisce. Tutto il visivo è aperto, compresa la scala del giro 2 se lo
argomenti. In parallelo Claude fa lo stesso lavoro: non leggere
docs/prototipi/redesign-2026-10-claude/ né la scheda I-29, se compaiono.

Nessun file di site/, tests/, server/, motore o dati, né docs/specifica.md,
docs/prossime-sessioni.md o docs/idee-dopo-gli-account.md. Guardiano verde.
Voce in fondo a [Unreleased], un commit con il trailer, versione invariata,
niente push. Chiudi con il resoconto di docs/prossime-sessioni.md.
```

### P-97 — Claude: il volto, giro A, i controlli

**Dove:** un worktree che parte da `main`, ramo della sessione.
**Nasce da:** la direzione scelta dall'autore il 25 ottobre 2026 — la Regata,
con la Home al computer «U — Terra beige» — e le decisioni 1–14 del §12 di
`docs/volto-progetto.md`; il testo viene dal §11.1 di quel progetto, con due
aggiunte della regia: la decisione 16 aperta e la porta 8620. **Sblocca:**
P-98, la pagina del giro A per ChatGPT.

```
Questo prompt è per Claude, in un worktree che parte da main. Se sei
ChatGPT, o sei in ~/Software/rotta-giusta-ui, o su un ramo ui/*, fermati e
dillo, senza scrivere niente.

Sessione P-97, A-controlli del volto: i controlli prima della pagina per la
Home al computer «U — Terra beige» e i colori della Regata. Leggi AGENTS.md,
docs/volto-progetto.md per intero (le decisioni 1–14 del §12 sono prese),
docs/regole-disegno-progetto.md §3 e §10.1 «Giro 2», e in tests/ il
contratto SCALA_CSS (test_interfaccia.py) e T-12/T-13 (client_account.mjs).

Che cosa fai, con il metodo del §4 del progetto:
- SCALA_CSS come nel §6.1 e nel §5.1 (corpi con i ruoli, 64, 800, interlinea
  dei titoli grandi, i colori della Regata, i ruoli «segno» e «terra»); le
  rotture del giro 2 rifatte sui numeri nuovi;
- T-12 e T-13 come nel §6.2 e nel §6.3;
- T-15 come nel §6.4, alle dimensioni dette; in tests/browser.mjs
  movimento(ridotto) e, in un modulo a parte, il lettore di PNG (§6.5);
- la pagina di riferimento del client con la Home U sopra la soglia, verde
  per intero; le diciotto rotture del §6.6, ognuna rossa per il suo motivo;
  le difese del §6.6 tolte a mano, una alla volta;
- nella specifica §9.11 i requisiti che cambiano e R-VOLTO-01…11 (§9 del
  progetto), con i nomi dei test letti in tests/;
- sulla pagina vera, i rossi dichiarati in docs/eccezioni-interfaccia.md, una
  riga per verifica, con i numeri misurati.

Restano aperte le decisioni 15–18 del §12. Nessuna ti ferma, ma la 16 (le
icone nella barra in basso, con le parole che restano) è dell'autore: i
controlli non vietano un'icona accanto alla parola e non la pretendono.

Nessun file di site/. Le cinque suite; l'interfaccia solo con la 8620
guardata libera per 90 s (lsof -iTCP:8620 -sTCP:LISTEN), e i tempi con
RG_TEMPI=1 (Q-SUITE). Una nota di consegna nel §11.1 di
docs/volto-progetto.md; voce in fondo a [Unreleased]; un commit con il
trailer, niente push, nessuna merge in main. Chiudi con il resoconto di
docs/prossime-sessioni.md.
```

**Esito, 26 ottobre 2026.** P-97 ha consegnato `9950388`: `SCALA_CSS` della
Regata, T-12 e T-13 al computer, T-15 nuovo con il contrasto letto sui pixel
(`tests/png.mjs`), la pagina di riferimento del client con la Home U, R-VOLTO
nella specifica, quattordici rossi dichiarati sulla pagina vera; la nota di
consegna per P-98 è in fondo al §11.1 di `docs/volto-progetto.md`. **Che cosa
ha controllato la regia:** l'interfaccia dal worktree di P-97, a macchina
scarica e con la 8620 libera per 90 s — **4.892 verifiche, zero rossi, in 5
min 54 s**; il primo giro di P-97, 28 rossi su 4.877 in 28 minuti, era di
sole attese scadute con un gioco al 336 % di CPU. Il controllo dei territori
sul ramo è rosso per sei file di `tests/` e `docs/specifica.md`, com'è atteso:
legge il nome del ramo, e quei file sono del motore, scritti da Claude per
`main`. Fuso in `4085f30`, con `--no-ff` perché `main` era avanzato di un
commit. Dopo la merge: motore 215/219 (quattro skip), server 89/89, specifica
1.138, dati 225 e guardiano verdi su una copia senza `.claude/worktrees/` —
nel checkout il guardiano è rosso solo per il worktree di P-97, il difetto
noto. Le decisioni 15–18 le ha prese l'autore il 26 ottobre, come
raccomandato. **Non controllato:** le cinque difese tolte a mano, rifatte una
per una; la regia si fida del collaudo scritto nel §11.1.

### P-98 — ChatGPT: il volto, giro A, la pagina

**Dove:** il worktree `~/Software/rotta-giusta-ui`, ramo **`ui/main`**,
allineato a `main`.
**Nasce da:** P-97, che il 26 ottobre 2026 è fuso su `main` (`4085f30`) con i
controlli del giro A e quattordici rossi dichiarati sulla pagina vera; la
direzione dell'autore del 25 ottobre (la Regata, con la Home al computer «U —
Terra beige»); le decisioni 1–18 del §12 di `docs/volto-progetto.md`, la 16 —
le icone nella barra in basso, con le parole — presa il 26 ottobre. **Sblocca:**
il giro 3, le parole (decisione 17), e il giro B dalla domanda e dal riepilogo
(decisione 18).

```
Questo prompt è per ChatGPT, nel worktree ~/Software/rotta-giusta-ui,
sul ramo ui/main, aperto in modalità Local. Se sei Claude, o sei nella
cartella principale ~/Software/rotta-giusta, o su un altro ramo, fermati e
dillo, senza scrivere niente.

Sessione P-98, il volto, giro A: la pagina. Prima di tutto allinea ui/main
a main: git merge --ff-only main. Poi leggi AGENTS.md, docs/volto-progetto.md
per intero — §5 i componenti, §6 il contratto dei controlli, §10 i testi,
§11 «A-pagina» e soprattutto la nota «Consegnato da P-97» in fondo al §11.1,
§12 le decisioni, tutte prese — e la scheda I-29 in
docs/idee-dopo-gli-account.md. I mock da guardare sono in
docs/prototipi/redesign-2026-10-claude/: g-regata/ per il telefono e per
tutto il resto del sito, u-terra-beige/ per la Home al computer.

Che cosa deve essere vero dopo, in site/index.html:
- un solo :root con i token della Regata, come li elenca la nota di P-97:
  --t-12…--t-56 senza 19, 30 e 40; --s-4…--s-64; --w-400…--w-800;
  --lh-testo 1.45, --lh-titoli 1.2, --lh-titoli-grandi 1.05; --testo-max
  480px; --acc #0a4f6e, --ko #b3261e, --warn #765000, --ok #12663a, --boa
  #ff6a1a, --rotta #b23f00, --terra #f2e6cf. Tutte le schermate cambiano
  colore: è voluto. I ruoli contano: 56 solo nell'h1 della Home sopra la
  soglia, 44 solo in «Come funziona» e nei blocchi di sole cifre sopra i
  900 px, 800 solo su titoli da 24 px in su o sulle cifre; l'arancio delle
  boe mai su un testo o un comando.
- i componenti condivisi della Regata (§5.5): la barra, la testata, il
  pulsante, il link, le righe, la scheda. Nella barra in basso, al
  telefono, un'icona sopra ogni parola (decisione 16): le parole restano
  intere, le icone sono SVG in linea, decorative (aria-hidden), nessuna
  risorsa da altri host, e la barra resta di quattro link con l'href
  canonico (R-NAV-03). Le forme del giro B — righe al posto dei pulsanti
  pallidi nelle altre sezioni, numeri grandi — non sono di questo giro.
- la Home al telefono della Regata (g-regata/home.html), e la Home al
  computer U da 1.200 × 680 px in su, con la carta, il percorso, le luci e
  gli stati del §5.4: H1 e HA nel primo pannello, sotto la prova; «Come
  funziona» sotto in tutti gli stati; la banca che non risponde senza
  numeri inventati. Sotto la soglia la Home della Regata; la pagina deve
  rispondere a un matchMedia che cambia, non solo al primo carico.
- gli agganci della nota di P-97, e solo quelli nuovi: data-luce su ogni
  lampo, data-rotta sul tracciato; il percorso è la <nav> di #v-home con
  un aria-label e undici link con href="#<id del pannello>", che non
  cambiano l'indirizzo né la cronologia, portano il fuoco al titolo del
  pannello e aggiornano aria-current="location" scorrendo; faro e boa sono
  due pulsanti con aria-expanded, e la sigla sta in testo vero in un
  aria-live="polite"; «Ferma le luci» è un pulsante visibile almeno con la
  scheda del faro aperta (decisione 10, scelta a). Con il movimento ridotto
  niente si muove: luci accese ferme, rotta intera.
- i numeri della Home al computer dalla banca e dal motore, mai scritti a
  mano: 1.722 quesiti, 135 esercizi, 53 segnali (non 27: le schede sono
  53, i fanali 27), gli oscurati, le note, la figura che manca, le
  condizioni della prova da meta.prove.base, «fino a 25» dell'allenamento
  consigliato dalla stessa fonte della preparazione.
- i testi della Home sono quelli del §10, con le correzioni della colonna
  «Da guardare»: la tappa 1 senza la frase della conservazione (l'avviso
  sta accanto a «Inizia», giro 1); la tappa 5 senza «vale la pena
  cominciare da lì», che è un consiglio di dovePesa(); la tappa 6 che dice
  dove tornano gli errori («Ripassa gli errori», l'allenamento
  consigliato); la tappa 8 con 53 e senza «di notte»; la tappa 10 «Con
  l'account, le risposte restano», senza pulsante. Le sigle del faro e
  della boa e le loro due frasi restano come nel mock, e vanno nell'elenco
  dei testi che l'autore deve verificare prima della merge.
- tutto quello che i giri 1 e 2 hanno portato resta: T-10, T-11, T-12,
  T-13, C-02, T-06, N-01; la Home senza risposte al telefono entro 78
  parole nel primo schermo.

I controlli sono su main e non si toccano. Sulla pagina vera sono rossi in
quattordici verifiche, dichiarate in docs/eccezioni-interfaccia.md (le
righe «P-97 … Lo chiude P-98»): toglile nello stesso commit della pagina,
e i gruppi devono girare verdi per intero. Il metro è
tests/pagina-client-ridisegno.html, che ha la Home U sopra la soglia e
passa tutto il banco. La tabella «Valori fuori scala» resta com'è, salvo
una riga che non serve più.

Prima e dopo, con le schermate guardate, a 375×667, 375×812, 1200×700,
1280×800, 1280×1024 e 1920×1080: la Home nei tre stati (senza risposte,
con risposte senza account, con l'account), la Home con la scheda del faro
aperta, Allenati, Esame, il runner dopo una risposta e il riepilogo.
Mettile in docs/collaudo-p98/ con un README che le cita una per una:
l'autore approva guardando quelle (decisione 11), e la regia non fonde
senza.

Se un controllo ti sembra sbagliato, o un numero del contratto non si
può tenere, fermati e scrivilo nel §11.1 del progetto, con la misura e la
schermata, invece di aggirarlo: i numeri stanno nei controlli, su main.

Nessun file di tests/, del motore (site/engine.js, site/dati/,
site/figure/), di server/ o dei dati; la versione non si tocca. Le cinque
suite verdi; l'interfaccia solo con la 8620 guardata libera per 90 s
(lsof -iTCP:8620 -sTCP:LISTEN) e con la macchina scarica (uptime): un giro
rosso di sole attese scadute a macchina carica si rifà. Voce in fondo a
[Unreleased], un commit con il trailer, niente push. Chiudi con il
resoconto di docs/prossime-sessioni.md.
```

### P-100 — Claude: la Home a pannelli, il progetto

**Superato il 18 novembre 2026:** non è stato fatto; P-101 ha scritto lui il §14 di `docs/volto-progetto.md`. Resta scritto com'era.

**Dove:** un worktree da `main` (ADR-007). **Nasce da:** la sessione «Redesign con Google Stitch 2.0»
del 28 ottobre 2026, che ha analizzato il prototipo di Stitch e ne ha fatto un
mock corretto (commit `94ee44d` e `df60237`); l'autore ha deciso lo stesso
giorno che il vento resta. **Aspetta:** le piccole correzioni al prototipo che
dirà l'autore, fatte nello stesso file. **Sblocca:** P-101.

```
Questo prompt è per Claude, in un worktree da main. Se sei un altro agente,
o sei nel checkout principale ~/Software/rotta-giusta, fermati e dillo,
senza scrivere niente.

Sessione P-100, la Home a pannelli: il progetto. Leggi AGENTS.md con
docs/specifica.md (§9.11, R-RIF e R-VOLTO), docs/volto-progetto.md per
intero, docs/procedure-disegno.md e la scheda I-30 in
docs/idee-dopo-gli-account.md.

Il contratto visivo è uno solo:
docs/prototipi/stitch-2026-10/carta-corretta/index.html, con l'analisi
accanto, docs/prototipi/stitch-2026-10/analisi-2026-10-28.md. Si apre
servendo la radice del repo: python3 -m http.server 8790, poi
http://127.0.0.1:8790/docs/prototipi/stitch-2026-10/carta-corretta/; con
?ridotto in fondo si vede il movimento ridotto. Non prendere disegno né
numeri da altro: non valgono come modello il progetto Stitch
8773036230449168149, docs/prototipi/stitch-2026-10/prompt-home-pannelli.md,
i mock U e T–S di docs/prototipi/redesign-2026-10-claude/, e i numeri di
I-30 in docs/idee-dopo-gli-account.md (Pv 060°, Dc 150°, Rv 078°, il 1°
caso), superati dal prototipo.

Che cosa c'è nel prototipo: 11 pannelli a scatto obbligato (scroll-snap y
mandatory, snap-stop: always); una costa continua in uno strato fisso, che
scorre di un pannello per volta; il faro a settori Lam.(2) BRV 10s, i cui
lampi accendono l'acqua solo nei settori; la cardinale est Sc.(3) 10s, con
la secca a ovest; il vento come particelle su un canvas; il 2° problema
delle correnti — Rv 165°, Dc 075°, Vc 2,0 kn, Vp 6,0 kn → Rs 184°, Ve
5,7 kn — con compasso e squadretta sulla rosa; lo scarroccio, Sc −5°, Pv
189° (il vento resta: deciso dall'autore il 28 ottobre); la rotta
arancione con la barca; il percorso di 11 triangoli; «Ferma il movimento»,
che ferma luci e vento; con il movimento ridotto tutto è già disegnato.
Mancano le miniature dei pannelli 1–10, il secondo faro e il porto.

Scrivi una sezione nuova di docs/volto-progetto.md — niente codice, niente
site/, niente tests/:
- gli scatti misurati nel prototipo alle cinque dimensioni di T-15
  (1200×700, 1280×800, 1280×1024, 1440×900, 1920×1080), e sotto la soglia
  della U: l'altezza di ogni pannello contro lo schermo, dove lo scorrimento
  si ferma, che cosa succede con la tastiera e con Indietro (R-VOLTO-10);
- la costa che scorre con transform dentro lo strato fisso, e perché
  R-VOLTO-01 (uno strato fisso dentro #v-home, solo nella Home) regge;
- i numeri del 2° caso ricalcolati da te, con il vento e lo scarroccio, e
  da dove vengono: se il caso è un esercizio della banca, il suo id e la
  risposta ufficiale; se no, dirlo. Un numero sbagliato su una carta che
  insegna è il guasto di casa;
- le miniature 1–10: che cosa mostra ognuna, con i numeri dalla banca o
  dal motore, mai a mano;
- il contrasto sopra la carta che si muove (R-VOLTO-03 sui pixel), il
  movimento (WCAG 2.2.2 e 2.3.3), e quanto pesa il canvas del vento;
- le rotture che P-101 dovrà avere, e i requisiti che cambiano o nascono;
- le decisioni che restano all'autore, una per riga, con una
  raccomandazione.
Misura servendo il prototipo, non leggendolo. Voce in fondo a [Unreleased],
un commit per nome con il trailer, niente push. Resoconto nella forma di
docs/prossime-sessioni.md.
```

### P-101 — Claude: la Home a pannelli, i controlli

**Fatto e non fuso, a 11 pannelli** (ramo `claude/p101-home-pannelli-656f00`, `318d01b`); lo riprende P-104, a 6 pannelli. Resta scritto com'era.

**Dove:** un worktree da `main`. **Aspetta:** P-100 e le decisioni dell'autore
che il suo progetto elenca. Può correre in parallelo al giro B: tocca solo
`tests/`, la specifica e `docs/eccezioni-interfaccia.md`. **Sblocca:** P-102.

```
Questo prompt è per Claude, in un worktree da main. Se sei un altro agente,
o sei nel checkout principale ~/Software/rotta-giusta, fermati e dillo,
senza scrivere niente.

Sessione P-101, la Home a pannelli: i controlli prima della pagina, con il
metodo di P-97. Leggi AGENTS.md con docs/specifica.md, la sezione di
docs/volto-progetto.md scritta da P-100 e le decisioni dell'autore che la
chiudono.

Il contratto visivo è uno solo:
docs/prototipi/stitch-2026-10/carta-corretta/index.html, con l'analisi
accanto, docs/prototipi/stitch-2026-10/analisi-2026-10-28.md. Si apre
servendo la radice del repo: python3 -m http.server 8790, poi
http://127.0.0.1:8790/docs/prototipi/stitch-2026-10/carta-corretta/; con
?ridotto in fondo si vede il movimento ridotto. Non prendere disegno né
numeri da altro: non valgono come modello il progetto Stitch
8773036230449168149, docs/prototipi/stitch-2026-10/prompt-home-pannelli.md,
i mock U e T–S di docs/prototipi/redesign-2026-10-claude/, e i numeri di
I-30 in docs/idee-dopo-gli-account.md (Pv 060°, Dc 150°, Rv 078°, il 1°
caso), superati dal prototipo.

Allarga T-15 nel banco del client (tests/client_account.mjs), sulla pagina
di riferimento tests/pagina-client-ridisegno.html, che prende i pannelli del
prototipo e passa tutto il banco:
- nessun pannello più alto dello schermo alle cinque dimensioni, e lo
  scorrimento che non si ferma mai a metà fra due pannelli (con la rotella,
  con la tastiera, con un tocco sul percorso);
- «Ferma le luci» che ferma anche il vento (WCAG 2.2.2);
- con il movimento ridotto la costruzione già intera: carteggio, rotta,
  barca, nessuna particella che si muove;
- R-VOLTO-03, il contrasto sui pixel, anche a 1280×1024, pannello per
  pannello mentre la costa scorre;
- i numeri del triangolo delle velocità e dello scarroccio che tornano con
  quelli di P-100, letti nel testo visibile.
Ogni controllo provato al contrario con le sue rotture, e le difese tolte a
mano una per volta. Sulla pagina vera i controlli nuovi sono rossi:
dichiarali in docs/eccezioni-interfaccia.md, una riga per verifica, «Lo
chiude P-102». Requisiti nel §9.11 della specifica, con il loro controllo.
Nessun file di site/. Le cinque suite verdi; l'interfaccia con la 8620
guardata libera per 90 s. Voce in fondo a [Unreleased], un commit per nome
con il trailer, niente push. Resoconto nella forma di
docs/prossime-sessioni.md.
```

### P-102 — Claude: la Home a pannelli, la pagina

**Superato il 18 novembre 2026:** a 11 pannelli. La pagina a 6 pannelli è A-2 di `docs/piano-2026-11.md`, da scrivere alla chiusura di P-104. Resta scritto com'era.

**Dove:** un worktree da `main`. Fino al 28 ottobre 2026 era di ChatGPT, su
`ui/main`; dall'ADR-007 è di Claude, e il prompt cambia solo nella cartella.
**Aspetta:** P-101 fuso; il passo del giro B su domanda e riepilogo, fuso
(decisione 18: una penna sola su `index.html`); il rilascio della v0.35.0.
**Sblocca:** la merge e il rilascio, della regia.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-102, la Home a pannelli: la pagina. Leggi AGENTS.md, la sezione di
docs/volto-progetto.md scritta da P-100 e la nota di consegna di P-101.

Il contratto visivo è uno solo:
docs/prototipi/stitch-2026-10/carta-corretta/index.html, con l'analisi
accanto, docs/prototipi/stitch-2026-10/analisi-2026-10-28.md. Si apre
servendo la radice del repo: python3 -m http.server 8790, poi
http://127.0.0.1:8790/docs/prototipi/stitch-2026-10/carta-corretta/; con
?ridotto in fondo si vede il movimento ridotto. Non prendere disegno né
numeri da altro: non valgono come modello il progetto Stitch
8773036230449168149, docs/prototipi/stitch-2026-10/prompt-home-pannelli.md,
i mock U e T–S di docs/prototipi/redesign-2026-10-claude/, e i numeri di
I-30 in docs/idee-dopo-gli-account.md (Pv 060°, Dc 150°, Rv 078°, il 1°
caso), superati dal prototipo.

Porta la Home al computer di site/index.html dalla carta U ai pannelli del
prototipo, sopra la soglia della U: gli 11 pannelli a scatto, la costa che
scorre nello strato fisso, il faro a settori, la cardinale est, il vento,
il 2° caso con lo scarroccio, la rotta con la barca, il percorso, «Ferma
le luci» che ferma anche il vento, e il movimento ridotto con tutto già
disegnato; le miniature come le ha decise P-100. Sotto la soglia la Home
della Regata resta com'è. I numeri dalla banca e dal motore, mai a mano.
Gli stati H1 e HA nel primo pannello, la banca che non risponde senza
numeri inventati: quello che i giri prima hanno portato resta.

Sulla pagina vera i controlli di P-101 sono rossi e dichiarati in
docs/eccezioni-interfaccia.md: toglile nello stesso commit della pagina, e
i gruppi devono girare verdi per intero. Il metro è
tests/pagina-client-ridisegno.html. Se un controllo ti sembra sbagliato,
fermati e scrivilo nel progetto, con la misura e la schermata.

Prima e dopo, con le schermate guardate, alle sei misure del giro A
(375×667, 375×812, 1200×700, 1280×800, 1280×1024, 1920×1080), in
docs/collaudo-p102/ con un README che le cita una per una: l'autore le
approva prima della merge. Nessun file di tests/, del motore, di server/ o
dei dati; la versione non si tocca. Le cinque suite verdi; l'interfaccia
con la 8620 guardata libera per 90 s. Voce in fondo a [Unreleased], un
commit per nome, niente push. Resoconto nella forma di
docs/prossime-sessioni.md.
```

### P-103 — Claude: `base-763` sul decreto

**Dove:** un worktree da `main`. **Nasce da:** il pilota dei concetti del 14
novembre 2026, che ha segnalato il quesito senza toccarlo
(`docs/prototipi/concetti-2026-11/README.md`). **Aspetta:** niente. **Sblocca:**
niente; è il passo Q-3 di `docs/piano-2026-11.md`. Riga 44.

```
Questo prompt è per Claude, in un worktree da main. Se sei un altro agente,
o sei nel checkout principale ~/Software/rotta-giusta, fermati e dillo,
senza scrivere niente.

Sessione P-103, base-763 sul decreto. Leggi AGENTS.md, il README («Che cosa
è stato corretto»), la voce di P-77 nel CHANGELOG (come si rilegge un
progressivo sul PDF) e la nota su base-763 in
docs/prototipi/concetti-2026-11/README.md.

Il quesito è 1.5.3-37: «L'abbreviazione in inglese "Oc (3) W 5s" […]
significa:», con esatta «intermittente bianco, periodo 5 secondi.», dove i
gruppi (3) sembrano mancare. Guarda la riga sull'immagine della sua pagina
del PDF in fonte/, rasterizzata, non sul testo estratto: è il testo estratto
che sbaglia, quando sbaglia.

- Se la banca diverge dal decreto, è un errore di estrazione: correggi solo
  il campo che diverge in site/dati/quiz.json, fissa la correzione con il
  valore letto e la pagina in tests/test_dati.py (prima rosso sulla banca di
  oggi), e scrivilo nel README fra le correzioni.
- Se il decreto scrive così, la risposta non si tocca: aggiungi una nota nb
  che lo dichiara, con la pagina del decreto, come per il quesito dei flap
  (0.13.2), e un test che la pretende e che pretende la risposta invariata.
In tutti e due i casi un confronto strutturale con main deve dare una
differenza sola. Le cinque suite verdi; l'interfaccia solo se tocchi qualcosa
che legge, con la 8620 guardata libera per 90 s. Voce in fondo a
[Unreleased], un commit per nome, niente push. Resoconto nella forma di
docs/prossime-sessioni.md.
```

### P-104 — Claude: la Home a 6 pannelli, i controlli

**Fuso** il 29 novembre 2026 (`c140836`, merge `b8f76c9`).

**Dove:** il worktree di P-101, `.claude/worktrees/p101-home-pannelli-656f00`,
sul suo ramo `claude/p101-home-pannelli-656f00` (`318d01b`), aggiornato con
`main`. **Nasce da:** P-101, fatto a 11 pannelli e non fuso; il 29 ottobre
l'autore ha deciso 6 pannelli. È il passo A-1 di `docs/piano-2026-11.md`.
**Aspetta:** ~~P-109 fuso~~ niente: P-109 è ritirato il 20 novembre 2026. Le
decisioni H-1…H-11 sono prese, come proposto: «Ferma il movimento» nella
testata, una frase in parole sotto il carteggio della carta. **Sblocca:** A-2,
la pagina. Riga 42.

```
Questo prompt è per Claude, nel worktree
~/Software/rotta-giusta/.claude/worktrees/p101-home-pannelli-656f00, sul
ramo claude/p101-home-pannelli-656f00. Se sei un altro agente, o sei nel
checkout principale, fermati e dillo, senza scrivere niente.

Sessione P-104, la Home a 6 pannelli: i controlli prima della pagina, con il
metodo di P-97. Leggi AGENTS.md, docs/piano-2026-11.md (§1, §2.1 con le
decisioni H-1…H-11 come le ha prese l'autore, §4 «A-1»), il §14 di
docs/volto-progetto.md che P-101 ha scritto su questo ramo, e
docs/prototipi/stitch-2026-10/argomenti-pannelli.md per intero: i sei
pannelli, i testi del §3, i numeri del §5. testi-pannelli.md, a 11
pannelli, è superato e non vale come fonte.
Il menu cambierà in questo giro (C-0), ma dopo, con B-5: qui i pannelli
nominano le sezioni di oggi, come argomenti-pannelli.md, e non si anticipa
niente del menu nuovo.

1. Aggiorna il ramo: git merge main. I due conflitti sono di righe aggiunte
   nello stesso punto — il registro di docs/specifica.md e le rotture di
   T-16/T-17 in tests/test_interfaccia.py —: tieni tutti e due i lati.
   Fai girare l'interfaccia prima di toccare altro, e scrivi il conto.
2. Porta tutto da 11 a 6 pannelli: la pagina di riferimento
   tests/pagina-client-ridisegno.html con i 6 pannelli e i testi del §3;
   TAPPE_U a 6 in tests/client_account.mjs; R-VOLTO-02 e 04 («undici») e
   R-VOLTO-08 riscritti sui numeri che il testo a 6 pannelli dice davvero;
   le parti di T-15 di P-101 (scatti, movimento, carteggio, velo) sui 6
   pannelli; la decisione 12 e il §10 di volto-progetto.md allineati; il
   §14 riscritto per 6 pannelli, miniature comprese (H-5), con H-1 e H-3
   come le ha decise l'autore.
3. Il controllo di D-36, nuovo: nessun titolo della Home finisce con una
   parola sola sulla sua ultima riga, e l'h1 sta in tre righe, a 375×812 e
   1280×800, misurato sulle righe vere (Range), non sul testo.
4. R-VOLTO-05 verificato di nuovo con il percorso a 6 tappe: il primo Tab
   dopo la testata va all'azione principale.
5. Le rotture: quelle di P-101 portate a 6, più «7 pannelli» e «un titolo
   che finisce con una parola sola». Ognuna rossa per il suo motivo; le
   difese nuove tolte a mano una per volta. Cerca nei banchi ogni posto che
   conta gli 11 pannelli: la rottura «7 pannelli» esiste per prendere quello
   dimenticato.
Sulla pagina vera le verifiche nuove sono rosse: dichiarale in
docs/eccezioni-interfaccia.md, una riga per verifica, «Lo chiude A-2», e
togli o riscrivi quelle di P-101 che parlavano di P-102. Requisiti nel
§9.11 della specifica, con il loro controllo. Nessun file di site/. Le
cinque suite verdi; l'interfaccia con la 8620 guardata libera per 90 s, e il
tempo di T-15 con RG_TEMPI=1. Voce in fondo a [Unreleased], un commit per
nome, niente push. Resoconto nella forma di docs/prossime-sessioni.md, con
la nota di consegna per A-2 nel §14.
```

### P-105 — Claude: il motore per le due porte

**Dove:** un worktree da `main`. **Nasce da:** I-32 in
`docs/idee-dopo-gli-account.md` e il passo B-1 di `docs/piano-2026-11.md`.
**Aspetta:** niente: non tocca la specifica, che in questo momento ha la penna
di A-1. **Sblocca:** B-4, insieme a B-3. Riga 46.

```
Questo prompt è per Claude, in un worktree da main. Se sei un altro agente,
o sei nel checkout principale ~/Software/rotta-giusta, fermati e dillo,
senza scrivere niente.

Sessione P-105, il motore per le due porte. Leggi AGENTS.md, la scheda I-32
in docs/idee-dopo-gli-account.md, docs/piano-2026-11.md (§1 «Che cosa il
motore sa già», §4 «B-1»), il §4 di docs/specifica.md (i contratti, e la
regola: prima di toccare una funzione condivisa si elencano i chiamanti) e
site/engine.js nelle parti che toccherai.

Tutto additivo: nessuna funzione che c'è cambia comportamento. Tre pezzi:
- I cinque stati come selettore: in coda() un'opzione nuova, per esempio
  statiQuesito: ['incerto', …], che filtra con statoQuesito(), accanto a
  stati, che resta quella della selezione. Un test pretende che
  statiQuesito: ['debole'] dia la stessa lista di soloDaRifare, sulla banca
  vera, tema per tema.
- allenati(): la selezione della porta «Allenati». Quando lo storico è
  scarso tocca tutte le voci, come screening(); poi è mirata(). Restituisce
  dalla stessa chiamata la lista, il perché di ogni quesito e la fase
  ('esplora', 'ripara', 'conferma'). La soglia fra scarso e no è una
  costante con un nome e la sua ragione, come quelle del §4.3. allenati()
  compone screening() e mirata(), non le riscrive.
- Il giro delle tecniche con la precedenza a quelle andate male: un
  parametro di giroTecniche(), o una funzione accanto; il giroTecniche() di
  oggi resta identico, e un test lo pretende.
Prima i test, rossi uno per uno; poi il codice; poi ogni funzione nuova
provata al contrario su rotture del motore, una per volta, tutte rosse nel
test che le riguarda. Le funzioni nuove fra gli orfani dichiarati di
docs/eccezioni-interfaccia.md, «li consuma B-5». Non toccare
docs/specifica.md né site/index.html: i requisiti che proponi (nome,
testo, controllo) scrivili nel resoconto, li porta B-4. Le cinque suite
verdi, il motore anche con la LTS pari di Node; l'interfaccia con la 8620
guardata libera per 90 s. Voce in fondo a [Unreleased], un commit per nome,
niente push. Resoconto nella forma di docs/prossime-sessioni.md.
```

### P-106 — Claude: i concetti di un tema

**Dove:** un worktree da `main` per tema, in parallelo. **Nasce da:** il pilota
sui fanali (`docs/prototipi/concetti-2026-11/`) e il passo B-2 di
`docs/piano-2026-11.md`. **Aspetta:** la riga 45 fusa, perché con nove worktree
aperti il guardiano nel checkout sarebbe rosso per tutti. La granularità è
decisa (C-2: due livelli, concetti e famiglie).
**Sblocca:** B-6. Riga 47. Si lancia nove volte, una per sorgente, cambiando
la riga «Il tuo tema»: gli otto temi della base in `site/dati/meta.json`
(`temi[].tema`) e la vela (`voci_vela`). La prima sessione che arriva alla
merge porta anche `strumenti/concetti/componi.py` e i test; le altre vi
aggiungono solo la loro sorgente. **Quando le nove partono insieme** (18
novembre 2026), `componi.py`, `site/dati/concetti.json`, `meta.json` e i test
li scrive soltanto la sessione del tema COLREG, che parte dal pilota; le altre
otto scrivono solo la loro sorgente, e la regia, fondendole dopo COLREG,
rigenera il file composto con `componi.py` nel commit di merge. **La seconda
lettura** è una sessione a parte
per tema, dopo la prima, con lo stesso prompt e la riga «Seconda lettura: sì».

```
Questo prompt è per Claude, in un worktree da main. Se sei un altro agente,
o sei nel checkout principale ~/Software/rotta-giusta, fermati e dillo,
senza scrivere niente.

Il tuo tema: <TEMA, com'è scritto in meta.json, oppure VELA>.
Seconda lettura: <no | sì>.

Sessione P-106, i concetti di un tema. Leggi AGENTS.md, la scheda I-32 in
docs/idee-dopo-gli-account.md, docs/piano-2026-11.md (§2.2, C-2 come l'ha
decisa l'autore; §4 «B-2»), e il pilota in docs/prototipi/concetti-2026-11/:
README.md e concetti-fanali.json, che è la forma da seguire.

Se «Seconda lettura» è no:
- scrivi strumenti/concetti/<tema in minuscolo, con i trattini>.json nella
  forma del pilota, più le famiglie: prima l'elenco dei concetti del tema
  dai quesiti e dal programma d'esame, poi i tag, da uno a tre per quesito;
  parole chiave da indice di manuale; ogni concetto in una famiglia, 4–5
  famiglie per voce. Se il tema contiene la voce dei fanali, parti dal
  pilota, non da zero. Leggi testi e figure; non leggere nessun archivio di
  risposte;
- se strumenti/concetti/componi.py non c'è ancora su main, scrivilo: unisce
  le sorgenti in site/dati/concetti.json e mette il conteggio in
  site/dati/meta.json; e in tests/test_dati.py: il file pubblicato è
  esattamente la composizione delle sorgenti; ogni concetto ha almeno tre
  quesiti; nessun id di quesito che non c'è; ogni concetto in una famiglia;
  nessun nome dalle etichette vietate di strumenti/controlla.py; ogni
  quesito delle sorgenti presenti ha almeno un concetto. «Ogni quesito della
  banca ha un concetto» si accende quando le nove sorgenti ci sono, non
  prima;
- se c'è già, aggiungi la tua sorgente e rigenera.
Se «Seconda lettura» è sì:
- prendi a caso il 10% dei quesiti del tema con un seme scritto; senza
  aprire la sorgente della prima lettura, scrivi i tuoi tag in
  strumenti/concetti/seconda-lettura/<tema>.json sugli stessi concetti;
  poi confronta e scrivi la concordanza (quesiti uguali, parziali,
  diversi), e rivedi con la prima lettura i quesiti dove divergete,
  correggendo la sorgente dove la prima sbagliava. Il perché di ogni
  correzione nella voce del CHANGELOG;
- i concetti e le famiglie leggili con uno script che stampa soltanto
  «famiglie» e «concetti» della sorgente, mai «quesiti»; non aprire
  site/dati/concetti.json, che porta i tag. Solo dopo aver scritto i tuoi
  tag apri quelli della prima lettura;
- un quesito che nessun concetto copre lo segnali, e un concetto nuovo lo
  aggiungi solo se serve a più di tre quesiti, scritto nella voce;
- se correggi la sorgente, rigenera con componi.py e committa anche
  site/dati/concetti.json e meta.json: le nove sessioni toccano lo stesso
  file composto, e la regia lo rigenera alla merge.
La pagina non legge il file: non toccare site/index.html, né la specifica.
Il README dice che la classificazione è nostra e non ministeriale, come le
12 tecniche. La banca non si tocca: un quesito che ti sembra sbagliato si
segnala nel resoconto. Le suite dei dati e della specifica verdi, il
guardiano verde. Voce in fondo a [Unreleased], un commit per nome, niente
push. Resoconto nella forma di docs/prossime-sessioni.md, con il numero di
concetti, famiglie e tag.
```

### P-107 — Claude: il progetto del menu e delle due porte

**Dove:** un worktree da `main`. **Nasce da:** I-32 e il passo B-3 di
`docs/piano-2026-11.md`, con le decisioni dell'autore del 18 novembre 2026: il
menu cambia in questo giro (C-0), un pulsante solo per l'account (C-6).
**Aspetta:** niente. Può correre insieme ad A-1 e A-2: scrive solo un documento
nuovo. **Sblocca:** B-4, insieme a P-105. Riga 48.

```
Questo prompt è per Claude, in un worktree da main. Se sei un altro agente,
o sei nel checkout principale ~/Software/rotta-giusta, fermati e dillo,
senza scrivere niente.

Sessione P-107, il progetto del menu e delle due porte. Leggi AGENTS.md, la
scheda I-32 in docs/idee-dopo-gli-account.md (con «I menu: oggi, la
proposta, e una versione migliorata»), docs/piano-2026-11.md (§1, §2 con le
decisioni prese dall'autore il 18 novembre, §4 «B-3», §5), i §5, §6 e §7 di
docs/specifica.md, docs/ridisegno-progetto.md (come è stato progettato il
menu di oggi: indirizzi, alias, ritorni, tragitti) e
docs/prototipi/stitch-2026-10/argomenti-pannelli.md (i pannelli della Home).

Scrivi docs/porte-progetto.md — nient'altro, nessun codice:
- il menu nuovo, deciso: Simulazione · Quiz · Carteggio · Statistiche; il
  marchio porta alla Home, l'avatar apre il Profilo; la prova di carteggio
  sta in Simulazione accanto a base e vela; i Segnali sono un extra dentro
  Quiz. Dove va ogni cosa di Allenati, Esame e Progressi, nessuna esclusa
  (una tabella, come «Dove sono finite le sette viste di prima» nel §5.2
  della specifica); i nomi in schermata e negli indirizzi; gli indirizzi di
  oggi — /?sezione=allenati|esame|progressi, i segmenti, gli alias data-v,
  /app — che continuano a portare al posto giusto; la Home, i cui pannelli
  nominano le sezioni di oggi, con i testi riscritti per il menu nuovo; la
  preselezione delle prove (C-5, fatta prima da P-109) che passa in
  Simulazione;
- il pulsante unico per accedere e creare l'account (C-6): dove sta, che
  cosa dice, che cosa apre, come i due moduli di oggi diventano un percorso,
  e i posti dell'invito (R-ACC-03) che non cambiano;
- le due porte dei quiz, «Allenati» e «Scegli tu», e quelle del Carteggio,
  con i testi per esteso, gli stati (vuoto, banca non raggiungibile, senza
  account, con l'account), le azioni e i ritorni. Senza account «Allenati»
  vede solo le risposte della pagina aperta e resta quasi sempre in
  esplorazione: la schermata lo dice;
- dove finiscono le otto porte di oggi, con la tabella di I-32, e che cosa
  ne è della Home «Allenati con 10 domande», dei segnalibri, di «Allena» e
  «Rifai» da Statistiche (Scegli tu già compilato) e della ricerca per
  numero (uno strumento accanto alle porte);
- il contratto per B-4 e B-5: navigazioneSito() e VISTE_RIDISEGNO per le
  quattro sezioni nuove, con la regola del regime in tests/regime_pagina.py;
  i raccordi della pagina con le loro firme, che sostituiscono
  selezioneQuiz() e MODI, sulle funzioni del motore di P-105 (allenati(),
  statiQuesito, il giro con precedenza) — se P-105 non è ancora fuso, sulle
  firme del suo prompt, e lo dici; quali requisiti cambiano (R-NAV-01, 03,
  04, 05, 06, 07, 09, 10, 11, R-SEL-17, R-ACC-03) e quali nascono; quali
  dei 108 tragitti di N-01 cambiano e come; come R-NAV-01 si estende al menu
  nuovo e alle due porte prima che le otto e le sezioni di oggi escano; e
  se B-4 va diviso in due sessioni, dove passa il taglio;
- le decisioni rimaste per l'autore, una per riga, con una raccomandazione.
Verifica servendo la pagina di oggi (python3 strumenti/serve.py) e
guardandola, non leggendo il codice, per ogni affermazione su che cosa c'è.
Voce in fondo a [Unreleased], un commit per nome, niente push. Resoconto
nella forma di docs/prossime-sessioni.md.
```

### P-108 — Claude: il guardiano salta `.claude/worktrees/`

**Dove:** un worktree da `main`. **Nasce da:** il §5 di `docs/piano-2026-11.md`:
`strumenti/controlla.py` esamina anche le copie del repo che le sessioni tengono
in `.claude/worktrees/`, e nel checkout principale è rosso per file che non
sono del repo. **Aspetta:** niente. **Sblocca:** la riga 47, che apre nove
worktree insieme. Riga 45.

```
Questo prompt è per Claude, in un worktree da main. Se sei un altro agente,
o sei nel checkout principale ~/Software/rotta-giusta, fermati e dillo,
senza scrivere niente.

Sessione P-108, il guardiano salta .claude/worktrees/. Leggi AGENTS.md e
strumenti/controlla.py per intero, e i test che lo esercitano in
tests/test_dati.py.

Il guardiano cammina con os.walk dalla radice, e dalla radice del checkout
principale entra anche in .claude/worktrees/<nome>/, dove ci sono copie
intere del repo — compreso controlla.py, che contiene le impronte che cerca.
Il risultato è un rosso che non riguarda il repo, e un rosso che si impara a
ignorare è un guasto muto in arrivo.
- Prima il test che fallisce: in una cartella temporanea che imita il repo,
  una .claude/worktrees/prova/ con dentro un file che il guardiano
  rifiuterebbe; oggi il guardiano lo trova, dopo no. E un secondo test che
  pretende che lo stesso file fuori da .claude/worktrees/ sia ancora preso:
  saltare la cartella sbagliata è il modo di spegnere il controllo.
- Poi la correzione: saltare .claude/worktrees/ in tutti i giri del
  guardiano, non altre cartelle. Se il guardiano oggi salta già .git o
  altro, la regola nuova sta accanto, con il perché in un commento.
- Prova: il guardiano nel checkout principale, con i worktree aperti, verde;
  e una rottura — la regola che salta tutta .claude/ — rossa sul secondo
  test.
Le suite dei dati e della specifica verdi. Voce in fondo a [Unreleased], un
commit per nome, niente push. Resoconto nella forma di
docs/prossime-sessioni.md.
```

### P-109 — Claude: la simulazione preseleziona le prove

**Dove:** un worktree da `main` aggiornato. **Nasce da:** la decisione C-5
dell'autore del 18 novembre 2026, «subito»: la simulazione sceglie già le prove
da «che cosa stai preparando?». Passo Q-4 di `docs/piano-2026-11.md`.
**Aspetta:** la riga 43 fusa, perché tocca `site/index.html`. **Sblocca:**
P-104. Riga 52.

**Ritirato il 20 novembre 2026, senza scrivere niente:** l'autore ha deciso di
nuovo il menu, e la preselezione diventa lo stato di partenza del selettore
«aggiungi le 5 domande di vela» di Esame. La regola va in P-111. Il prompt resta
com'era scritto.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-109, la simulazione preseleziona le prove. Leggi AGENTS.md,
docs/piano-2026-11.md (§2.2, C-5; §4 «Q-4»), il §7.9 di docs/specifica.md
(Esame) e R-ACC-55, e in site/index.html scelteConfermate(), il modulo di
«che cosa stai preparando?» e la preparazione della simulazione.

Oggi Esame sa quali prove servono all'obiettivo scelto e lo dice, ma la
preparazione della simulazione parte sempre dalla stessa scelta. Con le
scelte dette, la scelta fra quiz base, quiz vela e «base e vela» deve
partire su quella che serve; senza scelte, com'è oggi; chi studia la cambia
sempre, e nessuna prova è disabilitata. La regola dalla stessa fonte che
oggi in Esame dice quali prove servono — scelteConfermate() e il testo di
Esame —, non una seconda tabella; senza account le scelte valgono per la
pagina aperta, come oggi. Se la regola che Esame applica non basta a dire
che cosa preselezionare (per esempio con l'estensione dalla entro 12),
fermati e scrivilo nel resoconto invece di inventarla.

Prima il controllo, rosso sulla pagina di oggi: una parte nuova del banco
del client (tests/client_account.mjs) che, per ognuna delle combinazioni
delle due scelte e senza scelte, apre la preparazione della simulazione da
Esame e dalla Home e legge che cosa è selezionato; la pagina di riferimento
tests/pagina-client-ridisegno.html che lo fa; due rotture — la
preselezione che ignora le scelte, la preselezione che disabilita le altre
prove —, rosse per il loro motivo. Poi la pagina. Requisito nuovo nel §9
della specifica con il suo controllo, e il §7.9 che lo dice. Prima e dopo
guardati a 375 e 1280 px. Le cinque suite verdi; l'interfaccia con la 8620
guardata libera per 90 s. Voce in fondo a [Unreleased], un commit per nome,
niente push. Resoconto nella forma di docs/prossime-sessioni.md.
```

### P-110 — Claude: `sceltaCarteggio()` nel motore

**Dove:** un worktree da `main`. **Nasce da:** la decisione 12 di
`docs/porte-progetto.md`, presa dall'autore il 18 novembre 2026: la porta
«Scegli tu» del Carteggio ha bisogno di una selezione che il motore non ha
ancora, scritta prima di B-4b. **Aspetta:** niente: P-105 è fuso. **Sblocca:**
B-4b. Riga 53.

```
Questo prompt è per Claude, in un worktree da main. Se sei un altro agente,
o sei nel checkout principale ~/Software/rotta-giusta, fermati e dillo,
senza scrivere niente.

Sessione P-110, sceltaCarteggio() nel motore. Leggi AGENTS.md, il §7.2 di
docs/porte-progetto.md («Che cosa resta da scrivere nel motore prima di
B-5») e le parti del §5 che descrivono «Scegli tu» sulla carta, il §4 di
docs/specifica.md, la voce di P-105 nel CHANGELOG e in site/engine.js
tappeto(), giroTecniche(), giroTecnicheDaRivedere() e classifica().

Scrivi sceltaCarteggio(esercizi, progress, opt), con opt = { tecnica,
argomento, carta, cosa: 'tutti' | 'mai' | 'rivedere', n }, come dice il
contratto: con cosa: 'mai' e nessun filtro restituisce tappeto(n), e un test
lo pretende; «da rivedere» è classifica() === 'da_ripassare' sullo specchio
della carta, come in giroTecnicheDaRivedere(); i filtri si compongono; la
lista e il suo numero dalla stessa chiamata, e una selezione vuota lo dice
invece di restituire una lista vuota muta. Tutto additivo: nessuna funzione
che c'è cambia comportamento, e prima di toccarne una elenchi i chiamanti.

Prima i test, rossi uno per uno; poi il codice; poi la funzione provata al
contrario su rotture del motore, una per volta, tutte rosse nel test che le
riguarda. La funzione fra gli orfani dichiarati di
docs/eccezioni-interfaccia.md, «la consuma B-5b». Non toccare
docs/specifica.md né site/index.html: il requisito che proponi scrivilo nel
resoconto, lo porta B-4b. Le cinque suite verdi, il motore anche con la LTS
pari di Node; l'interfaccia con la 8620 guardata libera per 90 s. Voce in
fondo a [Unreleased], un commit per nome, niente push. Resoconto nella forma
di docs/prossime-sessioni.md.
```

### P-111 — Claude: il progetto del menu, rifatto per il menu nuovo

**Dove:** un worktree da `main` aggiornato. **Nasce da:** le decisioni
dell'autore del 20 novembre 2026, riportate nel §2.2 di
`docs/piano-2026-11.md`: il menu è Home · Esame · Allenati · Carteggio ·
Statistiche, Esame ha il solo selettore «aggiungi le 5 domande di vela», e la
Home a pannelli resta. Sostituiscono C-0 e assorbono C-5 (P-109, ritirato).
**Aspetta:** niente. **Sblocca:** la riga 49, B-4a…B-5b. Riga 48.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-111, il progetto del menu rifatto per il menu nuovo. Leggi
AGENTS.md, il §2.2 di docs/piano-2026-11.md — soprattutto il blocco «Decise
di nuovo dall'autore il 20 novembre 2026», con le sue parole —,
docs/porte-progetto.md per intero (scritto da P-107 sul menu di C-0), il
prompt ritirato di P-109 in docs/prossime-sessioni.md, il §7.9 di
docs/specifica.md (Esame) e R-ACC-55, e i 6 pannelli in
docs/prototipi/stitch-2026-10/argomenti-pannelli.md.

Riscrivi docs/porte-progetto.md sul menu nuovo, senza buttare quello che non
cambia: le due porte dei quiz e quelle della carta (§4, §5), il pulsante
unico (§3) e le decisioni del §10 che non toccano il menu restano. Cambiano:
- il menu (§2): Home · Esame · Allenati · Carteggio · Statistiche, l'accesso
  e il Profilo sotto l'avatar; dove va ogni cosa di oggi, nessuna esclusa;
  gli indirizzi e gli alias di oggi, compresi quelli che P-107 aveva
  previsto per Simulazione e Quiz, che portano al posto giusto;
- Esame (§6.1): la simulazione del quiz base con il selettore «aggiungi le 5
  domande di vela»; il suo stato di partenza da «che cosa stai
  preparando?» — acceso con «anche vela», spento altrimenti, sempre
  cambiabile —, dalla stessa fonte che oggi in Esame dice quali prove
  servono, non da una seconda tabella; senza scelte, spento; senza account
  le scelte valgono per la pagina aperta; con l'account «salvate» solo come
  dice R-ACC-55. È la regola che P-109 doveva scrivere: scrivila qui;
- il Carteggio come sezione: le sue porte, «Che tecnica serve?» e la prova a
  tempo, che sta lì e non in Esame (rivedi le decisioni 8 e 9 del §10);
- la Home a pannelli: il testo del pannello «Da dove si comincia» sulle
  sezioni nuove, e ogni altro testo dei pannelli che nomina una sezione;
- il contratto (§7): VISTE_RIDISEGNO con le cinque viste, navigazioneSito(),
  la porta /app (decisione 1), i requisiti che cambiano e nascono, i 108
  tragitti di N-01 che cambiano, il taglio fra B-4a e B-4b.
Guarda il sito di main servito con python3 strumenti/serve.py <porta> a
375×812 e 1280×800 prima di scrivere che cosa c'è oggi, e scrivi «guardato»
o «dal codice» come fa P-107.

Il caso di chi prepara l'estensione dalla entro 12 l'autore l'ha messo da
parte: lascialo com'è oggi, scritto fra le cose che il progetto non decide,
senza farne una domanda. Rivedi anche le
decisioni 14 e 15 (le prove fatte, il titolo della sezione) e mettile fra
quelle da prendere se cambiano. Non toccare site/, tests/ né
docs/specifica.md: i requisiti li porta B-4a. Guardiano verde, la suite
della specifica verde. Voce in fondo a [Unreleased], un commit per nome,
niente push. Resoconto nella forma di docs/prossime-sessioni.md.
```

### P-112 — Claude: la Home a 6 pannelli, la pagina

**Dove:** un worktree da `main` aggiornato, con la penna su `site/index.html`:
nessun'altra sessione la tiene, e B-4a aspetta questa. **Nasce da:** P-102, a
11 pannelli e superato; è il passo A-2 di `docs/piano-2026-11.md`.
**Aspetta:** niente: A-1 è P-104, fuso il 29 novembre 2026 (`b8f76c9`); la
riga 43 è fusa; H-11 è deciso (l'attesa del giro B è tolta). **Sblocca:** il
rilascio v0.36.0, della regia con il sì dell'autore sulle schermate; e B-4a.
Riga 42.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-112, la Home a 6 pannelli: la pagina. Leggi AGENTS.md,
docs/piano-2026-11.md (§2.1 con le decisioni H-1…H-11, §4 «A-2»), il §14 di
docs/volto-progetto.md per intero — il §14.9 è la nota di consegna di P-104,
cioè il tuo contratto —, e docs/prototipi/stitch-2026-10/argomenti-pannelli.md
per intero: i sei pannelli, i testi del §3, i numeri e le note del §5.
testi-pannelli.md, a 11 pannelli, è superato e non vale come fonte.

Il metro è la pagina di riferimento tests/pagina-client-ridisegno.html, che
ha già i sei pannelli e passa il banco intero: guardala servita, non solo
letta. Il disegno della carta viene dal prototipo
docs/prototipi/stitch-2026-10/carta-corretta/index.html (python3 -m
http.server 8790 dalla radice del repo; ?ridotto per il movimento ridotto),
con le correzioni di taste rimaste in
docs/prototipi/stitch-2026-10/analisi-taste-2026-10-29.md: le etichette
sovrapposte, la costruzione sotto il velo a 1280×1024, la barca tagliata a
1280×800. Dal prototipo prendi il disegno, mai i testi né il numero dei
pannelli.

1. Prima, sulla pagina vera, le schermate «prima» alle sei misure del giro A
   (375×667, 375×812, 1200×700, 1280×800, 1280×1024, 1920×1080), in
   docs/collaudo-a2/.
2. Porta la Home al computer di site/index.html, sopra la soglia della U,
   dalla carta U ai sei pannelli, con tutto quello che il §14.9 elenca:
   i sei pannelli e il percorso a sei tappe, la costa nello strato fisso, il
   faro a settori, la cardinale, il vento, il 2° problema delle correnti con
   lo scarroccio, la barca, gli scatti, «Ferma il movimento» nella testata
   (H-1), il movimento ridotto con tutto già disegnato, le miniature del
   §14.5 (H-5), e quello che P-101 lascia valere. I numeri dalla banca e dal
   motore, mai a mano, le migliaia con il punto; con la banca che non
   risponde nessun numero inventato. Gli stati H1 e HA nel primo pannello,
   in HA senza «Per cominciare non serve registrarsi» (H-10), e il primo
   pannello alto uno schermo in H1 e HA (H-4): misuralo con le schermate.
   Il pannello «Da dove si comincia» nomina le sezioni di oggi: il menu
   nuovo lo porta B-5a, qui non si anticipa niente.
3. Sotto la soglia la Home della Regata resta com'è, tranne quello che D-36
   chiede anche lì: l'h1 nuovo, «La patente nautica, un passo alla volta.»,
   e i titoli senza una parola sola sull'ultima riga a 375×812.
4. La frase in parole del carteggio (H-3) e «un esempio, non un esercizio
   della banca» (H-7), calcolate e non scritte a mano, fuori da ogni svg e da
   ogni aria-hidden. Il posto lo scegli tu con le schermate (§14.4: la
   pagina di riferimento la mette nel pannello 3, perché sotto il disegno
   non c'è spazio). Testo e posto sono da approvare dall'autore: scrivili
   nel README del collaudo, in una sezione «Per l'autore», con la schermata.
5. Le 11 righe «Lo chiude A-2» di docs/eccezioni-interfaccia.md escono nello
   stesso commit della pagina, e i gruppi T-15 girano verdi per intero sulla
   pagina vera. Se un controllo ti sembra sbagliato, fermati e scrivilo nel
   §14 di volto-progetto.md, con la misura e la schermata: i test li cambia
   un'altra sessione, non questa.
6. Le schermate «dopo» alle stesse sei misure, più H1 e HA al computer e il
   movimento ridotto, guardate una per una e citate nel README di
   docs/collaudo-a2/: l'autore le approva prima del rilascio.

Nessun file di tests/, del motore, di server/ o dei dati; la versione non si
tocca. Le cinque suite verdi; l'interfaccia con la 8620 guardata libera per
90 s, e il tempo di T-15 con RG_TEMPI=1. Voce in fondo a [Unreleased], un
commit per nome, niente push. Resoconto nella forma di
docs/prossime-sessioni.md.
```

### P-113 — Claude: il menu, Esame e l'account, i controlli (B-4a)

**Dove:** un worktree da `main` aggiornato, con la penna su `tests/` e su
`docs/specifica.md`: nessun'altra sessione le tiene. `site/index.html` non si
tocca. **Nasce da:** P-111, il progetto del menu rifatto per il menu nuovo, con
le decisioni del §10.2 di `docs/porte-progetto.md` prese il 20 novembre 2026; è
il passo B-4a del §7.8 di quel progetto e di `docs/piano-2026-11.md` §4.
**Aspetta:** niente: A-2 è fusa (P-112, `c083f58`) e rilasciata con la v0.36.0.
**Sblocca:** B-4b, che aspetta anche la riga 53, fusa. Riga 49.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-113, il menu, Esame e l'account: i controlli (B-4a). Leggi
AGENTS.md, docs/porte-progetto.md per intero — il §7 è il tuo contratto, il
§7.8 dice che cosa è di B-4a e che cosa di B-4b, il §10 le decisioni, con la
8 del §10.2: nel Carteggio la prima porta è «Simulazione d'esame», con il
pulsante pieno «Prepara la simulazione» —, e della specifica il §6.2, il
§9.4, il §9.9 e il §9.11.

Il metodo è quello di P-80 e di P-97: i controlli prima della pagina.
1. tests/regime_pagina.py riconosce per la transizione due liste esatte di
   VISTE_RIDISEGNO (§7.1): quella di ottobre, regime «ridisegno», e
   ['home', 'esame', 'allenati', 'carteggio', 'statistiche'], regime
   «porte». Ogni altra forma è rossa con il motivo, com'è oggi. La pagina
   vera resta nel «ridisegno» e passa i suoi controlli com'erano; il
   regime «ridisegno» scade alla merge di B-5a, e lo toglie la regia dopo.
2. Le pagine di riferimento passano al regime «porte», con quello che il
   §7.8 elenca per B-4a: le cinque viste e la barra a cinque link, Esame
   come preparazione con il selettore «Aggiungi le {n} domande di vela»
   (velaDiPartenza, il contesto { vela, toccato } del §7.2), il Carteggio
   con la Simulazione d'esame come prima porta, il pulsante unico e il
   modulo unico dell'account (§3). Le porte dei quiz e della carta restano
   quelle di oggi, spostate sotto Allenati e sotto il Carteggio: sono di
   B-4b.
3. I controlli del regime «porte», ciascuno provato contro sé stesso a ogni
   esecuzione sulla pagina di riferimento e su rotture rosse per il loro
   motivo, e con le difese tolte a mano una alla volta, come in P-85 e
   P-104: tests/ridisegno.mjs (navigazione con gli alias del §2.3 e della
   stesura di P-107, barra, porta /app, velaDiPartenza); N-01 per i compiti
   01, 05, 07, 08, 09, 10 e 12 della tabella del §7.6; R-ESAME-01 con
   N-01:scelte esteso; il gruppo nuovo di R-ACC-87/88, e C-04, C-05, C-08 e
   C-20 sul modulo unico; T-12 sulle superfici nuove, T-07 e T-13:distanze
   sulla barra a cinque voci a 320 e 375 px; le righe del menu di
   test_porte_di_prima (§7.7), che sulla pagina vera, lette con le porte di
   oggi, devono essere verdi: misuralo.
4. La specifica: il §5, il §6, il §7.9 (Esame) e il §7.3 (Carteggio) con la
   Simulazione d'esame come prima porta; le righe R-NAV-01, 03, 06, 09, 10,
   12, R-ACC-02, 03, 41, 55, 75, 76, R-UX-01, R-UX-03 (per la prova),
   R-RIF-19…22 come dice la tabella del §7.5, e le nuove R-ESAME-01,
   R-ACC-87, R-ACC-88 e R-PORTE-05, ognuna con il nome del test che hai
   scritto, letto in tests/. I due regimi si dicono come nel §6.2 di P-80;
   una voce nel registro.

Se un punto del contratto non regge alla misura — un conto di tocchi, un
alias, la barra a 320 px —, fermati e scrivilo nel §7 di
docs/porte-progetto.md con la misura: il progetto lo cambia l'autore, non
questa sessione. Nessun file di site/, server/, del motore o dei dati; la
versione non si tocca. Le cinque suite verdi; l'interfaccia con la 8620
guardata libera per 90 s, e i tempi dei gruppi nuovi con RG_TEMPI=1: la
suite oggi dura circa 6 minuti, di' quanto cresce. Voce in fondo a
[Unreleased], un commit per nome, niente push. Resoconto nella forma di
docs/prossime-sessioni.md.
```

### P-114 — Claude: le due porte dei quiz e della carta, i controlli (B-4b)

**Dove:** un worktree da `main` aggiornato, con la penna su `tests/` e su
`docs/specifica.md`: nessun'altra sessione le tiene. `site/index.html` non si
tocca. **Nasce da:** P-111 e P-113: è il passo B-4b del §7.8 di
`docs/porte-progetto.md`. P-113 (B-4a, `68a72dd`, merge `7937c03`) ha portato il
regime «porte» con le sue pagine di riferimento, e ha lasciato a B-4b le porte
dei quiz e della carta, ancora quelle di oggi sotto Allenati e sotto il
Carteggio. **Aspetta:** niente: P-113 è fuso, e la riga 53 (`sceltaCarteggio()`,
P-110) pure. **Sblocca:** B-5a, la pagina del menu e dell'account. Riga 49.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-114, le due porte dei quiz e della carta: i controlli (B-4b).
Leggi AGENTS.md e docs/porte-progetto.md per intero. Il tuo contratto è:
il §4 (Allenati e le sue due porte), il §5 (il Carteggio e le sue porte),
il §7.2 (i raccordi, e i «due conti da verificare in B-4b»), il §7.4 (i
mode delle righe), il §7.5 e il §7.6 per i compiti 02, 03, 04, 06 e 11,
il §7.7 per le righe delle porte, il §7.8 per il taglio con B-4a. Leggi
anche il §7.9, la nota di P-113: dice gli agganci che il banco già legge
e i 27 rossi del client sulla pagina «porte» che sono tuoi o di B-5a.
Della specifica: §6.2, §9.3, §9.4, §9.6, §9.10 e §9.11. Le decisioni
sono nel §10, tutte prese.

Il metodo è quello di P-113: i controlli prima della pagina, sul regime
«porte» che c'è già. La pagina vera resta nel «ridisegno», e i suoi
controlli girano com'erano.

1. Il banco dei quiz sulle due porte, tests/quiz_porte.mjs, con una sua
   pagina di riferimento. Deve:
   - eseguire preparaAllenati, avviaAllenati, preparaScelta e avviaScelta
     del §7.2 contro il motore vero, con una spia sulle chiamate: una
     selezione per lista, i parametri della tabella, la lista e i numeri
     da lì;
   - controllare che «Che cosa» e «Solo con figura» arrivino solo a Scegli
     tu (R-NAV-05);
   - controllare i cinque conteggi senza tetto;
   - controllare «Segnate» senza temi;
   - controllare la lista cambiata fra preparazione e Inizia;
   - controllare la lettura incompleta che blocca senza chiamare il motore;
   - controllare il mode 'allenati' / 'scegli' nelle righe (§7.4).
   tests/quiz_intenzioni.mjs resta, finché la pagina vera ha MODI: lo
   toglie la regia dopo B-5b. Il banco legge le porte dal raccordo, con la
   lezione di P-51, mai dal nome di un pulsante. Una pagina «porte» senza
   i raccordi dev'essere rossa con il motivo: è lo stato di main fra B-5a
   e B-5b, e B-5a lo dichiarerà in docs/eccezioni-interfaccia.md («Lo
   chiude B-5b»).
2. I due conti del §7.2, misurati, non supposti:
   - «mai», «rifare» e «confermare» di preparaScelta contro contaStati()
     sullo stesso filtro, su ogni tema e ogni voce della banca vera;
   - Scegli tu da «Rifai» contro rifai di quadro(), riga per riga.
   Se un conto diverge, ha ragione il motore: scrivilo nel §7 del progetto,
   con la misura.
3. tests/ciclo_carteggio.mjs con le quattro attività di preparaCarteggio
   del §7.2:
   - 'allenati' è giroTecnicheDaRivedere;
   - 'scegli' è sceltaCarteggio; con «Mai fatti» e «Tutto il foglio» è il
     tappeto, nell'ordine del foglio;
   - i conteggi accanto alle tre scelte vengono dalla stessa chiamata;
   - il foglio finito si dice, non spegne un pulsante;
   - i mode 'giro', 'tappeto' e 'scelta'.
   Copre R-PORTE-04 e R-SEL-17.
4. tests/mappa_progressi.mjs per R-PORTE-03: «Rifai» e «Allena» aprono
   Scegli tu già compilato. Numero e lista restano quelli di R-MAPPA-15 e
   R-MAPPA-18 (§4.4), e il titolo dell'origine sparisce appena il filtro
   cambia.
5. La pagina di riferimento del client «porte» prende le porte del §4 e
   del §5:
   - Allenati con le due porte, i temi, «Da rifare · N» e «Segnate · N»
     solo sopra zero, la ricerca e il riquadro dei Segnali extra banca
     (R-UX-04);
   - il Carteggio con Esercizi consigliati, Scegli tu e «Che tecnica
     serve?» accanto alla Simulazione d'esame di B-4a.
   Poi i controlli del banco del client:
   - N-01 per i compiti 02, 03, 04, 06 e 11, con i tocchi del §7.6. In H0
     il compito 11 pretende le dieci domande di allenati({ n: 10 }), non
     quelle di oggi;
   - le righe delle porte di test_porte_di_prima (§7.7). Sulla pagina
     vera, lette con le porte di oggi, devono essere verdi: misuralo;
   - T-12 sulle quattro preparazioni nuove;
   - R-RIF-22 nel primo schermo di Allenati (§4.1): se le due porte e due
     temi non entrano, i temi scendono, non si toglie una porta.
   Fai girare sulla pagina «porte» i gruppi che il §7.9 dice rossi: C-01,
   C-02, P-01, T-16, le parti di N-01, T-13:home e T-15:fuoco. Quelli che
   dipendono dalle porte vanno verdi. Per ognuno che resta rosso, scrivi
   nel §7 del progetto perché, e che è di B-5a.
6. Ogni controllo nuovo va provato contro sé stesso a ogni esecuzione, come
   in P-113: rotture rosse ognuna per il suo motivo, e le difese tolte a
   mano una alla volta. Fra le rotture devono esserci almeno queste:
   - le quattro del §7.7;
   - un conteggio con il tetto;
   - «Da rifare» che apre soloSbagliate;
   - «Segnate» filtrato per tema in pagina;
   - Esercizi consigliati che chiama giroTecniche;
   - il tappeto fuori dall'ordine del foglio.
7. La specifica. Riscrivi, ognuna con il nome del test letto in tests/, le
   righe R-NAV-04, 05, 07, 11, 13 e 14, R-SEL-17, R-MAPPA-15 e 18, R-UX-04
   e R-RIF-19…22, per le preparazioni nuove. Aggiungi le righe nuove
   R-PORTE-01, 02, 03 e 04, e R-PORTE-05 per le righe delle porte. Usa i
   paragrafi *Nel regime «porte»* come P-113, e una voce nel registro.

Se un punto del contratto non regge alla misura — un conto di tocchi, un
numero che diverge dal motore, il primo schermo di Allenati —, fermati e
scrivilo nel §7 di docs/porte-progetto.md con la misura: il progetto lo
cambia l'autore, non questa sessione. La riga «Simula il quiz vela» resta
con la frase provvisoria di P-113: il suo testo è dell'autore.

Nessun file di site/, server/, del motore o dei dati; la versione non si
tocca. Le cinque suite verdi, l'interfaccia con la 8620 guardata libera per
90 s. Misura i tempi dei gruppi nuovi con RG_TEMPI=1: la suite oggi dura
circa 6 minuti, di' quanto cresce. Voce in fondo a [Unreleased], un commit
per nome, niente push. Resoconto nella forma di docs/prossime-sessioni.md.
```

### P-115 — Claude: `'scelta'` fra i modi della bozza del Carteggio

**Dove:** un worktree da `main` aggiornato, con la penna su `site/engine.js`,
su `tests/test_engine.mjs` e su `tests/ciclo_carteggio.mjs`. `site/index.html`
e `docs/specifica.md` non si toccano. **Nasce da:** la decisione 21 del §10.3
di `docs/porte-progetto.md`, presa dall'autore il 7 dicembre 2026: le righe di
Scegli tu sulla carta che non sono «Mai fatti, tutto il foglio» si scrivono con
il `mode` `'scelta'`, un modo nuovo della bozza. Oggi `BOZZA_CARTEGGIO.modi`
(`site/engine.js:2692`) conosce solo `'simulazione'`, `'giro-tecniche'` e
`'tappeto'`, e `nuovaBozza()` lancia «modalità sconosciuta» su `'scelta'`.
**Aspetta:** niente: P-114 è fuso (`3e2d3d3`). **Sblocca:** B-5b, la pagina
delle porte. Riga 49.

```
Questo prompt è per Claude, in un worktree da main. Se sei un altro agente,
o sei nel checkout principale ~/Software/rotta-giusta, fermati e dillo,
senza scrivere niente.

Sessione P-115, 'scelta' fra i modi della bozza del Carteggio. Leggi
AGENTS.md; in docs/porte-progetto.md il §7.4 (i mode delle righe), il §7.10
(la nota di P-114) e la decisione 21 del §10.3; in site/engine.js
BOZZA_CARTEGGIO, validaBozza(), nuovaBozza(), riprendiBozza(), concludiBozza()
e sceltaCarteggio(), che dice già modo: 'scelta'; in tests/ciclo_carteggio.mjs
il commento in testa e la verifica intorno alla riga 421, «l'avvio si ferma su
nuovaBozza»; in tests/test_engine.mjs i test della bozza (R-BOZZA-01…04).

Aggiungi 'scelta' a BOZZA_CARTEGGIO.modi. È un allenamento come il tappeto:
nessuna variante, nessuna scadenza, nessuna riga di prova _t:'s', e un
riepilogo senza esito. Prima di cambiare una funzione elenca i chiamanti; poi
guarda, eseguendo e non leggendo, chi tratta in modo diverso i modi: le righe
finali di concludiBozza() con mode 'scelta', lette da attivitaCarteggio() e
dettaglioCarteggio(), devono essere un'attività sola, registrata, senza
esito; validaRiga() deve accettarle, quindi anche il server, che la importa.
Se un punto distingue 'tappeto' da un modo sconosciuto e 'scelta' ci cade
male, dillo e correggilo nello stesso commit.

Prima i test, rossi uno per uno: una bozza 'scelta' nasce, si scrive, si
riprende dopo una ricarica senza scadenza, si conclude nelle righe di P-33 con
mode 'scelta', e quelle righe sono un'attività sola senza esito; una bozza
'scelta' con variante o con scadenza è rifiutata come lo è un tappeto. Poi
gira la verifica del banco del Carteggio: oggi pretende che l'avvio di Scegli
tu con un filtro si fermi su nuovaBozza, e con 'scelta' fra i modi diventa
rossa apposta. Al suo posto il banco pretende che l'avvio parta con la lista
della preparazione, il mode 'scelta' e un'identità nuova, come per il tappeto;
riscrivi il commento in testa al banco e il §7.10 del progetto, che dicono il
contrario. Prova al contrario le rotture del motore — 'scelta' tolto dai modi,
'scelta' trattato come simulazione, una riga di prova scritta per 'scelta' —,
una per volta, tutte rosse nel test che le riguarda; e la verifica girata del
banco, rossa con il motore di prima.

Nessun file di site/ fuori da engine.js, né del server o dei dati; la versione
non si tocca. Le cinque suite verdi, il motore e il server anche con la LTS
pari di Node; l'interfaccia con la 8620 guardata libera per 90 s. Il requisito
che proponi per docs/specifica.md scrivilo nel resoconto: lo porta B-5b. Voce
in fondo a [Unreleased], un commit per nome, niente push. Resoconto nella
forma di docs/prossime-sessioni.md.
```

### P-116 — Claude: il menu, Esame e l'account, la pagina (B-5a)

**Dove:** un worktree da `main` aggiornato, con la penna su `site/index.html`,
`site/app.html` e `docs/eccezioni-interfaccia.md`: nessun'altra sessione le
tiene. `tests/`, il motore e `docs/specifica.md` non si toccano. **Nasce da:**
P-111, e dai controlli di P-113 (B-4a) e P-114 (B-4b): è il passo B-5a del §7.8
di `docs/porte-progetto.md`. **Aspetta:** niente: P-113, P-114 e P-115 sono
fusi. **Sblocca:** B-5b, la pagina delle porte; e, alla sua merge, la sessione
della regia che toglie il regime «ridisegno» dai controlli e riscrive il §5, il
§6 e il §7 della specifica, come P-89 dopo P-81. Il rilascio v0.37.0 viene solo
dopo B-5b. Riga 49.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-116, il menu, Esame e l'account: la pagina (B-5a). Leggi
AGENTS.md e docs/porte-progetto.md per intero. Il tuo contratto è:
- il §2 (il menu, dove va ogni cosa, gli indirizzi, lo stato di partenza
  del selettore, i testi della Home);
- il §3 (il modulo unico per accedere e creare l'account);
- il §5.1 e il §5.4 (il Carteggio come sezione, con la Simulazione d'esame
  prima porta);
- il §6 (Esame come preparazione della simulazione, e Statistiche);
- il §7.1 (la navigazione e il regime), il §7.6 e il §7.7;
- il §7.8 per il taglio con B-5b;
- il §7.9 e il §7.10, le note di P-113 e P-114: dicono gli agganci che i
  banchi leggono e quali rossi della pagina «porte» sono tuoi.
Le decisioni sono nel §10, tutte prese.

Il metro sono le pagine di riferimento del regime «porte»,
tests/pagina-client-porte.html con la sua porta
tests/pagina-porta-app-porte.html, e tests/pagina-porte.html per il banco
del ridisegno: guardale servite, non solo lette. Prendi da lì il contratto
e gli agganci. Il disegno resta quello della pagina vera: la Regata, la
scala, la Home a sei pannelli della v0.36.0.

1. Prima le schermate «prima» sulla pagina vera, in docs/collaudo-b5a/:
   - la Home, Allenati, Esame e il Carteggio (oggi segmento), a 375×667,
     375×812 e 1280×800;
   - la barra a 320 px;
   - il pannello «Accedi», dall'intestazione e dal riepilogo di
     un'attività.
2. Il menu. site/index.html dichiara VISTE_RIDISEGNO = ['home', 'esame',
   'allenati', 'carteggio', 'statistiche'] ed entra nel regime «porte».
   Poi:
   - la barra a cinque link con gli href del §2.1, sul telefono larga
     quanto la parola con un minimo di 44 px (decisione 17);
   - cinque .view con gli id del §2.1, e Progressi che diventa Statistiche
     nei testi e nei ritorni;
   - navigazioneSito() con la tabella degli alias del §2.3, compresi quelli
     della stesura di P-107; l'indirizzo canonico scritto, mai un alias;
   - site/app.html porta a /?sezione=allenati, con link e titolo come oggi
     (R-NAV-12).
3. Esame (§6.1). È la preparazione della simulazione, con:
   - il selettore solo, «Aggiungi le {n} domande di vela», con {n} da
     meta.prove.vela.n e lo stato di partenza velaDiPartenza(
     scelteConfermate()) (R-ESAME-01). Il tocco resta per la pagina aperta,
     in memoria, e non scrive le scelte;
   - «Inizia la prova» nel primo schermo, con l'avviso «senza account»
     accanto;
   - la riga verso la Simulazione d'esame del Carteggio (decisione 20);
   - «Che cosa stai preparando?» nel details chiuso, e «Com'è fatto
     l'esame»;
   - selezioneSimulazione({ vela }) al posto della preparazione «Simula la
     prova» con «Quale prova»; la simulazione della sola vela esce
     (decisione 19).
   La riga «Simula il quiz vela» del §7.7 vuole una frase che dica dove si
   allena la sola vela: il suo testo non è deciso (§7.9). Usa quella della
   pagina di riferimento, e scrivila nel README del collaudo, in una
   sezione «Per l'autore», con la schermata.
4. Il Carteggio (§5.1). Diventa una sezione: «Sei tu a giudicare» prima,
   poi la Simulazione d'esame come prima porta, con «Prepara la
   simulazione» unica azione piena (decisione 8). Le altre porte della
   carta restano quelle di oggi, spostate qui: le cambia B-5b.
5. Allenati senza segmenti. Restano le intenzioni di oggi, i temi, i
   segnalibri e la ricerca; i Segnali vanno in un riquadro «extra banca»
   (R-UX-04). Le due porte nuove sono di B-5b: qui non si anticipa niente,
   e «Rifai» e «Allena» delle Statistiche aprono ancora quello che aprono
   oggi.
6. Il modulo unico (§3). Un pulsante nell'intestazione, un modulo, «Accedi
   o crea un account», «Continua» con la strada dell'origine:
   - dall'intestazione prima l'accesso, e dopo un 401 l'offerta «Crea
     l'account con questi dati», con le condizioni e i 18 anni prima;
   - dal riepilogo «Conserva le risposte», prima la registrazione, e il
     409 con «Accedi con questa password»;
   - il ritorno che nomina l'origine vera (R-ACC-87, R-ACC-88).
   Il server non cambia: nessun account nasce senza un tocco che lo dice.
7. La Home (§2.5). I pannelli 0, 1, 2, 3, 5 e lo 0 in HA prendono i testi
   del §2.5, con le parole contate come lì. «Simula il quiz base» apre
   Esame. I link che nel §2.5 aprono le porte nuove («Allenati con 10
   domande», «Allenamento consigliato») aprono le porte di oggi fino a
   B-5b. T-13:home e T-15:fuoco sono tuoi: misurali.
8. Fra B-5a e B-5b la pagina vera ha le porte di oggi, e i controlli di
   B-4b che le cercano sono rossi. Dichiarali in
   docs/eccezioni-interfaccia.md, una riga per verifica, con «Lo chiude
   B-5b», e nient'altro: un controllo del menu, di Esame o dell'account
   rosso è un difetto tuo, non una dichiarazione. Se la tabella dei
   difetti aperti non sa dichiarare un controllo, fermati e scrivilo nel
   §7 di docs/porte-progetto.md: i test li cambia un'altra sessione.
9. Le chiamate al motore. selezioneSimulazione e velaDiPartenza entrano;
   quello che esce dalla pagina con il menu esce anche dalle chiamate
   protette di docs/eccezioni-interfaccia.md, nello stesso commit
   (R-PRES-01, R-NAV-02). Prima di togliere una chiamata, elencane i
   chiamanti. mirata, screening e gli altri del §7.3 restano finché B-5b
   non toglie le porte di oggi.
10. Le schermate «dopo» alle stesse misure del punto 1, più Esame con il
    selettore acceso e spento, il modulo unico nei tre casi (intestazione,
    401, riepilogo) e la barra a 320 px. Guardale una per una e citale nel
    README di docs/collaudo-b5a/: l'autore le approva prima del rilascio.

Se un controllo ti sembra sbagliato, o un punto del contratto non regge
alla misura, fermati e scrivilo nel §7 di docs/porte-progetto.md con la
misura e la schermata: il progetto lo cambia l'autore, i test un'altra
sessione.

Nessun file di tests/, del motore, di server/ o dei dati; la versione non
si tocca. Le cinque suite verdi, con le sole righe «Lo chiude B-5b»;
l'interfaccia con la 8620 guardata libera per 90 s, e i tempi con
RG_TEMPI=1: la suite oggi dura circa 6 minuti. Voce in fondo a
[Unreleased], un commit per nome, niente push. Resoconto nella forma di
docs/prossime-sessioni.md.
```

### P-117 — Claude: i controlli portati al menu nuovo, e le porte di B-5b dichiarabili

**Dove:** un worktree da `main` aggiornato, con la penna su `tests/` e su
`docs/specifica.md`: nessun'altra sessione le tiene. `site/` non si tocca.
**Nasce da:** P-116 (B-5a), fermata prima del commit il 10 dicembre 2026. La sua
pagina, nel regime «porte», ha 231 rossi su 6.653 nella suite dell'interfaccia,
e nessuno è della pagina. Lo dice il §7.11 di `docs/porte-progetto.md`, sul ramo
`claude/p116-menu-pagina-625404`. L'autore ha scelto la strada (c) del §7.11:
P-116 committa la pagina sul suo ramo, questa sessione porta i controlli, e
B-5a si fonde dopo. **Aspetta:** il commit di P-116 sul suo ramo. **Sblocca:** la
chiusura di B-5a, cioè le righe «Lo chiude B-5b» in
`docs/eccezioni-interfaccia.md` e la merge di P-116; poi B-5b. Riga 49.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-117, i controlli portati al menu nuovo, e le porte di B-5b
dichiarabili. Leggi AGENTS.md e docs/porte-progetto.md per intero, e il
§7.11 dal ramo claude/p116-menu-pagina-625404 (git show
claude/p116-menu-pagina-625404:docs/porte-progetto.md): è la nota di
P-116, e il tuo punto di partenza. Il contratto della pagina è il §7; il
taglio fra B-5a e B-5b è il §7.8.

Il metro sono due pagine:
- la pagina vera di main, ancora nel regime «ridisegno»: deve restare
  verde com'è;
- la pagina di P-116, nel regime «porte». Misurala con RG_SITO su una copia
  di site/ presa dal suo ramo (git archive claude/p116-menu-pagina-625404
  site), mai sul suo worktree.

1. Prima la misura, sulla copia di P-116: i 231 rossi, divisi nelle tre
   famiglie del §7.11. Se i conti non tornano, dillo con i tuoi.
2. La famiglia 2, i controlli statici rimasti al ridisegno:
   test_viste_dichiarate, test_ogni_vista_ha_una_porta, test_voci_barra
   e, in tests/test_dati.py, test_indirizzi, che deve passare il regime del
   canonico a regime_pagina.e_porta(). Nel regime «porte» chiedono quello
   che chiedono già i controlli di P-113 (le cinque viste, la barra a
   cinque link, gli alias del §2.3, /app verso /?sezione=allenati). Nel
   regime «ridisegno» restano come sono, fino alla merge di B-5a.
3. La famiglia 3, le parti del banco del client rimaste al ridisegno:
   - N-01:documento, indirizzi, cronologia, registrazione, stati e gesti;
   - T-15:fuoco, che riconosce l'azione principale della Home da
     [data-sim-home] nel regime «porte».
   Nel regime «porte» seguono il contratto del §2.3 e del §7.6: l'indirizzo
   canonico, Statistiche al posto di Progressi, la simulazione da Esame, il
   modulo unico. Verdi sulla pagina di riferimento del client «porte» e
   sulla copia di P-116. Rossi, con il motivo, sulle rotture che servono a
   provarli.
4. Le porte di B-5b, dichiarabili una verifica alla volta, con «Lo chiude
   B-5b». La tabella «Difetti aperti dichiarati» oggi si legge solo per
   scala-css, C-19…C-22 e T-*. Estendila, con la stessa regola delle righe
   di oggi: la verifica dichiarata gira sulla pagina vera ed è rossa per il
   motivo giusto, e quando diventa verde la riga mente e la suite lo dice.
   Deve coprire:
   - il banco delle due porte (tests/quiz_porte.mjs);
   - il banco della carta e quello delle Statistiche nel regime «porte»;
   - le righe delle porte di M-01;
   - i compiti 02, 03 e 04 di N-01 nei tre stati, e l'11 in H0;
   - C-01 «Quiz per argomento».
   T-12 e T-13 oggi si fermano sulla prima preparazione che non si apre, e
   fanno rosse tutte le loro verifiche. Devono invece misurare ogni
   superficie a sé: una preparazione di B-5b che non si apre è rossa da
   sola, e la Home, Esame e il Carteggio, che sono di B-5a, restano
   misurati. Lo stesso per «T-13 misura le superfici richieste senza
   intoppi», che oggi è una verifica di gruppo per prova.
5. Ogni controllo nuovo o cambiato va provato contro sé stesso, come in
   P-113 e P-114: le rotture rosse ognuna per il suo motivo, e le difese
   tolte a mano una alla volta. Per la tabella almeno:
   - una riga che dichiara una verifica che non esiste è rossa;
   - una riga su una verifica che diventa verde è rossa;
   - una riga che dichiara un controllo del menu, di Esame o dell'account
     non spegne niente: questi sono di B-5a, e non si dichiarano.
6. Alla fine, sulla copia di P-116 restano rossi soltanto i controlli delle
   porte di B-5b, ognuno con un nome che la tabella sa leggere. Scrivi
   l'elenco, una riga per verifica, nel §7 di docs/porte-progetto.md: sono
   le righe che P-116 metterà in docs/eccezioni-interfaccia.md prima della
   merge. Non le metti tu: docs/eccezioni-interfaccia.md è di P-116.
7. La specifica: le righe che cambiano per questi controlli, con il nome
   del test letto in tests/, e una voce nel registro.

Se un controllo della famiglia 2 o 3 ti sembra giusto e la pagina di P-116
sbagliata, fermati e scrivilo nel §7 di docs/porte-progetto.md, con la
misura: la pagina la cambia P-116, non questa sessione.

Nessun file di site/, server/, del motore o dei dati; la versione non si
tocca. Le cinque suite verdi sulla pagina vera di main; sulla copia di
P-116 solo i rossi del punto 6. L'interfaccia con la 8620 guardata libera
per 90 s, e i tempi con RG_TEMPI=1. Voce in fondo a [Unreleased], un
commit per nome, niente push. Resoconto nella forma di
docs/prossime-sessioni.md.
```

### P-118 — Claude: il regime del ridisegno esce dai controlli

**Dove:** un worktree da `main` aggiornato, con la penna su `tests/` e su
`docs/specifica.md`: nessun'altra sessione le tiene. `site/`, `server/`, il
motore e i dati non si toccano. **Nasce da:** la merge di P-116 (B-5a, merge
`5aad4e3`, 11 dicembre 2026) e la scadenza scritta nel §6.2 della specifica:
«Il regime del ridisegno scade con la merge di B-5a». E dalla nota per la
regia in fondo al §7.12 di `docs/porte-progetto.md`. **Aspetta:** niente.
**Sblocca:** B-5b, che si scrive sopra controlli con un regime solo; poi il
rilascio v0.37.0. Riga 49. Scritto il 12 dicembre 2026.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-118, il regime del ridisegno esce dai controlli. La pagina vera
di main è nel regime «porte» dalla merge di P-116 (5aad4e3), e il regime
del ridisegno ha finito il suo lavoro: il §6.2 della specifica dice che
scade con la merge di B-5a. Toglilo, come P-89 ha tolto il regime di prima
del ridisegno il 20 ottobre 2026.

Leggi AGENTS.md; docs/porte-progetto.md, il §7 per intero, con le note
§7.9–§7.12; nella specifica il §5, il §6.2, il §7 e il §9, con i paragrafi
«Nel regime «porte»»; tests/regime_pagina.py e chi lo importa; nel
CHANGELOG le voci di P-89 e di P-117; in docs/prossime-sessioni.md il
prompt e l'esito di P-89.

Attenzione al taglio: il regime del ridisegno è la navigazione a quattro
sezioni (VISTE_RIDISEGNO di ottobre), non le porte dei quiz e della carta.
La pagina vera ha ancora le porte di ieri, MODI e selezioneQuiz(): i loro
controlli (fra gli altri tests/quiz_intenzioni.mjs) e le 77 righe «Lo
chiude B-5b» di docs/eccezioni-interfaccia.md restano, fino a B-5b.

1. Prima di togliere, misura. La suite intera dell'interfaccia e quella
   dei dati con RG_SITO su una copia di site/ presa dal tag v0.36.0
   (git archive v0.36.0 site), l'ultimo rilascio nel regime del ridisegno:
   quante verifiche passa oggi. Dopo, sulla stessa copia, quanti rossi, e
   che il primo dica il regime con il motivo.
2. Il regime del ridisegno esce. tests/regime_pagina.py riconosce una
   lista sola, quella «porte»; la lista di ottobre diventa una pagina di
   prima, rossa con il motivo, in test_interfaccia.py e in test_dati.py.
   Escono i rami che tenevano verde il ridisegno: fra gli altri la barra a
   quattro link, i segmenti di Allenati, /app verso
   /?sezione=allenati&segmento=quiz, #v-progressi, e i gruppi che nel
   ridisegno «non si applicano». test_copia_del_sito prova anche il sito
   di v0.36.0, rosso in tutte e due le suite, come prova oggi quello di
   v0.31.0.
3. Le pagine di riferimento del ridisegno (fra le altre
   tests/pagina-ridisegno.html, pagina-client-ridisegno.html,
   pagina-porta-app.html, pagina-mappa-progressi.html,
   pagina-ciclo-carteggio.html): per ognuna di' se serve ancora. Se esce,
   le sue rotture e varianti passano alla pagina di riferimento «porte»
   corrispondente, e nessuna sparisce in silenzio: dai il conto, com'era,
   riscritta, tolta con il motivo. Ogni rottura portata dev'essere rossa
   per il suo motivo: P-89 ne ha trovate sedici che passavano verdi perché
   la stessa frase stava anche in un altro punto.
4. I controlli di B-4a sulla pagina vera, come chiede la nota in fondo al
   §7.12: C-24 (R-ACC-87, R-ACC-88), N-01:esame e N-01:scelte esteso
   (R-ESAME-01), T-12 del regime «porte». Oggi girano solo sulla pagina di
   riferimento «porte» (registra_porte). Sulla pagina vera devono fare
   almeno le verifiche della pagina di riferimento, gruppo per gruppo.
5. La specifica. Il §5, il §6 e il §7 descrivono la pagina che c'è, senza
   i paragrafi «Nel regime «porte»» e senza il ridisegno: il menu nuovo,
   Esame, il Carteggio, il modulo unico, e le porte dei quiz e della carta
   ancora quelle di ieri, con il rimando alle righe «Lo chiude B-5b». Il
   §6.2 dice che il regime è uno, con le misure del punto 1. I requisiti
   che dicono due regimi si riscrivono per uno, con il nome del test letto
   in tests/; dove un requisito descrive le porte di B-5b, dillo come il
   contratto che la pagina vera non rispetta ancora, dichiarato. Il
   registro.

Se un controllo registrato sulla pagina vera è rosso per un difetto della
pagina — per esempio in Esame, con la vela accesa, «Inizia la prova» a
375×667 sotto la barra, che P-116 ha lasciato all'autore —, non toccare
site/ e non dichiararlo: il menu, Esame e l'account non si dichiarano.
Fermati prima del commit e scrivilo nel §7 di docs/porte-progetto.md, con
la misura: decide la regia con l'autore.

docs/eccezioni-interfaccia.md si tocca solo se una riga nomina un
controllo che esce o cambia nome, e ogni riga toccata si dice. Nessun file
di site/, server/, del motore o dei dati; la versione non si tocca. Le
cinque suite verdi sulla pagina vera; l'interfaccia con la 8620 guardata
libera per 90 s, e i tempi con RG_TEMPI=1. Voce in fondo a [Unreleased],
un commit per nome, niente push. Resoconto nella forma di
docs/prossime-sessioni.md.
```

### P-119 — Claude: le due porte dei quiz e della carta, la pagina (B-5b)

**Dove:** un worktree da `main` aggiornato, con la penna su `site/index.html`,
`docs/eccezioni-interfaccia.md`, `docs/specifica.md` e, per la sola parte che
esce con le porte di ieri, `tests/`: nessun'altra sessione le tiene. Il motore,
`server/` e i dati non si toccano. **Nasce da:** P-114 (B-4b), che ha scritto i
controlli delle due porte, P-115, che ha messo `'scelta'` fra i modi della bozza,
e P-118, che ha lasciato un regime solo: è il passo B-5b del §7.8 di
`docs/porte-progetto.md`. **Aspetta:** niente: P-116, P-117 e P-118 sono fusi.
**Sblocca:** il rilascio v0.37.0. Riga 49. Scritto il 12 dicembre 2026.

**Una scelta della regia, detta:** questa volta la pagina e l'uscita dei
controlli delle porte di ieri stanno nella stessa sessione, invece che in due
come P-81 e P-89, P-116 e P-118. I controlli delle due porte ci sono già e sono
verdi sulle pagine di riferimento; quelli che restano rossi togliendo `MODI`
sono i controlli delle cinque intenzioni, che la specifica dice in uscita con
B-5b. Separarli avrebbe dato di nuovo una suite rossa al commit della pagina.
In cambio la sessione non tocca niente dei controlli delle due porte, del menu,
di Esame o dell'account.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-119, le due porte dei quiz e della carta: la pagina (B-5b).
Leggi AGENTS.md e docs/porte-progetto.md per intero. Il tuo contratto è:
- il §4 (Allenati con le due porte, l'Allenamento consigliato, Scegli tu,
  Scegli tu già compilato, dove finiscono le otto porte di oggi);
- il §5.2 e il §5.3 (Esercizi consigliati e Scegli tu sulla carta);
- il §7.2 (i raccordi), il §7.3 (che cosa esce), il §7.4 (i mode), il
  §7.6 e il §7.7;
- il §7.10, la nota di P-114: «sceltaDaRiga()», i conti misurati, il
  primo schermo di Allenati;
- il §7.12, la nota di P-117: le 77 righe «Lo chiude B-5b».
Le decisioni sono nel §10, tutte prese. La 21 dice 'scelta' per le righe
di Scegli tu sulla carta con un filtro, e P-115 l'ha messo nella bozza; la
22 dice che «Allena» apre «Mai viste · 20».

Il metro sono le pagine di riferimento delle due porte:
tests/pagina-quiz-porte.html, tests/pagina-ciclo-carteggio-porte.html,
tests/pagina-mappa-progressi-porte.html e tests/pagina-client-porte.html.
Guardale servite, non solo lette, e prendi da lì raccordi e agganci
(data-porta, data-cporta, data-ruolo). Il disegno resta quello della pagina
vera: la Regata, la scala, la Home a sei pannelli, il menu di B-5a.

1. Prima le schermate «prima» sulla pagina vera, in docs/collaudo-b5b/:
   Allenati, il Carteggio, la preparazione di «Scegli un argomento», quella
   del giro delle tecniche e le Statistiche con «Rifai» e «Allena», a
   375×667, 375×812 e 1280×800.
2. Prima di togliere, misura. Fai girare l'interfaccia su main com'è, e
   annota quali verifiche sono rosse e dichiarate: sono le 77 righe. Poi
   elenca i chiamanti di ogni funzione della pagina che esce (§7.3), e di
   giroTecniche e tappeto, prima di decidere se restano.
3. Allenati (§4.1). Le due porte, «Allenamento consigliato» piena e «Scegli
   tu» di contorno; i temi come scorciatoie di Scegli tu, in ordine di peso
   d'esame; «Da rifare · N» e «Segnate · N» solo sopra zero, dalla stessa
   chiamata che apre la lista; la ricerca per numero e il riquadro dei
   Segnali come oggi. Al più quattro bersagli nel primo schermo (R-RIF-22):
   se non entrano, i temi scendono sotto, non si toglie una porta.
4. Le due preparazioni (§4.2, §4.3), con preparaAllenati, avviaAllenati,
   preparaScelta e avviaScelta del §7.2. Ogni numero in schermata viene dalla
   stessa selezione che apre la lista; Inizia rilegge la selezione e si
   ferma su «cambiata»; le righe hanno mode 'allenati' e 'scegli' (§7.4).
   «Allenati con 10 domande» della Home apre l'Allenamento consigliato con
   Quante = 10.
5. Scegli tu già compilato (§4.4): «Rifai» e «Allena» delle Statistiche,
   i temi, «Da rifare · N», «Segnate · N», con sceltaDaRiga() o con il
   raccordo che la pagina di riferimento della mappa usa. «Allena» è «Mai
   viste · 20» (decisione 22); il titolo dell'origine sparisce appena il
   filtro cambia.
6. Il Carteggio (§5.2, §5.3). Esercizi consigliati da
   giroTecnicheDaRivedere(), con mode 'giro-tecniche'; Scegli tu sulla carta
   da sceltaCarteggio(), con 'tappeto' per «Mai fatti, tutto il foglio» e
   'scelta' per il resto; i tre numeri e il foglio finito dalla stessa
   chiamata. «Che tecnica serve?» e la Simulazione d'esame restano come sono.
7. Che cosa esce dalla pagina (§7.3): MODI, selezioneQuiz(), preparaBreve(),
   preparaSegnalibri(), avviaSegnalibri(), e le porte di oggi. In
   docs/eccezioni-interfaccia.md, nello stesso commit:
   - mirata, screening, lunghezzaScreening ed estraiNuoviPrima passano dalle
     chiamate protette agli orfani dichiarati, con il motivo;
   - allenati, giroTecnicheDaRivedere e sceltaCarteggio passano da orfani a
     protette;
   - giroTecniche e tappeto come dice l'elenco dei chiamanti del punto 2;
   - le 77 righe «Lo chiude B-5b» escono tutte. Una che resta rossa vuol
     dire che la porta non c'è: è un difetto tuo, non una riga da tenere.
8. I controlli che escono con le porte di ieri, e solo quelli: le cinque
   intenzioni (tests/quiz_intenzioni.mjs con la sua pagina, il ramo di
   test_modalita_quiz e test_selettori che le pretende), i raccordi
   preparaBreve, preparaSegnalibri e avviaSegnalibri di test_ridisegno_raccordi,
   le pagine di riferimento che il §6.2 della specifica dice in attesa di
   B-5b (tests/pagina-quiz-intenzioni.html, pagina-ciclo-carteggio.html,
   pagina-mappa-progressi.html), e le parti di M-01 che leggono le porte di
   oggi. Prima di togliere un controllo, dimostra che la sua garanzia la
   tiene un controllo delle due porte, e nominalo nel CHANGELOG. Le rotture
   delle pagine che escono passano alle pagine «porte» o escono con il
   motivo, contate come ha fatto P-118: nessuna sparisce in silenzio.
   Non cambiare un controllo delle due porte, del menu, di Esame o
   dell'account, e non abbassarne una soglia.
9. La specifica: il §5, il §6 e il §7 perdono i «(fino a B-5b)» e dicono le
   due porte; R-NAV-04, 05, 07, 11, R-SEL-17, R-MAPPA-15, 18, R-PORTE-01…05,
   R-RIF-19…22, R-DICH-01 e 02 dicono la pagina com'è, con i nomi dei test
   letti in tests/. R-DICH-01 resta: la tabella si legge ancora, vuota per le
   porte di B-5b. Voce di registro.
10. Le schermate «dopo» alle stesse misure del punto 1, più l'Allenamento
    consigliato da Allenati e da «Allenati con 10 domande», Scegli tu con le
    cinque «Che cosa», Scegli tu sulla carta con un filtro, e «Rifai» e
    «Allena» dalle Statistiche. Guardale una per una e citale nel README di
    docs/collaudo-b5b/: l'autore le approva prima del rilascio.

Se un controllo delle due porte è rosso sulla pagina vera e ti sembra
sbagliato, o un punto del contratto non regge alla misura, non cambiare il
controllo: fermati e scrivilo nel §7 di docs/porte-progetto.md con la
misura e la schermata, prima del commit.

Nessun file del motore, di server/ o dei dati; la versione non si tocca. Le
cinque suite verdi e nessuna riga «Lo chiude B-5b»; l'interfaccia con la
8620 guardata libera per 90 s, e i tempi con RG_TEMPI=1: la suite oggi dura
circa 7 minuti. Voce in fondo a [Unreleased], con i conti dei controlli e
delle rotture che escono; un commit per nome, niente push. Resoconto nella
forma di docs/prossime-sessioni.md.
```

### P-120 — Claude: l'analisi di tutte le superfici con impeccable e poi taste

**Dove:** un worktree da `main` aggiornato, in sola lettura su `site/`, `tests/`,
il motore, `server/` e i dati. Scrive soltanto in `docs/collaudo-p120/` e in
fondo a `[Unreleased]` del CHANGELOG. **Nasce da:** la revisione dell'autore
delle schermate di B-5b, il 13 dicembre 2026
(`docs/collaudo-b5b/README.md`, «La revisione dell'autore»): prima di
correggere, l'autore vuole che ogni pagina e ogni pulsante passino da
impeccable e poi da taste. **Aspetta:** niente: la v0.37.0 è in linea.
**Sblocca:** il prompt della riga 54, le correzioni. Riga 55. Scritto il 13
dicembre 2026.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-120, l'analisi di tutte le superfici con impeccable e poi taste.
Non correggi niente: misuri, guardi, giudichi e ordini. Le correzioni le fa
la riga 54, con quello che l'autore accoglie da qui.

Leggi AGENTS.md, PRODUCT.md e docs/procedure-disegno.md per intero: il tuo
metodo è la procedura A (§5), con le regole fisse del §4, il registro dei
disaccordi del §3 e il README del §7. Poi leggi le due skill per davvero,
non per sentito dire: i percorsi si leggono dal registro dei plugin, come
dice il §1 (oggi impeccable 4.7.1, taste 2.1.5; se la versione è un'altra,
scrivilo e guarda che cosa è cambiato). Di impeccable SKILL.md,
reference/critique.md, reference/audit.md, reference/operate.md e i tre
mode-*.md; di taste SKILL.md, references/app-screens.md per intero,
references/critique.md e references/tells.md. Se una skill fa una cosa in
modo diverso da come la procedura la descrive, vale la skill: annotalo nel
README come proposta di correzione della procedura.

Leggi anche docs/collaudo-b5b/README.md, la revisione dell'autore: le sue
note (le scelte delle preparazioni nel vuoto, i pulsanti larghi diversi, il
Carteggio discorsivo, il contorno blu sul titolo, i temi di Allenati al
computer) sono ipotesi da confermare o smentire con le skill, non verità.

Il bersaglio è il sito di main, servito da strumenti/serve.py su una porta
libera (non la 8620), mai aperto dal file (§2 punto 1). Le superfici, con la
modalità di impeccable (§4) e gli stati da nominare prima di misurare:
- la Home: H0, H1 (con risposte senza account), HA (con l'account); al
  telefono e al computer sopra la soglia della U, con i sei pannelli;
- Esame, con la vela spenta e accesa, e «Che cosa stai preparando?» aperto;
- Allenati; l'Allenamento consigliato (da Allenati e da «Allenati con 10
  domande»); Scegli tu con le cinque «Che cosa» e «Scegli gli argomenti»
  aperto; la ricerca per numero (trovato, non trovato, oscurato); i Segnali
  (preparazione, partita, risultato);
- il Carteggio; la Simulazione d'esame (preparazione, runner, consegna,
  confronto, giudizio, riepilogo); gli Esercizi consigliati; Scegli tu sulla
  carta (Tutti, Mai fatti, Da rivedere, con un filtro); «Che tecnica serve?»;
- le Statistiche senza account (H0, H1) e con l'account, con «Rifai»,
  «Allena» e «Prova N mai visti»;
- il runner dei quiz: prima e dopo una risposta giusta e una sbagliata, con
  una figura, «Avanti da solo», la simulazione con il timer e la consegna;
  il riepilogo con errori e senza; la revisione;
- il modulo unico «Accedi o crea un account» (dall'intestazione, dal
  riepilogo, dopo un 401); il Profilo e i suoi pannelli (Dati, Info,
  Data d'esame, Che cosa stai preparando?); le pagine legali.
Gli stati con l'account si fanno con il server degli account avviato in
locale su un database temporaneo e risposte sintetiche, come le schermate di
docs/collaudo-b5b/; nessun servizio remoto, nessun account vero.

Per ogni superficie, nell'ordine che l'autore ha chiesto:
1. impeccable. Il setup (impeccable context) una volta. Poi critique, con i
   due agenti separati come vuole reference/critique.md: A il giudizio, B il
   rilevatore e il browser; mai inline, mai con il banner DEGRADED se gli
   agenti ci sono. Poi audit sulle stesse superfici. Il rilevatore
   (detect) sull'indirizzo, a 375x812 e 1280x800. Raggruppa le superfici in
   un numero di critique che regga: una per sezione, con i suoi stati, non
   una per stato; scrivi quante e perché.
2. Poi taste: lint.mjs --app sul sorgente; inspect.mjs --app sull'indirizzo
   con --widths 1280,768,375, per ogni superficie raggiungibile da un
   indirizzo o da uno stato preparato; guarda ogni fotografia che produce,
   a ogni larghezza, prima di dire qualcosa; poi le sette domande del §2.7
   di app-screens.md, superficie per superficie.
3. Le misure dello schermo del progetto sono 375×812, 375×667 e 1280×800
   (§2 punto 6): che cosa sta nel primo schermo lo dicono le tue fotografie
   a quelle misure, non quelle di taste.
4. Il controllo dei dark pattern (§5 passo 4) su ogni schermata che chiede
   una scelta: l'invito a registrarsi, «Continua senza account», l'uscita,
   l'azzeramento, la cancellazione dell'account, la consegna della prova.
5. Per ogni difetto, lo standard con search.py di UI UX Pro Max (§5 passo
   5), una ricerca per esito; mai --persist, mai --design-system.

Il risultato, in docs/collaudo-p120/:
- README.md nella forma del §7 della procedura: bersaglio e commit, versioni
  delle skill, metodo del giudizio, punteggi (Nielsen per sezione, audit su
  20, FAIL e WARN di taste per larghezza), le fotografie scelte citate una
  per una, e la tabella del passo 6, una riga per difetto, con chi l'ha
  trovato (impeccable, taste o tutti e due: dillo), la regola nostra che lo
  copre già, lo standard, se contraddice una nostra regola, la gravità P0–P3
  e che cosa farne (correggere, diventa una regola, scartato);
- per ognuna delle note dell'autore di docs/collaudo-b5b/, che cosa ne dicono
  le due skill: confermata, smentita, o da decidere;
- le righe nuove proposte per il registro del §3, senza scriverle nella
  procedura: le porta la regia con il sì dell'autore;
- un elenco di decisioni per l'autore, ognuna con una domanda chiusa e due
  o tre risposte possibili, la tua per prima: la regia ne farà una pagina di
  revisione come quella di B-5b;
- che cosa non hai controllato.
Nel repo entrano solo il README e le fotografie che citi (PNG, al più una
cinquantina, le più utili); i file di lavoro delle skill restano in
.impeccable/, .taste-skill/ o in una cartella temporanea, fuori dal commit.

Nessun file di site/, tests/, del motore, di server/ o dei dati; nessuna
modifica a PRODUCT.md, DESIGN.md o docs/procedure-disegno.md; la versione
non si tocca; impeccable non deve scrivere DESIGN.md né iniettare script nei
file del sito (live-server stop --keep-inject, come dice critique.md). Prima
del commit guarda git status: se una skill ha scritto fuori da
docs/collaudo-p120/, rimettilo com'era e dillo. Il guardiano verde
(python3 strumenti/controlla.py). Le suite non servono se site/ e tests/
non cambiano: dillo. Voce in fondo a [Unreleased]; un commit per nome,
niente push. Resoconto nella forma di docs/prossime-sessioni.md.
```

### P-121 — Claude: l'analisi della struttura e della navigazione, per compiti

**Dove:** un worktree da `main` aggiornato, dopo la merge di P-120, in sola
lettura su `site/`, `tests/`, il motore, `server/` e i dati. Scrive soltanto in
`docs/collaudo-p121/` e in fondo a `[Unreleased]` del CHANGELOG. **Nasce da:**
la domanda dell'autore del 13 dicembre 2026: le skill di disegno possono dire
se i menu e la struttura del sito, cioè le scelte e la navigazione, sono facili
da usare? P-120 analizza una sezione alla volta, e vede la navigazione dentro
ogni pagina ma non il sito intero. **Aspetta:** P-120 fuso (riga 55).
**Sblocca:** il prompt della riga 54. Riga 56. Scritto il 13 dicembre 2026.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-121, l'analisi della struttura e della navigazione del sito, per
compiti e non per pagine. Non correggi niente: percorri, misuri, giudichi e
ordini. Le correzioni le fa la riga 54, con quello che l'autore accoglie.

Leggi AGENTS.md, PRODUCT.md, docs/procedure-disegno.md (le regole fisse del
§4, il registro del §3, il README del §7 valgono anche qui) e
docs/porte-progetto.md, soprattutto il §2 (il menu e gli alias), il §3 (il
modulo unico), il §4 e il §5 (le due porte), il §7.6 (i dodici compiti, con
i tocchi attesi e i ritorni) e il §10 (le decisioni, con chi le ha prese).
Leggi il §1 della specifica (le tre persone) e il §6 (la navigazione: che
cosa è deciso, e gli invarianti del §6.3). Poi leggi per intero il README di
docs/collaudo-p120/: non ripetere quello che P-120 ha già trovato, citalo.

Le skill, lette per davvero prima di usarle:
- impeccable (percorso dal registro dei plugin, §1 della procedura):
  SKILL.md, reference/critique.md, reference/operate.md, reference/shape.md;
  in particolare il carico cognitivo, i personaggi e le euristiche 3, 4, 6
  e 7 (controllo, coerenza, riconoscere invece di ricordare, efficienza);
- intent:organize, per l'organizzazione delle informazioni: le voci del
  menu, i nomi, come si raggruppano le funzioni, che cosa si trova dove;
- intent:journey, per i percorsi da un compito alla meta, con gli stati
  d'errore e i ritorni;
- taste solo per quello che dice sulla navigazione di una schermata d'app
  (references/app-screens.md: la regola 6 in testa al file, «Navigation
  recedes»; la domanda 7 del §2.7; il §3.2): come si
  vede il menu, non se il percorso ha senso.
Se una skill vuole fare una cosa che questo prompt vieta (scrivere file nel
sito, persistere un sistema di design, cambiare PRODUCT.md), non farla e
dillo.

Il bersaglio è il sito di main, servito da strumenti/serve.py su una porta
libera (non la 8620), guidato in un browser vero a 375×812 e a 1280×800.
Gli stati con l'account con il server degli account in locale su un database
temporaneo e risposte sintetiche; nessun servizio remoto, nessun account vero.

1. I compiti. I dodici del §7.6 di porte-progetto.md, più le porte
   secondarie dello stesso paragrafo (Rifai e Allena dalle Statistiche, i
   segnalibri, la ricerca per numero), più questi, che chi studia ha
   davvero e il progetto non elenca:
   - rifare gli errori di ieri;
   - capire che cosa manca prima dell'esame;
   - riprendere una prova di carteggio interrotta, con l'account;
   - cambiare «che cosa stai preparando?» e la data d'esame;
   - scaricare i progressi; uscire dall'account;
   - tornare alla Home da un runner a metà;
   - arrivare da un link vecchio (/app, /?sezione=progressi, un segmento di
     ieri) e capire dove si è.
   Ognuno nei tre stati della Home dove ha senso (H0, H1, HA), percorso dalla
   Home, con i tocchi veri, le scelte presenti a ogni passo (quante, e se si
   distinguono), le parole che il percorso chiede di capire, dove si esita,
   il ritorno, e se il risultato è quello promesso. Confronta i tocchi con
   quelli attesi del §7.6: una differenza è un dato, non un errore tuo.
2. Le persone. Per ogni compito, le tre persone della specifica (chi comincia
   da zero, chi è in formazione, chi ripassa sotto esame) più i personaggi di
   impeccable che critique.md sceglie per un'app di questo tipo. Scrivi che
   cosa si rompe per ciascuno, con l'elemento esatto, come chiede
   critique.md: non descrizioni generiche delle persone.
3. Il giudizio con impeccable. critique con i due agenti separati, A e B,
   come vuole reference/critique.md, con il bersaglio «la navigazione del
   sito»: A percorre i compiti e giudica struttura, nomi, scelte e
   orientamento; B il rilevatore e il browser sulle schermate dove i percorsi
   passano. Nessun banner DEGRADED se gli agenti ci sono.
4. L'organizzazione con intent:organize: il menu a cinque voci e l'avatar,
   le due porte di Allenati e del Carteggio, dove stanno le funzioni minori
   (ricerca, segnalibri, Segnali, «Che tecnica serve?», Profilo, Dati, Info),
   i nomi delle cose (Esame, Allenamento consigliato, Scegli tu, Esercizi
   consigliati, Statistiche), le parole ripetute con due significati, e gli
   alias degli indirizzi di ieri.
5. I percorsi con intent:journey: per i compiti più importanti (01, 02, 05,
   11, 12, rifare gli errori, capire che cosa manca) la mappa del percorso
   con gli stati d'errore, i vicoli ciechi e le uscite.
6. Il controllo dei dark pattern sui percorsi che chiedono una scelta
   (registrarsi, continuare senza account, uscire, azzerare, consegnare),
   come nel §5 passo 4 della procedura.

Il risultato, in docs/collaudo-p121/:
- README.md nella forma del §7 della procedura, con in più una tabella per
  compito: stato, persona, tocchi attesi e veri, scelte per passo, parole
  difficili, dove si esita, ritorno, esito;
- la tabella dei difetti del §5 passo 6, una riga per difetto, con chi l'ha
  trovato (impeccable, organize, journey, la tua misura), la regola o la
  decisione nostra che lo copre o lo contraddice — una decisione dell'autore
  del §10 di porte-progetto.md si cita, non si ribalta: se la critichi,
  scrivi perché e lasciala all'autore —, la gravità P0–P3 e che cosa farne;
- che cosa conferma, smentisce o aggiunge rispetto a docs/collaudo-p120/;
- le decisioni per l'autore, ognuna con una domanda chiusa e due o tre
  risposte, la tua per prima: la regia ne farà una pagina di revisione;
- le fotografie che citi (PNG, al più una quarantina);
- che cosa non hai controllato, a cominciare dalle persone vere (riga 18).

Nessun file di site/, tests/, del motore, di server/ o dei dati; nessuna
modifica a PRODUCT.md, DESIGN.md, docs/procedure-disegno.md o
docs/porte-progetto.md; la versione non si tocca; impeccable non scrive
DESIGN.md né inietta script nei file del sito. Prima del commit guarda git
status: se una skill ha scritto fuori da docs/collaudo-p121/, rimettilo
com'era e dillo. Il guardiano verde (python3 strumenti/controlla.py). Voce
in fondo a [Unreleased]; un commit per nome, niente push. Resoconto nella
forma di docs/prossime-sessioni.md.
```

### P-122 — Claude: le Statistiche dicono i cinque stati di ogni riga

**Dove:** un worktree da `main` aggiornato. Ha la penna di `site/index.html`, di
`site/engine.js` e di `docs/specifica.md` per questa correzione sola. **Nasce
da:** il P0 di P-120 (`docs/collaudo-p120/README.md`), riprodotto dalla regia
con il motore vero, e la decisione 2 dell'autore del 13 dicembre 2026: prima
di tutto e da sola, con un controllo che lo veda e un rilascio PATCH.
**Aspetta:** niente. **Sblocca:** il rilascio v0.37.1, poi la riga 54. Riga 57.
Scritto il 13 dicembre 2026.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-122: nelle Statistiche le barre e le legende dei cinque stati di
ogni tema e di ogni voce mostrano i numeri di tutta la banca. Lo correggi,
ma prima scrivi il controllo che lo vede. Non tocchi altro: le altre
correzioni delle analisi sono della riga 54.

Leggi AGENTS.md, il §4.1 e il §4.3 della specifica, R-MAPPA-14…18 e
R-STATI-06 nel §9, e in docs/collaudo-p120/README.md il difetto delle
Statistiche e «Le decisioni dell'autore».

Il difetto, come l'ha riprodotto la regia: mappaProgressi() in
site/index.html (intorno alla riga 4413) passa a E.contaStati() il filtro di
ogni riga di E.quadro(), che porta tema e voce al singolare
({kind, tema}, {kind, tema, voce}, {kind, voce}). contaStati() in
site/engine.js legge soltanto temi e voci al plurale, quindi ignora il
filtro e conta tutta la banca della kind: Navigazione ha 322 quesiti e i
suoi cinque stati sommano 1472. coda() invece accetta tutti e due, e il
commento di contaStati() dice «come in coda()», che oggi è falso. Riproducilo
tu prima di fare altro, con il motore vero e la banca vera, e scrivi i
numeri.

Perché nessun controllo l'ha visto: il banco della mappa
(tests/mappa_progressi.mjs) e R-MAPPA-18 confrontano gli stati della pagina
con una contaStati() chiamata con lo stesso filtro, cioè con lo stesso
errore. È lo strumento che rassicura di cui parla AGENTS.md.

1. Prima il rosso. Un controllo che non usi lo stesso oracolo: per ogni riga
   della mappa, e per ogni voce sotto un tema, la somma dei cinque stati è
   uguale ai quesiti della riga (n di quadro()), e i tre stati di
   classifica() si ottengono dai cinque (STATI_IN_TRE) riga per riga. Mettilo
   nel banco della mappa, sulla pagina vera e sulla pagina di riferimento
   «porte»; e nel motore un test che contaStati() con tema e voce al
   singolare restringe come coda(). Fallo girare sulla pagina di oggi e
   scrivi il rosso che dà, con i numeri, prima di correggere.
2. La correzione. Due strade: contaStati() accetta anche tema e voce al
   singolare, come coda() (additiva, e il commento torna vero), oppure il
   raccordo traduce il filtro. Prima di scegliere elenca i chiamanti di
   contaStati() in site/, server/ e tests/ e di' che cosa cambia per
   ciascuno; poi scegli e scrivi perché. «Chi disegna non ricalcola»: se la
   regola sta nel motore, sta lì una volta sola.
3. Prova al contrario: rimetti il difetto, a mano, e il controllo nuovo è
   rosso per il suo motivo; e una rottura nuova della pagina di riferimento
   della mappa, «gli stati di ogni riga con il filtro ignorato», rossa nel
   controllo nuovo. Togli a mano la difesa nuova e la rottura passa verde:
   dillo.
4. Guarda, non leggere: le Statistiche con l'account, a 375 e a 1280 px,
   prima e dopo, con un tema aperto. Le barre di temi diversi devono essere
   diverse, e la somma della legenda di Navigazione deve fare 322 nella banca
   base. Schermate in docs/collaudo-p122/ con un README breve.
5. La specifica: R-MAPPA-18 dice il controllo nuovo e perché il vecchio non
   bastava; voce nel registro.

Suite intera prima del commit: motore, server (anche con la LTS pari, come
dice AGENTS.md, se tocchi il motore), dati, interfaccia (con la 8620 guardata
libera per 90 s), specifica, guardiano. Voce in fondo a [Unreleased] del
CHANGELOG che dice il perché e i numeri. Un commit, per nome. Niente numero
di versione, niente tag, niente push: il rilascio v0.37.1 lo fa la regia
dopo la merge.

Resoconto: che cosa era rotto (con i numeri), il controllo nuovo e il rosso
che dava, la strada scelta e i chiamanti, le prove al contrario, le
schermate, le suite con i numeri, che cosa resta fuori.
```

### P-123 — Claude: C-1, il Carteggio e la prova interrotta

**Dove:** un worktree da `main` aggiornato. Ha la penna di `site/index.html`, di
`docs/specifica.md` e, per il solo testo dell'assunzione, di `site/engine.js`.
**Nasce da:** le due analisi del 13 dicembre 2026 (`docs/collaudo-p120/`,
`docs/collaudo-p121/`) e le decisioni dell'autore dello stesso giorno, scritte
in fondo ai due README. **Aspetta:** la riga 57 rilasciata (v0.37.1, fatto).
**Sblocca:** C-2. Riga 54, la prima delle sei sessioni. Scritto il 13 dicembre
2026.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-123, la prima delle sei correzioni della riga 54: il Carteggio e
la prova di carteggio interrotta. Non tocchi le altre superfici: il runner
dei quiz ed Esame sono di C-2, la barra e il sistema visivo di C-3, Allenati
e le preparazioni dei quiz di C-4, la Home (salvo la striscia del punto 2) e
le Statistiche di C-5, l'account e i legali di C-6.

Leggi AGENTS.md; nella specifica il §7.3, il §7.6, il §9.11 (R-BOZZA-*) e
R-UX-03, R-FLU-24, R-SEL-12, R-SEL-17; in docs/porte-progetto.md il §5;
in docs/collaudo-p121/README.md i difetti 1, 2 e 8, la decisione 1 del §13 e
«Le decisioni dell'autore»; in docs/collaudo-p120/README.md i difetti 6, 7,
16, 30, 32 e 33, la nota 3 del §7, e «Le decisioni dell'autore» con la nota
della decisione 6, che vale anche qui.

Che cosa correggi:

1. Il vicolo cieco (P-121 n. 1). Con una prova di carteggio in corso — una
   bozza nella copia dell'account —, la porta «Simulazione d'esame» e la sua
   preparazione dicono che c'è una prova in corso e offrono «Riprendi la
   prova» al posto di «Inizia la prova», con lo scarto accanto, secondario.
   L'avviso che oggi dice «Riprendi il confronto o scarta il lavoro» senza
   pulsanti porta le sue due azioni, se resta. Dal runner, «Torna al
   Carteggio» torna al Carteggio e non alla preparazione.
2. `/` apre la Home (P-121 n. 2, decisione 1). offriBozze() non chiama più
   mostraVista('cart') e non scorre: il sito apre dove si è chiesto. La
   proposta di riprendere sta in una striscia «Riprendi la prova» in testa
   alla Home e sulla porta «Simulazione d'esame», nel primo schermo a
   375×812; dopo una ricarica il lavoro si propone e non si riapre da solo
   (§7.6). Questa striscia è l'unica cosa della Home che tocchi.
3. Le parole della bozza (P-121 n. 8). Un nome solo per il lavoro in corso, e
   nessun «Valutazione in corso» o «Riprendi il confronto» per una prova non
   consegnata; una data detta come una persona la dice, non
   «2026-12-09T10:27».
4. Il runner della carta (P-120 n. 6): all'apertura di un esercizio il fuoco
   va sul suo titolo, non sul campo, così al telefono la tastiera non si apre
   da sola.
5. La fine della prova (P-120 n. 7): l'esito («Superata · 3 su 4», o non
   superata, o da giudicare) è la cosa più grande; il plurale giusto
   («1 risultato scritto»).
6. Meno discorsivo (P-120 n. 16, nota 3 dell'autore): le condizioni della
   prova una volta nella sua preparazione, l'avviso senza account una volta
   (R-RIF-21), l'introduzione una volta in «Che tecnica serve?». «Q-CART4» non
   compare in schermata: il testo dell'assunzione in PROVA_CARTEGGIO diventa
   una frase per chi studia, del tipo «La composizione della prova è
   un'assunzione: chiedi alla tua scuola». È testo del motore: elenca prima i
   test che lo leggono (R-SEL-12, R-SEL-17, il banco del Carteggio, che lo
   ritorna con un valore suo) e di' che cosa cambia per ciascuno.
7. La nota della decisione 6 di P-120: il sito non si costruisce sul
   carteggio come prima prova, anche per chi fa l'esame entro le 12 miglia.
   Nei testi del Carteggio nessuna frase lo presenta come la prova che viene
   prima o che decide il resto («la prima prova», «eliminatoria»,
   «propedeutico»); il fatto resta, detto una volta e senza enfasi, in «Com'è
   fatto l'esame», che è di C-2: lì non lo tocchi. Il carteggio entro 12
   miglia (carteggio_e12.json, Q-AMBITO) resta fuori dalla pagina.
8. Le rifiniture (P-120 n. 30, 32, 33): «Che tecnica serve?» senza schede
   dentro una scheda; nel confronto la risposta ministeriale neutra prima del
   giudizio, e «Il risultato coincide» con lo spazio di un bersaglio vero;
   nessuna parola spezzata a metà (break-word al posto di anywhere).

Che cosa resta: «Sei tu a giudicare» prima di «Prepara la simulazione»
(R-UX-03), «Prepara la simulazione» unica azione piena del Carteggio
(R-RIF-19, R-RIF-20), la bozza che regge una ricarica e non si cancella senza
una scelta (R-BOZZA-06), la lista annunciata che è quella che parte
(R-SEL-17), il giudizio di chi studia.

Come: prima i controlli, rossi sulla pagina di oggi, con i numeri del rosso
scritti; poi la pagina; poi le prove al contrario. Almeno: dal runner con del
testo, «Torna al Carteggio» porta al Carteggio e lì, e nella preparazione
della simulazione, un'azione di ripresa è nel primo schermo; con una bozza,
`/` resta `/` e mostra la Home con la striscia; nessun «Q-CART4» nel testo
che si vede; il fuoco all'apertura di un esercizio non è su un campo. Le
pagine di riferimento del client e del Carteggio imparano quello che la
pagina vera fa, con una rottura per ogni controllo nuovo, rossa per il suo
motivo. I requisiti nuovi nella specifica, con il loro controllo, e il §7.3
e il §7.6 che dicono la pagina com'è.

Guarda, non leggere: Carteggio, preparazione della simulazione, runner della
carta, confronto, fine della prova, «Che tecnica serve?», e la Home con la
striscia, a 375×812 e a 1280×800, prima e dopo, senza account e con un
account di prova sul server degli account in locale con una bozza aperta.
Schermate in docs/collaudo-c1/ con un README breve che le cita e dice che
cosa l'autore deve guardare.

Suite intera prima del commit: motore (anche con la LTS pari se tocchi il
motore, come dice AGENTS.md; se non è sul disco dillo), server, dati,
interfaccia (con la 8620 guardata libera per 90 s), specifica, guardiano.
Voce in fondo a [Unreleased] del CHANGELOG che dice il perché e i numeri. Un
commit, per nome. Niente numero di versione, niente tag, niente push.

Resoconto: che cosa era rotto e come l'hai riprodotto, i controlli nuovi e il
rosso che davano, le scelte che hai preso e perché, le prove al contrario,
le schermate, le suite con i numeri, che cosa resta a C-2…C-6 o all'autore.
```

### P-124 — Claude: C-2, il runner dei quiz, il riepilogo ed Esame

**Dove:** un worktree da `main` aggiornato. Ha la penna di `site/index.html` e
di `docs/specifica.md`. **Nasce da:** le due analisi del 13 dicembre 2026
(`docs/collaudo-p120/`, `docs/collaudo-p121/`) e le decisioni dell'autore
dello stesso giorno, scritte in fondo ai due README. **Aspetta:** C-1 fusa
(P-123, 14 dicembre 2026, fatto). **Sblocca:** C-3, e la proposta di
rilascio dopo C-2. Riga 54, la seconda delle sei sessioni. Scritto il 14
dicembre 2026.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-124, la seconda delle sei correzioni della riga 54: il runner dei
quiz, il suo riepilogo ed Esame. Non tocchi le altre superfici: il Carteggio
e la prova interrotta sono di C-1 (fusa: la sua striscia e le sue porte
restano come sono), la barra, i colori e il sistema visivo di C-3, Allenati
e le preparazioni dei quiz di C-4, la Home e le Statistiche di C-5,
l'account e i legali di C-6. Il runner della carta non è tuo.

Leggi AGENTS.md; nella specifica il §7.5, il §7.9, R-RIF-17, R-RIF-18,
R-RIF-19, R-RIF-20, R-RIF-21, R-RIF-31, R-RIF-32, R-UX-06, R-FLU-01,
R-ESAME-01; in docs/porte-progetto.md il §6 e le decisioni 8, 15, 19 e 20 del
§10.2; in docs/collaudo-p120/README.md i difetti 3, 4, 25, 26, 27, 28 e 34 e
«Le decisioni dell'autore» con la nota della decisione 6; in
docs/collaudo-p121/README.md i difetti 5 e 19 e «Le decisioni dell'autore»;
in docs/collaudo-c1/README.md «Che cosa resta a te».

La nota della decisione 6 di P-120 vale anche qui, ed è la parte più
delicata: il sito non si costruisce sul carteggio come prima prova, anche per
chi fa l'esame entro le 12 miglia. Dove Esame elenca le parti dell'esame
l'ordine è quiz base, vela, carteggio, e nessuna frase presenta il carteggio
come la prova che viene prima o che decide il resto («la prima prova»,
«eliminatoria», «propedeutico»).

Che cosa correggi:

1. Dopo una risposta sbagliata, al telefono (P-120 n. 3, decisione 3). A
   375×812, con un quesito lungo, nel primo schermo stanno la risposta
   scelta e quella corretta; verdetto e richiesta del tag vengono sotto, non
   sopra. «Avanti» resta raggiungibile (R-RIF-17) e la figura resta in vista
   prima di rispondere (R-RIF-18). R-RIF-17 prende la parte nuova: dopo un
   errore le due risposte, scelta e corretta, nel primo schermo.
2. Esame con la vela accesa (P-120 n. 4). A 375×667 «Inizia la prova» sta nel
   primo schermo anche con il selettore acceso; R-RIF-20 misura Esame nei due
   stati del selettore.
3. La riga del carteggio in Esame (decisione 3 di P-121, difetto 5). Sale
   sopra «Inizia la prova», nel primo schermo, e porta alla Simulazione
   d'esame del Carteggio, senza dire che il carteggio viene prima: per
   esempio «La prova di carteggio si simula nel Carteggio →». «Esame» resta
   il nome della sezione (decisioni 8, 15 e 20 del §10.2: si citano, non si
   ribaltano). Le altre righe di Esame e «Com'è fatto l'esame» elencano le
   parti nell'ordine quiz base, vela, carteggio, ognuna detta una volta e
   senza enfasi; il fatto che all'esame il carteggio sia la prima prova, se
   resta, sta una volta sola nell'approfondimento. Il carteggio entro 12
   miglia (carteggio_e12.json, Q-AMBITO) resta fuori dalla pagina.
4. Il selettore della vela e l'avviso (P-120 n. 28). Il selettore si legge
   come un interruttore: un segno che dice acceso o spento, non il solo
   colore (role="switch" c'è già). Con l'account l'avviso accanto a «Inizia la
   prova» non deve sparire con il suo contenitore lasciando un vuoto o un
   testo che non vale più: il difetto è dedotto dal codice e non provato,
   quindi prima riproducilo e dillo. Via «propedeutico» e «le prove
   pertinenti qui sotto».
5. Il runner al computer (P-120 n. 25). A 1280×800 non è un modulo stirato:
   le risposte in una colonna leggibile, «Avanti» largo quanto serve, una
   larghezza massima per testo e risposte (D-19).
6. Il riepilogo dei quiz (P-120 n. 26). Il titolo dice com'è andata:
   «Attività conclusa» quando si è finito, «Attività interrotta» solo quando
   si è fermato prima; le uscite sono tre al più, con una sola piena. Le frasi
   restano quelle ammesse (R-UX-06) e la riprova quella di R-FLU-10.
7. La simulazione dei quiz (P-120 n. 27). Il tempo prende il colore d'avviso
   solo sotto i cinque minuti, come dice il §7.5; la conferma della consegna
   dice quante domande sono senza risposta e che con domande mancanti la
   prova non è superata.
8. Il seguito della simulazione (P-121 n. 19). Il risultato offre, oltre al
   ritorno all'origine vera (§7.6 del progetto delle porte, che resta), una
   riga di seguito che riguarda l'esame, come «Rifai la simulazione». Non
   «la prima prova è il carteggio»: lo esclude la nota della decisione 6.
9. Le etichette rimaste (P-120 n. 34): «Torna ad Allenati · Carteggio» dalla
   preparazione delle tecniche diventa il ritorno al Carteggio, dove ora sta;
   in Esame «Non hai concluso simulazioni in questa pagina» non compare con
   l'account, dove le simulazioni stanno nell'account.

Che cosa resta: nessuna correzione durante la simulazione e la scelta che si
cambia fino ad «Avanti» (R-RIF-31); «Avanti da solo» com'è (R-RIF-32);
l'avviso «senza account» una volta, accanto a «Inizia» (R-RIF-21); una sola
azione piena per superficie (R-RIF-19); il selettore che parte da
velaDiPartenza() e non scrive le scelte (R-ESAME-01); il ritorno all'origine
vera; i numeri del riepilogo dal raccordo (R-FLU-01).

Come: prima i controlli, rossi sulla pagina di oggi, con i numeri del rosso
scritti; poi la pagina; poi le prove al contrario. Almeno: dopo un errore a
375×812, con il quesito più lungo della banca, scelta e corretta nel primo
schermo; Esame a 375×667 con la vela accesa, «Inizia la prova» nel primo
schermo e la riga del carteggio sopra; nel testo che si vede di Esame
nessuna delle parole della nota 6 e l'ordine quiz, vela, carteggio; il
runner a 1280×800 con una larghezza massima; il titolo del riepilogo che
segue come si è finito; il tempo della simulazione non in avviso sopra i
cinque minuti. Le pagine di riferimento imparano quello che la pagina vera
fa, con una rottura per ogni controllo nuovo, rossa per il suo motivo. I
requisiti nuovi o cambiati nella specifica, con il loro controllo, e il §7.5
e il §7.9 che dicono la pagina com'è.

Guarda, non leggere: Esame (vela spenta e accesa), runner dei quiz prima e
dopo una risposta giusta e una sbagliata, simulazione con il tempo e la
conferma della consegna, riepilogo di un allenamento finito e di uno
interrotto, risultato di una simulazione, a 375×812, 375×667 e 1280×800,
prima e dopo, senza account e con un account di prova sul server degli
account in locale. Schermate in docs/collaudo-c2/ con un README breve che le
cita e dice che cosa l'autore deve guardare.

Suite intera prima del commit: motore (anche con la LTS pari se tocchi il
motore, come dice AGENTS.md; se non è sul disco dillo), server, dati,
interfaccia (con la 8620 guardata libera per 90 s), specifica, guardiano.
Voce in fondo a [Unreleased] del CHANGELOG che dice il perché e i numeri. Un
commit, per nome. Niente numero di versione, niente tag, niente push.

Resoconto: che cosa era rotto e come l'hai riprodotto, i controlli nuovi e il
rosso che davano, le scelte che hai preso e perché, le prove al contrario,
le schermate, le suite con i numeri, che cosa resta a C-3…C-6 o all'autore.
```

### P-125 — Claude: C-3, il sistema visivo

**Dove:** un worktree da `main` aggiornato. Ha la penna di `site/index.html`, di
`docs/specifica.md` e, per la riga del §2.3, di `docs/porte-progetto.md`.
**Nasce da:** le due analisi del 13 dicembre 2026 (`docs/collaudo-p120/`,
`docs/collaudo-p121/`) e le decisioni dell'autore dello stesso giorno, scritte in
fondo ai due README; più quello che C-2 ha lasciato al sistema visivo
(`docs/collaudo-c2/README.md`). **Aspetta:** C-2 fusa (P-124, 14 dicembre 2026,
fatto). **Sblocca:** C-4. Riga 54, la terza delle sei sessioni. Scritto il 14
dicembre 2026.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-125, la terza delle sei correzioni della riga 54: il sistema
visivo, cioè quello che vale per tutte le superfici. Non ridisegni le
superfici: il Carteggio è di C-1 e il runner dei quiz, il riepilogo ed Esame
di C-2 (fuse: restano come sono, salvo i due punti di layout che C-2 ti ha
lasciato, qui sotto), Allenati e le preparazioni di C-4, la Home e le
Statistiche di C-5, l'account, il Profilo e i legali di C-6. Se una
correzione del sistema cambia una di quelle superfici, cambiala quanto basta
e dillo nel resoconto; non risolvere i loro difetti.

Leggi AGENTS.md; nella specifica il §5.2, il §6.2, il §6.3, R-NAV-03,
R-NAV-08, R-ARCH-12, R-RIF-06, R-RIF-07, R-RIF-09, R-RIF-23…R-RIF-30;
in docs/porte-progetto.md il §2.3; in docs/procedure-disegno.md il registro
dei disaccordi; in docs/collaudo-p120/README.md i difetti 2, 11, 35, 36 e 39
e le decisioni 4 e 8; in docs/collaudo-p121/README.md i difetti 11, 15, 17 e
20 e le decisioni 9 e 10; in docs/collaudo-c2/README.md «Che cosa resta a
te».

Che cosa correggi:

1. 768 px (P-120 n. 2, decisione 4). A 768 px l'intestazione sborda di
   49 px su ogni superficie, `#conto-etichetta` 36 px oltre il bordo e
   «Accedi» tagliato. Si corregge, e 768 entra fra le larghezze che i
   controlli misurano: T-07 (R-RIF-09) misura 1280, 768, 640, 375 e 320.
   Prima misura quante superfici sbordano a 768 e dillo; le altre misure di
   T-12 e T-13 a 768 le decidi tu, con il perché.
2. La voce attiva della barra (P-121 n. 11, decisione 9). In colore pieno,
   le altre più chiare, e la barretta resta. Oggi attiva e altre sono a 1,04:1
   fra loro e tutte a peso 700. Il contrasto delle voci non attive resta
   almeno 4,5:1 sul fondo (R-RIF-11), e la barra resta di cinque parole
   intere, larghe quanto la parola (R-NAV-03, decisione 17).
3. Il fuoco sui titoli (P-120 n. 11). I titoli che ricevono il fuoco da
   script (`tabindex="-1"`) mostrano il contorno del browser, a gradino e
   largo tutta la riga. Via il contorno sui soli titoli; il fuoco resta,
   per il lettore di schermo, e quello dei controlli non cambia (R-RIF-06,
   R-RIF-07, T-05).
4. Ombre e sfocature (P-120 n. 39, decisione 8). Un'ombra sola, per le
   finestre sopra la pagina; nessuna sfocatura; nessun pulsante con effetto.
   Conta prima quante ombre, sfocature ed effetti ci sono, poi togli; la
   riga «da decidere» del registro dei disaccordi in
   docs/procedure-disegno.md si chiude con la decisione.
5. «Accedi» e la sua icona (P-121 n. 17). Senza account porta l'icona di
   Info (ⓘ), che dice «informazioni» e apre il modulo; con l'account
   l'icona sparisce. Una sagoma di persona in tutti e due gli stati, o
   nessuna icona: scegli e dillo. Il pallino ambra dei guasti resta
   sull'avatar (R-STA-05).
6. Le emoji (P-120 n. 35): ⚠ nelle note e ✓ nella miniatura della Home
   diventano segni disegnati o parole, senza cambiare che cosa dicono.
7. Il CSS morto (P-120 n. 36): le regole con sette e quattro colonne per
   una barra di cinque voci, e quello che trovi accanto senza un elemento
   che lo usi. Elenca che cosa togli.
8. Un indirizzo che il sito non ha (P-121 n. 15, decisione 10). Prima
   verifica se statichost.eu permette una pagina d'errore nostra: la sua
   documentazione, letta, con la data e il collegamento nel resoconto; non
   dedurlo. Se sì, `site/404.html`: una pagina con la barra o almeno il
   marchio, «Vai alla Home», meta viewport, indirizzi puliti (R-ARCH-05),
   nessuna risorsa da altri host. `strumenti/serve.py` la serve come la
   servirebbe l'host, e R-ARCH-12 lo pretende. Due cose da dire, non da
   scoprire dopo: che cosa cambia su .pages.dev, dove oggi un indirizzo che
   non c'è risponde 200 con la Home perché site/ non ha un 404.html; e che
   la pagina in produzione si vede solo dopo il rilascio, quindi la verifica
   vera è della regia. Se statichost.eu non lo permette, non fare niente
   nella pagina e dillo.
9. La specifica che dice due cose (P-121 n. 20). R-NAV-08 dice «/allenati è
   404»; la riga del §2.3 di docs/porte-progetto.md dice «Home, Questa
   destinazione non è disponibile…». La riga del §2.3 descrive
   navigazioneSito(), non l'host: correggila perché lo dica, e se fai il
   punto 8 R-NAV-08 dice che cosa si vede.
10. Quello che C-2 ti ha lasciato (docs/collaudo-c2/README.md): al computer
    «Inizia la prova» di Esame è largo tutta la colonna; nel runner dei quiz
    a 1280 il titolo sta a sinistra mentre domanda e risposte sono centrate.
    E una cosa che la regia ha visto nelle schermate: nel risultato di una
    simulazione, a 375×812, le uscite stanno sotto il primo schermo. Per
    ognuna di' se è del sistema (un pulsante pieno al computer è largo
    quanto la parola, una colonna ha un allineamento solo) e correggila lì,
    oppure se è della superficie, e allora lasciala e scrivi a chi va.

Che cosa resta: la scala di corpi, spazi, pesi e colori (R-RIF-23…R-RIF-30,
SCALA_CSS) — se una correzione la tocca, cambia il contratto con il suo
perché, non la pagina da sola; una sola azione piena per superficie
(R-RIF-19); il primo schermo (R-RIF-20) e i quattro bersagli (R-RIF-22); la
Home al computer a pannelli com'è (T-15); le parole della barra; nessuna
dipendenza e nessun build step.

Come: prima i controlli, rossi sulla pagina di oggi, con i numeri del rosso
scritti; poi la pagina; poi le prove al contrario. Almeno: lo sbordo a 768
su ogni superficie che T-07 visita; la voce attiva distinta da colore e peso
oltre la barretta, con il contrasto misurato; nessun contorno a gradino sui
titoli con tabindex="-1" e il fuoco ancora lì; ombre e sfocature contate nei
valori calcolati; nessuna emoji nel testo che si vede; e, se c'è, la pagina
404 servita da serve.py con il suo codice. Le pagine di riferimento imparano
quello che la pagina vera fa, con una rottura per ogni controllo nuovo, rossa
per il suo motivo. I requisiti nuovi o cambiati nella specifica, con il loro
controllo.

Guarda, non leggere: la barra con ogni voce attiva, l'intestazione e una
superficie per sezione a 768, il fuoco su un titolo dopo un cambio di
sezione, una finestra sopra la pagina con la sua ombra, «Accedi» e
«Account», e la 404 se c'è, a 375×812, 768×1024 e 1280×800, prima e dopo,
senza account e con un account di prova sul server degli account in locale.
Schermate in docs/collaudo-c3/ con un README breve che le cita e dice che
cosa l'autore deve guardare.

Suite intera prima del commit: motore (anche con la LTS pari se tocchi il
motore, come dice AGENTS.md; se non è sul disco dillo), server, dati,
interfaccia (con la 8620 guardata libera per 90 s), specifica, guardiano.
Voce in fondo a [Unreleased] del CHANGELOG che dice il perché e i numeri. Un
commit, per nome. Niente numero di versione, niente tag, niente push.

Resoconto: che cosa era rotto e come l'hai riprodotto, i controlli nuovi e il
rosso che davano, le scelte che hai preso e perché (l'icona di «Accedi», le
larghezze a 768, la 404), le prove al contrario, le schermate, le suite con i
numeri, che cosa resta a C-4…C-6 o all'autore.
```

### P-126 — Claude: C-4, Allenati e le preparazioni

**Dove:** un worktree da `main` aggiornato. Ha la penna di `site/index.html`, di
`docs/specifica.md` e, per le righe che descrivono titoli, porte e ritorni, di
`docs/porte-progetto.md`.
**Nasce da:** le due analisi del 13 dicembre 2026 (`docs/collaudo-p120/`,
`docs/collaudo-p121/`) e le decisioni dell'autore dello stesso giorno, scritte in
fondo ai due README; dalla revisione di B-5b (`docs/collaudo-b5b/README.md`); e
da quello che C-3 ha lasciato ad Allenati (`docs/collaudo-c3/README.md`).
**Aspetta:** C-3 fusa (P-125, 14 dicembre 2026, fatto). **Sblocca:** C-5. Riga
54, la quarta delle sei sessioni. Scritto il 14 dicembre 2026.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-126, la quarta delle sei correzioni della riga 54: Allenati e le
preparazioni — dei quiz, della carta, di «Che tecnica serve?» e dei
Segnali. Non ridisegni le altre superfici: il Carteggio come sezione è di
C-1, il runner dei quiz, il riepilogo ed Esame di C-2, il sistema visivo di
C-3 (fuse: restano come sono), la Home e le Statistiche di C-5, l'account,
il Profilo e i legali di C-6. Tre decisioni di questa sessione toccano
quelle superfici — il titolo della selezione nel runner, nel riepilogo e
nella revisione; «Termina» nei runner della carta e dei Segnali; il nome
«Allenamento consigliato» nella Home —: cambiale quanto basta e dillo nel
resoconto, senza risolvere i loro altri difetti.

La selezione non cambia. Le liste vengono dai raccordi del §7.2 di
docs/porte-progetto.md (preparaAllenati, avviaAllenati, preparaScelta,
avviaScelta, preparaCarteggio, avviaCarteggio) e dal motore; numeri, liste
e mode delle righe restano quelli di oggi, e i controlli che li tengono
(R-PORTE-01…05, R-NAV-04, R-NAV-05, R-NAV-11, R-SEL-17, R-MAPPA-15,
R-MAPPA-18) restano verdi senza toccarne la soglia. Cambia come la pagina li
presenta.

Leggi AGENTS.md; nella specifica il §5.2, il §5.3, il §5.4, il §7.2, il
§7.3, il §7.7, R-RIF-12, R-RIF-19…R-RIF-22, R-PORTE-01…05, R-ACC-88,
R-NAV-08, R-NAV-14; in docs/porte-progetto.md il §4, il §5, il §7.2 e il
§7.6; in docs/collaudo-p120/README.md i difetti 5, 13, 14, 17, 18 e 19, le
note 1, 2 e 5 e la decisione 1; in docs/collaudo-p121/README.md i difetti
3, 6, 7, 13 e 14 e le decisioni 4, 5, 7 e 8; in docs/collaudo-b5b/README.md
il punto su «Prova N mai visti»; in docs/collaudo-c3/README.md «Da
guardare, per l'autore».

Che cosa correggi:

1. Le scelte in vista (P-120 n. 5, nota 1, decisione 1). Al telefono, sotto
   l'avvio delle preparazioni c'è una striscia bianca e le scelte stanno
   fuori dal primo schermo: è `#prep-testa{min-height:calc(100svh - …)}`,
   messo per stare nei quattro bersagli di R-RIF-22. L'autore ha deciso: le
   scelte in vista subito sotto l'avvio, e nelle preparazioni R-RIF-22 conta
   soltanto l'avvio e il ritorno. Prima cambia il controllo (R-RIF-22 nella
   specifica e T-12:scelte nel banco), con la riga di B-5b nella specifica
   riscritta; poi la pagina. Vale per tutte le preparazioni: Allenamento
   consigliato, Scegli tu, la Simulazione d'esame e Scegli tu sulla carta,
   «Che tecnica serve?», i Segnali. La revisione di B-5b proponeva un
   riquadro che si apre col tocco: la decisione lo sostituisce.
2. Il titolo dice che cosa si studia (P-121 n. 3, decisione 4). Toccato
   «Meteorologia», la preparazione si intitola «Scegli tu», e così il
   runner, il riepilogo e la revisione: la parola «Meteorologia» non c'è.
   Il titolo è la selezione, presa dalla stessa configurazione che apre la
   lista («Meteorologia · 20 domande», «Da rifare · Navigazione», «Domande
   segnate»…), con «Scegli tu» piccolo sopra; lo stesso nel runner, nel
   riepilogo e nella revisione. Dalle Statistiche il titolo resta la
   selezione con l'origine («da Statistiche»), e sparisce appena il filtro
   cambia come oggi (R-PORTE-03). Scrivi le forme per ogni «Che cosa» e per
   più argomenti insieme, e dille nel resoconto: sono proposte.
3. «Prova N mai visti» (revisione di B-5b; P-121 n. 14). La frase in cima
   alle Statistiche apre Scegli tu con Mai viste, sul tema, ma senza il
   titolo dell'origine: lo prende, come «Rifai» e «Allena». E il pulsante
   diventa «Allena i N mai visti»: dove «prova» è la prova d'esame, il verbo
   si legge come un nome. È l'unica cosa delle Statistiche che tocchi.
4. Le uscite (P-121 n. 6, decisione 5). Una regola sola: in ogni
   preparazione «← nome della sezione» sempre nello stesso posto, ed Esc
   che la chiude; nelle attività «Termina». Oggi le forme sono sei — «Torna
   ad Allenati», «Cambia attività» nelle preparazioni della carta, nessun
   ritorno e Esc muto nella preparazione dei Segnali, «×» nei runner della
   carta e dei Segnali, «Termina l'attività» in quello dei quiz. La regola
   diventa un controllo, provato su ogni preparazione e ogni runner
   (sezione nominata, posto, Esc), come R-ACC-88 per il modulo. Il ritorno
   vero resta quello di oggi (la porta effettiva, §5.2): cambia il nome, non
   la destinazione; dalla Home «← Home».
5. Le porte (P-121 n. 7, decisione 8). Una forma sola: una scheda con un
   pulsante che dice l'azione. In Allenati il pulsante ripete il titolo
   («Allenamento consigliato» due volte, «Scegli tu» due volte); nel
   Carteggio «Esercizi consigliati» e «Scegli tu» sono schede intere
   toccabili, senza pulsante. Il pulsante dice che cosa fa («Prepara
   l'allenamento», «Scegli argomenti e quante»…: proposte); una sola
   azione piena per superficie (R-RIF-19), e C-3 ha fatto i pulsanti pieni
   larghi quanto la parola al computer: guarda che le schede reggano.
6. Il nome della porta consigliata (P-121 n. 13, decisione 7).
   «Allenamento consigliato» ovunque, con «10 domande» come dettaglio nella
   Home. Oggi la stessa porta ha tre nomi: «Allenati con 10 domande» (Home
   H0 e H1), «Apri l'allenamento consigliato» (HA), «Allenamento
   consigliato» (Allenati). Nella Home cambi soltanto il nome del pulsante
   e il suo dettaglio. Il nome sta in molti controlli (il compito 11 di
   N-01, le righe di M-01 e di R-PORTE-05, R-VOLTO-08, i testi di
   argomenti-pannelli.md): cercali tutti prima, e cambia il nome dove lo
   cercano, non che cosa provano.
7. Le scelte (P-120 n. 14, nota 2). Le pillole hanno larghezze diverse
   dentro lo stesso gruppo; «Quante» è a 34 px, sotto i 44 di R-RIF-12; le
   opzioni a zero si scelgono e aprono una selezione vuota. Stessa
   larghezza dentro ogni gruppo, «Quante» segmentata ad almeno 44 px, e
   un'opzione a zero si vede come tale e non si sceglie (con il perché
   accanto, come il filtro figure su una banca che non ne ha).
8. Allenati al computer (P-120 n. 17, nota 5). Otto temi su due colonne da
   circa 520 px, quasi vuote, che mandano sotto la piega la ricerca e i
   Segnali. Quattro colonne sopra i 1000 px, o righe compatte: scegli e
   dillo.
9. Il riquadro dei Segnali a 375 (P-120 n. 18): tre colonne strette e il
   pulsante su tre righe. Va a capo; R-RIF-09 non lo vede perché niente
   sborda, quindi serve una misura del pulsante su una riga sola, o del
   testo non spezzato.
10. Le preparazioni della carta a 1280 (P-120 n. 13): incollate al bordo
    sinistro (`#c-preparazione{margin:var(--s-24) 0}`), mentre quelle dei
    quiz sono centrate. Una colonna sola, allineata come le altre.
11. La ricerca per numero (P-120 n. 19): il titolo «Numeri che lo
    completano» compare anche con la lista vuota. Solo con una lista non
    vuota.

Che cosa resta: la selezione e i numeri (sopra); la scala di corpi, spazi,
pesi e colori (R-RIF-23…R-RIF-30, SCALA_CSS) — se una correzione la tocca,
cambia il contratto con il suo perché; il sistema visivo di C-3; il primo
schermo (R-RIF-20); i temi in ordine di peso d'esame, scorciatoie di Scegli
tu (A-1); i Segnali «extra banca» e fuori dalla mappa (R-UX-04); nessuna
dipendenza e nessun build step. La nota della decisione 6 di P-120 vale anche
qui: nelle preparazioni della carta il carteggio non è la prova che viene
prima.

Come: prima i controlli, rossi sulla pagina di oggi, con i numeri del rosso
scritti; poi la pagina; poi le prove al contrario. Almeno: le scelte nel
primo schermo sotto l'avvio, con R-RIF-22 che conta avvio e ritorno; il
titolo della selezione in preparazione, runner, riepilogo e revisione per
un tema, per «Da rifare» e da «Allena i N mai visti»; il ritorno nominato e
Esc in ogni preparazione e «Termina» in ogni runner; il pulsante di ogni
porta che non ripete il titolo; le pillole uguali, «Quante» ad almeno 44 px
e un'opzione a zero che non si sceglie; il riquadro dei Segnali a 375; la
colonna della carta a 1280; il titolo della ricerca solo con risultati. Le
pagine di riferimento imparano quello che la pagina vera fa, con una rottura
per ogni controllo nuovo, rossa per il suo motivo. I requisiti nuovi o
cambiati nella specifica, con il loro controllo; nella specifica e in
docs/porte-progetto.md i titoli, le porte e i ritorni come sono adesso.

Guarda, non leggere: Allenati, le due preparazioni dei quiz, le tre della
carta, «Che tecnica serve?» e i Segnali, e un tema toccato fino al runner, al
riepilogo e alla revisione, a 375×812, 375×667 e 1280×800, prima e dopo,
senza account e con un account di prova sul server degli account in locale
(per «Allena i N mai visti» dalle Statistiche). Schermate in
docs/collaudo-c4/ con un README breve che le cita e dice che cosa l'autore
deve guardare.

Suite intera prima del commit: motore (anche con la LTS pari se tocchi il
motore, come dice AGENTS.md; se non è sul disco dillo), server, dati,
interfaccia (con la 8620 guardata libera per 90 s), specifica, guardiano.
Voce in fondo a [Unreleased] del CHANGELOG che dice il perché e i numeri. Un
commit, per nome. Niente numero di versione, niente tag, niente push.

Resoconto: che cosa era rotto e come l'hai riprodotto, i controlli nuovi e il
rosso che davano, le scelte che hai preso e perché (le forme dei titoli, le
parole dei pulsanti delle porte, le colonne di Allenati al computer), le
prove al contrario, le schermate, le suite con i numeri, che cosa resta a
C-5, C-6 o all'autore.
```

### P-127 — Claude: C-5, la Home e le Statistiche

**Dove:** un worktree da `main` aggiornato. Ha la penna di `site/index.html`, di
`docs/specifica.md` e, per le righe che descrivono la Home e i pannelli, di
`docs/porte-progetto.md` e di `docs/prototipi/stitch-2026-10/argomenti-pannelli.md`.
**Nasce da:** le due analisi del 13 dicembre 2026 (`docs/collaudo-p120/`,
`docs/collaudo-p121/`) e le decisioni dell'autore dello stesso giorno, scritte in
fondo ai due README, con la nota della decisione 6 di P-120; e da quello che
C-1…C-4 hanno lasciato alla Home e alle Statistiche
(`docs/collaudo-c1/README.md`…`docs/collaudo-c4/README.md`).
**Aspetta:** C-4 fusa (P-126, 15 dicembre 2026, fatto; rilasciata con la v0.39.0).
**Sblocca:** C-6. Riga 54, la quinta delle sei sessioni. Scritto il 16 dicembre
2026.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-127, la quinta delle sei correzioni della riga 54: la Home — al
telefono e a pannelli al computer — e le Statistiche. Non ridisegni le altre
superfici: il Carteggio è di C-1, il runner, il riepilogo ed Esame di C-2,
il sistema visivo di C-3, Allenati e le preparazioni di C-4 (fuse: restano
come sono), l'account, il Profilo e i legali di C-6. Se una correzione qui
tocca una di quelle superfici, cambiala quanto basta e dillo nel resoconto.

La selezione e i numeri non cambiano. Le Statistiche prendono la mappa e la
frase da quadro(), contaStati() e dovePesa() attraverso il raccordo del
§10.1 di docs/area-5-progetto.md; la riprova di un'attività passa dal
raccordo del ciclo (riepilogoQuiz, anteprimaRiprova, avviaRiprova); le
attività della pagina vengono da riepilogoPagina(). I controlli che li
tengono (R-MAPPA-14…18, R-FLU-01, R-FLU-10, R-ARCH-19, R-STATI-06,
R-PORTE-03, R-PORTE-07) restano verdi senza toccarne la soglia. Se un numero
nuovo serve e il motore non lo espone, prima l'export nel motore con i suoi
test («chi disegna non ricalcola», AGENTS.md); ma prima guarda se c'è già
(traccia() ha copertura, quota e giorni).

Leggi AGENTS.md; nella specifica il §4.3, il §4.4, il §5.4, il §7.1, il §7.4,
il §8, R-RIF-19…R-RIF-23, R-VOLTO-01…18, R-MAPPA-14…18, R-FLU-01, R-FLU-04,
R-FLU-10, R-ARCH-19, R-ACC-03, R-ACC-04, R-STATI-06, R-BOZZA-09, R-PORTE-07;
in docs/porte-progetto.md il §2.5 e il §6.1; in
docs/prototipi/stitch-2026-10/argomenti-pannelli.md i sei pannelli; in
docs/collaudo-p120/README.md i difetti 20, 21, 22, 23 e 24, le decisioni 6 e
9 e la nota della decisione 6; in docs/collaudo-p121/README.md i difetti 4,
9, 10 e 18 e le decisioni 2 e 6; nei README di docs/collaudo-c1/…c4/ quello
che dicono della Home e delle Statistiche.

Che cosa correggi:

1. La Home dice com'è fatto l'esame, senza costruirsi sul carteggio (P-120
   n. 21, decisione 6 e la sua nota). Al telefono la Home non dice di che
   parti è fatto l'esame. L'autore ha deciso: una riga, o la piccola mappa
   delle sezioni, anche al telefono; e con la nota, con le sue parole:
   «nonostante durante l'esame il carteggio sia la prima prova, l'app non
   deve essere basata su questo, anche nell'ottica di servire, e non
   confondere, gli utenti che fanno l'esame entro le 12 miglia. quindi
   propongo questo ordine: quiz, vela, carteggio». Quindi: quiz base, vela,
   carteggio, in quest'ordine, e il carteggio mai come «la prima prova»,
   «eliminatoria», «propedeutico» o la prova che decide il resto. Il fatto
   sta già una volta, nell'approfondimento di «Com'è fatto l'esame» in Esame
   (R-ESAME-02): non ripeterlo. Guarda anche i sei pannelli al computer — il
   pannello del carteggio, «Da dove si comincia» — e le frasi che ci stanno
   oggi, e cambia quelle che lo presentano come prima prova. La Home H0 al
   telefono ha un tetto di 78 parole nel primo schermo (T-13:home), quattro
   bersagli (R-RIF-22) e la principale in vista (R-RIF-20): la riga entra
   dentro quei limiti, oppure dimmi che cosa ne esce.
2. Un'azione piena sola nella Home H1 al computer (P-120 n. 20). Con
   risposte senza account «Simula il quiz base» e «Conserva le risposte»
   sono tutti e due pieni, dello stesso colore. Una sola piena; R-RIF-19
   oggi misura H1 solo a 375 e la Home al computer solo in H0: la misura
   entra anche per H1 (e HA) a 1280×800, prima rossa.
3. «Che cosa mi manca prima dell'esame» (P-121 n. 4, decisione 2). Una riga
   in testa alle Statistiche: la data dell'esame, i giorni che mancano, e i
   numeri che il motore già calcola (traccia(): copertura nei tre stati,
   quanti ne restano, la quota). Senza data la riga dice dove metterla e
   non inventa niente (R-STA-01: niente quota né semaforo senza data). Il
   «sei qui» del Percorso resta di P-76: non costruirlo. Dove sta la riga
   senza account (la data vale per la pagina aperta) scegli tu, e dillo.
4. Gli errori di ieri (P-121 n. 9, decisione 6). «Le ultime attività» in
   testa alle Statistiche, con l'account: tre righe, le ultime attività
   dei quiz, ognuna con «Riprova gli errori» quando ne ha, che passa dal
   raccordo del ciclo come la riprova dal riepilogo (anteprima, poi
   Inizia; R-FLU-10 com'è). Un'attività senza errori non offre la
   riprova; una ambigua o ricostruita lo dice come oggi. Senza account
   restano «Le attività di questa pagina» di riepilogoPagina().
5. Le sessioni dicono che cosa hanno toccato (P-121 n. 10, P-120 n. 23 e
   decisione 9). Oggi sono righe uguali, «Allenamento consigliato» nove
   volte che differiscono per la data, con il punteggio colorato di verde,
   ambra e rosso (`rigaSessione`), che dà un voto a un allenamento (§7.4).
   Via i colori: la riga dice i numeri. Ogni riga dice che cosa ha toccato
   (i temi principali, o la selezione come il titolo di C-4). «confine
   ricostruito» e «raggruppamento da verificare» in parole per chi studia
   («gruppo ricostruito dalle risposte», o meglio), senza nascondere il
   fatto (R-FLU-04).
6. La mappa a temi chiusi (P-120 n. 22). A temi chiusi non c'è niente da
   confrontare, e la nota «Conta soltanto la prima risposta» si ripete
   fino a 53 volte. La barra dei cinque stati già sul tema chiuso, con i
   numeri di contaStati() della riga (R-MAPPA-18, com'è), e la nota una
   volta in testa.
7. I nomi e i plurali (P-120 n. 24; P-121 n. 18). I temi in maiuscolo come
   arrivano dai dati nelle Statistiche, e in Allenati no: la stessa forma
   ovunque (non toccare site/dati/: è la pagina che li scrive). «1 domande
   nella prova», «Rifai 1 errori»: i plurali giusti, da una funzione sola.
   I verbi degli errori dicono l'ambito: «Rifai gli errori di
   Meteorologia» su una riga della mappa, «Riprova gli errori» su
   un'attività; «Da rifare · N» di Allenati è di C-4 e resta. Proposte: le
   parole le approva l'autore.

Che cosa resta: la selezione e i numeri (sopra); la scala di corpi, spazi,
pesi e colori (R-RIF-23…R-RIF-30, SCALA_CSS) — se una correzione la tocca,
cambia il contratto con il suo perché; il sistema visivo di C-3; la Home a
pannelli com'è nei controlli T-15 (R-VOLTO-01…18): pannelli alti uno
schermo, scatti, carta, numeri dalla banca, contrasto sui pixel; la
striscia «Riprendi la prova» in testa alla Home (R-BOZZA-09); i tre posti
dell'invito e nessun quarto (R-ACC-03); senza account nessuna copertura
cumulativa (R-ACC-04, §7.4); la vela senza la frase di dovePesa(); il
carteggio entro 12 miglia fuori dalla pagina (R-UX-07, Q-AMBITO); nessuna
dipendenza e nessun build step.

Come: prima i controlli, rossi sulla pagina di oggi, con i numeri del rosso
scritti; poi la pagina; poi le prove al contrario. Almeno: la Home al
telefono e al computer che nomina le parti dell'esame nell'ordine quiz
base, vela, carteggio e non dice «prima prova» né «eliminatoria» nel testo
che si vede; un'azione piena sola in H1 e HA al computer; la riga della
data in testa alle Statistiche con i numeri di traccia() e senza numeri
senza data; «Le ultime attività» con tre righe e «Riprova gli errori» che
apre la stessa lista del riepilogo; le righe delle sessioni senza colori
d'esito e con che cosa hanno toccato; la barra dei cinque stati sul tema
chiuso e la nota una volta; i plurali giusti e i temi nella stessa forma.
Le pagine di riferimento imparano quello che la pagina vera fa (la mappa
delle Statistiche sta solo nella pagina vera: come in C-28:statistiche, la
rottura si applica a una sua copia), con una rottura per ogni controllo
nuovo, rossa per il suo motivo. I requisiti nuovi o cambiati nella
specifica, con il loro controllo; nella specifica (§5.4, §7.1, §7.4) e nei
documenti dei pannelli la Home e le Statistiche come sono adesso.

Guarda, non leggere: la Home in H0, H1 e HA a 375×812, 375×667 e 1280×800
(al computer i sei pannelli), e le Statistiche senza account e con un
account di prova sul server degli account in locale, con risposte in più
temi, una data d'esame e senza, a temi chiusi e con un tema aperto, e una
«Riprova gli errori» fino alla prima domanda; prima e dopo. Schermate in
docs/collaudo-c5/ con un README breve che le cita e dice che cosa l'autore
deve guardare.

Suite intera prima del commit: motore (anche con la LTS pari se tocchi il
motore, come dice AGENTS.md; se non è sul disco dillo), server, dati,
interfaccia (con la 8620 guardata libera per 90 s), specifica, guardiano.
Voce in fondo a [Unreleased] del CHANGELOG che dice il perché e i numeri. Un
commit, per nome. Niente numero di versione, niente tag, niente push.

Resoconto: che cosa era rotto e come l'hai riprodotto, i controlli nuovi e il
rosso che davano, le scelte che hai preso e perché (la riga o la mappa
dell'esame nella Home, dove sta la data senza account, le parole delle
righe delle sessioni e dei verbi degli errori), le prove al contrario, le
schermate, le suite con i numeri, che cosa resta a C-6 o all'autore.
```

### P-128 — Claude: C-6, l'account, il Profilo e le pagine legali

**Dove:** un worktree da `main` aggiornato. Ha la penna di `site/index.html`,
di `site/privacy.html`, di `site/avvertenza.html`, di `docs/specifica.md` e,
per la sola riga che descrive il menu, di `PRODUCT.md`.
**Nasce da:** le due analisi del 13 dicembre 2026 (`docs/collaudo-p120/`,
`docs/collaudo-p121/`) e le decisioni dell'autore dello stesso giorno, scritte
in fondo ai due README; e da quello che C-1…C-5 hanno lasciato all'account
(`docs/collaudo-c1/README.md`…`docs/collaudo-c5/README.md`).
**Aspetta:** C-5 fusa (P-127, 16 dicembre 2026, fatto).
**Sblocca:** la fine della riga 54. L'ultima delle sei sessioni. Scritto il 16
dicembre 2026.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-128, l'ultima delle sei correzioni della riga 54: l'account — il
modulo unico, la striscia della conferma, il Profilo e i suoi pannelli, Info
— e le pagine legali. Non ridisegni le altre superfici: il Carteggio è di
C-1, il runner, il riepilogo ed Esame di C-2, il sistema visivo di C-3,
Allenati e le preparazioni di C-4, la Home e le Statistiche di C-5 (fuse:
restano come sono). Se una correzione qui tocca una di quelle superfici,
cambiala quanto basta e dillo nel resoconto.

Il client degli account non cambia nel suo contratto: la coda, i
trasferimenti, la copia rg-account-<chiave>, l'uscita, l'azzeramento, i
conflitti, le scelte e la data salvate solo con i valori riletti dal server.
I controlli che lo tengono (C-01…C-24, R-ACC-01…R-ACC-89, R-BOZZA-05…10,
R-RIF-01…R-RIF-08, R-STA-05) restano verdi senza toccarne la soglia. Il
server non si tocca. Il contenuto giuridico dell'informativa e delle
condizioni non cambia: cambiano l'aspetto e l'ordine (decisione 7); se una
frase ti sembra sbagliata, dillo, non riscriverla.

Leggi AGENTS.md; nella specifica il §2.4, il §5.2, il §5.4, il §7.8, il §8,
R-ACC-02, R-ACC-03, R-ACC-41, R-ACC-46, R-ACC-47, R-ACC-48, R-ACC-55,
R-ACC-57, R-ACC-75, R-ACC-76, R-ACC-87, R-ACC-88, R-ACC-89, R-RIF-06,
R-RIF-19…R-RIF-30, R-STA-05, R-BOZZA-06; in docs/account-client-progetto.md
il §4, il §5, il §11.2 e il §12; in docs/porte-progetto.md il §3; in
docs/collaudo-p120/README.md i difetti 8, 9, 10, 12, 15, 29, 31 e 37 e le
decisioni 5 e 7; nei README di docs/collaudo-c1/…c5/ quello che dicono
dell'account (fra l'altro la finestra d'uscita con un carteggio non concluso,
C-1, e la striscia della conferma, C-5).

Che cosa correggi:

1. Il modulo unico si usa nel primo schermo (P-120 n. 8). Dall'avatar a
   375×667 «Continua» sta fuori dallo schermo sotto due paragrafi di
   informativa; dal riepilogo «Torna al risultato» non si vede nemmeno a
   1280; da anonimi il modulo si porta dietro le porte del Profilo. L'ordine
   diventa: campi, la frase delle condizioni e dei 18 anni (R-ACC-75, che
   deve restare prima di «Continua» e visibile, R-ACC-76), «Continua», e poi
   l'informativa in un <details>; il ritorno (R-ACC-88) si vede; da anonimi
   niente porte del Profilo nel modulo.
2. Dopo un accesso sbagliato (P-120 n. 9, decisione 5). Il modulo resta
   compilato e l'email si corregge; «Riprova» e «Crea l'account con questi
   dati» con lo stesso peso, nessuno dei due pieno se la misura delle azioni
   piene (R-RIF-19) lo vuole così, e nessun avviso rosso (`role="alert"`) per
   un caso che non è un errore del sito. Il contratto di R-ACC-87 resta: la
   frase dopo il 401, le condizioni e i 18 anni prima dell'offerta, nessun
   account senza il tocco.
3. La striscia della conferma dell'account (quello che C-5 ha lasciato). Con
   un account non confermato la striscia compare anche sopra la revisione di
   un'attività (`docs/collaudo-c5/`, `dopo-ha-riprova-anteprima-375x812`):
   decidi dove ha senso che stia (la Home e il Profilo sì, dentro
   un'attività, un runner, una revisione no — ma la scadenza resta detta dal
   primo momento, R-ACC-47) e com'è fatta, con il sistema visivo di C-3.
4. Il Profilo a gruppi (P-120 n. 10). Oggi è un muro di 11 pulsanti uguali;
   «Azzera i progressi» e «Cancella l'account» hanno l'aspetto di «Cambia
   email»; «Riprova l'invio» c'è anche con tutto confermato; il menu vero
   (data, preparazione, dati, Info, legali) sta in fondo. Diventa: in testa
   l'account e lo stato dell'invio, poi le voci (Data d'esame, Che cosa stai
   preparando?, Dati, Info e diagnostica, i legali), in fondo le due azioni
   distruttive con il bordo e il testo --ko e la conferma che c'è già
   (R-ACC-15, R-ACC-66). «Riprova l'invio» solo quando c'è qualcosa da
   inviare.
5. Le porte portano dove dicono, e si torna da dove si è venuti (P-120 n. 12
   e 15). «Dati» apre Info; «Data d'esame» e «Che cosa stai preparando?»
   aprono lo stesso pannello e «Modifica la data d'esame» un altro; Info
   offre «Accedi o apri Account» a chi è già dentro; il Profilo aperto dalla
   Home dice «Torna all'attività». Chiudendo Info o un legale aperti dal
   Profilo il fuoco va sul body e il Profilo non torna: si torna all'origine
   vera, con il fuoco sulla porta (R-RIF-06, ora provato sulla sola finestra
   «Accedi»: il controllo si allarga).
6. Info si legge (P-120 n. 31). Via il gergo («copia di questo account in
   IndexedDB», «0,2 MB su 10240,2 disponibili»): parole per chi studia, con
   il dettaglio tecnico dietro un <details> se serve alla diagnosi; i titoli
   con il loro ritmo (R-RIF-24, R-RIF-25). Il pallino ambra e la riga
   «ultima scrittura fallita» restano (R-STA-05: non spegnerli mai).
7. Le pagine legali prendono l'aspetto del sito (P-120 n. 29, decisione 7).
   Oggi hanno il tema scuro di prima, il carattere di sistema, righe da
   89–101 caratteri, titoli di sezione a 13 px in maiuscolo, nessun indice;
   aperte sopra il lavoro partono già scorse e «Chiudi» non si vede. Vanno: i
   token della Regata e Manrope (dal file del sito, nessuna risorsa da altri
   host), righe sotto i 75 caratteri, titoli h2 veri a 20 px, un indice in
   testa, aperte sopra il lavoro dall'inizio con «Chiudi» in vista. L'ancora
   #condizioni resta una sola, sul titolo delle condizioni (R-ACC-75);
   gli indirizzi restano puliti (R-ARCH-05); il ritorno di un legale caricato
   da solo resta / (R-ARCH-06). Il testo non cambia.
8. La finestra d'uscita dall'account con un carteggio non concluso (lasciata
   da C-1): guarda com'è, e falla dire con le parole di C-1 («Prova di
   carteggio in corso», la scelta esplicita: R-BOZZA-06).
9. PRODUCT.md dice ancora il menu di ottobre (P-120 n. 37): la riga del menu
   diventa Home · Esame · Allenati · Carteggio · Statistiche, più l'avatar.
   Nient'altro di PRODUCT.md.

Che cosa resta: il contratto del client e del server (sopra); il contenuto
dell'informativa e delle condizioni; la scala di corpi, spazi, pesi e colori
(R-RIF-23…R-RIF-30, SCALA_CSS) — se una correzione la tocca, cambia il
contratto con il suo perché; il sistema visivo di C-3 (un'ombra sola, per le
finestre); i tre posti dell'invito e nessun quarto (R-ACC-03); senza account
niente nel browser (R-ACC-09); nessuna dipendenza e nessun build step.

Come: prima i controlli, rossi sulla pagina di oggi, con i numeri del rosso
scritti; poi la pagina; poi le prove al contrario. Almeno: il modulo unico
con «Continua» e il ritorno nel primo schermo a 375×667 dall'avatar e dal
riepilogo, e senza porte del Profilo da anonimi; dopo un 401 il modulo
compilato, nessun alert, e le due strade con lo stesso peso; la striscia
della conferma che non sta sopra una revisione o un runner; il Profilo con
le due azioni distruttive in fondo e del colore del pericolo, e «Riprova
l'invio» solo con righe da inviare; ogni porta del Profilo che apre il suo
pannello, e il ritorno da Info e dai legali al Profilo con il fuoco sulla
porta; Info senza il gergo; le pagine legali con righe sotto i 75 caratteri,
h2 a 20 px, un indice e i colori del sito, aperte dall'inizio. Le pagine di
riferimento del client imparano quello che la pagina vera fa, con una
rottura per ogni controllo nuovo, rossa per il suo motivo. I requisiti nuovi
o cambiati nella specifica, con il loro controllo; nella specifica (§5.2,
§5.4, §7.8) l'account, il Profilo e i legali come sono adesso; il §11.2 del
progetto del client se una frase cambia.

Guarda, non leggere: con un account di prova sul server degli account in
locale (confermato e non confermato, con righe in coda e senza), il modulo
dall'avatar e dal riepilogo, un accesso sbagliato, il Profilo, ogni porta e
il suo ritorno, Info, l'uscita con un carteggio in corso; e la privacy e
l'avvertenza aperte da sole e sopra il lavoro; a 375×812, 375×667 e
1280×800, prima e dopo. Schermate in docs/collaudo-c6/ con un README breve
che le cita e dice che cosa l'autore deve guardare.

Suite intera prima del commit: motore (anche con la LTS pari se tocchi il
motore, come dice AGENTS.md; se non è sul disco dillo), server, dati,
interfaccia (con la 8620 guardata libera per 90 s), specifica, guardiano.
Voce in fondo a [Unreleased] del CHANGELOG che dice il perché e i numeri. Un
commit, per nome. Niente numero di versione, niente tag, niente push.

Resoconto: che cosa era rotto e come l'hai riprodotto, i controlli nuovi e il
rosso che davano, le scelte che hai preso e perché (dove sta la striscia
della conferma, i gruppi del Profilo, il peso delle due strade dopo un 401,
le parole di Info e dell'indice dei legali), le prove al contrario, le
schermate, le suite con i numeri, che cosa resta all'autore.
```

### P-129 — Claude: il risultato di una simulazione al telefono

**Dove:** un worktree da `main` aggiornato. Ha la penna di `site/index.html` e
di `docs/specifica.md`. **Nasce da:** un seguito di C-2, trovato da C-3
(CHANGELOG, «Corretto — P-125 (C-3)», ultimo punto) e lasciato aperto alla
chiusura della riga 54. **Aspetta:** niente: la riga 54 è chiusa e la v0.40.0
è in linea. **Sblocca:** niente; un rilascio PATCH, se l'autore lo vuole.
Riga 58. Scritto il 17 dicembre 2026.

**Misurato dalla regia il 17 dicembre 2026**, sulla pagina di `main` (v0.40.0)
servita da `strumenti/serve.py`, senza account: Esame, una risposta data,
«Avanti», «Consegna la prova», «Consegna». Il risultato scorre in `#r-fine`,
che va da 70 px al fondo dello schermo. A **375×812**: il titolo
«Simulazione quiz base conclusa» 106–183 px (77 px, su due righe); «Esito di
questa prova, non una previsione dell'esame.» 187–233; l'elenco dei valori
249–493 (244 px, quattro righe da 55 px: corrette, errate, senza risposta,
errori ammessi); «Prova non superata» 509–548; poi tre paragrafi, «Prova
consegnata.» 560–584, «Le domande senza risposta non entrano nella riprova
degli errori…» 596–665, «Puoi rivedere le risposte o riprovare gli errori…»
677–724; le uscite «Riprova questo quesito» (piena) 748–797, «Rivedi gli
errori» 809–858, «Torna alla Home» 870–919 e «Rifai la simulazione» 935–981.
Sotto, l'avviso «Senza account le risposte valgono solo finché questa
pagina…» 993–1086, l'invito «Conserva questa prova» 1110–1689 — che ripete
«Senza account, chiudendo o ricaricando la pagina perdi…» — e «Puoi concludere
qui.» 1701–1724. **Sopra il risultato resta la barra delle sezioni**, fissa in
fondo, 742–812 (z-index 45, ma `#r-fine` sta sotto di lei): sul centro di
«Riprova questo quesito» `elementFromPoint` restituisce la barra. Il primo
schermo del risultato finisce quindi a 742 px, e **nessuna uscita ci sta**:
la piena è coperta per intero. Lo scorrimento arriva comunque all'ultima riga
(`padding-bottom` 32 px basta). A **375×667** le stesse posizioni, con la
barra a 597.

**E nel Simulatore iOS**, lo stesso giorno: Safari vero su un iPhone 17e
(iOS 27.2), con il sito servito in locale. Le barre di Safari tolgono altro
spazio: il risultato si vede fra l'intestazione del sito (circa 116 px CSS) e
la barra delle sezioni (circa 675), circa 560 px contro i 672 della misura in
Chrome a 375×812, e sotto la barra delle sezioni c'è ancora quella di Safari.
Al primo schermo si leggono il titolo, l'elenco dei valori, «Prova non
superata» e «Prova consegnata.»; le uscite si trovano solo scorrendo. Le
schermate sono nei risultati della sessione di regia, non nel repo.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-129: il risultato di una simulazione dei quiz al telefono. Al
telefono le uscite stanno sotto il primo schermo, e chi ha appena consegnato
una prova deve scorrere per sapere che cosa può fare. Tocchi soltanto il
risultato di una simulazione (quiz base, quiz vela, le due fasi di «Base e
vela»); il riepilogo di un allenamento lo tocchi solo se una regola comune lo
porta con sé, e allora lo dici e lo misuri anche lì. Non tocchi il runner, la
preparazione, Esame, il Carteggio né l'account.

Leggi AGENTS.md; nella specifica il §7.5 («La fine di un'attività»), R-UX-06,
R-UX-09, R-FLU-01, R-FLU-10, R-FLU-28, R-ACC-02, R-ACC-03, R-RIF-19,
R-RIF-20, R-RIF-21; il §4.2 e il §4.3 di docs/area-3-progetto.md (le frasi
ammesse del riepilogo e della simulazione); in docs/collaudo-c2/README.md le
schermate *-sim-risultato-*; nel CHANGELOG l'ultimo punto di «Corretto —
P-125 (C-3)»; in docs/prossime-sessioni.md, sopra questo prompt, le misure
della regia.

Che cosa deve essere vero dopo:

1. A 375×812 tutte le uscite del risultato stanno nel primo schermo, con il
   centro sotto il dito e niente sopra: la piena, le altre due del
   riepilogo e «Rifai la simulazione». A 375×667 almeno l'azione piena e il
   ritorno all'origine. Il primo schermo finisce dove comincia la barra
   delle sezioni, che oggi copre la piena: decidi tu, e scrivi perché, se la
   barra sul risultato resta (e allora il risultato le lascia il suo spazio)
   o se sparisce come nel runner (§7.5: «Nel runner la barra delle sezioni
   sparisce»).
2. Che cosa il risultato dice non cambia: l'esito («Prova non superata» o
   superata, con il numero), corrette, errate, senza risposta ed errori
   ammessi, «non una previsione dell'esame», le domande senza risposta fuori
   dalla riprova, al più tre uscite con una sola piena (R-UX-09), «Rifai la
   simulazione» che riapre Esame (R-FLU-28), l'invito nel risultato con la
   frase di A-6 (R-ACC-03), e la frase «senza account» alla fine
   dell'attività (R-ACC-02). Cambia dove sta e quanto spazio prende.
3. La strada la scegli tu, misurando: per esempio i quattro valori su due
   colonne o in una riga sola, il titolo su una riga, i tre paragrafi fusi in
   uno o portati sotto le uscite, l'esito accanto al titolo. Scrivi nel
   resoconto le strade provate con le loro misure, e perché quella scelta.
4. Guarda e dimmi, senza deciderlo da solo: la frase «senza account» compare
   due volte, nell'avviso sotto le uscite e dentro l'invito; e «Puoi
   concludere qui.» in fondo. Se una delle due ripetizioni si può togliere
   senza rompere R-ACC-02 o R-ACC-03, proponilo; se no dillo.

Come: prima il controllo, rosso sulla pagina di oggi con i numeri del rosso
scritti — un controllo nuovo nel banco del client, accanto a C-26:simulazione,
che consegna una simulazione a 375×812 e a 375×667 senza account e misura le
uscite nel primo schermo come fa R-RIF-20, con l'elemento sopra il centro
(elementFromPoint); poi la pagina; poi la prova al contrario, con almeno una
rottura della pagina di riferimento del client (la pagina di riferimento
impara quello che la pagina vera fa) rossa per il suo motivo. Il requisito
nuovo nella specifica, con il suo controllo, e il §7.5 che dice la pagina
com'è.

Guarda, non leggere: il risultato di una simulazione non superata (una
risposta e consegna), di una superata, di «Base e vela» alla fine della base e
della vela, a 375×812, 375×667 e 1280×800, prima e dopo, senza account e con
un account di prova sul server degli account in locale. Se la sessione ha
il Simulatore iOS, guarda il risultato anche in Safari su un iPhone 17e, con
il sito servito da strumenti/serve.py: è la misura più vicina a un telefono
vero, con le barre di Safari; se non ce l'ha, dillo. Schermate in
docs/collaudo-p129/ con un README breve che le cita e dice che cosa l'autore
deve guardare.

Suite intera prima del commit: motore, server, dati, interfaccia (con la 8620
guardata libera per 90 s), specifica, guardiano. Voce in fondo a
[Unreleased] del CHANGELOG che dice il perché e i numeri prima e dopo. Un
commit, per nome. Niente numero di versione, niente tag, niente push.

Resoconto: le misure prima e dopo, il controllo nuovo e il rosso che dava, le
strade provate e quella scelta, la prova al contrario, le schermate, le suite
con i numeri, e le due ripetizioni del punto 4 con la tua proposta.
```

### P-130 — Claude: i testi del sito, letti tutti e riscritti in una tabella

**Dove:** un worktree da `main` aggiornato, in sola lettura su tutto tranne
`docs/testi-2026-12.md` e il CHANGELOG. **Nasce da:** l'autore, il 18 dicembre
2026: la grafica contiene ancora molti segni di «AI slop», **titoli compresi**;
il suo esempio è «Revisione della simulazione quiz base», che «non è semplice
ed elegante, potrebbe essere "Rivediamo i risultati"». **Aspetta:** niente.
**Sblocca:** la riga 60, i testi nella pagina, dopo le scelte dell'autore.
Riga 59. Scritto il 18 dicembre 2026.

**Trovato dalla regia lo stesso giorno.** P-120 ha usato di impeccable
`critique`, `audit` e `detect`; il passo sui testi, `clarify`, nei suoi
documenti non compare, quindi nessuno ha letto i testi del sito con quel
metodo. La regia ha fatto all'autore sette proposte, che sono un punto di
partenza e non decisioni: «Revisione della simulazione quiz base» e «Revisione
dell'attività» → «Rivedi le risposte»; «Riprova gli errori di questa attività»
→ «Riprova gli errori»; «Simulazione quiz base conclusa» → «Com'è andata»;
«Esiti autovalutati» → «Come ti sei giudicato»; «Riconoscimento concluso» →
«Hai finito»; «Archivio azzerato altrove» → «Hai azzerato i progressi da un
altro dispositivo».

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-130: i testi del sito. Leggi tutti i testi che chi studia vede,
e proponi come riscrivere quelli che suonano burocratici, gonfi o scritti da
un'AI. Consegni una tabella «oggi / proposta» per l'autore. Non cambi la
pagina, i test, la specifica né i dati: scrivi soltanto
docs/testi-2026-12.md e la voce del CHANGELOG.

Leggi AGENTS.md; docs/filosofia.md e PRODUCT.md (il tono, e a chi parliamo);
docs/procedure-disegno.md; nella specifica il §1, il §7 e le decisioni chiuse
del §10 sui nomi (Q-NAV, Q-STATI); il §10 di docs/porte-progetto.md; «Le
decisioni dell'autore» in docs/collaudo-p120/README.md e
docs/collaudo-p121/README.md; in docs/idee-dopo-gli-account.md I-22…I-27 (le
letture da fuori e le regole per i testi); in docs/prossime-sessioni.md, sopra
questo prompt, l'esempio dell'autore e le proposte della regia.

Gli strumenti: impeccable con clarify, e la skill design:ux-copy se la
sessione le ha. Non installare niente. Se la skill scrittura-italiana è
nell'elenco della sessione usala come rilettura finale, se no dillo e vai
avanti. Le regole di una skill in inglese non valgono da sole per l'italiano:
quando ne segui una, la frase deve suonare bene ad alta voce in italiano.

1. L'inventario, dalla pagina e non solo dal codice. Servi il sito con
   strumenti/serve.py, percorri ogni superficie a 375 e a 1280 px, senza
   account e con un account di prova sul server degli account in locale:
   le cinque sezioni, ogni preparazione, i tre runner, i risultati, la
   revisione e la riprova, il Carteggio dalla preparazione al confronto, il
   modulo dell'account, il Profilo e i suoi pannelli, Info e Dati, gli
   avvisi, gli errori, gli stati vuoti, le conferme, 404.html e la porta
   /app. Poi confronta con le stringhe di site/index.html: quelle che non
   hai saputo far comparire le elenchi a parte, lette solo nel codice.
   Titoli, sottotitoli, pulsanti, etichette, frasi, title e aria-label.
2. Il giudizio, riga per riga: va bene, o perché no. I segni da cercare:
   il nome di una funzione al posto di una frase («Revisione della…»,
   «Riconoscimento concluso»); i nomi in -zione dove basta un verbo; la
   stessa cosa detta due volte fra titolo e testo, o fra due avvisi; due
   nomi per la stessa cosa in due punti; parole che sa solo chi ha scritto
   il sito; frasi che spiegano il sito invece di aiutare a studiare; titoli
   tutti con la stessa cadenza; pulsanti che non dicono che cosa succede.
   Quello che va bene resta com'è: non riscrivere per cambiare.
3. La proposta: una per testo, più corta o uguale, in italiano parlato e
   corretto, con il tu. Dove la scelta è vera, una seconda alternativa.
   Preferisci togliere una frase a riscriverla. Niente esclamativi, niente
   entusiasmo finto, niente slogan. Un titolo che cambia si porta dietro il
   pulsante che ci arriva e il ritorno: stesse parole per la stessa cosa.
4. Che cosa non si tocca, o si segnala soltanto: i quesiti, le risposte e
   gli esercizi del decreto; privacy e avvertenza, la frase delle condizioni
   e dei 18 anni e ogni frase che dice che cosa conserviamo (si possono
   proporre, segnate «contenuto legale, decide l'autore»); i nomi già decisi
   — le cinque sezioni, le parole dei cinque stati, «Allenamento
   consigliato», «Scegli tu», «Simulazione d'esame» —: se uno ti sembra
   sbagliato lo dici a parte, con il perché, senza metterlo fra le proposte.
   Nessuna proposta cambia un fatto, un numero, o toglie un avviso che la
   specifica vuole.
5. Per ogni proposta, che cosa la tiene ferma: il requisito e il controllo
   che cerca quella frase (i banchi leggono molti testi parola per parola:
   per esempio FRASI_RIEPILOGO e USCITE_RIEPILOGO in tests/client_account.mjs,
   C-18, T-12, C-25…C-30), cercati con grep e nominati. È quello che la
   sessione dopo dovrà cambiare insieme alla pagina.

La consegna, docs/testi-2026-12.md: in testa, in dieci righe, che cosa hai
trovato e i cinque testi peggiori; poi una tabella per superficie con numero,
dove sta, oggi, proposta, perché in poche parole, che cosa la tiene ferma;
le proposte che toccano un nome usato in più punti raggruppate in una riga
sola con tutti i punti; poi i testi che vanno bene, contati e non elencati;
poi gli elenchi a parte (letti solo nel codice, contenuto legale, nomi
decisi). In fondo, un glossario: una parola per cosa. L'autore deve poter
rispondere con i numeri delle righe.

Prima di consegnare rileggi le proposte ad alta voce, tutte di fila: se
suonano tutte uguali fra loro, quello è lo slop che cercavi. E guardale nella
pagina: con le proposte dei titoli messe al posto di quelle di oggi nel
browser, senza toccare i file, a 375 px, controlla quante righe occupano
(nessun titolo finisce con una parola sola, D-36). Tre o quattro schermate
prima e dopo in docs/testi-2026-12/, citate nel documento.

Suite: guardiano, dati e specifica; le altre non servono, perché niente di
quello che leggono cambia. Voce in fondo a [Unreleased] del CHANGELOG. Un
commit, per nome. Niente versione, niente tag, niente push.

Resoconto: quanti testi letti, quanti da cambiare, i cinque peggiori con la
proposta, che cosa non hai potuto far comparire, i dubbi per l'autore.
```

### P-131 — Claude: il rework della grafica, dagli esempi alle bozze

**Dove:** un worktree da `main` aggiornato; scrive soltanto in
`docs/prototipi/rework-2026-12/`. **Nasce da:** l'autore, il 18 dicembre 2026:
«sono ancora poco convinto della grafica», «sembra fatto da un'AI, parti da
una raccolta di esempi». Gli piace lo stile di GreenWay, il concept di V.
Alipov per la patente di guida. **Aspetta:** niente. **Sblocca:** la scelta
dell'autore, poi il progetto e i controlli. Riga 61. Si lavora **con l'autore
presente**: è un ragionamento, non un incarico da finire da soli. Scritto il
18 dicembre 2026.

**Gli esempi.** Cinque schermate di GreenWay, date dall'autore, stanno fuori
dal repo in `~/Software/rotta-giusta-riferimenti/greenway/` (`1.webp`…`5.webp`),
e **non entrano nel repo**, che è pubblico: sono opera di altri. Le pagine:
<https://dribbble.com/shots/26892978-GreenWay-Driving-Test-App-Onboarding> e
<https://dribbble.com/shots/26873346-GreenWay-Driving-Theory-Tests-Mobile-App>.
Dribbble dà una pagina vuota al lettore automatico; in Chrome si leggono. La
palette che la pagina dichiara: `#E6E3D9 #E6D3BC #C5BEAE #0E0E0C #5E5D5A
#484A21 #7E8153`. Se ne era già scritto il 4 ottobre, in
`docs/idee-dopo-gli-account.md`, «Un riferimento visivo: GreenWay».

**Letto dalla regia sulle schermate**, da verificare: un fondo chiaro e caldo
e un solo colore forte; un'immagine per schermata, e il resto quasi vuoto;
titoli di due o tre parole; testo in una riga sotto il titolo; pulsante nero
unico in fondo, sempre nello stesso posto; righe con icona, nome e freccia al
posto di riquadri pieni di frasi; numeri grandi. Non ci serve tutto: la serie
«Passed», i grafici senza soglie e «unlocked your next learning step»
contraddicono le nostre regole sui numeri.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-131: il rework della grafica. All'autore la grafica di oggi
sembra fatta da un'AI. Ottobre ha già prodotto quattordici direzioni e poi la
Regata, e ogni giro è partito dalle nostre regole: la pagina è corretta e non
ha convinto. Questa volta parti da esempi che gli piacciono. Non tocchi site/,
tests/, la specifica, la coda: scrivi soltanto docs/prototipi/rework-2026-12/
e la voce del CHANGELOG.

Parla con l'autore in parole semplici, una domanda alla volta, e fermati ai
tre punti segnati FERMATI. Guardate insieme: mostragli le immagini.

Leggi AGENTS.md, PRODUCT.md, docs/filosofia.md, docs/procedure-disegno.md;
I-27, I-29 e I-30 in docs/idee-dopo-gli-account.md (perché ottobre è andato
com'è andato); il README di docs/prototipi/redesign-2026-10-claude/ per non
rifare una direzione già vista; in docs/prossime-sessioni.md quello che sta
sopra questo prompt. Guarda le cinque schermate di GreenWay e il sito vero,
servito con strumenti/serve.py, a 375 px.

1. La diagnosi, corta: che cosa fa sembrare il sito di oggi «fatto da
   un'AI», guardando la Home, Allenati, una domanda dopo un errore e il
   risultato di una simulazione accanto a GreenWay. Cose concrete che si
   vedono e si contano (quanti riquadri, quante frasi, quanti stili di
   pulsante, dove cade l'occhio), non aggettivi.
2. La raccolta: 12–16 esempi oltre a GreenWay, diversi fra loro — app di
   quiz e di studio, app nautiche e meteo, qualcosa fuori settore —, da
   Mobbin se il connettore c'è, da Dribbble, dall'App Store. Di ognuno il
   link e una riga su che cosa prenderemmo. Le immagini non entrano nel
   repo: link nel README, e mostrale all'autore nella conversazione.
   FERMATI: quali sì, quali no, e perché.
3. Dai sì ricava cinque o sei principi per noi, in una frase ciascuno, e
   l'elenco delle nostre regole che li ostacolano (scala dei corpi, colori
   per ruolo, pesi, D-01…D-36, la decisione 8 sulle ombre…): per ciascuna
   proponi se tenerla o cambiarla. Le regole di accessibilità e quelle di
   onestà sui numeri e sui dati restano. FERMATI: conferma dell'autore.
4. Le bozze: due direzioni davvero diverse, HTML autoconsistenti, quattro
   schermate ciascuna — Home, Allenati, una domanda dopo un errore, il
   risultato di una simulazione — con dati veri della banca e testi corti
   (i titoli di oggi sono in revisione in P-130: scrivili semplici). Le
   illustrazioni isometriche con le barche le prepara P-132: lascia il
   posto con una sagoma dichiarata, nella misura giusta, e scrivi quali
   soggetti servono. Guardale in Chrome a 375×812 e 375×667, a 1280×800, e
   in Safari nel Simulatore iOS su un iPhone 17e se c'è. FERMATI: quale, o
   nessuna.
5. Se una piace, ritoccala con lui finché non la approva, poi scrivi nel
   README che cosa cambia rispetto al sito di oggi, regola per regola, e
   l'ordine in cui si potrebbe portare nella pagina.

Da ogni esempio si prende l'idea, mai un elemento riconoscibile: niente
illustrazioni, icone o composizioni copiate. Nessuna risorsa da altri host
nelle bozze; un carattere nuovo solo con una licenza che permetta di servirlo
da noi, dichiarata.

Commit per nome quando l'autore approva un punto. Guardiano verde prima di
ogni commit. Niente versione, niente tag, niente push.

Resoconto: la direzione scelta, i principi, le regole da cambiare, i soggetti
per P-132, che cosa resta da decidere.
```

### P-132 — Claude: le barche isometriche, come farle

**Dove:** un worktree da `main` aggiornato; scrive soltanto in
`docs/prototipi/isometrico-2026-12/`. **Nasce da:** l'autore, il 18 dicembre
2026: vorrebbe un tema isometrico, barche dentro un contesto, ed è indeciso
fra pixel e render; chiede di ragionare su come farle: Blender, FreeCAD,
ChatGPT, Nano Banana. **Aspetta:** niente; lo stile finale lo dà P-131.
**Sblocca:** le immagini per la direzione scelta. Riga 62. Si lavora **con
l'autore presente**. Scritto il 18 dicembre 2026.

**Guardato dalla regia lo stesso giorno.** Blender non è installato su questo
Mac, e il suo server MCP non parte; FreeCAD non risulta fra le applicazioni;
ChatGPT c'è. Le cinque immagini dell'autore sono tutte renderizzate (fuori dal
repo, `~/Software/rotta-giusta-riferimenti/greenway/`): un esempio pixelato
manca ancora. L'ipotesi della regia, da mettere alla prova: **modelli 3D in
Blender, costruiti da script**, con un generatore di immagini soltanto per gli
schizzi. La ragione è che le immagini devono essere una famiglia — stessa
angolazione, stessa luce, stessi colori — e giuste per chi studia: fanali, boe
e vele sbagliate in un sito di patente nautica sono un errore, non un
dettaglio. E dallo stesso modello si può provare sia il render sia il pixel,
rimpicciolendo e riducendo i colori: la scelta non va fatta al buio.

```
Questo prompt è per Claude, in un worktree da main aggiornato. Se sei un
altro agente, o sei nel checkout principale ~/Software/rotta-giusta,
fermati e dillo, senza scrivere niente.

Sessione P-132: illustrazioni isometriche con barche in un contesto, per
Rotta Giusta. L'autore è indeciso fra pixel e render, e vuole ragionare su
come crearle. Non tocchi site/, tests/, la specifica, la coda: scrivi
soltanto docs/prototipi/isometrico-2026-12/ e la voce del CHANGELOG.

Parla con l'autore in parole semplici, una domanda alla volta, e mostragli
le immagini. Leggi AGENTS.md, PRODUCT.md, README.md (la provenienza di ogni
cosa pubblicata) e, in docs/prossime-sessioni.md, quello che sta sopra
questo prompt.

1. Le strade, confrontate per quello che serve a noi: Blender con script,
   FreeCAD, ChatGPT, Nano Banana, e se vale una scena isometrica disegnata
   da codice (SVG o WebGL). Per ciascuna: coerenza fra dieci immagini,
   esattezza nautica, quanto è facile cambiare un dettaglio dopo, costo,
   licenza delle immagini in un repo pubblico, che cosa serve installare.
   Prezzi e licenze si leggono oggi alla fonte, con il link. Cerca 6–8
   esempi isometrici con barche o porti, metà pixel e metà render, e
   mostrali: link nel README, immagini non nel repo. Di' anche con onestà
   quale delle due strade rischia di più di sembrare «fatta da un'AI».
   FERMATI: quali esempi gli piacciono, e con quali strade fare la prova.
2. La prova, uguale per tutte: una barca a vela di circa 10 metri ormeggiata
   in un porticciolo, con un molo e un faro, vista isometrica, fondo
   trasparente. Prima di installare Blender o un altro programma, o di
   scaricare qualcosa, chiedi il sì all'autore con nome, fonte e dimensione.
   I generatori di immagini li usa l'autore nei suoi account con un prompt
   che scrivi tu, oppure un connettore già presente: niente chiavi, niente
   account nuovi, niente spese. Se una strada non si può provare dillo, non
   simularla.
3. Dallo stesso modello 3D, se c'è, due versioni: render morbido e pixel
   (rimpicciolito, pochi colori, bordi netti). Mettile accanto a 343 px di
   larghezza, come starebbero in un telefono, e a 96 px, come in una riga di
   elenco. FERMATI: pixel o render.
4. L'esattezza, controllata e scritta: verde a dritta e rosso a sinistra;
   boe della regione A dell'IALA; bandiere, vele e manovre che stanno in
   piedi; niente scritte generate. Quello di cui non sei sicuro lo chiedi
   all'autore, che ha la patente.
5. Con la scelta fatta, la ricetta per farne altre uguali: angolazione,
   luce, colori, scala, nomi dei file, peso massimo per il telefono (proponi
   tu un tetto misurato), lo script o il prompt che le rifà, e una lista dei
   soggetti utili al sito. Poi un secondo soggetto fatto con la ricetta, per
   vedere se regge.

Nel repo entrano soltanto cose nostre: script, modelli e immagini prodotti
qui, con la provenienza scritta accanto, e senza file pesanti: se un modello
supera qualche MB chiedi alla regia. Lo stile finale lo decide l'autore con
P-131, che prepara le schermate.

Commit per nome quando l'autore approva un punto. Guardiano verde prima di
ogni commit. Niente versione, niente tag, niente push.

Resoconto: le strade provate con le loro immagini, la scelta, la ricetta, che
cosa è stato installato, che cosa resta da decidere.
```

### I segnaposto — i prompt che non si possono ancora scrivere

**Dopo P-59, dal 4 ottobre 2026.** I mock sono cinque passi, tutti in
`docs/prototipi/interfaccia-2026-10/`, per ChatGPT su `ui/main`; ognuno aspetta
il resoconto del precedente, e la regia scrive il suo prompt allora.

- **P-66**: scritto il 12 ottobre 2026, chiuso il 13.
- **P-67**: scritto il 13 ottobre 2026, chiuso lo stesso giorno.
- **P-68**: scritto il 13 ottobre 2026, dopo Q-STATI, e chiuso lo stesso giorno.
- **P-69**: scritto il 13 ottobre 2026, chiuso il 14.
- **P-70**: scritto il 14 ottobre 2026, e fatto a metà lo stesso giorno: i bot sì, le persone no; la metà con le persone passa a dopo il rilascio.
- **P-79**: scritto il 14 ottobre 2026, chiuso il 15: il progetto del ridisegno.
- **P-80**: scritto il 15 ottobre 2026, chiuso lo stesso giorno.
- **P-83**: scritto il 15 ottobre 2026, dopo la decisione A-5, chiuso lo stesso giorno.
- **P-82**: scritto il 15 ottobre 2026, chiuso il 17.
- **P-81**: scritto il 17 ottobre 2026, qui sopra; lanciato e fermato lo
  stesso giorno sul collaudo della copia; P-84 scritto e chiuso il 17;
  ripartito e fermato di nuovo il 17 sulla barra a link; P-85 scritto e chiuso
  il 17, e P-81 riparte dalla copia in `/private/tmp/rg-p81`. Si fonde dopo la
  v0.31.0 (P-86), e il suo rilascio accende le scelte di preparazione sul
  server. Fermato una terza volta il 18 sul contratto dei controlli; riparte
  con P-88 fuso; P-88 chiuso il 18. Il suo rilascio accende le scelte di
  preparazione. Fuso il 20 ottobre 2026 (`ebe2e47`); P-89 e P-90 scritti
  lo stesso giorno, qui sopra, e chiusi lo stesso giorno (`46c8583`,
  `44c70b3`). Rilasciato il 20 ottobre con la v0.32.0 (`e281865`), che
  accende le scelte di preparazione sul server.
  Alla sua merge la regia
  scrive un prompt per Claude che toglie il regime di oggi dai controlli, come
  P-12, P-37, P-47 e P-50 — e che mette una guardia alla lettura di C-22 che
  la rottura «ricarica le pagine aperte» fa cadere: fatto da P-87 —;
  poi un rilascio con lo schema 6, e la riga 18: le persone sul sito vero.

**Dopo P-63 e P-64, dal 4 ottobre 2026.**

- **P-74**: scritto il 12 ottobre 2026, chiuso il 13.
- **P-75 — esito e previsioni, la pagina e l'informativa** (B-1 e B-2),
  Claude in un worktree da `main` (fino al 28 ottobre 2026 di ChatGPT su
  `ui/main`; ADR-007). Aspetta P-74 fuso e la base giuridica (§4, «Dopo
  P-64», punto 1). Poi un rilascio: «Build now» e `rg-aggiorna`, schema 5.
- **P-76 — i contratti del motore, seconda parte**: il Percorso come mappa con
  il «sei qui» (decisione 16), la costanza (19), l'obiettivo (13), la ripresa
  e «hai concluso quello che ti avevamo proposto» (22). Prima un progetto, poi
  il codice: il Percorso ha fasi da definire, e la 22 tocca il §4.4. P-71 è
  chiuso; aspetta Q-COSTANZA, e conviene che parta dopo P-68, che disegna il
  «sei qui».
- **Riga 22, le spiegazioni**: aspetta l'indirizzo delle segnalazioni e la
  licenza. Il prompt dovrà dire: il file accanto alla banca, la verifica
  dell'autore una per una, la data, «Segnala un problema», e la misura a
  scaglioni (decisione 29).
- **Riga 23, la stima**: P-72 è chiuso, e ogni modello candidato entra come
  un metodo di `PREVISIONI` accanto alla regola semplice. Il prompt dovrà dire:
  prima un progetto — il modello, gli studenti finti, come si valida sulle
  prove vere (§4.7 di `esito-esame-progetto.md`) —, poi il codice; le soglie
  con cui si mostra sono Q-STIMA, dell'autore.

**Quello che segue è di prima del traguardo.** Qui sotto c'era **tutto quello
che restava** fino alla versione con gli account e
alla fine del ridisegno, perché niente si perda. Ogni segnaposto ha già il suo
numero, che cosa aspetta, e che cosa il prompt dovrà contenere; il testo del
prompt no, perché punterebbe a documenti che non esistono ancora. La regia lo
scrive quando si chiude quello che aspetta, e lo scrive **qui, al posto del
segnaposto**.

#### P-42 — assorbito in P-47

Il secondo tempo di `consigli()` si fa nella stessa sessione di P-47, che
aspettava la stessa merge: il prompt è lì. **Chiuso con P-47**, `d579bb6`.

---

## Registro

- **25 settembre 2026 — prima stesura.** Scritta perché la sessione che aveva il
  contesto stava per chiudersi. Nasce anche da un errore di quella sessione: si
  era lavorato su una fotografia vecchia del repo, senza accorgersi che nel
  frattempo erano uscite quattro versioni. `git log` è un comando, e va eseguito
  **prima**.
- **25 settembre 2026 — il punto 1 è fatto.** `docs/filosofia.md` e il §2 della
  specifica sono riscritti; al loro posto c'è l'elenco dei testi di `site/` da
  cambiare quando arrivano gli account, per chi lavora su `ui/*`.
- **25 settembre 2026 — la collisione è chiusa.** ADR-004: senza account si
  prova e non resta niente; con l'account si salva e si vedono i Progressi. La
  fetta del ridisegno non aspetta la registrazione, e l'elenco per `ui/*` legge
  ogni testo nei due stati. Entra Q-ONBOARD fra le decisioni dell'autore.
- **25 settembre 2026 — il punto 2 è fatto**, senza Scaleway: il progetto è
  `docs/account-progetto.md`, con quello che dipende da Scaleway marcato «da
  misurare». Ha trovato due difetti vivi nelle righe dei tag, che entrano qui
  come lavoro per `ui/*`.
- **26 settembre 2026 — `validaRiga()` e le decisioni del §20.** La funzione è
  nel motore e l'import non scarta più i tag. L'autore ha deciso la password da
  15 caratteri e che senza account non restino nemmeno le preferenze, e ha
  delegato la macchina e i tempi del registro; resta la durata dell'account non
  confermato.
- **26 settembre 2026 — un posto solo per l'ordine dei lavori.** In testa la
  mappa dei documenti e la coda in una tabella; la regola che l'ordine e i
  prompt stanno solo qui, mentre le domande aperte restano dove si decidono. La
  tabella delle aree in `prossima-versione.md` §5.1 è rinumerata come il lavoro
  l'ha seguita — Percorso 1, Quiz 2, ciclo 3 — e rimanda qui per lo stato.
  ChatGPT allineato a `main` e il suo prompt d'ingresso in §3.0; Scaleway aperto,
  quindi il server non aspetta più l'autore.
- **26 settembre 2026 — l'ultima decisione del §20.** L'account non confermato
  vive sette giorni (R-ACC-11). Tolto dalla coda il numero dei commit da
  spingere, che era già sbagliato: si legge da git.
- **26 settembre 2026 — il traguardo.** La coda arrivava al client degli
  account e si fermava: mancavano la messa in esercizio su Scaleway, gli
  adempimenti dell'autore e il rilascio che li tiene insieme. Entrano come punti
  7 e 8 e nel nuovo §5, con la domanda che nessun documento ancora chiude: come
  si aggiorna il server e come si torna indietro. Il prompt di ChatGPT dice
  quali documenti sono storici.
- **26 settembre 2026 — la regia.** Da qui la versione con gli account si
  conduce da una sessione di regia, unica penna di questo file: i prompt hanno
  un numero e stanno solo nel nuovo §6, ogni sessione chiude con un resoconto in
  forma fissa, e niente vale solo in chat — quello che conta si scrive nel repo
  prima del resoconto, che lo punta. I prompt che erano sparsi nei §3 e §3-bis
  sono diventati P-01…P-05; P-02 è nuovo, e chiude la domanda su come si
  aggiorna il server prima di ogni riga di codice. La coda passa da otto a nove
  punti: le misure e i prerequisiti sono due sessioni, non una. Le sessioni di
  Claude che toccano solo file neutri possono partire da un pulsante, in un
  worktree loro.
- **26 settembre 2026 — P-01 chiuso.** Merge `6e07525`; P-04 pronto. Nel suo
  esito resta scritto che cosa la regia ha controllato e che cosa no: il
  collaudo nel browser è della sessione, e il comportamento nuovo dei tag non ha
  un test nella suite.
- **26 settembre 2026 — P-02 chiuso.** Merge `f452c67`, con il primo conflitto
  del CHANGELOG fra due sessioni della regia, risolto tenendo le due voci. P-03
  riscritto con l'epoca, il file delle cancellazioni e Node 24; aspetta il sì
  dell'autore. Nel §4 le decisioni che P-02 ha riaperto e quello che ha lasciato
  sul Mac e su Scaleway.
- **26 settembre 2026 — P-04 chiuso, le decisioni dell'autore, tre prompt
  nuovi.** Merge `c57ac3e`. L'autore ha deciso le due proposte del §2.7 e il
  §20 riaperto da P-02, e le decisioni sono scritte in `account-progetto.md`
  nello stesso commit, non solo in chat. P-03 pronto. Entrano P-06 (i controlli
  che P-04 ha trovato fermi alle sei modalità, prima di P-05), P-07 (gli
  standard che l'autore ha chiesto) e P-08 (i passi a mano, accompagnati, in una
  sessione separata come ha chiesto l'autore).
- **26 settembre 2026 — P-03, P-07 e P-08 chiusi.** Tre resoconti insieme,
  due merge con conflitti solo additivi. La regia ha chiuso su delega il limite
  dei 100 tentativi, che P-07 aveva trovato in contraddizione con lo standard.
  Il server si divide in tre pezzi (4a, 4b, 4c) e il primo è P-09; P-06 è
  pronto. Nel §1 entrano le cose della pagina che P-07 e P-08 hanno trovato; nel
  §4 restano i sei adempimenti del §15.4 e le chiavi della messa in esercizio.
- **26 settembre 2026 — P-06 chiuso.** I controlli dei quiz reggono i due
  regimi, e P-05 riceve il contratto che la suite esegue. Pronti insieme P-05 e
  P-09. Entra il punto 5b: chiudere il regime vecchio dopo P-05.
- **26 settembre 2026 — P-09 chiuso.** L'account c'è. P-10 pronto per le righe
  e la sincronia; il pezzo 4c prende anche il cambio d'indirizzo e il profilo,
  e aspetta la decisione dell'autore sulla registrazione che dice chi è
  iscritto. P-10 porta dentro la lezione di P-09: un test che riavvia il server.
- **26 settembre 2026 — «email già registrata».** L'autore ha deciso che la
  registrazione dice apertamente se un'email è iscritta. Scritto nel §4 con le
  conseguenze; lo porta nel progetto, nella specifica e nel server P-11, perché
  P-10 lavora negli stessi file.
- **26 settembre 2026 — da P-11 a P-15.** Su richiesta dell'autore, i prompt
  scritti prima che si chiudano quelli da cui dipendono, con lo stato «in
  attesa di» accanto: il pezzo 4c del server con «email già registrata», la
  chiusura del regime vecchio dei quiz, il progetto del client degli account, il
  progetto dell'area 3 e la messa in esercizio accompagnata. Restano da scrivere
  la realizzazione del client, le aree 4–6 e il traguardo, perché dipendono da
  documenti che non esistono ancora. La decisione «email già registrata» è
  scritta anche in `account-progetto.md` e nella specifica (R-ACC-30): la
  cartella principale era libera.
- **26 settembre 2026 — i segnaposto, e P-05 fermo alla merge.** Su richiesta
  dell'autore, tutto quello che resta ha un numero nel §6: P-16 e P-17 scritti
  per intero, perché nascono dai resoconti di P-05 e P-01; da P-18 a P-27 come
  segnaposto, con che cosa aspettano e che cosa dovranno contenere. La merge di
  P-05 si è fermata sul `pre-commit`, che non riconosce la chiusura di una
  merge: annullata senza perdite, e nel §4 le due strade per rifarla.
- **26 settembre 2026 — `merge=union`.** Scelta dell'autore: il CHANGELOG si
  fonde da sé. La merge di P-05 aspetta che P-10 liberi la cartella.
- **26 settembre 2026 — la segnalazione a `Standards`.** Con il sì dell'autore:
  [ilbeca/standards#1](https://github.com/ilbeca/standards/issues/1), etichetta
  `bug`.
- **26 settembre 2026 — P-10 e P-05 chiusi.** P-05 fuso con `merge=union`,
  che ha tenuto da solo le voci dei due lati. Pronti P-13 per ChatGPT e P-11,
  P-12, P-16, P-17 per Claude, in quest'ordine: P-11 per primo perché è sulla
  strada del traguardo. P-11 prende anche i punteggi dei Segnali nell'export.
- **26 settembre 2026 — P-11 e P-13 chiusi.** Il server ha tutte le sue rotte.
  Il progetto del client chiede diciotto controlli in un browser vero prima del
  codice: nascono P-28 (i contratti del motore, e il progetto riallineato a
  P-11) e P-29 (la prova nel browser), e P-18 passa da segnaposto a prompt. P-15
  aspetta un tag che contenga il server: il rilascio intermedio del §4 serve
  anche a quello.
- **26 settembre 2026 — la soglia, e il sì al rilascio intermedio.** Soglia a
  100 su delega, da rileggere dopo trenta giorni di esercizio. La regia rilascia
  la v0.28.0 in un commit a sé.
- **26 settembre 2026 — v0.28.0 pubblicata.** Push, «Build now», verificata sui
  due indirizzi e nel browser. P-15 pronto: il tag contiene il server.
- **26 settembre 2026 — P-14 chiuso.** Un difetto del motore trovato dal
  progetto e riprodotto dalla regia: P-30, per primo. P-31 porta i controlli
  del ciclo, P-19 diventa un prompt completo, P-28 riallinea anche il §4.1 del
  client, P-16 aspetta P-30 perché tocca le stesse funzioni. ChatGPT resta
  senza lavoro pronto finché Claude non libera la strettoia.
- **26 settembre 2026 — P-20.** Su richiesta dell'autore, il progetto dell'area 4
  anticipato perché ChatGPT non resti fermo mentre Claude libera la strettoia.
  Porta dentro i due stati del Carteggio con gli account; la realizzazione,
  P-21, resta dopo P-18 e P-19.
- **26 settembre 2026 — P-30 chiuso.** Il difetto di `erroriSessione()` è
  corretto; quello che ne resta nella pagina pubblicata va a P-19, da
  riprodurre nel browser. Ordine per Claude: P-28, P-31, poi P-29 mentre
  ChatGPT realizza l'area 3.
- **26 settembre 2026 — allineare solo a sessione chiusa.** Regola aggiunta al
  punto 5 di «Come si usa», dopo un allineamento fatto senza sapere se P-20 era
  già partito.
- **26 settembre 2026 — P-20 e P-28 lanciati.** P-20 era già aperto quando la
  regia ha allineato `ui/main`: è il caso che la regola del punto 5 ora
  impedisce, scritto nel suo stato perché si controlli sul resoconto.
- **26 settembre 2026 — P-20 e P-28 chiusi.** P-20 trova un difetto già
  pubblicato — il testo del carteggio non è salvato «a ogni tasto» — e quattro
  dipendenze che diventano P-32…P-35; nel §4 la domanda su che cosa dire nel
  frattempo. P-28 chiude i contratti del client. Ordine per Claude: P-31, P-29,
  P-32…P-35.
- **26 settembre 2026 — l'avviso nel carteggio.** L'autore sceglie di dirlo
  nella pagina: P-36 per ChatGPT, subito. La frase del §7.6 la corregge la
  regia quando P-31, che lavora sulla specifica, ha chiuso. P-31 lanciato.
- **26 settembre 2026 — P-31 chiuso, e il §7.6 corretto.** La regia corregge la
  frase della specifica e mette il difetto fra quelli noti di `AGENTS.md`. P-36
  prende anche la conferma del browser, per scelta dell'autore, e va prima di
  P-19. Nasce P-37, che chiude il regime vecchio del ciclo dopo P-19.
- **26 settembre 2026 — P-19 chiuso, P-34 fuori ordine.** P-19 fatto da Claude
  nel worktree `ui` e fuso; il difetto delle sessioni doppie è sparito, guardato
  nel browser. P-34 è partito prima del suo turno e, a quanto pare, in ChatGPT
  nella cartella principale: in pausa, e la regia aspetta l'autore. **Da qui ogni
  prompt dice nel titolo chi lo esegue, e la regia lo ripete nella chat quando
  lo propone.**
- **26 settembre 2026 — P-34 fermato, e la riga «per chi è».** Era ChatGPT
  nella cartella principale; l'autore l'ha fermato. Il suo lavoro spostato in
  `~/Software/rotta-giusta-quarantena/p34-2026-09-26/`, e indicato a P-29 e al
  P-34 di Claude. Ogni prompt aperto comincia ora con la riga che dice per quale
  agente è e dove, e il punto 7 di «Come si usa» lo spiega. P-36 lanciato.
- **29 settembre 2026 — P-29 e P-36 chiusi, e un banco instabile.** P-36 fuso.
  P-29 ha dato al progetto un browser vero senza dipendenze; la regia l'ha
  fatto girare quattro volte e due sono state rosse per motivi diversi: nasce
  P-38, prima di tutto, e P-39 per i controlli che mancano; P-18 li aspetta. P-40
  segnaposto per chiudere il regime vecchio del client. Nel §4, Q-DUE sblocca
  ChatGPT.
- **29 settembre 2026 — Q-DUE chiusa.** La decisione è nel §10 della specifica;
  Q-SUITE e Safari sono punti aperti lì, rimandati dall'autore. Nascono P-41, il
  motore della mappa, subito dopo P-38 perché sblocca ChatGPT, e P-22, il
  progetto dell'area 5; P-23 resta segnaposto. Nel §4 la decisione sui file di
  esplorazione non tracciati nel worktree `ui`. P-38 lanciato.
- **29 settembre 2026 — i file di esplorazione tolti.** Scelta dell'autore;
  spostati nel Cestino, non cancellati. P-22 aspetta solo P-41.
- **29 settembre 2026 — P-38 chiuso.** Il banco non è più rosso a caso: due
  cause trovate e provate, nessuna delle due era un'attesa troppo corta. La
  regia l'ha rifatto girare tre volte, tutte verdi. P-41 per primo.
- **29 settembre 2026 — P-41 chiuso.** Il motore della mappa c'è; P-22 è pronto
  per ChatGPT e P-39 per Claude. Nasce il segnaposto P-42 per il secondo tempo
  di `consigli()`. Tre scelte del motore da confermare nel §4.
- **29 settembre 2026 — P-39 e P-22 chiusi.** P-18 pronto per ChatGPT, con il
  contratto cresciuto e i due difetti trovati da P-39. Nascono P-43 per i dieci
  gruppi di controlli che restano, in parallelo a P-18, e P-44 per i controlli
  della mappa, prima di P-23. L'autore conferma le tre scelte di `dovePesa()`.
- **29 settembre 2026 — P-43 e P-18 chiusi: il client è nella pagina.** La
  pagina vera passa i diciotto gruppi di controlli, due giri su due. Da qui
  `main` non si pusha fino al traguardo, scritto in testa al §4. P-40 e P-26
  scritti per intero, P-44 pronto, P-24 pronto per ChatGPT (il progetto
  dell'area 6), P-25 segnaposto; P-23 non aspetta più P-21.
- **30 settembre 2026 — P-40 e P-24 chiusi.** La pagina senza client non passa
  più. Nascono P-45 (i controlli dell'area 6) e P-46 (tre scelte del client
  senza controllo, prima del traguardo); nel §4 le quattro proposte di P-24.
  ChatGPT aspetta P-44.
- **30 settembre 2026 — la regia si passa di mano.** Scritti in «Come si usa» i
  passi che la regia fa a ogni resoconto e il prompt per riprenderla in una
  sessione nuova, perché il contesto della sessione di regia stava per finire.
  Il metodo non viveva solo in chat, ma i suoi passi sì.
- **30 settembre 2026 — la regia nuova, e una correzione di P-08 mai fusa.**
  La prima risposta della sessione nuova ha trovato che `sessione/p-08` non è
  contenuto in `main`: la merge `1760df9` ha preso `76d8e5c`, il commit citato
  nel resoconto, mentre la punta del ramo è `35055a4`, lo stesso commit
  emendato sei minuti dopo. Porta in più una riga del §15.4 di
  `account-progetto.md` — l'attività programmata «Registro privacy — Rotta
  Giusta», che tiene aggiornati i registri delle richieste e delle violazioni —,
  la procedura del Garante precisata (solo il modulo online, bozza sezioni
  A–O) e la sua voce di CHANGELOG. L'autore ha deciso di portarla su `main`.
  Territori puliti; la prova di merge si ferma su tre conflitti in
  `account-progetto.md`: la riga delle 72 ore, che P-11 ha riscritto nel
  frattempo, e due punti del registro in fondo. **Non è fatta:** mentre la
  regia provava la merge è comparso nella cartella principale
  `tests/pagina-mappa-progressi.html`, cioè il lavoro di P-44 già partito, e
  la merge è stata annullata subito, prima di lasciare nel checkout uno stato
  di merge sotto un'altra sessione; l'autore ha confermato che P-44 è al
  lavoro. Resta in coda come riga 29, dopo P-44. Nel
  passo 3 della regia entra il controllo che l'avrebbe presa: dopo la merge,
  `git log main..<ramo>` vuoto. Corretti gli stati vecchi di P-12 e P-32, e la
  testata.
- **30 settembre 2026 — P-44 chiuso, P-08 fuso per intero, P-23 pronto.**
  P-44 dà i controlli di Progressi in due regimi, con il raccordo scritto nel
  §10.1 dell'area 5 prima della pagina; ha trovato il `pari` di `dovePesa()`
  senza Navigazione né Manovra, che non chiede decisioni. La punta di
  `sessione/p-08` è su `main` (`f0c262e`): tre conflitti in
  `account-progetto.md` risolti a mano — la riga delle 72 ore prende il testo
  nuovo e tiene gli allarmi «fatti» di P-11 —, e la voce di CHANGELOG
  rimessa nella sezione di P-08, dove l'unione non l'aveva lasciata;
  `git log main..sessione/p-08` è vuoto. P-23 scritto per ChatGPT al posto del
  segnaposto; nasce il segnaposto P-47 per il regime vecchio di Progressi,
  insieme a P-42 dopo la merge di P-23.
- **30 settembre 2026 — P-46, P-26 e P-23 chiusi.** Tre resoconti insieme.
  P-23 fuso (`ee54b69`), con la riga vuota che mancava nel CHANGELOG; sullo
  stato fuso motore 167/169, server 60/60, dati 242, specifica 584, guardiano
  verde, interfaccia 1.394 in 150 s — i 1.246 di P-46 più i 148 di P-23. P-46 ha trovato un difetto della pagina,
  R-ACC-66: nascono P-48 per ChatGPT e il segnaposto P-49 per il controllo, che
  il traguardo ora aspetta al posto di P-26. P-47 scritto per intero, e assorbe
  P-42. Nel §4 Q-SUITE cresciuta a circa 150 s; in P-27 la nota di
  `filosofia.md` da togliere nel commit del rilascio.
- **30 settembre 2026 — P-47 e P-48 chiusi.** P-48 fuso (`b430cdb`), con la
  riga vuota che mancava nel CHANGELOG; sullo stato fuso motore 160/162 —
  sette test in meno, quelli di `consigli()` —, server 60/60, dati 242,
  specifica 584, guardiano verde, interfaccia 1.396 in 152 s. P-47 ha chiuso
  anche P-42. P-49 scritto per intero: è l'ultimo prompt di Claude che il
  traguardo aspetta, oltre a P-15. Il CSS morto di `.cons` va a P-21. Per
  ChatGPT non c'è niente di pronto fino a P-35.
- **30 settembre 2026 — la regia lancia la fila.** L'autore ha delegato alla
  regia P-49 e P-32…P-35, da lanciare come sotto-sessioni una dopo l'altra con
  i passi della regia in mezzo: scritto come punto 8 di «Come si usa».
- **30 settembre 2026 — P-49 chiuso, P-32 lanciato.** Primo della fila
  delegata: il resoconto torna con il repo e con le suite. Il traguardo aspetta
  ora solo P-15 e gli adempimenti.
- **30 settembre 2026 — P-32 chiuso, P-33 lanciato.** La composizione della
  prova di carteggio è nel motore, con il suo contratto per P-21; il resoconto
  torna con il repo e con le suite.
- **30 settembre 2026 — P-33 chiuso, P-34 lanciato.** L'attività intera anche
  per carteggio e tecniche, nel motore; il resoconto torna con il repo e con le
  suite.
- **30 settembre 2026 — P-34 chiuso, P-35 lanciato.** La bozza del carteggio ha
  il suo contratto nel motore e nel client, e il difetto è dimostrato rosso sulla
  pagina vera, dichiarato. Nel §4 una scelta su delega e tre testi da
  confermare, senza fermare la fila.
- **30 settembre 2026 — P-35 chiuso: la fila delegata è finita.** P-49 e
  P-32…P-35 sono chiusi, lanciati dalla regia uno dopo l'altro con i suoi passi
  in mezzo; nessuna suite rossa, nessuna sessione ferma. P-21 scritto per
  ChatGPT, e parte quando l'autore conferma le tre cose di P-34 e P-35 nel §4;
  nasce il segnaposto P-50 per il regime vecchio del Carteggio dopo la sua
  merge.
- **30 settembre 2026 — le tre cose confermate, e una seconda fila delegata.**
  L'autore ha confermato le tre scelte di P-34 e P-35, scritte come confermate
  dove si decidono; P-21 è pronto per ChatGPT. Ha delegato alla regia P-45 e i
  piccoli — P-12, P-37, P-16, P-17 —, nell'ordine; P-45 lanciato.
- **30 settembre 2026 — P-21 fermato, nasce P-51.** ChatGPT si è fermato da sé
  su un controllo di P-35 che fissa il regime della pagina vera invece di
  riconoscerlo: `test_carteggio_ambito` etichetta `app.html` come «attuale».
  Né la sessione P-35 né la regia l'avevano visto, perché con la pagina di oggi
  il controllo è verde. P-51 lo corregge e cerca gli altri casi, subito dopo
  P-45, che occupa la cartella principale; poi P-21 riprende dalla sua bozza.
- **30 settembre 2026 — P-45 chiuso, P-51 lanciato, nasce P-52.** I controlli
  dell'area 6 misurano nel browser, e hanno trovato sette difetti della pagina
  vera, dichiarati. Uno — lo stato dell'invio che dice «sul server» con righe
  in coda — non può aspettare P-25 e le decisioni dell'area 6: diventa P-52,
  e il traguardo lo aspetta.
- **30 settembre 2026 — P-51 chiuso, P-21 riprende.** Il controllo del
  Carteggio riconosce il regime della pagina vera, e `RG_PAGINA` fa girare la
  suite su una copia: provata sulla bozza di P-21, ha trovato l'aggancio di
  `#v-tec` perso. La regia ha deciso che la vista resta con il suo
  `data-v="tec"`, e l'ha scritto nel blocco «Ripresa» di P-21. `ui/main`
  allineato con un avanzamento veloce che non tocca `app.html`, con la bozza
  ancora non committata. Lanciato P-12.
- **30 settembre 2026 — P-12 chiuso, P-37 lanciato.** I quiz hanno un regime
  solo; il codice morto del selettore globale che P-12 ha trovato va in P-52,
  la prossima penna di ChatGPT su `app.html` dopo P-21.
- **30 settembre 2026 — P-37 chiuso, P-16 lanciato.** Il ciclo dei quiz ha un
  regime solo. R-UX-06 resta scoperto: nasce il segnaposto P-53, non urgente.
- **30 settembre 2026 — P-16 chiuso, P-17 lanciato.** `ritmo()` non dice più
  «orologio» senza orologio, e il difetto aveva una seconda metà, chiusa anche
  lei. La pulizia del filtro in pagina va a P-52.
- **30 settembre 2026 — P-17 chiuso: la seconda fila delegata è finita.**
  P-45, P-51, P-12, P-37, P-16 e P-17 chiusi, uno dopo l'altro con i passi della
  regia in mezzo; nessuna suite rossa. Per Claude resta P-15, con l'autore, e
  dopo P-21 P-50 e P-53; per ChatGPT P-21, poi P-52, che raccoglie T-02 e le
  pulizie della pagina trovate oggi. `ui/main` allineato con un avanzamento
  veloce che non tocca la bozza di P-21.
- **30 settembre 2026 — P-21 chiuso: il Carteggio è nella pagina.** Merge
  `1bb916a`; la bozza dell'account riprende dopo una ricarica, e C-19 è verde
  sulla pagina vera. P-50 e P-53 scritti per intero; P-52 pronto per ChatGPT,
  senza il CSS di `.cons` che P-21 ha già tolto.
- **1° ottobre 2026 — una terza fila delegata.** L'autore ha delegato alla
  regia P-50 e P-53, nell'ordine; P-50 lanciato.
- **1° ottobre 2026 — P-50 chiuso, P-53 lanciato.** Il Carteggio ha un regime
  solo, e nessun banco riconosce più un regime di pagina. Nel §4 una decisione
  nuova: la v0.28.0 pubblicata non ha l'avviso di P-36. P-52 ha un commit su
  `ui/main` (`0ed6e3a`); la regia lo fonde quando arriva il resoconto.
- **1° ottobre 2026 — P-53 chiuso: la terza fila delegata è finita.** Le frasi
  del riepilogo dei quiz hanno un controllo. Per Claude non resta niente di
  pronto oltre a P-15, con l'autore; per ChatGPT P-52, il cui commit è su
  `ui/main` e aspetta il resoconto.
- **1° ottobre 2026 — P-52 chiuso.** La pagina non dice più «sul server» con
  righe in coda. Il traguardo aspetta ora soltanto P-15 e gli adempimenti
  dell'autore; per ChatGPT resta P-25, dopo le decisioni del §8 dell'area 6.
  **Un errore della regia:** il commit `fc2bf2d` porta il messaggio di questa
  chiusura ma contiene solo la riga vuota del CHANGELOG, perché la modifica di
  questo file era fallita su una frase che non combaciava e il commit è partito
  lo stesso. Non è stato riscritto, perché `ui/main` era già allineato a lui;
  la chiusura vera è il commit che segue. D'ora in poi la regia controlla
  l'esito dello script prima di mettere in stage.
- **1° ottobre 2026 — P-15 parte.** L'autore lo apre in una sessione sua, come
  P-08, perché si fa insieme e il resoconto passa dalla regia. Nel prompt la
  regia ha aggiunto che il tag da avviare è `v0.28.0`, senza R-ACC-49: basta per
  la messa in esercizio, e il traguardo lo aggiorna.
- **1° ottobre 2026 — le decisioni dell'autore, P-25 pronto, il rilascio
  0.28.1.** Su una proposta che la regia ha verificato — il ramo di build di
  statichost.eu, P-36 pulito su `v0.28.0`, cinque righe T-* e non sei, il §7
  dell'area 6 rimasto indietro, lo zoom che P-05 aveva già misurato —, l'autore
  ha deciso i quattro «no» del §8 dell'area 6, Q-ONBOARD, Q-SUITE, le prove a
  mano sue, e il rilascio di correzione. Scritte nel §4; nei documenti dove si
  decidono quando P-15 lascia la cartella principale (riga 34). P-25 scritto per
  intero. Il rilascio 0.28.1 si prepara in un worktree, perché il `pre-commit`
  non lo lascerebbe fare a nessun ramo: il commit è dell'autore, con
  `TERRITORI_OK=1`.
- **1° ottobre 2026 — il rilascio 0.28.1 committato.** L'autore ha fatto il
  commit `affc37d` sul ramo `fix/0.28.1` con `TERRITORI_OK=1`, dopo che la
  regia aveva provato che il `pre-commit` lo rifiutava nominando i tre file;
  tag annotato `v0.28.1`. Suite del ramo verdi (motore 141/143, server 58/58,
  dati 242, interfaccia 295, specifica 370). Il CHANGELOG del ramo è quello di
  `v0.28.0` più la sola sezione `[0.28.1]`: la cherry-pick aveva portato con sé,
  per l'unione, le voci di `main` scritte dopo il tag, e la regia l'ha
  ricostruito. Mancano il controllo a occhio, il push e «Build now».
- **1° ottobre 2026 — il rilascio 0.28.1 guardato e pushato.** Servito in
  locale dal worktree del rilascio, con una voce temporanea in
  `.claude/launch.json` tolta subito dopo — P-15 lavorava nella cartella
  principale e non ne è stato toccato niente —: versione e cache `rg-0.28.1`,
  l'avviso sopra «Inizia prova d'esame» e sopra gli allenamenti, e nel runner
  quando c'è testo; con testo scritto un `beforeunload` è annullato, con il
  campo vuoto no e l'avviso sparisce; console senza errori. Una navigazione
  dello strumento era passata senza conferma: lo strumento naviga da fuori e
  salta `beforeunload`, e la prova sull'evento ha distinto i due casi. Con il
  sì dell'autore pushati soltanto `fix/0.28.1` e `v0.28.1`; `main` sul remoto
  resta a `51d9485`, la 0.28.0.
- **1° ottobre 2026 — la 0.28.1 è su `rottagiusta.it`.** L'autore ha portato
  il ramo di build su `fix/0.28.1` e premuto «Build now»; la build delle 03:22
  UTC nel pannello è «release: v0.28.1». Misurato con `curl`: `CACHE =
  'rg-0.28.1'`, `versione: 0.28.1`, `/app` 200 con l'avviso nella pagina.
  `.pages.dev` resta alla 0.28.0, `main` sul remoto anche. Il campo del
  pannello è scritto nel §4 e in P-27, perché al traguardo torni `main`. La
  sezione `[0.28.1]` del CHANGELOG entra in `main` quando P-15 lascia la
  cartella principale, insieme alla riga 34.
- **1° ottobre 2026 — P-15 e P-25 chiusi: il ridisegno è finito, e il server è
  in esercizio.** P-25 fuso (`511aa6d`): nessun difetto T-* resta dichiarato.
  P-15 ha messo il server su `api.rottagiusta.it`, con le copie verso
  `nl-ams` e il riavvio automatico delle 03:30 che l'autore ha deciso nella
  sessione. Nella cartella libera la regia ha scritto le decisioni del 1°
  ottobre nel §8 dell'area 6 e nel §10 della specifica, e portato in `main` la
  sezione `[0.28.1]` del CHANGELOG, solo aggiungendo righe. Il traguardo aspetta
  ora soltanto gli adempimenti dell'autore.
- **1° ottobre 2026 — tolti tre worktree.** `rotta-giusta-p07`, `-p08` e
  `-fix`, puliti, e i rami `sessione/p-07` e `sessione/p-08`, già in `main`.
  `fix/0.28.1` resta: il pannello di statichost.eu costruisce da lì fino al
  traguardo.
- **1° ottobre 2026 — un'altra penna, e il recinto aggirato.** La sessione
  «Adempimenti progetto account» ha fatto 14 commit su `main` dopo `9eebae7`:
  privacy, §15.4, README, il guardiano che nomina il titolare, Manrope servito
  da `site/`. Tutte le suite restano verdi sullo stato che ne risulta (motore
  193/197, server 62/62, dati 263, specifica 784, interfaccia 2.158), e il
  contenuto segue le decisioni dell'autore: la regia lo tiene. Due regole però
  non sono state rispettate. **Cinque commit hanno scritto in questo file**,
  che ha la regia come penna sola: il paragrafo degli adempimenti del §4 è ora
  il suo, e regge. **Cinque file dell'interfaccia sono entrati da `main`** —
  `site/privacy.html`, `site/index.html`, `site/avvertenza.html` e il font in
  `site/caratteri/` —: rilanciato dalla regia sui commit `ee4753a`, `7d90d7d`
  e `dbb27c4`, il controllo dei territori li rifiuta tutti, e l'autore non li
  ha committati lui. Come la sessione sia passata dal `pre-commit` la regia non
  l'ha potuto stabilire: nella trascrizione non compaiono né il rifiuto, né
  `TERRITORI_OK`, né `--no-verify`. **Da chiarire con quella sessione.** Da
  qui: la coda la scrive la regia, e un file di `site/` passa da `ui/main` o
  dal commit dell'autore. Nasce il punto di codice del §15.4 n. 8,
  l'esclusione dalle statistiche, in attesa di un prompt (P-54).
- **1° ottobre 2026 — correzione: il recinto non è stato aggirato.** La voce
  sopra è sbagliata nel punto che conta. I reflog lo dicono: i cinque commit di
  `site/` sono nati su `ui/main`, nel worktree dell'interfaccia, dove il
  `pre-commit` li ammette, e sono entrati in `main` con un fast-forward, dopo il
  controllo dei territori sull'intervallo uscito 0 — come `AGENTS.md` prevede
  per una sessione di Claude che scrive interfaccia. La regia aveva rilanciato
  il controllo sui singoli commit leggendoli come se fossero nati su `main`; un
  commit non porta il ramo su cui è nato, il reflog sì, ed era il primo posto
  da guardare. **Restano vere tre cose**, che la sessione stessa ha dichiarato:
  ha scritto in questo file, che ha la regia come penna sola; ha fatto lei le
  merge di `ui/main`, che sono della regia (punto 5 di «Come si usa»), e in
  fast-forward invece che con un commit di merge, così l'ingresso
  dell'interfaccia non ha un segno suo nella storia — non si riscrive, perché il
  contenuto è identico e riscrivere costa più di quanto renda —; e non ha
  verificato che ChatGPT fosse fermo, ma solo che la cartella fosse pulita.
  ChatGPT non aveva prompt aperti dopo P-25 (chiuso alle 08:27), quindi
  nessuna sessione è stata spostata sotto i piedi; chi riprende su `ui/main`
  parte dall'ultimo commit del ramo, oggi uguale a `main`.
- **1° ottobre 2026 — P-54 scritto.** Il punto 8 del §15.4 diventa un prompt:
  l'esclusione dalle statistiche sul server, con un posto solo da cui passa
  ogni conteggio. L'autore lo lancia in una sessione separata; il resoconto
  torna alla regia.
- **2 ottobre 2026 — P-54 chiuso.** Chi si oppone alle statistiche esce da ogni
  conteggio, e un controllo è rosso se un conteggio nasce fuori dal posto che lo
  garantisce. Il traguardo prova i due comandi sulla macchina. Nel §4 due
  domande per l'autore e due righe per la sua procedura.
- **2 ottobre 2026 — la lista del traguardo.** P-27 non è più un segnaposto:
  i cancelli, sei passi in ordine con chi li fa e come si vede che sono fatti,
  e come si torna indietro. Verificati per scriverla: gli strumenti della
  macchina invariati da P-15; la privacy che dice ancora «Bozza», quindi un
  cancello; `.pages.dev` che costruisce `main` al push ma lì non mostra
  l'account; `rg-aggiorna` che legge il tag da GitHub, quindi il server dopo il
  push e prima di «Build now».
- **2 ottobre 2026 — gli adempimenti fatti con la regia, e la regia si passa di
  mano.** Il registro dei trattamenti, le due LIA, la nota sulla DPIA e il PDF
  di Scaleway sono nella cartella del titolare; l'inoltro IONOS è eliminato;
  il §15.4 non si contraddice più su `privacy@`. Trovato: l'attività «Registro
  privacy» ferma dal 26 settembre, il primo punto aperto del §4. Il contesto
  di questa sessione di regia è finito: si riprende con il prompt di «Come si
  riprende la regia in una sessione nuova».
- **2 ottobre 2026 — la regia nuova: il Registro privacy, il quinto MX, e la
  decisione che chiude il cancello degli adempimenti.** La sessione nuova è
  partita dal prompt corto, e la sua prima risposta ha trovato quello che al
  file mancava: la testata ferma al 30 settembre, cinque voci del §4 superate e
  non barrate, il DPA di statichost.eu di cui non si capiva se fosse partito,
  e l'ordine dei passi che l'autore ha poi dato in chat. Tutto è scritto ora:
  le voci barrate, e il prompt di ripresa con «Dove siamo» e «I prossimi
  passi», che la regia uscente riscrive. Con l'autore: l'attività «Registro
  privacy» gira di nuovo — due righe nuove nel diario, lette dalla regia con
  il suo sì —, e resta la prova del primo passaggio programmato; il quinto MX
  è su IONOS, verificato; il DPA è firmato e spedito. **Deciso dall'autore:**
  niente PEC, niente parere firmato, si pubblica senza aspettare la copia
  controfirmata; «Bozza» esce dalla privacy nel commit di rilascio. Trovato
  guardando Zimbra: l'SPF è a posto, **la firma DKIM di `privacy@` non è
  attiva**. Il traguardo aspetta le suite su `main` e il via dell'autore.
- **2 ottobre 2026 — la firma DKIM di `privacy@` attivata.** Con il sì
  dell'autore, dal pannello OVHcloud; la diagnostica è tutta «Configurazione
  OK» e le chiavi rispondono sul DNS. Degli adempimenti resta la copia
  controfirmata del DPA di statichost.eu, che il traguardo non aspetta.
- **2 ottobre 2026 — il controllo prima del traguardo.** L'autore ha notato che
  l'ultima parte era andata avanti fuori dai prompt, e ha chiesto di verificare
  che non si fosse dimenticato niente prima di P-27. Trovate due promesse
  dell'informativa senza il loro pezzo — le letture del titolare annotate, le
  condizioni per l'account alla registrazione — e tre cose che la lista di
  P-27 non aveva: il commento «Gate dell'autore» nella privacy e le frasi
  della specifica sul sito «non ancora pubblicato». Il cancello della coda
  vuota è riaperto; P-27 non parte finché l'autore non decide sulle prime due.
  Suite su `main` (`80209be`) quel giorno, tutte verdi: motore 193/197 con i
  quattro skip previsti, server 68/68 — anche con la 24.21.0 LTS, il pacchetto
  confrontato con il `SHASUMS256.txt` di nodejs.org, e con lei il motore dà gli
  stessi numeri —, dati 263, specifica 800, interfaccia 2.158, `ripristina
  --prova` verde, guardiano verde. Il cancello delle suite è chiuso su questo
  stato, e si riapre a ogni commit che tocca codice.
- **2 ottobre 2026 — P-55, P-56 e P-57 scritti.** L'autore ha deciso che le
  condizioni nel modulo di registrazione le fa ChatGPT: P-56, pronto, con la
  forma consigliata dalla regia, una frase con il link. P-57 è il suo
  controllo, dopo la merge. P-55, lo strumento delle letture, aspetta ancora il
  suo sì. Il meccanismo torna quello di prima: un prompt con il numero, un
  resoconto, la merge della regia.
- **2 ottobre 2026 — P-55 lanciato.** L'autore ha detto sì allo strumento e ha
  delegato il lancio alla regia; P-56 è nelle sue mani, per ChatGPT.
- **2 ottobre 2026 — P-55 e P-56 chiusi, P-57 lanciato.** Lo strumento delle
  letture del titolare è su `main`, con i suoi quattro requisiti; la frase
  sulle condizioni è nel modulo di registrazione, fusa (`1540158`). Sullo stato
  fuso tutte le suite verdi: motore 193/197, server 72/72 anche con la LTS,
  dati 263, specifica 816, interfaccia 2.158. L'autore ha delegato alla regia
  anche P-57, lanciato dopo la merge. Due domande nuove per lui nel §20, da
  P-55; nel passo 5 di P-27 entra `leggi.mjs`.
- **2 ottobre 2026 — P-57 chiuso, e un difetto che ferma il traguardo.** Il
  controllo delle condizioni nel modulo c'è (R-ACC-75), e scrivendolo la
  sessione ha trovato che il modulo aperto dal riepilogo resta sotto il
  riepilogo, da P-18: chi vuole registrarsi alla fine di un'attività non vede
  niente. Dichiarato, con la verifica che lo dimostra (R-ACC-76); P-58 per
  ChatGPT lo chiude, con i link delle finestre dell'account in una scheda
  nuova. P-57 si era interrotto per il limite d'uso dell'account ed è stato
  ripreso senza perdere niente. Suite sullo stato di `dcced58`: motore 193/197,
  server 72/72 anche con la LTS, dati 263, specifica 824, interfaccia 2.248.
- **2 ottobre 2026 — P-58 chiuso: i tre cancelli di P-27 sono chiusi.** La
  finestra dell'account sta sopra i riepiloghi, e nessun difetto dichiarato
  resta. In un giorno il controllo chiesto dall'autore ha prodotto quattro
  prompt — P-55, P-56, P-57, P-58 — per due promesse dell'informativa senza il
  loro pezzo e per un difetto che c'era da P-18 sulla strada dell'ADR-004. Il
  traguardo aspetta il via dell'autore, e comincia dal passo 1.
- **3 ottobre 2026 — il commit di rilascio, e la regia si passa di mano.**
  L'autore ha lanciato il commit della 0.29.0 (`9c7afe8`) la mattina del 3
  ottobre, sull'albero che la regia aveva preparato la sera prima: per questo
  la data dentro era il 2, e la correzione è rimasta in stage, da committare
  da lui. Il tag non c'è e niente è pushato. Su sua richiesta P-27 prosegue in
  una sessione sua, con un prompt scritto ora nel §6 insieme allo stato esatto,
  e la regia si riprende in una sessione nuova: il contesto di questa era
  pieno. Il prompt di ripresa dice che cosa aspetta la regia nuova — il
  resoconto di P-27, e le cose aperte del §4. Il Registro privacy, la notte,
  ha avuto un passaggio scaduto e uno durato 76 minuti: non è ancora
  dimostrato che giri da solo.
- **3 ottobre 2026 — la data del rilascio corretta.** L'autore ha committato
  la correzione (`3198803`): il rilascio è datato 3 ottobre. Il tag `v0.29.0`
  va su quel commit, e lo fa la sessione di P-27 dopo le suite.
- **3 ottobre 2026 — P-27 chiuso: la v0.29.0 è in linea.** La regia nuova ha
  confrontato il resoconto con il repo e con quello che servono
  `rottagiusta.it`, `.pages.dev` e `api.`: il tag su `3198803`, dodici file del
  sito identici byte per byte al tag, il server a 0.29.0 con schema 4 e il
  `Retry-After` esposto solo al sito. La sessione di P-27 ha lanciato lei
  `rg-aggiorna`, su richiesta dell'autore, e ha trovato che statichost.eu
  etichetta la build con l'ultimo commit del ramo: è una regola in `AGENTS.md`.
  Esce la riga 9 della coda; la testa del §4, «`main` non si pusha», è barrata;
  §1 e §5 dicono che sono passato. Nel §4 entra «Dopo il traguardo»: la
  decisione sull'archivio di prima, che vive ancora solo nel CHANGELOG, il ramo
  `fix/0.28.1`, il redirect del 16 ottobre, la soglia del 2 novembre, Safari su
  iPhone. Il prompt di ripresa dice lo stato nuovo. Restano, con un sì
  dell'autore, `fix/0.28.1` da GitHub e l'allineamento dei rami di ChatGPT.
- **3 ottobre 2026 — il passo 6 finito.** Con il sì dell'autore: la chiusura
  della coda pushata, `fix/0.28.1` tolto dal Mac e da GitHub, `ui/main` e
  `ui/vetrina` allineati a `main`. Per la regia resta il §4.
- **3 ottobre 2026 — dopo il traguardo: tre decisioni e tre prompt.**
  L'autore ha deciso di togliere subito il passaggio dell'archivio di prima,
  con il criterio che per chi arriva dalla 0.29.0 non cambia niente: P-60 per
  la decisione scritta e i controlli, P-61 per la pagina. Il Registro privacy
  letto con il suo sì: gira, e il fallimento del 2 ottobre era il Mac in
  stop; l'attività ora dice il ritardo dall'ultima scansione. La casella OVH
  nell'app Mail e un filtro in Gmail restano da fare. Per i miglioramenti e
  le donazioni l'autore vuole un brainstorming in una sessione sua: P-59; lo
  smistamento in prompt è della regia, dal suo resoconto. Rilasci piccoli e
  frequenti.
- **3 ottobre 2026 — via anche l'offline, in un lavoro solo.** L'autore ha
  deciso di togliere l'offline per semplicità, e di considerare che nessuno
  abbia usato il sito prima degli account. P-60 e P-61 riscritti: un ADR, il
  `sw.js` che si toglie di mezzo, la versione in due posti, la pagina; poi il
  rilascio 0.30.0 (riga 13). La copia nel dispositivo per chi ha l'account
  resta.
- **3 ottobre 2026 — un errore della regia, rimediato.** Per confrontare i
  conti di `test_specifica.py` su versioni diverse di questo file, la regia ha
  lanciato `git stash` nella cartella principale senza guardare prima `git
  status`: P-60 ci stava lavorando, e lo stash ha tolto per qualche secondo le
  sue modifiche a tredici file. Ripristinate subito con `git stash pop`, senza
  conflitti e con lo stash svuotato; i file sono tornati com'erano. Se in quei
  secondi P-60 ha letto un file o lanciato una suite, ha visto lo stato di
  `main`: glielo si dice. Il passo 1 di «Che cosa fa la regia» lo diceva già —
  `git status` prima di tutto — e la regia non l'ha fatto; d'ora in poi nella
  cartella principale non lancia comandi git che toccano l'albero, né
  `checkout` di file, mentre una sessione ci lavora.
- **3 ottobre 2026 — P-60 chiuso, P-61 pronto, P-62 per la mail.** P-60 ha
  tolto l'offline e il passaggio dell'archivio di prima dai documenti e dai
  controlli, in un ADR solo, e ha lasciato a P-61 il contratto della pagina.
  La regia ha rifatto le suite sullo stato di `main`. La casella `privacy@`
  sull'iPhone non si è collegata: la regia aveva indicato come server
  `zimbra1.mail.ovh.net`, che è la webmail, senza verificarlo sulla guida
  OVHcloud. L'autore ha chiesto una sessione a parte: P-62.
- **3 ottobre 2026 — la v0.30.0 è in linea.** P-61 fuso (`6ad7342`), suite
  verdi sullo stato fuso e sull'albero del rilascio; commit di rilascio
  dell'autore con `TERRITORI_OK=1` (`decdf76`), tag e push della regia con il
  suo sì. Su richiesta dell'autore la regia ha premuto «Build now» nel suo
  Chrome e lanciato `rg-aggiorna` sulla macchina con l'alias `rg-api`. Pagina
  e server alla 0.30.0, verificati da fuori; il dettaglio è nella voce
  «Verificato — la v0.30.0, in linea» del CHANGELOG. Resta aperta P-59, il
  brainstorming, e P-62, la casella `privacy@` sull'iPhone.
- **4 ottobre 2026 — P-59 chiuso e smistato, e la regia si è passata di mano.**
  La regia nuova è partita da un prompt che l'autore le ha dato in chat, perché
  quello scritto qui era ancora della v0.29.0: è riscritto ora, in «Come si
  riprende la regia». La sua prima risposta ha trovato quello che al file
  mancava: una modifica di `docs/idee-dopo-gli-account.md` non committata — i
  giri dei bot del 4 ottobre —, committata con il sì dell'autore (`84e6230`);
  l'esito di P-59 ancora «—», e il suo resoconto rimasto in chat; la testata e
  la coda ferme al 3 ottobre; l'ADR-005 fuori dalla tabella dei documenti. «Le
  decisioni di P-59» sono smistate nella tabella della coda, righe 15–23, con
  l'ordine deciso con l'autore: prima le decisioni formali (P-63), poi i mock
  in cinque passi (P-65…P-69) e la prova con le persone (P-70), poi il codice;
  «com'è andata» presto (P-64). Il §5, il §6 e i controlli R-NAV della
  specifica aspettano il progetto del ridisegno. Nel §4, «Dopo P-59»: otto
  cose per l'autore, e la nota della sessione parallela sul menu da
  riallineare. `ui/main` e `ui/vetrina` allineati a `main`.
- **4 ottobre 2026 — P-63 e P-64 chiusi; P-71, P-72 e P-73 pronti.** I due
  resoconti letti contro il repo: i commit ci sono, questo file non l'ha
  toccato nessuno, le cinque suite rifatte dalla regia sullo stato di `main`.
  Le righe 15 e 16 escono dalla coda; la riga 20 si divide in due — la prima
  parte, P-71, ha tutto deciso; la seconda aspetta Q-COSTANZA e un progetto —;
  entrano le righe 24–27 per esito e previsioni. Nel §4: quattro punti nuovi
  in «Dopo P-59» dal resoconto di P-63, e «Dopo P-64» con le dodici decisioni
  del progetto ordinate per che cosa fermano. P-72 e P-73 partono con le
  proposte del §11 come valori: l'autore le ha confermate lo stesso giorno
  (4, 7, 8, 9, 10, 11). Con il suo sì: `main` pushato, la issue #1 commentata
  e chiusa con la decisione 14, `ui/main` e `ui/vetrina` allineati a `main`.
- **12 ottobre 2026 — P-72, P-73 e P-71 chiusi; P-74, P-77 e P-78 pronti.** I
  tre resoconti letti contro il repo: i tre commit del 4 ottobre ci sono,
  tutti nel territorio del motore, questo file non l'ha toccato nessuno, le
  cinque suite rifatte dalla regia sullo stato di `main` a `9beb360` — motore
  210/214, server 80/80, dati 223, specifica 870, interfaccia 2.288 —, i nomi
  dei test dei requisiti proposti nel §9 del progetto ritrovati in `tests/`.
  Le righe 20, 24 e 25 escono dalla coda; entrano la 28, la banca con i
  progressivi da correggere, e la 29, il server che conta i tipi di riga nuovi,
  tutte e due dal resoconto di P-71. P-74 è scritto: A-3 con il meccanismo dei
  due regimi delle aree 2–5, A-4, i due conti delle sole risposte che P-72 ha
  lasciato a `main`, R-PREV-02 allungato con i contratti di P-71 — misurato
  dalla regia: non li nomina —, e la nota di A-2 nel §10.1 del progetto, che
  P-73 non poteva scrivere. Nel §4, «Dopo P-64», i due punti di P-73 per
  l'autore, che non fermano niente. Gli allineamenti di `ui/main` e
  `ui/vetrina` e il push aspettano il sì dell'autore.
- **12 ottobre 2026 — P-65 fuso e chiuso, P-66 pronto.** Il resoconto di
  ChatGPT letto contro il repo: un commit su `ui/main` con il trailer, recinto
  verde sul diff del ramo, merge `46d5a3c`, `main..ui/main` vuoto; la riga
  vuota fra le due voci del CHANGELOG aggiunta dalla regia. Guardiano, dati e
  specifica sullo stato fuso; motore, server e interfaccia non rilanciati, per
  un documento solo. Nel §4, «Dopo P-59»: gli otto nomi aperti di P-65 nel
  punto 4, e i quattro tocchi per un argomento scelto nel punto 13. Con il sì
  dell'autore: `main` pushato, `ui/main` e `ui/vetrina` allineati.
- **13 ottobre 2026 — P-74, P-77 e P-78 chiusi; P-66 fuso e chiuso; P-67
  pronto.** Sessione di regia nuova, partita dal prompt del §«Come si
  riprende»: la prima risposta ha trovato lo stato del file giusto, e in più
  i tre commit non pushati e il ramo di P-66 non fuso. I quattro resoconti
  letti contro il repo: i tre commit di Claude su `main`, nei territori del
  motore e nei neutri, questo file toccato solo dalla regia; il commit di
  ChatGPT con il trailer, recinto verde sul diff del ramo, merge `05580c5`,
  `main..ui/main` vuoto, la riga vuota fra le voci del CHANGELOG aggiunta
  dalla regia. Le cinque suite sullo stato fuso: motore 212/216 con i quattro
  skip previsti, server 81/81, dati 229, specifica 958, interfaccia
  2.453 in 4 min 14 s, con la 8620 guardata libera per 60 s prima; guardiano
  verde. Le righe 26, 28 e 29 escono; P-67 è scritto; nel §4 il punto 14
  di «Dopo P-59» (il punto come trattino, da P-77) e il punto 8 di «Dopo
  P-64». La query del §4.7 di `esito-esame-progetto.md` riscritta su `righe`,
  come P-78 chiedeva. La «discrepanza» di P-66 fra 4 note e 11 divergenze
  spiegata nel suo esito: otto divergenti sono oscurati, e lì la nota si
  omette. Il push di `main` e l'allineamento di `ui/main` e `ui/vetrina`
  aspettano il sì dell'autore.
- **13 ottobre 2026 — P-67 fuso e chiuso.** L'autore l'aveva lanciato prima
  dell'allineamento di `ui/main`: il ramo partiva da P-66, e la merge l'ha
  preso com'era, senza conflitti; dopo la merge `ui/main` è un antenato di
  `main`, e l'allineamento `--ff-only` passa. Il resoconto letto contro il
  repo: il commit con il trailer, recinto verde, diff limitato ai prototipi e
  al CHANGELOG, `main..ui/main` vuoto; guardiano, documentazione, dati 229 e
  specifica 958 sullo stato fuso. P-68 non si scrive: aspetta Q-STATI, le
  parole dei cinque stati sulla barra. Con il sì dell'autore, dato in chat:
  `main` pushato, `ui/main` e `ui/vetrina` allineati.
- **13 ottobre 2026 — Q-STATI chiusa su delega, P-68 scritto.** L'autore ha
  delegato alla regia le parole dei cinque stati («decidi tu e procedi»): mai
  visti · da rifare · da confermare · recuperati · acquisiti, con le ragioni e
  le scartate fra le chiuse del §10 della specifica, R-STATI-06 che le nomina e
  resta scoperto finché la pagina non le scrive, il §4.1 e il §4 qui che lo
  dicono. P-68 scritto: il «sei qui» con le fasi come proposta dichiarata per
  P-76, la mappa a cinque stati con le parole, i Progressi senza account come
  spiegazione e non come invito, la decisione 22 mostrata e lasciata
  all'autore. `main` pushato, `ui/main` e `ui/vetrina` allineati, sul
  «procedi» dell'autore.
- **13 ottobre 2026 — P-68 fuso e chiuso; P-69 scritto.** Il resoconto letto
  contro il repo: il commit con il trailer, recinto verde, diff limitato ai
  prototipi e al CHANGELOG, merge, `main..ui/main` vuoto; guardiano,
  documentazione, dati 229 e specifica 958 sullo stato fuso. Dalla nota di
  P-68 due cose per l'autore nel §4, «Dopo P-59»: l'ambito della conclusione
  (punto 10) e le fasi proposte del «sei qui» (punto 15, nuovo), che fermano
  P-76 e non P-69. P-69, l'ultimo mock, scritto; dopo di lui P-70 con
  l'autore. `main` pushato, i rami di ChatGPT allineati, sul «procedi»
  dell'autore.
- **14 ottobre 2026 — P-69 fuso e chiuso: i cinque mock ci sono tutti; P-70
  scritto.** Il resoconto letto contro il repo: il commit con il trailer,
  recinto verde, diff limitato ai prototipi e al CHANGELOG, merge,
  `main..ui/main` vuoto; guardiano, documentazione, dati 229 e specifica 958
  sullo stato fuso. La riga 17 esce dalla coda; la 18, la prova con le
  persone, è P-70, con l'autore, scritto dalla parte «P-70» delle quattro note
  dei mock. `main` pushato, i rami di ChatGPT allineati, sul «procedi»
  dell'autore.
- **14 ottobre 2026 — P-70 fatto a metà: i bot sì, le persone no.** Il
  resoconto letto contro il repo: il commit su `main` con il trailer, il
  verbale e la voce del CHANGELOG, guardiano e documentazione verdi, la coda
  intatta. L'esito dei bot nel §4, «Dopo P-59», punti 4 e 13, con la scelta per
  l'autore — le persone, o i nomi chiusi sui bot — che ferma il progetto del
  ridisegno. `main` pushato, i rami di ChatGPT allineati.
- **14 ottobre 2026 — i nomi chiusi provvisori, P-79 scritto.** L'autore:
  «non ho le persone», e vuole chiudere il ridisegno e allineare il sito. La
  regia ha proposto e lui ha accettato: i nomi approvati senza il richiamo
  accanto ad Allenati, provvisori, le persone dopo il rilascio sul sito vero,
  la decisione 33 marcata come non rispettata per metà; scritto nel §10 della
  specifica accanto a Q-NAV e alla decisione 33, e nel §4 qui. La riga 21
  diventa tre passi come le aree — P-79 il progetto, P-80 i controlli e la
  specifica, P-81 la realizzazione — e P-79 è scritto, con le quattro cose
  che il progetto deve decidere prima del codice: il documento solo
  sull'host statico, `/app` e `start_url`, gli agganci dei banchi, il
  controllo sui tragitti. `main` pushato, i rami di ChatGPT allineati.
- **15 ottobre 2026 — P-79 fuso e chiuso; P-80 scritto; tre decisioni nel
  §4.** Il resoconto letto contro il repo: il commit con il trailer, recinto
  verde, diff limitato al progetto e al CHANGELOG, merge, `main..ui/main`
  vuoto; guardiano, documentazione, dati 229 e specifica 958 sullo stato
  fuso. Il §10.1 del progetto smistato in quattro prompt — P-80 i raccordi e
  la specifica, P-82 il banco dei tragitti, P-83 il profilo sul server se
  A-5, P-81 la realizzazione — perché un prompt solo con tutto E dentro
  sarebbe stato una sessione che non chiude. Dal §11 del progetto i punti
  16–18 del §4, con la proposta della regia per ciascuno; A-2, A-3 e A-4
  erano già aperti. `main` pushato, i rami di ChatGPT allineati.
- **15 ottobre 2026 — A-1, A-5 e A-6 decise; P-83 scritto.** L'autore ha
  scelto le tre proposte della regia: i temi nel segmento Quiz a tre tocchi,
  i due campi del profilo sul server, la frase del risultato a metà fino a
  P-76. Scritte nel §4, nel §11 del progetto e, per i campi, nel §20 di
  `account-progetto.md`; l'ADR-006 non cambia, perché il suo secondo prezzo
  diceva già che la frase intera aspetta il Percorso. P-83 scritto, pronto
  con P-80, uno alla volta. `main` pushato, i rami di ChatGPT allineati.
- **15 ottobre 2026 — P-80 e P-83 chiusi; P-82 scritto.** I due resoconti
  letti insieme contro il repo: due commit su `main` con il trailer, tutti i
  file nel territorio del motore, nessuno dei due ha toccato la coda; le
  cinque suite sullo stato con tutti e due sopra — motore 215/219, server
  85/85, dati 230, specifica 988 prima delle righe nuove, interfaccia con la
  8620 guardata libera per 90 s —, guardiano e documentazione verdi. P-83
  non aveva la specifica fra i suoi file: R-ACC-78…81 li ha portati la regia
  nel §9.9, con i nomi dei test letti in `tests/`, e le quattro frasi che
  dicevano «P-83 non c'è ancora» dicono ora il presente. Due righe del
  resoconto di P-83 vivevano solo in chat e sono entrate nel repo: le due
  domande per l'autore nel §20 di `account-progetto.md` e nel §4 qui, e la
  riga dell'informativa per P-81 nel §11.2 del progetto del client. P-82
  scritto dal punto E e da «Che cosa resta a P-82» del §10.1: la pagina di
  riferimento del client nel regime nuovo, il gruppo dei tragitti, le
  rotture, R-NAV-08 e R-STATI-06 da coprire. La LTS 24 che P-80 chiedeva di
  poter scaricare l'ha riscaricata P-83 nello scratchpad, verificata con
  `SHASUMS256.txt`: il sì resta per sessione, com'è sempre stato.
- **17 ottobre 2026 — P-82 chiuso; P-81 scritto.** Il resoconto letto contro
  il repo: il commit su `main` con il trailer, dieci file tutti nel
  territorio del motore, la coda non toccata; le cinque suite sullo stato
  fuso — motore 215/219, server 85/85, dati 230, specifica 1.012,
  interfaccia 2.938 con la 8620 guardata libera per 90 s —, guardiano e
  documentazione verdi. Gli scostamenti di P-82 stanno nel §10.1 del
  progetto, sotto E, e l'esito li punta invece di ripeterli. P-81 scritto
  per ChatGPT dal blocco P-81 del §10.1, con le tre cose che P-82 ha trovato
  costruendo la pagina, la misura con `RG_PAGINA` sulla copia, P-75 non
  fuso e la regola di non fondere un frammento. Al rientro del resoconto la
  regia guarda la merge a 375 e 1280 px prima di fonderla.
- **17 ottobre 2026 — P-81 fermo sul collaudo della copia; P-84 scritto.**
  ChatGPT ha fatto quello che il prompt chiede quando un contratto non
  regge: si è fermato prima di scrivere una riga, ha riprodotto il blocco
  — `test_porta_app()` sulla copia della pagina di riferimento, 6 su 7,
  perché `RG_PAGINA` sostituisce il solo canonico e `site/app.html` resta la
  pagina di oggi — e l'ha scritto nel §10.1 del progetto, senza committare.
  La regia ha portato quella nota su `main` com'era, byte per byte, e ha
  ripulito il worktree, perché un worktree sporco ferma l'allineamento. È un
  buco del contratto di P-80 e di chi ha scritto P-81, non di P-81: il
  rimedio è `tests/`, quindi un prompt per Claude, P-84 — `RG_SITO`, la copia
  intera del sito per la suite, il banco e `test_dati.py`, con il blocco di
  P-81 riprodotto come test rosso prima —; il banco serve già una cartella
  intera per C-22, quindi è piccolo. P-81 riparte con lo stesso prompt e la
  riga su `RG_SITO`. Nessuna suite rilanciata qui: nessun codice è cambiato.
- **17 ottobre 2026 — P-84 chiuso, P-81 di nuovo pronto; il brainstorming
  del 17 smistato.** Il resoconto letto contro il repo: il commit con il
  trailer, quattordici file nel territorio del motore più la riga di
  `AGENTS.md`, la coda non toccata; le cinque suite sullo stato fuso —
  motore 215/219, server 85/85, dati 230, specifica 1.012, interfaccia 2.960
  con la 8620 guardata libera per 90 s. Il §10.1 del progetto dice ora che il
  raccordo c'è e qual è il metro della copia. Sopra P-84 c'era un commit che
  nessun prompt aveva chiesto, `4ca0228`: un brainstorming con l'autore in
  un'altra sessione, sul file unico delle idee, con nove decisioni. La regia
  le ha smistate: la misura propria è la riga 24, che aspetta un ADR; la
  casella `segnalazioni@` chiude il punto 2 del §4 e la crea l'autore; le
  persone vere e il contatore restano da definire nel §4. P-84 aveva trovato
  quel file modificato nel checkout e l'aveva lasciato fuori dal commit,
  com'è giusto: la sua voce di CHANGELOG è entrata però in stage con quella
  di P-84, e il commit dopo lo dice. Due sessioni nello stesso checkout nello
  stesso giorno sono la cosa che `AGENTS.md` chiede di non fare: è andata
  bene perché i file erano diversi, non perché fosse sicuro.
- **17 ottobre 2026 — P-81 fermo una seconda volta, sulla barra; P-85
  scritto.** Ripartito dopo P-84, ChatGPT ha costruito la copia intera con
  la barra del §3.3 — quattro link con l'href canonico — e si è fermato
  sull'unico rosso di 799 verifiche mirate: `test_voci_barra()` e `statica()`
  censiscono solo `<button data-v>`; controprova in memoria, con i pulsanti
  il banco è verde. L'ha scritto nel §10.1 del progetto senza committare, e la
  regia ha portato la nota su `main` com'era e ripulito il worktree, come la
  prima volta. La decisione è la stessa di P-84: il progetto è il contratto e
  i banchi lo imparano — P-85, per Claude, con le due pagine di riferimento
  che passano ai link e una barra di pulsanti rossa nel ridisegno. Due fermi
  nello stesso giorno sullo stesso prompt dicono una cosa di P-80 e di chi
  ha scritto P-81: i banchi del ridisegno sono stati scritti sulla pagina di
  riferimento, non sul §3 del progetto, e la pagina di riferimento era più
  povera del progetto in due punti. P-85 misura la copia di P-81 intera con
  `RG_SITO`, letta e non toccata, e nomina i rossi che restano: così il terzo
  avvio di P-81 sa che cosa lo aspetta. La copia resta in `/private/tmp`, che
  un riavvio del Mac può svuotare: se sparisce, P-81 riparte da capo e lo
  dice. Nessuna suite rilanciata qui: nessun codice è cambiato.
  **Un rosso a volte, nel banco e non nel codice:** nel primo giro della suite
  qui la rottura di C-22 «il sw.js che ricarica le pagine aperte» è uscita
  rossa per «Inspected target navigated or closed» invece che per il suo
  motivo — la rottura ricarica la scheda mentre il banco la sta interrogando
  in `finche()`, e la lettura cade prima del controllo che la prenderebbe; il
  secondo giro, 2.960 verdi. È la famiglia di P-38: va messa dentro una
  guardia come la lettura che la segue, nel prossimo prompt del motore, e
  fino ad allora un rosso con quel testo si rilancia e si dice.
- **17 ottobre 2026 — P-85 chiuso; tre decisioni dell'autore; P-86 e P-87
  scritti, P-81 pronto per la terza volta.** Il resoconto di P-85 letto contro
  il repo: il commit con il trailer, sette file nel territorio del motore e nei
  neutri, la coda non toccata; motore 215/219, server 85/85, dati 230,
  specifica 1.012, guardiano verde, e l'interfaccia sulla pagina vera, 3.004
  in 4 min 16 s, con la 8620 guardata libera per 90 s. Prima, su richiesta dell'autore, la regia ha
  discusso Q-COSTANZA con lui e chiesto un parere a ChatGPT su sei punti, con
  un prompt in chat e non in questo file, perché era in sola lettura e non
  scriveva niente. Il parere ha corretto la regia in tre posti, e le
  decisioni lo dicono dove stanno: la soglia degli allarmi non si ricava dal
  massimo osservato, che può essere un attacco; i 23 secondi a domanda e
  l'osservazione al giorno del modello non giustificano il 10, che resta una
  soglia pratica; e soprattutto **«la pagina non ha il pulsante» non vuol dire
  che la raccolta non c'è** — una riga `'a'` arriva sul server con l'import di
  un file, e le rotte nuove rispondono a una sessione. È la forma di P-54 e
  P-55, e la regia l'aveva mancata, per il rilascio anticipato come per quello
  dopo P-81. Deciso dall'autore: Q-COSTANZA chiusa (specifica §10, ADR-006 §3,
  I-15); il criterio della soglia (§15.4 di `account-progetto.md`); le
  raccolte spente sul server fino alla loro decisione, con due attivazioni
  separate — esiti e previsioni con P-75, le scelte di preparazione con il
  rilascio di P-81 —, e la v0.31.0 così, prima di P-81 (§2.7-bis e §20 di
  `account-progetto.md`, una nota nel §10.1 di `esito-esame-progetto.md` e di
  `ridisegno-progetto.md`). Push e pubblicazione restano a una conferma
  separata dell'autore. Sul parere: anche la frase sulla stima, la licenza
  CC BY 4.0, le donazioni e la ricerca per numero — esatto letterale, senza
  convertire il punto — sono passate da lì; restano aperte nel §4, «Dopo
  P-59», 1, 5, 6 e 14, e il parere non le chiude.
- **18 ottobre 2026 — P-86 e P-87 chiusi; P-81 fermo una terza volta; i
  segnalibri spenti; P-88 scritto.** I tre resoconti letti contro il repo: i
  due commit di Claude su `main` con il trailer, nei territori del motore e nei
  neutri, la coda non toccata; sullo stato con tutti e due, motore 215/219,
  server 89/89, dati 230, specifica 1.032, `ripristina --prova` 24 controlli,
  guardiano verde, e l'interfaccia sulla pagina vera, 3.012 in 4 min 15 s,
  con la 8620 guardata libera per 90 s. P-81 non ha commit: si è fermato su tre punti del contratto
  dei controlli e li ha scritti nel §10.1 del progetto, senza committare; la
  regia ha portato la nota su `main` byte per byte e ha ripulito il worktree.
  **Due dei tre punti erano buchi della regia:** il prompt di P-81 diceva di
  misurare «dalla cartella principale», dove la suite legge le dichiarazioni di
  `main` e — al passo finale — anche il `site/` di `main` invece della pagina
  sostituita; e il prompt di P-86 diceva «la pagina vera resta verde con tutto
  spento» senza pensare che la pagina vera, dalla merge di P-81, è quella del
  ridisegno. Decisi: la suite dal worktree di P-81, con `git diff main --
  tests/ server/ site/engine.js` vuoto come garanzia; `classifica` fuori dalle
  protette, perché resta usata dentro il motore; il banco che accende per
  parte, con P-88. Dall'autore, sul resoconto di P-86: il segnalibro spento
  fino al rilascio di P-81, «Svista» acceso, e la riga dell'informativa che li
  nomina. Il prompt di P-81 è aggiornato sui tre punti e sulla privacy; P-88 è
  scritto, e la v0.31.0 lo aspetta.
- **18 ottobre 2026 — i segnalibri restano accesi; P-88 ridotto al banco.**
  L'autore, sulla spiegazione della regia: «ancora non abbiamo iscritti», la
  strada più semplice, e un buco di tempo limitato va bene. Il segnalibro resta
  acceso sul server dalla v0.31.0, la riga dell'informativa arriva con P-81
  (`account-progetto.md` §2.7-bis, §20). P-88 fa soltanto il banco per parte; la
  v0.31.0 non lo aspetta più e aspetta solo il sì dell'autore per push e
  pubblicazione. Da qui, su richiesta dell'autore, ogni domanda della regia
  dice prima in parole semplici che cos'è e che cosa cambia per chi studia.
- **18 ottobre 2026 — la v0.31.0 in linea.** Con il sì dell'autore: il
  commit di rilascio `6a61436` e il tag, dopo le cinque suite sull'albero del
  rilascio — motore 215/219, server 89/89, dati 230, specifica 1.032,
  interfaccia 3.012 in 4 min 17 s, `ripristina --prova` 24 controlli —; push
  di `main` e del tag; `rg-aggiorna` sulla macchina, schema da 4 a 6, raccolte
  spente, stessa epoca; «Build now» su statichost.eu con il rilascio in cima,
  e dodici file del sito identici al tag. L'esito per esteso è nella voce
  «Verificato — la v0.31.0, in linea» del CHANGELOG. La riga 28 esce dalla
  coda.
- **18 ottobre 2026 — P-88 chiuso; P-81 pronto per la quarta volta.** Il
  resoconto letto contro il repo: il commit con il trailer, sette file nel
  territorio del motore, la coda non toccata; motore 215/219, server 89/89,
  dati 230, specifica 1.032, guardiano verde, interfaccia 3.018 in 4 min 17 s
  con la 8620 guardata libera per 90 s. La nota «punto 3 fatto» nel §10.1 del
  progetto, che il prompt non lasciava a P-88, l'ha scritta la regia. Sulla
  copia di P-81 restano 50 rossi di N-01, tutti della pagina: sono il suo
  lavoro. Per Claude non c'è un prompt pronto fino al resoconto di P-81.
- **19 ottobre 2026 — P-81 fermo una quarta volta, e il blocco tolto dalla
  regia.** Il resoconto letto contro il repo e contro la copia: nessun commit
  su `ui/main`, base `2604667`; nel worktree solo la nota del progetto e le
  dichiarazioni di `docs/eccezioni-interfaccia.md` che il prompt gli chiede di
  tenere non committate. Il rosso di C-03 riprodotto nel suo log: il filtro di
  `test_client_tutte_le_attivita()` cercava il solo nome del regime di oggi,
  un buco lasciato da P-80. La regia l'ha corretto su `main` — una riga in
  `tests/test_interfaccia.py`, i due nomi presi dal loro prefisso comune, e la
  pretesa che l'esito ci sia e sia verde resta —, perché un prompt per una
  riga costava più del lavoro. La nota del progetto è su `main` byte per
  byte, con sotto quella della regia; il worktree di `ui/main` è allineato e
  tiene le sole dichiarazioni. P-81 riparte con lo stesso prompt.
- **20 ottobre 2026 — P-81 fermo una quinta volta, e la controprova tolta
  dalla regia.** Il resoconto letto contro il repo: nessun commit, base
  `4369abf`, `site/` com'era; nel worktree la nota del progetto e le
  dichiarazioni. La copia è verde intera, 3.458/3.458, e collaudata a vista;
  dopo la sostituzione due rossi di `test_copia_del_sito()`, che prendeva
  `site/app.html` come l'app da rifiutare. Riprodotto in un worktree di prova
  con la porta della copia, corretto su `main` leggendo l'app di prima dal tag
  `v0.31.0`, e provato al contrario. Le due regressioni dei conti che P-81 ha
  trovato le scrive la regia dopo la merge. P-81 riparte con lo stesso prompt.
- **20 ottobre 2026 — P-81 fermo una sesta volta, e P-01:visto stabile.** Il
  resoconto letto contro il repo: nessun commit, base `410b11c`, `site/`
  com'era; nel worktree la nota del progetto e le dichiarazioni. Un solo rosso,
  sulla pagina di riferimento del ridisegno: `TESTI_SIM.runner` lasciava nel
  testo la nota `#r-nbp` di un quesito oscurato, e «regolamento» scattava come
  «regola». Riprodotto con una variante nuova (`VARIANTI_RIDISEGNO`, base-593
  in testa a una sola simulazione), rossa 2 su 2; corretto togliendo anche
  `#r-nbp`, verde 3 su 3; suite su `main` 3.020. P-81 riparte con lo stesso
  prompt.
- **20 ottobre 2026 — P-81 fermo una settima volta, e il ritorno a Esame
  stabile.** Il resoconto letto contro il repo: nessun commit, base `4d8c324`,
  `site/` com'era; nel worktree la nota del progetto e le dichiarazioni. Il
  rosso era del riferimento: nel rimbalzo di Indietro durante un'attività il
  gestore di `popstate` scriveva il fuoco del runner sulla tappa di prima.
  Riprodotto forzando il fuoco su «Accedi» nel runner, 3 su 3; corretto, 4 su 4
  e 24 su 24 senza forzatura; la forzatura entra fra le varianti
  (`VARIANTI_RIDISEGNO`). Suite su `main` 3.022. P-81 riparte con lo stesso
  prompt.
- **28 ottobre 2026 — P-99 e P-98 fusi.** Il banco del client con Chrome 156
  (merge `379a26e`), poi la pagina del volto, giro A (merge `a94b3c1`). Suite
  su `main`: interfaccia 4.866, le 4.892 meno le ventisei verifiche delle
  quattordici dichiarazioni chiuse. La riga 41 aspetta il sì dell'autore sulle
  schermate di `docs/collaudo-p98/` e sui testi delle due luci; il rilascio
  della v0.35.0 aspetta anche la riga 37.
- **28 ottobre 2026 — la Home a pannelli in coda (riga 42).** Proposta dalla
  sessione «Redesign con Google Stitch 2.0» e passata dalla sessione che ha
  lanciato questa regia: il prototipo corretto
  `docs/prototipi/stitch-2026-10/carta-corretta/index.html` è il contratto
  visivo unico. Scritti P-100 (il progetto), P-101 (i controlli) e P-102 (la
  pagina, dopo il giro B su domanda e riepilogo e dopo la v0.35.0). Prima
  ancora, le correzioni al prototipo che dirà l'autore.
- **28 ottobre 2026 — un agente solo (ADR-007).** Decise dall'autore in chat:
  ChatGPT esce dal progetto, il territorio dell'interfaccia esce da
  `territori.yaml`, e al posto del recinto un worktree per sessione, con la
  regia sola nel checkout principale. «Come si usa» e «Che cosa fa la regia»
  dicono il presente; le righe 22, 27, 38 e 42 e i prompt P-75 e P-102 sono di
  Claude, P-100 e P-101 chiedono un worktree. Misurato prima: dalle cartelle
  `.claude/worktrees/` il `pre-commit` non trovava `Standards` e lasciava
  passare tutto in silenzio; ora lo trova, e se non lo trova rifiuta. I rami
  `ui/main` e `ui/vetrina` e le loro cartelle restano, puliti, finché l'autore
  non decide (§4, «Dopo l'ADR-007»).
