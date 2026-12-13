# Gli account — progetto di realizzazione

**Aperto il 25 settembre 2026.** Documento di lavoro, non specifica.
**Parte da:** `docs/adr/ADR-003-account-obbligatorio-e-dati-sul-server.md` e
`docs/adr/ADR-004-senza-account-si-prova-con-l-account-si-salva.md`. Gli ADR
dicono *che cosa* e *perché*, e lasciano apposta a questo documento il *come*:
tabelle, hashing, sessione, forma dell'API — dall'ADR-003 — e, dall'ADR-004, il
passaggio di chi ha già un archivio nel browser, la sessione mentre l'email non
è confermata, le impostazioni senza account, che cosa resta nel browser
all'uscita.
**Riprende senza rifarle** le sezioni ancora valide di
`docs/recupero-progetto.md`: §5 (l'endpoint su un'origine sua, misurata), §8
(dove vive il codice), §9 (che cosa diventa falso), §10 (che cosa non è
misurato). Qui c'è solo quello che cambia rispetto a loro.
**Territorio:** neutro. Le proposte accolte entrano in `docs/specifica.md` per
mano di chi la fa (§0 della specifica).
**Niente codice:** l'interfaccia è in ridisegno. Il server, che non tocca
`site/`, può partire dopo questo documento (`docs/prossime-sessioni.md`,
punto 3-bis); il client aspetta una fetta del ridisegno.

Ogni scelta porta un'etichetta: **Proposto** (la raccomandazione, con il perché)
oppure **Aperto** (manca una decisione, e la riga dice chi la prende). Dove c'è
un numero, è misurato e lo dice; dove non lo è, lo dice lo stesso.

**Scritto senza l'account Scaleway**, che la coda indicava come necessario.
Tutto ciò che dipende da Scaleway — prestazioni della macchina, posta,
certificato, copie di sicurezza — è progettato sui requisiti e marcato **da
misurare** (§19). Nessuna scelta di questo documento cambia se le misure
tornano, e nessuna è stata presa per non doverle fare.

**Misurato su Scaleway il 26 settembre 2026** (sessione P-02), su due macchine
di prova create e poi cancellate: i numeri stanno nel §2.6, come si aggiorna e
come si torna indietro nel §2.7, la posta nel §9.4. Una misura ha smentito il
§2.2 sul costo, e la scelta della macchina è tornata all'autore (§20).

---

## 1. Quattro regole, prima dei dettagli

Il resto discende da queste. Sono le tre regole di `recupero-progetto.md` §1
tradotte per righe in chiaro, più una che prima non serviva.

1. **Il server conserva righe, mai stato.** Lo specchio non viaggia in nessuna
   direzione e si ricalcola sempre in locale con `ripiega()` (R-ARCH-01). Il
   server non ha un «progresso per quesito», non ha una copertura, non ha una
   colonna che un giorno qualcuno sarebbe tentato di fondere.
2. **Nessuna riga si modifica, e nessuna si perde in silenzio.** Il server
   aggiunge; non corregge, non riscrive, non normalizza. Quello che restituisce
   è byte per byte quello che ha ricevuto. Una riga che rifiuta la dichiara, con
   il motivo, e il client la tiene — visibile — invece di buttarla.
3. **«Salvato» si scrive solo dopo la conferma per `uid`.** Un 200 dice che una
   richiesta è arrivata. Il client toglie dalla coda soltanto le righe che il
   server nomina come accolte o già presenti: è la correzione della 0.4.6, dove
   `filter` sulla coda corrente buttava le risposte date durante l'invio.
4. **Una cancellazione è l'unica operazione che toglie, ed è sempre chiesta.**
   L'unione per `uid` non ha conflitti, ma ha un nemico: il dispositivo rimasto
   offline che, dopo un azzeramento fatto altrove, rimanda le righe cancellate.
   Senza un freno la cancellazione **non cancella**, e lo fa senza un errore.
   Il freno è la *generazione* (§8.4).

---

## 2. Dove gira

### 2.1 L'origine: quella di `recupero-progetto.md` §5

**Invariata:** `https://api.rottagiusta.it`, un'origine separata dal sito.
statichost.eu serve solo file statici; il service worker ignora già le altre
origini (`site/sw.js:143` — era la 91 quando `recupero-progetto.md` è stato
scritto: la riga si è spostata, la regola no). Il guscio offline non sa che
l'API esiste.

**Una misura nuova la rende obbligatoria in HTTPS dal primo giorno.**
`rottagiusta.it` risponde, misurato oggi:

```
strict-transport-security: max-age=31536000; includeSubDomains; preload
```

`includeSubDomains` vale per **ogni** sottodominio, compreso `api.`: un browser
che ha visto il sito rifiuta di parlargli in chiaro per un anno. Nessuna fase di
prova in HTTP sul dominio vero.

### 2.2 Su che cosa — Proposto

**Una macchina Scaleway in `fr-par`, un processo Node, un file SQLite, zero
dipendenze npm.**

| Pezzo | Con che cosa | Perché |
|---|---|---|
| HTTP | `node:http` | niente framework: sono una ventina di rotte |
| Hashing | `crypto.argon2` | misurato presente in Node 25.3 senza avvisi sperimentali (§5) |
| Database | `node:sqlite`, in WAL | un file, un solo scrittore (§2.3) |
| Posta | `fetch` verso l'API di Scaleway Transactional Email | nessun client SMTP da installare |
| Validazione delle righe | **`site/engine.js`, importato** | la stessa funzione nel browser e sul server (§4) |

La ragione che pesa di più è l'ultima riga. `AGENTS.md` vieta una seconda
implementazione della logica, «in nessun posto». Un server in Node importa
`engine.js` così com'è — logica pura, senza DOM né rete, cioè esattamente la
forma che lo rende importabile — e il browser e il server rifiutano **le stesse**
righe per **gli stessi** motivi. Un server in un altro linguaggio avrebbe una
seconda copia delle regole, e il giorno in cui le due divergono una riga
accettata dal server rompe `ripiega()` su ogni dispositivo dell'account: è la
riga con `ts: "boh"` della 0.4.6, che spegneva la palestra dappertutto.

**Il prezzo, dichiarato:** `node:sqlite` in Node 25.3 stampa ancora
`ExperimentalWarning: SQLite is an experimental feature`. Il rischio è sulla
**firma delle funzioni**, non sui dati: il formato del file è SQLite, lo stesso
di sempre, leggibile da qualunque altro strumento. Un'API che cambia rompe la
suite al primo aggiornamento di Node, non un archivio.
*(26 settembre 2026, misurato: l'avviso lo stampa solo la 25.3 del Mac. Sulla
macchina, con Node 24.21.0 LTS e 26.10.0, `node:sqlite` e `crypto.argon2` ci
sono e non stampano niente. E la 25 non è una versione da produzione: è
dispari, ed è già senza supporto — §2.6.)*

**Deciso il 26 settembre 2026, su delega dell'autore:** questa forma. L'altra
era Serverless Containers più il database PostgreSQL gestito di Scaleway: toglie
la macchina da tenere aggiornata, e aggiunge una dipendenza (`pg`), un secondo
servizio da pagare e il problema del §2.3. L'autore ha detto di non avere gli
elementi per scegliere; la scelta è quella con meno pezzi, e si riapre solo se
le misure su Scaleway (§19) la smentiscono — per esempio se la macchina più
piccola non regge Argon2id sotto i 250 ms.
*(26 settembre 2026: le misure non smentiscono la forma — Argon2id sta a 37 ms
anche sulla macchina più piccola —, smentiscono il posto e il prezzo. In
fr-par la più piccola disponibile costa 11,15 € al mese, sopra il tetto di
10 € che l'autore ha dato oggi; quella che ci starebbe lì è esaurita. §2.6, e
la scelta nel §20.)*

### 2.3 Perché un solo scrittore conta: il cursore

Il client scarica le righe nuove dall'ultima che ha visto (§8.2). Il cursore
**non può essere `ts`**: `ts` lo scrive l'orologio del telefono, e una risposta
data offline il 3 e inviata il 10 ha un `ts` più vecchio dell'ultimo scaricato —
un cursore su `ts` la salterebbe per sempre, su ogni altro dispositivo, senza un
errore. Il cursore è un numero di sequenza **assegnato dal server** all'arrivo.

Con un solo scrittore i numeri diventano visibili nell'ordine in cui sono
assegnati. Con più transazioni concorrenti — PostgreSQL, una sequenza — la 101
può essere confermata prima della 100: chi legge in quel momento vede la 101,
avanza il cursore, e la 100 non la vedrà mai. È un difetto noto e risolvibile,
ma è un difetto da risolvere; con SQLite in WAL non esiste.

### 2.4 Quanto pesa, misurato

Un database con 100 account da 2.100 risposte l'uno — cento preparazioni
complete, righe sintetiche nella forma vera — scritto con `node:sqlite` sul
Mac: **210.000 righe in 771 ms, 69,6 MiB, 347 byte a riga** con la chiave e
l'indice sul cursore. Il doppio dei 192 byte di una riga in IndexedDB, perché
accanto al JSON verbatim ci sono le colonne estratte (§3). Mille preparazioni
stanno in meno di un giga.

### 2.5 Il backup, con il ripristino provato

È una delle tre cose che `prossime-sessioni.md` chiede **prima** della prima
riga di codice server, ed è la lezione della 0.4.6 portata sui dati di altri:
*un backup mai ripristinato non è un backup, è un file.*

**Proposto:**

- la copia si fa con `VACUUM INTO`, **mai** copiando il file: in WAL il file
  principale può essere vuoto mentre i dati stanno nel `-wal` accanto —
  misurato il 24 agosto sul progetto originario, zero righe nel `.db`, 108 nel
  WAL;
- ogni copia si verifica (`PRAGMA integrity_check`) e **si confronta il numero di
  righe con la precedente**: le righe si tolgono solo per cancellazione, quindi
  un calo senza cancellazioni registrate nel §15 è un allarme, non un dato;
- due volte al giorno, verso l'Object Storage di Scaleway in **un'altra regione**
  (`nl-ams`), con uno strumento della macchina e non con codice del server;
- **le copie si tengono 30 giorni, non di più**: una copia è anche un posto in
  cui un dato cancellato sopravvive (§14.4);
- `ripristina --prova` fa il giro intero su un'istanza sacrificabile — scrive,
  copia, cancella, ripristina, confronta — ed entra nella suite del server.

**Pronto su Scaleway dal 26 settembre 2026:** il bucket `rottagiusta-copie` in
`nl-ams`, privato, con la regola `scadenza-30-giorni` attiva su tutti gli
oggetti. **La copia dalla macchina non è misurata**: serve una chiave API con il
solo permesso di scrivere su quel bucket, che la crea e la mette sulla macchina
l'autore — un segreto non passa per una sessione (§19). E ripristinare una copia
ha due trappole che questa lista non vedeva: il §2.7.

### 2.6 Misurato su Scaleway — 26 settembre 2026

Due macchine di prova nel progetto «Rotta Giusta», Ubuntu 26.04.1 LTS, cancellate
a fine sessione con IP e disco. Gli script dei banchi di prova non sono nel repo:
non sono codice del server, e quello che dicono sta qui.

| | DEV1-S, `fr-par-1` | STARDUST1-S, `pl-waw-2` |
|---|---|---|
| Processore, memoria | 2 vCPU AMD EPYC 7282 condivise, 2 GB (1,56 GB liberi a riposo) | 1 vCPU, stesso processore, 1 GB (538 MB liberi a riposo) |
| Disponibilità | c'è | **esaurita in `fr-par-1`**, «low stock» in `nl-ams-1`, disponibile a `pl-waw-2` |
| Costo all'ora, dalla console | 0,00898 macchina + 0,0013 disco da 10 GB + 0,005 IPv4 = **0,01528 €** | 0,0006 + 0,0013 + 0,005 = **0,0069 €** |
| Al mese (730 h, come la console) | **11,15 €** | **5,04 €** |
| Argon2id m=19456 t=2 (i parametri del §5.1) | 37 ms, 95° percentile 44–46 | 34–35 ms, 95° percentile 40–41 |
| Argon2id m=65536 t=2 | 161–165 ms, p95 177–178 | 148–149 ms, p95 154–156 |
| Argon2id m=65536 t=3 | 232 ms, p95 251–253 | 203–218 ms, p95 223–243 |
| Quattro accessi insieme, m=19456 t=2 | 85 ms per tutti e quattro | 147 ms: un core solo |
| 210.000 righe in SQLite (§2.4) | 1,7–1,9 s | 1,5–2,0 s |
| Un account intero riletto, 2.100 righe | 2,4–2,7 ms | 1,7–2,3 ms |
| Latenza dal Mac dell'autore | 29 ms | 46 ms |

Ogni cifra di Argon2id è una mediana su 15 calcoli, con Node 24.21.0 e 26.10.0:
le due versioni danno gli stessi numeri. Le righe di SQLite pesano **279 byte**
l'una sulla macchina come sul Mac — con uno schema di prova più povero di quello
del §3, quindi non smentisce i 347 byte del §2.4, che restano la stima per lo
schema vero.

**Che cosa ne segue.**

- **Argon2id non è un problema su nessuna delle due.** La STARDUST, con un core
  solo, è più veloce della DEV1-S su un calcolo singolo e più lenta quando gli
  accessi si sommano; il limite di due calcoli insieme del §5.1 tiene anche lei
  sotto i 100 ms. I parametri: §5.1.
- **Il costo smentisce il §2.2.** La forma — una macchina, SQLite, Node — regge;
  il posto no. In `fr-par` la macchina più piccola che si può creare è la DEV1-S,
  e con IPv4 e disco costa **11,15 € al mese**, sopra il tetto di **10 €**
  dato dall'autore il 26 settembre 2026. La STARDUST starebbe a 5 €, ma in
  `fr-par` è esaurita, e dove c'è ha scorte scarse: ricrearla dopo un guasto
  potrebbe non essere possibile subito. Senza IPv4 si risparmiano 3,65 € al
  mese, ma `api.` diventerebbe irraggiungibile da chi ha una rete solo IPv4, cioè
  da buona parte dei telefoni. **Aperto — decide l'autore** (§20).
- **Node non viene da `apt`.** Ubuntu 26.04 offre Node 22.22, che non ha
  `crypto.argon2` (è arrivato con la 24). Node si installa dal pacchetto
  ufficiale di nodejs.org, **verificato con `SHASUMS256.txt`**, in una cartella
  per versione (§2.7). La versione è una **LTS pari**: oggi la 24 «Krypton»; la
  26 lo diventa a ottobre, secondo il calendario di Node. La 25.3 che gira sul
  Mac è dispari e già senza supporto: l'ultima 25 è del 31 marzo 2026. La suite
  del server deve girare anche con la versione della macchina, non solo con
  quella del Mac.
- **Quello che la macchina ha già, e va bene così:** gli aggiornamenti di
  sicurezza automatici (`unattended-upgrades` attivo), SSH solo con chiave
  (`PasswordAuthentication no`), e nessuna porta in ascolto oltre la 22.
- **La chiave delle prove non c'è più** (26 settembre 2026, P-08). La chiave
  SSH `rotta-giusta-p02-misure` è stata tolta sia dal progetto Scaleway, che
  adesso ha **zero** chiavi, sia dal Mac. Registrata nel progetto, sarebbe stata
  iniettata in ogni macchina nuova, compresa quella di produzione. Per la
  produzione si crea una chiave nuova alla messa in esercizio, con un nome che
  dica a che cosa serve. La CLI `scw` resta installata sul Mac, senza
  configurazione: senza una chiave API non fa niente.
- **Due trappole della console, sui costi.** Cancellando un'istanza, la casella
  «Delete Block Storage volumes» è **spenta**: il disco resta, si paga, e niente
  lo dice. E «Delete» su un'istanza **accesa** l'ha soltanto spenta, due volte
  su due: senza IP, fatturazione «Inactive», ma ancora in elenco, finché il
  comando non si ripete a macchina ferma. Una cancellazione si controlla
  riaprendo l'elenco delle istanze e quello dei volumi, zona per zona.

### 2.7 Come si aggiorna, e come si torna indietro

Non era scritto da nessuna parte. È stato provato davvero sulla DEV1-S del §2.6,
con due tag pubblici del repo (`v0.26.2` e `v0.27.0`) e un server finto al posto
di quello vero, che non esiste ancora: importa `site/engine.js` dal rilascio in
uso, legge `VERSION` e apre il database in WAL, cioè fa le tre cose del server
vero che contano per un aggiornamento.

**Tre regole.**

1. **Sulla macchina gira solo un tag pubblicato.** Mai un ramo, mai una copia dal
   Mac. Il tag è quello del rilascio (`AGENTS.md`, «Chiusura di ogni sessione»),
   quindi il server e il sito hanno lo stesso numero, e quello che gira si può
   sempre ritrovare nel repo.
2. **Codice e dati tornano indietro separatamente.** Tornare al codice di prima
   è una cosa di un secondo, e non tocca il database. Ripristinare il database è
   un'operazione rara, pesante, con regole sue (sotto). Confonderle significa
   perdere le risposte arrivate nel frattempo per riparare un difetto che stava
   nel codice.
3. **Le migrazioni dello schema sono solo additive** — colonne e tabelle nuove,
   mai tolte né rinominate —, come quella di `sim_uid` nella 0.8.0. Solo così il
   rilascio precedente gira sul database di quello nuovo, e il ritorno indietro
   del codice resta di un secondo. Togliere qualcosa si fa in due rilasci: il
   primo smette di usarlo, il secondo lo toglie quando il primo non deve più
   tornare. Lo schema porta il suo numero in `PRAGMA user_version`; un server
   che trova un numero più alto del suo **parte e lo scrive nel registro**,
   perché le migrazioni additive lo permettono: rifiutarsi di partire
   vorrebbe dire che tornare indietro non funziona proprio quando serve.

**Come sta sulla macchina.**

```
/srv/rg/repo.git              copia nuda del repo pubblico, solo lettura
/srv/rg/rilasci/<tag>/        un rilascio, estratto con git archive: niente .git
/srv/rg/attuale -> rilasci/<tag>   il rilascio in uso: un collegamento
/opt/node-v24.21.0-linux-x64/ una cartella per versione di Node
/opt/node -> node-v24.21.0-linux-x64   la versione in uso: un collegamento
/var/lib/rg/conti.db          il database, fuori dai rilasci
/var/lib/rg/copie/            la copia fatta prima di ogni aggiornamento
/var/lib/rg/precedente        il rilascio a cui torna rg-torna
```

Il servizio è un'unità di systemd, `rg-api`, con un utente suo (`rg`, senza
shell) e il resto del sistema in sola lettura: `ProtectSystem=strict`,
`ReadWritePaths=/var/lib/rg`, `ProtectHome`, `PrivateTmp`, `NoNewPrivileges`.
All'avvio risolve `/srv/rg/attuale` una volta, quindi cambiare il collegamento
non tocca il processo che gira: conta solo al riavvio.

**Aggiornare — `rg-aggiorna <tag>`**, provato con `v0.26.2` → `v0.27.0`:

1. scarica i tag e **stampa il commit del tag**, da confrontare con
   `git rev-parse <tag>^{commit}` sul Mac: se non coincidono ci si ferma;
2. estrae il rilascio in una cartella temporanea e la rinomina solo a
   estrazione finita, così un rilascio a metà non ha mai il suo nome;
3. fa una copia del database con `VACUUM INTO` e la controlla con
   `PRAGMA integrity_check`: se non dice `ok`, l'aggiornamento non procede;
4. si ricorda il rilascio in uso in `/var/lib/rg/precedente`;
5. cambia il collegamento in modo atomico (`ln -sfn` su un nome nuovo, poi
   `mv -T`), riavvia il servizio, e interroga il server finché non risponde con
   la versione nuova.

**Misurato: 1,5 secondi in tutto, e il servizio non risponde per circa 105 ms.**
Con una richiesta ogni 20 ms per otto secondi, 6 su 371 sono state rifiutate, in
una finestra di 104 ms. Per le righe non è un problema: il client le tiene «da
inviare» finché il server non le nomina come accolte (§8.1), e le rimanda. Per
una registrazione o un accesso sì: chi preme il pulsante in quei 100 ms vede un
errore. **Proposto:** su una connessione rifiutata il client ritenta **una
volta**, dopo un secondo, prima di dirlo.

**Tornare indietro — `rg-torna`**, provato con `v0.27.0` → `v0.26.2`: rimette il
collegamento sul rilascio di `/var/lib/rg/precedente` e riavvia. **1,1 secondi,
e gli stessi 105 ms.** Il database non si tocca, per la regola 2.

**Cambiare Node** è la stessa operazione con un altro collegamento: una cartella
nuova in `/opt`, verificata con `SHASUMS256.txt`; `/opt/node` spostato;
riavvio. Provato 24.21.0 → 26.10.0 → 24.21.0. Si fa in un momento diverso da un
rilascio, così se qualcosa si rompe si sa quale dei due è stato.

**Il sistema operativo** si aggiorna da solo per la sicurezza. Un aggiornamento
del kernel chiede un riavvio della macchina, che **non è automatico e non è
misurato**: quanto dura, e se il servizio riparte da solo (`systemctl enable`
dice di sì, ma nessuno l'ha visto succedere), si misura alla messa in esercizio.

**Ripristinare il database** è l'eccezione, e ha due trappole che il §2.5 non
vedeva. Si trovano solo pensando a chi è collegato mentre si ripristina.

- **Il cursore torna indietro, e le righe nuove diventano invisibili.**
  Misurato: 1.000 righe, una copia, altre 50 righe (il client ha letto fino a
  `seq` 1050), ripristino. La prima riga arrivata dopo prende `seq` **1001**, e
  `?dopo=1050` ne restituisce **zero**. Ogni riga che arriva da un dispositivo
  finché la numerazione non supera il cursore di un altro dispositivo, per
  quell'altro non esiste: nessun errore, e i due dispositivi non si allineano
  mai più. È il cursore su `ts` del §2.3 per un'altra strada. E c'è di peggio:
  le righe accolte dopo la copia sono sparite dal server, e i client che le
  avevano inviate le hanno già tolte dalla coda (regola 3 del §1), quindi non le
  rimanderanno mai.

  **Deciso dall'autore il 26 settembre 2026: un'*epoca* del database.** Un identificatore casuale, scritto nel
  database quando nasce e **rigenerato da ogni ripristino**, che il server
  restituisce con ogni risposta delle righe. Un client che vede cambiare l'epoca
  azzera il suo cursore e **rimanda tutte le righe che ha**: l'unione per `uid`
  rende il rinvio innocuo, e il server si riprende da ogni dispositivo le righe
  che la copia aveva perso. Costa un invio completo per dispositivo dopo un
  ripristino — 2.100 righe, meno di mezzo mega — cioè quasi mai. R-ACC-24, §17.
- **Il registro sta dentro il database che si ripristina.** Il §14.4 vuole che il
  ripristino ricancelli gli account cancellati dopo la copia, leggendoli dal
  `registro`: ma il `registro` ripristinato è quello **della copia**, e le
  cancellazioni successive non ci sono. Lo stesso per gli azzeramenti: una copia
  di prima riporta la generazione di prima (§8.4), e con lei le righe azzerate.
  **Deciso dall'autore il 26 settembre 2026:** le cancellazioni e gli azzeramenti si scrivono **anche** in un
  file a parte, `/var/lib/rg/cancellazioni`, una riga ciascuno — `id` interno,
  data, generazione nuova, nessuna email —, che il ripristino non tocca e
  rilegge prima di riaprire il servizio. Fa parte di `ripristina --prova`.

**Fatto il 26 settembre 2026 (P-03)**, in `server/db.mjs` e `server/copie.mjs`,
con `node server/ripristina.mjs --prova` nella suite (20 controlli). Il file
delle cancellazioni è una riga JSON per evento, scritta **prima** della
transazione e con `fsync`: se il processo cade fra i due, il file dice
«cancellato» e il database no, e il ripristino successivo cancella un account
che l'aveva chiesto; nell'ordine opposto un account cancellato potrebbe tornare
da una copia, che è il guasto che il file esiste per impedire. Tre cose trovate
scrivendolo, ognuna con il suo test in `tests/test_server.mjs`:

- **Un `id` si riusa, e il solo `id` nel file cancellerebbe la persona
  sbagliata.** Dopo un ripristino il database riparte dal massimo della copia,
  quindi un account nuovo prende l'`id` di uno cancellato dopo la copia —
  misurato: lo prende davvero. Il ripristino successivo rileggerebbe «`id` N
  cancellato» e cancellerebbe lui. Il file porta anche `chiave_locale`, casuale
  e senza dati personali, e si ricancella solo se combaciano tutte e due.
- **Un azzeramento si rifà solo se la copia non lo contiene già.** Il file si
  rilegge per intero, anche le voci più vecchie della copia; rifare un
  azzeramento che la copia ha già toglierebbe le risposte date dopo, con la
  generazione nuova. La condizione è `generazione` dell'account minore di
  quella del file. Trovato rompendola apposta: nessun test lo prendeva.
- **Il cursore viene da un contatore, non da `MAX(seq) + 1`.** Cancellare
  l'account con le righe più recenti fa scendere il massimo, e un numero già
  dato torna in circolo. Oggi non morderebbe, perché ogni cursore è quello di
  un account; ma basta una risposta che esponga il numero globale, e la riga
  nuova sta prima del cursore. Il contatore sta in `impianto`, con l'epoca, e
  il ripristino lo riporta indietro con la copia: è il caso che l'epoca copre.

*(1° ottobre 2026, P-54: il file porta anche le opposizioni alle statistiche e
i loro ritiri, per la stessa ragione — il segno sta sull'account, e l'account
di una copia è quello di ieri. `leggiCancellazioni()` le restituisce a parte,
così non spiegano un calo di righe; il ripristino porta la copia allo schema
del codice prima di rileggerle; e il `ripristina.mjs` di `v0.28.0` le conta fra
le righe illeggibili. §15.2.)*

*(4 ottobre 2026, P-73: il file porta anche i ritiri dell'esito dell'esame,
«esito tolto» — numero dell'account, chiave casuale, giorno, le prove se non
sono tutte, quando; nessun valore dell'esito —, scritti prima del database come
le cancellazioni. `leggiCancellazioni()` li restituisce a parte, in `ritiri`:
non spiegano un calo di righe. Il ripristino, dopo aver portato la copia allo
schema del codice, toglie di nuovo le prove di quel giorno con `cambiato_il`
**prima** del ritiro: un esito detto di nuovo dopo il ritiro resta. Il
`ripristina.mjs` di `v0.30.0` li conta fra le righe illeggibili e li lascia —
misurato —, e per questo il server li rilegge a ogni avvio, come le
opposizioni. §3, §14.4.)*

**Non fatto, e resta della macchina:** il trasporto delle copie verso `nl-ams`,
che vuole la chiave del §19, e i due giri al giorno. `node server/copia.mjs`
fa la copia, la verifica e il confronto con la precedente, ed esce 1 su un calo
che il file delle cancellazioni non spiega: è il pezzo che il giro chiamerà.
*(1° ottobre 2026, P-15: fatto, §2.8.)*

**Non provato**, e resta per la messa in esercizio: le istantanee del disco di
Scaleway come ritorno indietro del sistema intero, e il gruppo di sicurezza
della macchina, che la console crea da sola e che va guardato prima di aprire la
443. *(1° ottobre 2026, P-15: il gruppo di sicurezza è guardato e chiuso, §2.8.
Le istantanee del disco restano non provate.)*

### 2.7-bis Le raccolte nuove, spente fino alla loro decisione — Deciso il 17 ottobre 2026

**Deciso dall'autore il 17 ottobre 2026**, dopo un parere di ChatGPT che la
regia aveva mancato. Dalla v0.30.0 il server accetta tre cose che nessuna
pagina usa ancora: le righe d'avvio con la previsione (`_t:'a'`, P-72), gli
esiti dell'esame (`PUT /v1/esito`, P-73) e le scelte di preparazione nel
profilo (`abilitazione`, `conseguimento`, P-83). «La pagina non ha il
pulsante» non vuol dire che la raccolta non c'è: una riga `'a'` passa da
`fondiArchivio()` e arriva sul server con l'import di un file, e le due rotte
rispondono a chiunque abbia una sessione. Base giuridica e informativa vengono
prima del trattamento, non dopo il primo dato.

- **Due attivazioni, separate.** Esiti e previsioni si accendono con le
  decisioni di P-75 — la base giuridica, l'informativa (§4, «Dopo P-64», punti
  1 e 4, di `docs/prossime-sessioni.md`). Le scelte di preparazione si
  accendono con il rilascio di P-81, che porta la loro riga nell'informativa
  (§11.2 di `account-client-progetto.md`).
- **Spente vuol dire scritture impedite sul server**, non soltanto taciute
  alla pagina: un `PUT /v1/esito`, una riga `'a'` in `POST /v1/righe` o in un
  import, un `PUT /v1/profilo` con i due campi sono rifiutati con un motivo
  che si legge, e non scrivono niente. La descrizione dell'account non
  dichiara la capability spenta (`esiti`, `'a'` in `tipi_riga`,
  `campi_profilo`), così la pagina si comporta come con il server di prima —
  la strada che R-PREV-09, R-ESITO-03 e R-ACC-55 già provano.
- **Spegnere dopo aver acceso non toglie niente a chi ha già dato un dato:**
  quello che è nel database resta accessibile, esportabile e cancellabile —
  l'export lo porta, lo strumento del titolare lo mostra, `DELETE /v1/esito` e
  la cancellazione dell'account funzionano.
- **Prove nei due versi**: i rifiuti con le funzioni spente, il funzionamento
  com'è oggi con le funzioni accese, e lo spegnimento dopo l'accensione.
- **Il rilascio v0.31.0 esce con tutte e tre spente**, prima di P-81. Lo fa
  P-86; il come — dove sta l'interruttore, e che un tag dica che cosa è
  acceso — lo scrive lui qui. **La v0.32.0, il rilascio di P-81, accende le
  scelte di preparazione** (20 ottobre 2026), nello stesso tag della privacy
  che le nomina; esiti e previsioni restano spenti fino a P-75.

**Fatto il 18 ottobre 2026 (P-86).** Il come, e le scelte che il contratto
non diceva.

**L'interruttore sta nel codice: `RACCOLTE` in `server/raccolte.mjs`**, la
proposta della regia, confermata. Due voci, una per decisione:
`esiti_e_previsioni` (l'esito dell'esame e la riga d'avvio, che si accendono
insieme con la merge di P-75) e `scelte_di_preparazione` (con il rilascio di
P-81). Il perché, oltre a quello della proposta: **`rg-torna` riporta anche
l'interruttore** — tornare al tag di prima rimette le raccolte di quel tag, e
con una variabile in `/etc/rg/ambiente` un ritorno indietro lascerebbe accesa
una raccolta che il codice di prima non sa spegnere; un file della macchina si
cambia a mano, non si rivede in un diff, e non sta in nessun tag. **Il processo
avviato dalla riga di comando non legge niente dall'ambiente per cambiarle**:
un test lo lancia attraverso un collegamento, come l'unità `rg-api`, con
`RG_RACCOLTE` impostata apposta, e la salute dice quelle del codice. I test e i
banchi le cambiano con l'opzione d'avvio `raccolte` di `avvia()`, e il banco
del client a server acceso con `cambiaRaccolte()`; un nome che non esiste o un
valore che non è `true` o `false` è un errore, non un interruttore che non
accende niente.

**Accenderne una è un commit**: la riga di `RACCOLTE`, il test di R-ACC-82 che
la tiene ferma, e le righe di questa sezione e della specifica che dicono
«spenta». Poi il rilascio, `rg-aggiorna`, e `GET /v1/salute`, che porta
`raccolte: {esiti_e_previsioni, scelte_di_preparazione}`; il log d'avvio dice
«raccolte accese: …».

**Che cosa fa il server a raccolta spenta**, misurato dai test di R-ACC-83…85:

| | Scrittura | Descrizione dell'account | Quello che c'è già |
|---|---|---|---|
| Esito dell'esame | `PUT /v1/esito` che dice una prova: `403 {errore: 'raccolta_spenta', raccolta: 'esiti_e_previsioni', messaggio}`, prima di guardare il corpo — non è il corpo il problema —, e niente scritto. Un `PUT` che dice soltanto `null` toglie, e passa | niente `esiti`: la pagina non accende la domanda (R-ESITO-03) | `GET /v1/esporta` lo porta; `server/leggi.mjs` lo mostra; `DELETE /v1/esito` e un `PUT` di soli `null` lo tolgono, con la voce nel file delle cancellazioni; la cancellazione dell'account lo porta via |
| Riga d'avvio (`_t: 'a'`) | in `POST /v1/righe` — quindi anche in un import, che passa di lì — scartata riga per riga con il motivo **«riga d'avvio non raccolta»**, fra gli `scartate` come una riga che `validaRiga()` rifiuta; le altre righe dello stesso invio entrano | `tipi_riga` senza `'a'`: la pagina non la scrive (R-PREV-09); per `rigaScrivibile()` del motore è «tipo che il server non accoglie» | la ricezione e l'export la restituiscono com'era; lo strumento del titolare la conta fra le prove avviate; rimandata da un dispositivo è «già presente», non uno scarto; l'azzeramento e la cancellazione la portano via |
| Scelte di preparazione | `PUT /v1/profilo` con `abilitazione` o `conseguimento` non nulli: `422 {errore: 'raccolta_spenta', raccolta: 'scelte_di_preparazione', campo, messaggio}`, e niente scritto, nemmeno la data o i punteggi mandati accanto. `null` toglie, e passa | niente `abilitazione` né `conseguimento`; `campi_profilo` dice `['data_esame', 'segnali']`, quello che il profilo conserva adesso, e la pagina del ridisegno non promette la persistenza (R-ACC-55) | l'export le porta; lo strumento del titolare le mostra; `null` le toglie; la cancellazione dell'account le porta via |

Tre scelte. **Il `403` dell'esito non è un `404`**, come quello del server di
prima: la rotta c'è, e togliere funziona; un «non esiste» sarebbe falso.
**Il profilo dà un `422` e non un `403`**, perché è il contratto che il profilo
ha già per un campo che non conserva (P-83): un campo, nominato, e niente
scritto. **La riga d'avvio già sul server, rimandata, è «già presente»**: il
controllo della raccolta viene dopo quello dell'`uid`. Dopo un ripristino, che
fa rimandare tutto (§2.7), dirla scartata farebbe credere a chi la rimanda di
averla persa, e gli bloccherebbe l'uscita.

**Che cosa vede chi importa un file con righe `'a'`**, misurato sulla pagina
vera in Chrome (C-10:avvio, R-ACC-86): l'anteprima le conta fra le nuove,
perché per il motore della pagina sono righe valide; dopo l'importazione la
finestra dice «3 nuove · 0 già presenti · 1 scartate», «L'importazione non è
completa. Le righe non confermate restano in questo dispositivo.» e
«riga d'avvio non raccolta: 1», con «Scarica le righe non importate», il cui
file porta la riga d'avvio. Le risposte del file arrivano sul server, la riga
d'avvio no. Resta nella copia del dispositivo fra le non accolte: Info dice
«1 righe non accolte dal server», e l'uscita chiede di scaricare la copia di
recupero prima di cancellarla — il comportamento della pagina per ogni riga che
il server scarta, non nuovo. Un file con righe `'a'` oggi può venire solo da un
server con la raccolta accesa, che in esercizio non c'è mai stato (la v0.30.0
le rifiuta come «tipo sconosciuto»), o da un file scritto a mano.

**I banchi accendono sul loro server quello che provano**: le suite del server
le accendono test per test (i quattordici di P-72, P-73, P-78 e P-83, con
`raccolte: ACCESE`); il banco del client dà alla pagina vera il server com'è nel
codice — oggi spento, e la pagina di oggi resta verde — e alle pagine di
riferimento le raccolte accese, perché sono il contratto di quando lo saranno:
E-01, P-01 e N-01:scelte, provato al contrario, sono rossi con tutto spento.
Dalla merge di P-75 e di P-81, la pagina vera trova accese le raccolte che il
codice accende in quel commit, e se il commit non le accende i suoi gruppi lo
dicono. *Corretto dalla regia il 18 ottobre 2026, dal fermo di P-81:* accendere
per **pagina** lascia senza strada la pagina del ridisegno, che è la pagina
vera ma deve passare N-01:scelte prima che il rilascio di P-81 accenda le
scelte. Il banco accende le raccolte per **parte**: la parte che prova una
raccolta accesa la accende sul suo server, su qualunque pagina; il caso
«spento» si prova con il server spento davvero. Lo fa P-88.

**I segnalibri restano accesi — deciso dall'autore il 18 ottobre 2026**,
dal resoconto di P-86 (§20), dopo un primo «spegnili» dello stesso giorno:
«ancora non abbiamo iscritti», e la strada più semplice. Nessuna pagina ha il
gesto prima di P-81, quindi un segnalibro arriverebbe al server solo con una
richiesta costruita a mano; lo scopo è lo stesso delle risposte, salvare lo
studio, con la stessa base. Il prezzo, accettato: dalla v0.31.0 al rilascio di
P-81 il server accoglie un dato che l'informativa non nomina. La riga
dell'informativa arriva con P-81 (§11.2 del progetto del client). *Il testo
della decisione di poche ore prima, sostituito:* Il segnalibro (`_t:'b'`, P-71) non è una risposta né
un risultato, e l'informativa non dice niente che lo comprenda: è spento sul
server come le altre — la riga `'b'` scartata con il suo motivo anche da un
import, `'b'` fuori da `tipi_riga` — e si accende con il rilascio di P-81, che
porta nella pagina il gesto e nell'informativa la riga del §11.2 del progetto
del client. **Il tag «Svista» (`S`) resta acceso**: è una classificazione
dell'errore come N, L e C, che il server tiene dalla v0.29.0; la stessa riga
dell'informativa nomina le classificazioni degli errori e i segnalibri. Lo fa
P-88, con la correzione del banco; la v0.31.0 esce dopo P-88. *Fine del testo
sostituito: P-88 fa solo il banco, e la v0.31.0 non lo aspetta.*

### 2.8 In esercizio — 1° ottobre 2026 (P-15)

La macchina c'è, e risponde su `https://api.rottagiusta.it`. Gli strumenti che
la preparano stanno in `strumenti/macchina/`, non in `server/`: servono prima
che esista un rilascio, e `main` non si pusha fino al traguardo, quindi sulla
macchina sono arrivati con `scp` dal checkout, e le loro impronte SHA-256 sono
quelle del commit di P-15. **Il codice del server invece arriva solo dal tag**
(regola 1 del §2.7): `rg-aggiorna` lo estrae dalla copia nuda del repo pubblico.

| | |
|---|---|
| Macchina | STARDUST1-S `rg-api`, `pl-waw-2`, Ubuntu 26.04.1, disco 10 GB, 5,04 € al mese |
| Indirizzi | `151.115.74.77`, `2001:bc8:1d90:2cd4:dc00:ff:fe78:573a` (record `A` e `AAAA` di `api.` su IONOS, TTL 1 ora) |
| Chiave d'accesso | `rg-produzione` (ed25519), l'unica del progetto; sul Mac in `~/.ssh/rg-produzione`, con la passphrase nel portachiavi |
| Impronta della macchina | `SHA256:WB77SvOkaSGD+lJIi1B8JQD8ddmNxTohEySMTXa8os4` (ed25519): una sessione che entra la confronta |
| Node | 24.21.0 LTS da nodejs.org, verificato con `SHASUMS256.txt` (`installa-node`) |
| Server | `v0.29.0`, commit `31988034ac0ecf57596e8b15cd286a0270b89f2c`, dal 3 ottobre 2026 (sotto); prima `v0.28.0`, `51d94858…` |
| Proxy | Caddy 2.6.2 dai pacchetti di Ubuntu, certificato Let's Encrypt (YE2), rinnovo suo |

**Il gruppo di sicurezza era tutto aperto.** La console lo crea con la politica
in entrata «Accept» e nessuna regola: ogni porta su cui un processo ascolta è
raggiungibile. Ora in entrata è **Drop**, con «Accept» per TCP 22, TCP 443 e
ICMP, su `0.0.0.0/0` e `::/0`; in uscita resta «Accept», con l'SMTP bloccato da
Scaleway. Le regole si sono aggiunte **prima** del Drop, per non chiudere fuori
la 22. Misurato dal Mac: un processo in ascolto sulla 8080 della macchina non
risponde da fuori e risponde da dentro, la 22 sì, la 80 no. **Solo in IPv4**: il
Mac non ha IPv6, e le regole `::/0` non sono provate da fuori.

**La 80 resta chiusa, e il certificato si prende sulla 443.** Il primo
certificato è arrivato al secondo tentativo: la sfida HTTP-01 è fallita, com'era
ovvio, poi la TLS-ALPN-01 è passata. Il Caddyfile spegne la sfida HTTP, così un
rinnovo non spreca un tentativo; e spegne HTTP/3, che Caddy annunciava con
`alt-svc` su una UDP 443 che il gruppo di sicurezza non apre. I browser
arrivano su `api.` in HTTPS comunque, per l'HSTS dell'apice (§2.1). Caddy non
scrive log di accesso, quindi gli IP stanno solo nel registro del §15.3.

**Un guasto muto, trovato avviando il server.** Lanciato come lo lancia l'unità
del §2.7 — `node /srv/rg/attuale/server/server.mjs`, attraverso il collegamento
— il server di `v0.28.0` usciva con 0, senza una riga di log, e systemd scriveva
«Deactivated successfully». Node mette in `import.meta.url` il percorso
**risolto** e lascia `process.argv[1]` com'era, quindi il controllo
`process.argv[1] === fileURLToPath(import.meta.url)` è falso e il modulo non fa
niente. Il banco di P-02 non l'aveva visto perché usava un server finto.
Due correzioni: **sulla macchina** l'unità risolve il collegamento all'avvio
(`readlink -f`) e passa a Node il percorso vero, che è proprio la semantica del
§2.7 — un rilascio risolto una volta —; **su `main`** il controllo confronta il
percorso risolto (`realpathSync`), con un test che lancia il server e il
caricatore delle copie da un collegamento ed è rosso con il controllo di prima.
Il tag che lo porta è il primo dopo `v0.28.0`.

**Le copie, verso `nl-ams`.** `rg-copia.timer` alle 04:00 e alle 16:00 UTC (più
fino a dieci minuti a caso, e un giro saltato a macchina spenta si recupera):
`server/copia.mjs` del rilascio in uso fa la copia, la verifica e scrive
l'esito nel registro; poi `gzip` e `carica-copia.mjs`, una `PUT` firmata SigV4
senza dipendenze, che dice arrivata una copia solo se l'ETag del bucket è l'MD5
di quello che ha mandato. Una copia che non passa resta sulla macchina come
`scartata-…`, non parte, e l'unità resta «failed». Sulla macchina se ne tengono
tre giorni. La firma coincide con i due esempi pubblicati da AWS, e un test lo
tiene fermo. Prime due copie: 1.569 e 1.746 byte, MD5 confermati; nel registro
del database vivo due righe «copia fatta».

**Le due chiavi API hanno ciascuna un'applicazione IAM sua**, creata da Claude
nella console con l'autore, e la chiave generata dall'autore, che l'ha scritta
sulla macchina: nessun segreto è passato da una sessione.

| Applicazione | Policy | Permesso | Dove sta la chiave |
|---|---|---|---|
| `rg-api-posta` | `rg-api-posta (solo invio mail)` | `TransactionalEmailEmailApiCreate`, progetto Rotta Giusta | `/etc/rg/ambiente`, `0600 root` |
| `rg-copie` | `rg-copie (solo scrittura sul bucket delle copie)` | `ObjectStorageObjectsWrite`, progetto Rotta Giusta | `/etc/rg/copie`, `0600 root` |

Che la chiave delle copie **non** legga e **non** cancelli è misurato, non
dedotto: con lei leggere un oggetto, elencare il bucket e cancellare rispondono
`403 AccessDenied`. Il prezzo che resta: `ObjectsWrite` permette anche di
riscrivere un oggetto con lo stesso nome, quindi chi prende la macchina potrebbe
sovrascrivere le copie; i nomi hanno l'ora, e chi prende la macchina ha già il
database. Le condizioni per singola risorsa di IAM non sono state usate: la
documentazione non dice se valgano per Object Storage, e il progetto ha un
bucket solo.

**L'ambiente di `rg-api`**: `RG_DB`, `RG_CANCELLAZIONI`, `RG_HOST=127.0.0.1`,
`RG_PORTA=8620`, `RG_PROXY=1` nell'unità; in `/etc/rg/ambiente`
`RG_SCW_CHIAVE`, `RG_SCW_PROGETTO`, `RG_SCW_REGIONE=fr-par` e
`RG_TITOLARE=privacy@rottagiusta.it`. All'avvio il server non stampa più
«posta non configurata» né «titolare non configurato».

**Misurato sulla macchina vera.**

- **Argon2id** con i parametri del §20 (`m=65536, t=2, p=1`): mediana 148 ms,
  p95 152 ms su 15 calcoli, due calcoli insieme 292 ms; con `m=19456` 34 ms.
  Gli stessi numeri della STARDUST di P-02. Un accesso con un'email che non
  esiste, da fuori, risponde `401` in circa 0,5 s, contro 0,34 s di una
  `salute`: la differenza è Argon2id.
- **Il riavvio dopo un aggiornamento del kernel.** Il kernel `7.0.0-34` era
  trattenuto dagli aggiornamenti graduali di Ubuntu («11 updates can be applied
  immediately» dopo un `apt upgrade` completo): installato, la macchina ha
  chiesto il riavvio. Dal comando a SSH e `GET /v1/salute` di nuovo in piedi:
  **32,5 s**, di cui 20,7 di avvio. `rg-api`, `caddy`, il timer delle copie e
  `unattended-upgrades` sono ripartiti da soli, e l'epoca è rimasta quella: un
  riavvio non è un ripristino. **Ubuntu però non riavvia da solo**: un kernel
  di sicurezza resta in attesa finché qualcuno non lo fa, e niente lo dice.
  *Deciso dall'autore lo stesso giorno (§20):* riavvio automatico alle 03:30
  UTC, con `strumenti/macchina/52rg-riavvio`. Gli aggiornamenti li installa
  `apt-daily-upgrade.timer` verso le 06 UTC, quindi un kernel nuovo è in uso al
  più tardi il giorno dopo, alle 03:30.
- **Una copia arrivata a `nl-ams` e ripristinata.** Scaricata dalla console
  dall'autore — la chiave della macchina non legge —, MD5 uguale a quello che il
  bucket aveva confermato, ripristinata sul Mac con `server/ripristina.mjs` di
  `v0.28.0` su un database di prova: `integrity_check` ok, schema 3, l'epoca
  della copia era quella della macchina (`278fd81e…`) ed è stata rigenerata, e
  un server di `v0.28.0` parte sul database ripristinato. **Il database era
  vuoto**, quindi la prova dimostra il giro e non confronta righe: il confronto
  riga per riga lo fa `ripristina --prova` nella suite.
- **Il sorgente di una mail vera**, §9.5.

**Resta da fare, e non è di questa sessione:** il server in esercizio non riceve
nessuno, perché la pagina non lo chiama fino alla versione con gli account; al
traguardo `rg-aggiorna` lo porta al tag nuovo, che ha anche R-ACC-49 — il
`Retry-After` esposto dal CORS — e il controllo del modulo principale corretto.
Le istantanee del disco come ritorno indietro del sistema intero non sono
provate. *(3 ottobre 2026: fatto al traguardo, sotto. Le istantanee restano
non provate.)*

**Al traguardo — 3 ottobre 2026 (P-27).** La sessione è entrata nella macchina
con `rg-produzione` dal portachiavi, su richiesta dell'autore, verificando
l'impronta qui sopra; nessuna password digitata. Prima di toccare: `v0.28.0` in
uso, `rg-api`, `caddy` e `rg-copia.timer` attivi, 4,7 GB liberi, e
`rg-aggiorna` e `rg-torna` sulla macchina uguali a quelli di
`strumenti/macchina/` (SHA-256), che da P-15 non sono cambiati — quindi niente
da ricopiare.

- **`rg-aggiorna v0.29.0 31988034…`: 1,9 s, uscita 0.** Il tag sul commit
  atteso; la copia di prima (`aggiorna-20261003T060725Z.db`) con
  `integrity_check` ok, 0 righe e 0 account; nel log «schema del database
  portato da 3 a 4», e nessun «posta non configurata» né «titolare non
  configurato». `/var/lib/rg/precedente` dice `v0.28.0`: è lì che torna
  `rg-torna`.
- **Da fuori:** `GET /v1/salute` risponde 0.29.0, schema 4/4, epoca
  `278fd81e…` invariata. Il CORS espone `Retry-After` nella preflight e nella
  risposta, solo per `https://rottagiusta.it`; un'origine estranea non riceve
  intestazioni CORS (R-ACC-49).
- **Gli strumenti del titolare, come utente `rg`** (`runuser -u rg`, dal
  rilascio in uso). `statistica.mjs` conta (0, poi 1 iscritto e 2 risposte) e
  rifiuta una query sulla tabella `account` — anche una che nomina «account»
  solo come colonna: il controllo è sul nome. `leggi.mjs` e `opposizione.mjs`
  su un'email che non c'è escono con 1, e il registro resta a 10 righe; senza
  motivo `leggi.mjs` esce con 2. Sull'account dell'autore, con il suo sì e un
  motivo che dice la prova: `leggi.mjs` annota «lettura del titolare» (registro
  da 14 a 15) e non mostra password, chiave locale né impronte; `--metti` porta
  gli iscritti contati da 1 a 0 con «fuori dai conteggi: 1», `--togli` li
  rimette. Il file `/var/lib/rg/cancellazioni` nasce lì, `0600 rg`, con le due
  voci, numero dell'account e chiave, senza email.
- **Il primo account vero** è dell'autore: mail di conferma spedita un secondo
  dopo la registrazione, arrivata in Posta in arrivo con il link intatto,
  confermata 28 s dopo. È arrivato **in IPv6**.
- **Il riavvio di `rg-api`** ha chiuso il processo partito il 1° ottobre dopo
  due giorni e due ore, 175 MB di picco.

---

## 3. Le tabelle

Nomi italiani, come il resto del repo. Date in UTC, ISO 8601, salvo `ts` delle
righe, che resta com'è arrivato.

```sql
account (
  id                     INTEGER PRIMARY KEY,   -- interno, mai esposto
  email                  TEXT NOT NULL UNIQUE,  -- minuscolo, spazi tolti
  email_verificata_il    TEXT,                  -- NULL finché non confermata
  password               TEXT NOT NULL,         -- stringa PHC, con i parametri dentro
  creato_il              TEXT NOT NULL,
  ultimo_accesso_il      TEXT NOT NULL,         -- il GIORNO, non l'ora (§14.2)
  avviso_inattivita_il   TEXT,                  -- quando è partito l'avviso dei due anni
  generazione            INTEGER NOT NULL DEFAULT 1,   -- sale a ogni azzeramento (§8.4)
  azzerato_il            TEXT,
  data_esame             TEXT,                  -- facoltativa, specifica §2.4
  chiave_locale          TEXT NOT NULL UNIQUE,  -- casuale: il nome dell'archivio nel browser (§8.1)
  accessi_falliti        INTEGER NOT NULL DEFAULT 0,   -- di fila; al centesimo la password si disattiva (§6.5)
  password_disattivata_il TEXT,                 -- NULL finché non si arriva a cento; la toglie la reimpostazione
  fuori_statistiche_dal  TEXT,                  -- NULL, o da quando si è opposto alle statistiche (§15.2)
  abilitazione           TEXT,                  -- 'motore' | 'vela' | NULL: che cosa prepara (§13.4, P-83)
  conseguimento          TEXT                   -- 'prima' | 'estensione_e12' | NULL: da dove parte (§13.4, P-83)
)

riga (
  account_id   INTEGER NOT NULL REFERENCES account(id) ON DELETE CASCADE,
  uid          TEXT NOT NULL,
  seq          INTEGER NOT NULL UNIQUE,  -- il cursore, assegnato all'arrivo (§2.3)
  tipo         TEXT NOT NULL,            -- _t
  item_id      TEXT,
  ts           TEXT,                     -- verbatim; NULL solo per le righe di tag storiche (§4.2)
  ricevuta_il  TEXT NOT NULL,
  dati         TEXT NOT NULL,            -- la riga intera, JSON, così come è arrivata
  PRIMARY KEY (account_id, uid)
) WITHOUT ROWID

sessione (
  id_hash       BLOB PRIMARY KEY,    -- SHA-256 del token; il token non si conserva
  account_id    INTEGER NOT NULL REFERENCES account(id) ON DELETE CASCADE,
  creata_il     TEXT NOT NULL,
  scade_il      TEXT NOT NULL        -- creata_il + 30 giorni, e non si sposta (§6.2)
)

gettone (                            -- i link che partono per email
  id_hash       BLOB PRIMARY KEY,    -- SHA-256; il gettone non si conserva
  account_id    INTEGER NOT NULL REFERENCES account(id) ON DELETE CASCADE,
  scopo         TEXT NOT NULL,       -- 'verifica' | 'password' | 'email'
  nuova_email   TEXT,                -- solo per 'email'
  creato_il     TEXT NOT NULL,
  scade_il      TEXT NOT NULL,
  usato_il      TEXT
)

segnali (                            -- i punteggi del gioco, fuori dall'archivio (§4.5 della specifica)
  account_id    INTEGER NOT NULL REFERENCES account(id) ON DELETE CASCADE,
  modo          TEXT NOT NULL,
  migliore      INTEGER NOT NULL,
  giocate       INTEGER NOT NULL,
  PRIMARY KEY (account_id, modo)
)

registro (                           -- sicurezza e responsabilità, §15
  id            INTEGER PRIMARY KEY,
  quando        TEXT NOT NULL,
  evento        TEXT NOT NULL,
  account_id    INTEGER,             -- senza vincolo: sopravvive alla cancellazione dell'account
  ip            TEXT,                -- tolto dopo 6 mesi; la riga dopo un anno (§15.3)
  dettaglio     TEXT
)

esito (                              -- l'esito dell'esame, detto da chi studia (P-73)
  account_id    INTEGER NOT NULL REFERENCES account(id) ON DELETE CASCADE,
  giorno        TEXT NOT NULL,       -- AAAA-MM-GG, il giorno della prova
  prova         TEXT NOT NULL,       -- 'carteggio' | 'base' | 'vela' | 'pratica'
  esito         TEXT NOT NULL,       -- 'superata' | 'non_superata' | 'non_sostenuta' | 'non_detto'
  errori        INTEGER,             -- facoltativo; NULL per la pratica e per chi non lo sa
  detto_il      TEXT NOT NULL,       -- la prima volta
  cambiato_il   TEXT NOT NULL,       -- l'ultima: il ripristino la confronta con i ritiri (§2.7)
  PRIMARY KEY (account_id, giorno, prova)
) WITHOUT ROWID
```

*(4 ottobre 2026, P-73: la tabella `esito`, con lo schema 5, una migrazione
additiva. È il progetto di `docs/esito-esame-progetto.md` §3.3, e la ragione per
cui è una tabella e non una riga dell'archivio né una colonna del profilo è lì,
misurata: un esito si deve poter togliere davvero, un azzeramento non lo tocca,
e un campo del profilo sconosciuto al server di prima sparirebbe con un `200`.
Niente `CHECK` sui valori: una prova nuova vorrebbe rifare la tabella invece di
aggiungere; le regole stanno in `server/esiti.mjs`, controllate tutte prima di
scrivere. La chiave esterna fa sì che anche il codice di prima, che non sa della
tabella, la svuoti cancellando l'account — provato con `v0.30.0`, §14.4.)*

*(15 ottobre 2026, P-83: `abilitazione` e `conseguimento`, due colonne
dell'account con lo schema 6, una migrazione additiva — `ALTER TABLE … ADD
COLUMN`, `NULL` per chi c'era prima, nessun valore predefinito, perché un
default sarebbe una risposta che nessuno ha dato. Colonne e non una tabella,
perché sono un fatto dell'account e se ne vanno con lui, anche con il codice di
prima che cancella la riga intera; niente `CHECK`, come per `esito`: i valori
stanno in `SCELTE_PROFILO` di `server/conti.mjs`, e un valore nuovo sarebbe
un'aggiunta. È la regola qui sotto, «quello che Q-ONBOARD deciderà di chiedere
diventerà colonne, ognuna con la sua validazione», applicata alla decisione 13
di P-59 e ad A-5. §13.4.)*

Cinque scelte che non si vedono dallo schema.

- **La chiave delle righe è `(account_id, uid)`, non `uid`.** L'`uid` lo genera
  il browser (`site/app.html:1186`: millisecondi in base 36 più otto caratteri
  casuali). Unico dentro un archivio, non fra archivi di persone diverse — e
  soprattutto non **garantito** dal server. Con la chiave composta, nessuno può
  scrivere nell'archivio di un altro indovinando un `uid`.
- **`dati` è la riga intera, verbatim.** La forma delle righe la decide la
  pagina e cresce nel tempo (`chosen`, `sim_uid`, `input_json`, `attempt_uid`…).
  Il server non la ricostruisce dalle colonne: la restituisce com'è arrivata,
  così l'export dal server è lo stesso file di `esporta()` (§7) e un campo nuovo
  del client non richiede una migrazione del server. Le colonne estratte servono
  a indicizzare, alle statistiche e alla scadenza, e basta.
- **Nessun sacco di impostazioni in JSON** accanto all'account. `data_esame` è
  una colonna; quello che Q-ONBOARD deciderà di chiedere diventerà colonne,
  ognuna con la sua validazione. Un campo `impostazioni TEXT` diventerebbe un
  secondo schema che nessuno valida.
- **Nessun user-agent, nessun nome di dispositivo** nelle sessioni. Un elenco
  «i tuoi dispositivi» sarebbe comodo e raccoglierebbe dati che nessuna delle
  tre aspettative dell'ADR-003 chiede.
- **`id` intero e mai esposto.** Il client sa di essere dentro perché il
  cookie funziona, e l'API risponde sempre «il mio account», mai «l'account 42».
  L'unico identificatore che vede è `chiave_locale`, casuale, che serve solo a
  dare un nome all'archivio nel suo browser (§8.1).

---

## 4. Le righe che il server accetta

### 4.1 Una funzione sola: `validaRiga()`, nel motore

**Fatto il 26 settembre 2026.** `site/engine.js` esporta
`validaRiga(riga, { quesiti }) → null | motivo`, e la usano — o la useranno —
**tre** chiamanti: `fondiArchivio()` nel browser (da subito), la conversione di
un file (§11) e il server. Prima `fondiArchivio()` aveva la sua regola in linea —
`uid`, `_t` e `ts` presenti — e il server ne avrebbe avuta un'altra: la forma
del difetto di casa, due conti della stessa cosa in due posti. R-ACC-07 della
specifica.

Il motivo è una frase breve e stabile — «data non valida», «senza uid», «tag
non valido» — e `fondiArchivio()` restituisce ora anche `motivi`,
`{ motivo: quante }`: l'import può dire **perché** ha scartato, non solo quante.
`quesiti` è l'insieme degli id della banca: se c'è, un `item_id` inesistente è
rifiutato; la pagina oggi non lo passa, il server sì.

**Le regole sono state misurate prima di fissarle**, sull'archivio vero del
progetto di preparazione (2.341 righe: 2.100 quiz, 52 carteggio, 29 prove, 160
tag; lette sulla macchina dove stanno, non copiate). Hanno cambiato una regola:
**135 righe hanno la data in UTC con la `Z`**, scritte prima della 0.4.5, e
«con offset» vuol dire anche quella. Poi `validaRiga()` è stata eseguita su
tutte e 2.341, con la banca accanto: **2.341 accettate, zero scarti**.

| Campo | Regola |
|---|---|
| `uid` | stringa, 1–64 caratteri (nell'archivio vero: tutte stringhe, da 17) |
| `_t` | uno di `q c t s g` |
| `ts` | obbligatorio salvo per `g` (§4.2), e se c'è dev'essere una data; ISO 8601 **con `Z` o `±hh:mm`** e `Date.parse` finito. Senza offset si rifiuta: un'ora senza fuso non dice quando è |
| `item_id` | obbligatorio per `q c t`; con `quesiti`, esistente nella banca — la banca è immutabile, quindi un id sconosciuto è un sintomo |
| `g` | `attempt_uid` presente e `tag` uno di `N L C` (nell'archivio vero: 139, 20, 1) |
| la riga intera | ≤ 4 KiB serializzata: il carteggio porta testo libero in `input_json`; la più grande misurata pesa 241 byte |
| campi sconosciuti | **ammessi e conservati**: la regola 2 del §1 vale anche per quello che il server non capisce |

**Cambiare `fondiArchivio()` cambia che cosa scarta, quindi prima si sono
elencati i chiamanti** (regola di `AGENTS.md`): uno solo, `importa()` in
`app.html`, che legge `nuove`, `gia` e `scartate` e non tocca altro. Con la regola
nuova scarta di meno (le righe di tag, §4.2) e di più (`ts` che non è una data,
`ts` senza offset, `uid` non stringa); sull'archivio vero la differenza è
soltanto la prima. `motivi` è un campo in più: la pagina può cominciare a
mostrarlo quando vuole, senza che niente si rompa prima.

### 4.2 Due difetti trovati misurando, che vanno chiusi prima

**Le righe dei tag N/L/C non hanno `ts`, e ogni import le scartava.**
`app.html:4319` scrive `{ _t: 'g', uid, attempt_uid, tag }` e basta.
`fondiArchivio()` rifiutava ogni riga senza `ts`. Misurato: un file con una
risposta e il suo tag dava `nuove: 1, scartate: 1`. **Chiuso nel motore il 26
settembre**: `validaRiga()` accetta `g` senza data, e il test che lo tiene fermo
era rosso prima della correzione. Nell'archivio vero erano 160 righe: chi avesse
esportato e reimportato quella preparazione le avrebbe perse tutte.

**Ritaggare cancella la riga vecchia.** `app.html:4316-4318` toglie le righe di
tag dello stesso tentativo con `ARCH.cancella()` prima di scrivere la nuova. È
l'unico punto in cui l'archivio **non** è append-only. Con l'unione per `uid`
la riga cancellata su un dispositivo resta sul server e torna indietro alla
sincronia successiva: due tag per lo stesso tentativo, nessun errore.

**Proposto, per `ui/*` e prima del client degli account:** le righe di tag
nascono con `ts`, ritaggare **aggiunge** una riga e non cancella niente, e chi
legge prende l'ultima per tentativo. `validaRiga()` continuerà ad accettare `g`
senza `ts`, perché negli archivi di oggi ce ne sono; il server non le ordina mai
per `ts`.

---

## 5. La password e l'hashing

### 5.1 L'algoritmo — Proposto

**Argon2id, `m = 19456` (19 MiB), `t = 2`, `p = 1`**: una delle cinque
configurazioni equivalenti della cheat sheet OWASP sul salvataggio delle
password, consultata oggi. Sale di 16 byte casuali per password, uscita di 32,
tutto nella stringa PHC:

```
$argon2id$v=19$m=19456,t=2,p=1$<sale>$<hash>
```

Misurato sul Mac con `crypto.argon2Sync` di Node 25.3:

| Configurazione | ms |
|---|---:|
| Argon2id m=19456 t=2 p=1 | 27 |
| Argon2id m=47104 t=1 p=1 | 34 |
| Argon2id m=65536 t=3 p=1 | 148 |
| scrypt N=2¹⁵ r=8 p=1 | 47 |
| scrypt N=2¹⁶ r=8 p=1 | 95 |
| scrypt N=2¹⁷ r=8 p=1 | 191 |

Sulla macchina Scaleway sarà più lento: **da misurare** lì, e i parametri si
alzano finché un accesso resta sotto i 250 ms. Il ripiego, se `crypto.argon2`
non ci fosse nella versione di Node installata, è scrypt `N=2¹⁷, r=8, p=1`,
l'altra riga OWASP.

**Misurato il 26 settembre 2026 (§2.6):** non è più lento. Con i parametri
OWASP, 37 ms sulla DEV1-S e 35 sulla STARDUST1-S; `crypto.argon2` c'è in Node 24
e 26, quindi il ripiego su scrypt non serve. La regola dei 250 ms, presa alla
lettera, porta a **`m = 65536` (64 MiB), `t = 2`, `p = 1`**: 161–165 ms di
mediana e 178 al 95° percentile sulla più lenta delle due. È più robusta di
tutte e cinque le righe OWASP, e con due calcoli insieme sono 128 MiB, che anche
la macchina da 1 GB tiene. La configurazione che la RFC 9106 raccomanda con
64 MiB, `t = 3`, sta a 232 ms di mediana e 253 al 95° percentile: sul limite,
quindi no. **Proposto: `m=65536, t=2, p=1`.**

**I parametri stanno nella stringa**, quindi alzarli non richiede una
migrazione: all'accesso riuscito, se la stringa porta parametri vecchi, si
ricalcola con quelli nuovi.

**Niente pepe** (un segreto aggiunto a tutte le password): protegge solo se il
database esce e il segreto no, e aggiunge una chiave da custodire e da non
perdere, perché perderla vuol dire che nessuno entra più. Da riconsiderare solo
se il database finisse su una macchina diversa da quella del processo.

**19 MiB per ogni accesso in corso** sono il modo più semplice per esaurire la
memoria di una macchina piccola: al massimo **due** calcoli insieme, gli altri
in coda. Il limite di frequenza (§6.5) fa il resto.

### 5.2 Le regole sulla password

**NIST SP 800-63B-4**, letto oggi: una password usata da sola **deve** essere
lunga almeno **15 caratteri**; il massimo ammesso deve essere almeno 64;
**nessuna regola di composizione** (maiuscole, cifre, simboli); e va confrontata
con un elenco di password comuni o compromesse.

**Proposto:** 15 caratteri, massimo 256 (oltre, il calcolo diventa un modo di
consumare CPU), nessuna regola di composizione, nessuna scadenza periodica, e un
elenco locale delle password più comuni sul server. La schermata suggerisce una
frase — «tre o quattro parole» — invece di chiedere simboli.

**Deciso il 26 settembre 2026, dall'autore:** 15 caratteri, come NIST. È più
di quello a cui chi arriva è abituato, e per questo la schermata suggerisce una
frase invece di una parola. R-ACC-10 della specifica.

**L'elenco deve essere locale**: il servizio più usato per il controllo delle
password compromesse gira su Cloudflare e riceverebbe un pezzo dell'hash di ogni
password scelta. Un file di password comuni è materiale di terzi, quindi licenza
e provenienza vanno dichiarate nel README, e `strumenti/controlla.py` deve
continuare a fallire su quello che non è dichiarato.

**Scelto il 26 settembre 2026 da P-07, sulla delega dell'autore a uno
standard: l'elenco.** Lo standard è lo stesso dei 15 caratteri, **NIST SP
800-63B-4** (agosto 2025, la versione corrente), letto oggi nel testo di
`pages.nist.gov`. Non nomina un elenco: dice com'è fatto, e tre sue regole
decidono la scelta.

- **Si confronta la password intera**, non le parole che contiene (§3.1.1.2).
- **Bastano le voci lunghe quanto il minimo**: l'appendice A lo dice in chiaro,
  perché una password più corta la rifiuta già la lunghezza.
- **Grande quanto serve, non di più**: deve fermare le password che un
  attaccante proverebbe prima del limite di tentativi (§3.2.2), e un elenco
  eccessivo, per lo standard, non aggiunge sicurezza e frustra chi prova a
  scegliere una frase memorabile (§3.1.1.2 e appendice A).

**Misurato oggi: la regola dei 15 caratteri fa quasi tutto da sola.** Nel
milione di password più frequenti della fonte scelta, la prima lunga almeno 15
caratteri è al posto **2.209**; la centesima al posto **130.955**. Di un milione
ne restano **10.908** (1,1 %), **10.898** portate in minuscolo: **192 KB** di
testo, 93 KB compressi, tutte ASCII, al più 39 caratteri. Il peso è quello di
una figura del decreto, non quello di un database.

**La fonte: i «ten million passwords» di Mark Burnett (febbraio 2015), nel file
`Passwords/Common-Credentials/xato-net-10-million-passwords-1000000.txt` di
SecLists** — le prime 1.000.000 per frequenza —, all'ultimo commit che lo tocca,
`c205c36a44` dell'8 maggio 2025, SHA-256
`424a3e03a17df0a2bc2b3ca749d81b04e79d59cb7aeec8876a5a3f308d0caf51`.

- **La licenza.** La raccolta di Burnett è in **pubblico dominio**: la copia
  dell'Internet Archive (`archive.org/details/10MillionPasswords`, datata
  9 febbraio 2015) porta il Public Domain Mark 1.0, e la stampa del tempo
  riporta così l'annuncio. L'articolo originale di Burnett su Medium oggi
  risponde `403` e **non è stato letto**: il marchio sull'Internet Archive l'ha
  messo chi ha caricato la copia, non Burnett. SecLists, che l'ha ordinata e
  deduplicata, è **MIT**. Pubblico dominio e MIT entrano in un repo MIT: il
  README dichiara fonte, commit e impronta, e accanto al file va la nota MIT di
  SecLists.
- **Scartato Pwned Passwords**, la raccolta più ampia: si scarica solo come
  impronte SHA-1 o NTLM, quindi il filtro sulla lunghezza — che qui è il punto —
  non si può applicare, e si porterebbe tutto il corpus per usarne una parte che
  non si sa riconoscere.
- **Scartato l'elenco del NCSC britannico** (i 100.000 più frequenti di Pwned
  Passwords, in chiaro, 2019): all'indirizzo originale,
  `ncsc.gov.uk/static-assets/documents/PwnedPasswordsTop100k.txt`, oggi risponde
  `404`, misurato; ne resta la copia in SecLists, di cui solo **331** voci
  arrivano a 15 caratteri. Una provenienza che non si può più verificare alla
  fonte non si dichiara.
- **Il milione, non i 5,2 milioni** della raccolta intera: è la regola «grande
  quanto serve». Con il limite di tentativi che lo standard impone (§3.2.2) un
  attaccante prova al più cento password per account prima di fermarsi;
  diecimila voci lunghe sono già cento volte tanto. **Quel limite, oggi, il §6.5
  non ce l'ha**: vedi la nota lì.

**Come si usa — Proposto.**

- **Il file si genera, non si trascrive**: uno script in `strumenti/` scarica
  la fonte, ne controlla l'impronta, tiene le voci da 15 a 256 caratteri, le
  porta in minuscolo e scrive `server/password-comuni.txt`, una per riga,
  ordinate. Chiunque può rifarlo, come `fonte/verifica.py` per il decreto. Il
  file entra nel repo, perché il server non deve scaricare niente per partire.
- **Il confronto è sulla password intera, portata in minuscolo**: `Iloveyou…` e
  `iloveyou…` sono la stessa scelta. Il confronto resta sull'intera stringa,
  come lo standard chiede.
- **Più le parole del contesto**, la terza categoria dello standard: l'email di
  chi si registra, la sua parte prima della `@`, e i nomi del servizio. Si
  scrivono nel codice del server, non nel file.
- **Il rifiuto dice perché** («è fra le password più usate») **e suggerisce una
  frase**: sono due obblighi (SHALL) dello stesso paragrafo, e la frase è già il
  consiglio della schermata.
- Due obblighi dello standard che questo documento non diceva, e che la pagina
  deve rispettare: **i gestori di password e il riempimento automatico si
  lasciano funzionare** (SHALL), e **incollare si permette** (SHOULD).

Il controllo è R-ACC-25, proposto nel §17.

### 5.3 Non dire chi è iscritto

- **Accesso sbagliato**: un messaggio solo, «email o password non corrette», e
  per un'email che non esiste si calcola comunque un hash, così la risposta
  impiega lo stesso tempo.
- **Registrazione con un'email già iscritta** — *deciso dall'autore il 26
  settembre 2026, vedi sotto*: si dice apertamente. La schermata scrive «Questa
  email è già registrata» e offre le due strade, accedere o reimpostare la
  password. Nessuna mail parte. *(Fino a quel giorno: «ti abbiamo scritto» e una
  mail «hai già un account», perché solo il proprietario lo scoprisse.)*
- **Password dimenticata**: sempre `202`, sempre «se l'indirizzo è iscritto, ti
  è arrivata una mail».

**Fatto il 26 settembre 2026 (P-09), con una cosa che non regge.** L'accesso e la
password dimenticata non dicono chi è iscritto: stesso codice e stesso corpo, un
calcolo di Argon2id anche per l'email che non esiste — con un hash fittizio
calcolato all'avvio con i parametri veri —, e la mail di reimpostazione parte
**senza aspettare il fornitore**, così il tempo della risposta non dipende da
lei. Anche il limite dei tentativi (§6.5) dà gli stessi codici per le due email,
e c'è un test che li confronta uno per uno per cento tentativi.

**La registrazione invece lo dice, per il codice di risposta.** Il §7.1 vuole
`201` con la sessione aperta per un'email nuova e `202` senza sessione per una
già iscritta, e il §9.6 vuole che l'account non confermato funzioni da subito,
quindi la sessione alla registrazione non si può togliere. Chi prova a
registrarsi con l'email di un altro scopre se è iscritta — non dalla schermata,
che dice la stessa frase, ma da quello che la pagina riceve. La frase qui sopra,
«solo il proprietario lo scopre», è vera per la mail e falsa per la risposta. È
il caso che la cheat sheet OWASP sull'autenticazione riconosce come comune, e il
freno che resta è il limite di 5 registrazioni l'ora per indirizzo (§6.5).

**Deciso dall'autore il 26 settembre 2026: la registrazione lo dice
apertamente**, «Questa email è già registrata», come fa la maggior parte dei
siti. È la prima delle tre strade che il §20 elencava, resa esplicita invece
che nascosta dietro la stessa frase: nasconderla nella schermata e rivelarla
nel codice di risposta era il peggio delle due cose. Tre conseguenze:

- il server risponde `409` con il suo perché, senza aprire la sessione, al
  posto del `202` del §7.1;
- la mail «hai già un account» non parte più: serviva solo a non dirlo, e ogni
  mail conta nelle 300 al mese;
- l'accesso sbagliato e la password dimenticata restano come sono, e R-ACC-17
  e R-ACC-28 con loro. Non proteggono più l'iscrizione, che la registrazione
  dice, ma non costano niente e non la dicono per un'altra strada.

Il server lo fa con P-11 (`docs/prossime-sessioni.md`), con il suo test:
R-ACC-30.

**Fatto il 26 settembre 2026 (P-11).** `409 email_registrata`, nessuna
sessione, nessuna mail, nessun hash. Una cosa che la decisione non diceva:
**l'ordine dei controlli è il freno.** La password si guarda per prima, e un
rifiuto non conta nel limite; poi il limite delle cinque registrazioni l'ora
per indirizzo, che il `409` consuma; solo dopo si guarda se l'email è iscritta.
Chi vuole sapere chi è iscritto lo scopre al prezzo di uno dei cinque posti
l'ora, e una password troppo corta non gli dice niente. La mail «hai già un
account» non esiste più, nemmeno in `server/posta.mjs`.

---

## 6. La sessione

### 6.1 Il cookie — Proposto

```
Set-Cookie: __Host-rg=<32 byte casuali, base64url>; Path=/; Secure; HttpOnly; SameSite=Strict; Max-Age=2592000
```

- **Opaco**, non un JWT: la sessione vive in una riga della tabella `sessione`,
  quindi si revoca cancellando la riga. Il server conserva l'**hash** del
  token: chi legge il database non trova sessioni da usare.
- **`__Host-`**: il browser lo accetta solo se `Secure`, `Path=/` e senza
  `Domain` — cioè legato a `api.rottagiusta.it` e a nessun altro sottodominio.
- **`SameSite=Strict` funziona anche fra le due origini**, ed è il punto che
  rende possibile un'origine separata: `rottagiusta.it` e `api.rottagiusta.it`
  sono origini diverse ma **lo stesso sito** (stesso dominio registrabile), e il
  cookie viaggia con le `fetch` fatte dalla pagina con
  `credentials: 'include'`. Da nessun altro sito viaggia.
- **Unico cookie** dell'account, tecnico: nessun banner (ADR-003).

**Da misurare, ed è Q-PROVE:** che Safari tratti `api.rottagiusta.it` come
stesso sito anche con la prevenzione del tracciamento attiva. È documentato, non
verificato qui.

### 6.2 Quanto dura

**Scelto il 26 settembre 2026 da P-07, sulla delega dell'autore a uno
standard: 30 giorni dall'accesso, qualunque sia l'uso, e nessuna scadenza per
inattività.** Poi si rimette la password.

**Lo standard è NIST SP 800-63B-4**, §2.1.3 e §5.2, lo stesso dei 15 caratteri
del §5.2: un'autenticazione sola, un documento solo. **Il livello è AAL1**, e le
ragioni sono due, ciascuna sufficiente. Una password da sola non può dare di
più: AAL2 chiede due fattori distinti. E il danno di una sessione rubata è
basso: lo storico delle risposte e un'email, niente dati dell'art. 9, e
azzerare, cancellare o cambiare indirizzo chiedono comunque la password (§7.1).

A AAL1 lo standard chiede tre cose: un tempo massimo della sessione definito
(SHALL), non oltre **30 giorni** (SHOULD), e lascia facoltativa la scadenza per
inattività (MAY). Il tempo massimo si conta **dall'accesso o dall'ultimo
riaccesso**, non dall'ultimo uso; un nuovo accesso azzera il conto (§5.2 dello
standard).

**Che cosa cambia rispetto alla proposta di prima** — 60 giorni senza uso,
rinnovati a ogni richiesta, e un anno al massimo —: l'anno diventa un mese, e il
rinnovo sparisce. La ragione di allora regge ancora: chiedere la password ogni
giorno spingerebbe verso password peggiori, e una volta al mese è lontano da
ogni giorno.

**Scartato l'OWASP Session Management Cheat Sheet**, che per le applicazioni a
basso rischio indica 15–30 minuti d'inattività e un massimo di 4–8 ore. Pensa
alla giornata di un impiegato, non a chi studia dieci minuti sul telefono fra
una cosa e l'altra, e dice lui stesso che i valori dipendono dall'applicazione.
Non è graduato per livello di garanzia, e prendere la password da NIST e la
sessione da un'altra fonte darebbe due risposte alla stessa domanda.

**Le conseguenze sul resto del documento, fatte qui:**

- il cookie del §6.1 passa a `Max-Age=2592000`, trenta giorni;
- `sessione.usata_il` non serve più alla scadenza ed esce dallo schema del §3;
  l'attività che conta i due anni (§14.2) resta su `account.ultimo_accesso_il`,
  come prima;
- una sessione che scade mentre si studia offline è già il caso del §8.5: `401`,
  le righe da inviare non si toccano, si rientra con la password e partono.

**Proposto: nessun avviso prima della scadenza.** Lo standard lo permette, e
fra le sue considerazioni d'uso chiede di far salvare il lavoro prima di un
riaccesso fisso; qui il lavoro si salva da solo, riga per riga (§8). Basta che
la schermata di accesso, quando compare per questo, dica perché: «sono passati
30 giorni dall'ultimo accesso».

Il controllo è R-ACC-26, proposto nel §17.

### 6.3 Che cosa la chiude

| Evento | Sessioni |
|---|---|
| «Esci» | quella corrente |
| «Esci da tutti i dispositivi» | tutte |
| Password cambiata o reimpostata | tutte **tranne** quella da cui si è cambiata; con il reimpostare da email, tutte |
| Email cambiata | nessuna; ma all'indirizzo vecchio parte un avviso |
| Account cancellato | tutte, con l'account |

### 6.4 CSRF, e perché non serve un token apposta

Tre difese che si sommano, nessuna nuova: il cookie `SameSite=Strict`; il
server **rifiuta ogni richiesta che cambia qualcosa se l'intestazione `Origin`
non è esattamente `https://rottagiusta.it`**; e il corpo è sempre
`application/json`, che obbliga il browser a un preflight che il CORS del §7.3
non concede a nessun'altra origine.

### 6.5 I limiti di frequenza — Proposto

In memoria, non nel database: si perdono al riavvio, ed è accettabile.

| Che cosa | Limite |
|---|---|
| Accessi falliti per account | dal quinto, un'attesa che raddoppia fino a 15 minuti — **mai un blocco**: un blocco è un modo di chiudere fuori il proprietario |
| Accessi per indirizzo IP | 30 all'ora |
| Registrazioni e mail di reimpostazione per IP | 5 all'ora |
| Mail per indirizzo di destinazione | 3 all'ora, 10 al giorno: nessuno usa il sito per tempestare una casella altrui |
| Richieste complessive per sessione | 600 all'ora |

**Una nota di P-07, 26 settembre 2026: la prima riga contraddice lo standard
scelto per la password.** NIST SP 800-63B-4 §3.2.2: dopo **al più 100**
tentativi falliti consecutivi su un account, la password si **disattiva**
(SHALL), e torna utilizzabile solo ricollegandola all'account — qui, con la
reimpostazione per email. «Mai un blocco» va contro un obbligo. La riga è
Proposta, non decisa, quindi P-07 non si è fermata; ma l'elenco del §5.2 è
dimensionato proprio su quel limite, e senza limite le attese che raddoppiano
lasciano all'attaccante un numero di tentativi che cresce col tempo, senza tetto.

La ragione della riga — non chiudere fuori il proprietario — lo standard la
risolve così: il proprietario rientra con la mail di reimpostazione, che resta
sempre a un tocco, e fra i modi per ridurre il fastidio elenca proprio le attese
crescenti fra un tentativo e l'altro. **Deciso dalla regia il 26 settembre
2026, dentro la delega dell'autore a uno standard:** le attese restano come
sono, e al centesimo fallimento consecutivo la password si disattiva finché non
arriva una reimpostazione. La prima riga della tabella va letta così.

**Fatto il 26 settembre 2026 (P-09)**, in `server/limiti.mjs` e
`server/conti.mjs`. Le scelte che la tabella non diceva:

- **L'attesa parte da 30 secondi** dopo il quinto fallimento di fila, e
  raddoppia fino a 15 minuti: 30, 60, 120, 240, 480, 900. Durante l'attesa la
  password non si guarda nemmeno — `429` con `Retry-After`, e il tentativo non
  conta. Un accesso riuscito o una reimpostazione azzerano il conto.
- **Il conto dei fallimenti di un account sta nel database**, non in memoria:
  è lui a disattivare la password al centesimo, e un riavvio che lo azzerasse
  regalerebbe altri cento tentativi. Le attese restano in memoria, come dice la
  prima riga di questa sezione. Trovato provando al contrario: con il conto in
  memoria la suite restava verde, e il test ora riavvia il server a metà.
- **Un'email che non esiste ha il suo conto in memoria**, con le stesse attese
  e lo stesso `403` al centesimo: altrimenti il limite direbbe chi è iscritto
  (§5.3). Il prezzo, dichiarato: attraverso un riavvio il conto di un account
  vero resta e quello di un'email inesistente riparte, quindi chi fa novantanove
  tentativi su un'email, aspetta un riavvio e ne fa un altro, lo scopre. Costa
  un giorno di tentativi per email, e un riavvio che non comanda lui.
- **Al centesimo il proprietario riceve una mail**, con il link per scegliere
  una password nuova: altrimenti lo scoprirebbe solo al primo accesso.
- **Il limite di 5 registrazioni l'ora per indirizzo conta quelle che costano un
  hash e una mail**, non le password rifiutate per la lunghezza o perché comuni:
  chi ne prova cinque troppo corte non deve restare fuori un'ora.
- **Tre mail l'ora per destinazione:** oltre, la password dimenticata risponde
  `202` come sempre — un `429` direbbe chi è iscritto — e la mail non parte;
  il registro lo scrive. Il rinvio della verifica, che ha una sessione e quindi
  non ha niente da nascondere, risponde `429`.
- **L'indirizzo di chi chiede**, dietro il proxy della macchina, è l'ultimo di
  `X-Forwarded-For`, quello che il proxy aggiunge; il server lo legge solo con
  `RG_PROXY=1`, e senza usa quello della connessione.

---

## 7. L'API

JSON dentro e fuori, sotto `/v1`. Ogni errore è
`{ "errore": "<codice>", "messaggio": "<che cosa è successo e che cosa fare>" }`:
il principio del §8 della specifica — un errore è un'informazione più un modo di
uscirne — vale anche per chi legge la risposta in console.

### 7.1 L'account

| Rotta | Che cosa | Risposte |
|---|---|---|
| `POST /v1/registrazione` `{email, password}` | crea l'account **non verificato**, apre la sessione, spedisce la mail (§9) | `201` + cookie; `409` «email già registrata», senza sessione e senza mail (§5.3, deciso il 26 settembre 2026); `422` password che non rispetta il §5.2, col perché; `503` se la mail non è partita (§9.3) |
| `POST /v1/accesso` `{email, password}` | apre la sessione | `200` + cookie; `401` |
| `POST /v1/uscita` | chiude questa sessione | `204` |
| `POST /v1/uscita/ovunque` | chiude tutte | `204` |
| `GET /v1/io` | chi sono | `{email, verificata, scade_se_non_verificata, data_esame, abilitazione, conseguimento, campi_profilo, segnali, generazione, azzerato_il, epoca, chiave_locale, righe, ultima_seq, esiti, tipi_riga}`; `401`. Dal P-86 `abilitazione` e `conseguimento` solo con le scelte di preparazione accese, `esiti` solo con esiti e previsioni accesi, `tipi_riga` senza `'a'` e `campi_profilo` senza le scelte a raccolta spenta (§2.7-bis) |
| `POST /v1/verifica` `{gettone}` | conferma l'email | `200`; `410` gettone scaduto o usato |
| `POST /v1/verifica/rinvia` | nuova mail di verifica | `202` |
| `POST /v1/password/dimenticata` `{email}` | mail di reimpostazione | sempre `202` |
| `POST /v1/password/nuova` `{gettone, password}` | reimposta | `200`; `410` |
| `POST /v1/password/cambia` `{attuale, nuova}` | cambia | `200`; `401` |
| `POST /v1/email/cambia` `{password, nuova}` | mail di conferma al nuovo indirizzo, avviso al vecchio | `202`; `401`; `403` indirizzo non ancora confermato (§9.6); `409` nuovo indirizzo già registrato; `422`; `503` se la mail non è partita |
| `POST /v1/email/conferma` `{gettone}` | il nuovo indirizzo diventa quello dell'account, confermato | `200` nella forma di `GET /v1/io`; `410`; `409` se nel frattempo l'ha preso un altro account |
| `PUT /v1/profilo` `{data_esame, segnali, abilitazione, conseguimento}` | onboarding e impostazioni (§13); un campo assente resta com'è, `null` toglie la data o una scelta (P-83) | `200` nella forma di `GET /v1/io`; `422 {errore, campo, messaggio}` con il campo che non va — anche un campo che il server non conosce, `errore: 'profilo'`, e dal P-86 una scelta di preparazione a raccolta spenta, `errore: 'raccolta_spenta'` —, e niente scritto |
| `POST /v1/azzera` `{password}` | cancella le righe, alza la generazione (§8.4) | `200` con la generazione nuova, nella forma di `GET /v1/io`; `401` |
| `DELETE /v1/account` `{password}` | cancella tutto, adesso (§14.1) | `204`, e il cookie tolto; `401` |
| `PUT /v1/esito` `{giorno, prove: {carteggio?, base?, vela?, pratica?}}`, ogni prova `{esito, errori?}` o `null` | scrive le prove nominate per quel giorno; una assente resta com'è, `null` la toglie (P-73) | `200 {esiti}`; `422 {errore: 'esito', campo, messaggio}` e niente scritto; `409 {errore: 'troppi_giorni'}` oltre 20 giorni per account; `403 {errore: 'raccolta_spenta'}` a raccolta spenta, salvo un corpo di soli `null` (P-86, §2.7-bis); `401` |
| `DELETE /v1/esito` `{giorno}` | toglie tutte le prove di quel giorno, anche dai byte e da un ripristino futuro (§14.4) | `200 {esiti}`, anche se non c'era niente; `422`; `401` |

**Fatto il 26 settembre 2026 (P-11)**, in `server/conti.mjs`: le rotte che
mancavano. Le scelte che la tabella non diceva:

- **La conferma del nuovo indirizzo è una rotta sua**, `POST
  /v1/email/conferma`, che la tabella non aveva: il link del §9.2 porta
  `#email=<gettone>`, e si apre anche da un dispositivo senza sessione, come
  quello della verifica. Aprirlo conferma il nuovo indirizzo.
- **L'avviso al vecchio indirizzo parte alla richiesta**, non alla conferma,
  e dice verso dove: è il momento in cui il proprietario può ancora fare
  qualcosa. **Quel qualcosa funziona**: una password cambiata o reimpostata
  annulla ogni cambio d'indirizzo in sospeso, ed è il rimedio che l'avviso
  suggerisce.
- **Un indirizzo già registrato dà `409`**, come la registrazione (§5.3), ma
  solo dopo la password: chi lo chiede ha già dimostrato di essere il
  titolare di un account.
- **Il profilo non scrive a metà.** Si controlla tutto prima di scrivere: una
  data finta accanto a punteggi buoni non lascia scritti i punteggi. Una data
  è `AAAA-MM-GG` ed esiste nel calendario; i modi dei Segnali sono quelli di
  `SEGNALI` nel motore, e il migliore non supera `lunghezzaPartita()`: il
  server importa l'uno e l'altra da `site/engine.js`.
- **`GET /v1/io` porta anche `segnali`**, nella forma di `segPunti` della
  pagina, perché il client sappia i punteggi fusi senza scaricare l'export.

**Fatto il 4 ottobre 2026 (P-73)**, in `server/esiti.mjs`: l'esito dell'esame,
il lavoro A-2 di `docs/esito-esame-progetto.md` §10.1, con le regole del §3.3 di
quel progetto. Senza password, come la data d'esame; il registro di sicurezza
non lo annota. Quello che il progetto non diceva, o diceva diversamente:

- **`GET /v1/io` — e ogni risposta nella sua forma — porta `esiti` e
  `tipi_riga`.** `esiti` è l'elenco intero, `[{giorno, prova, esito, errori,
  detto_il, cambiato_il}]`, ordinato per giorno e per prova nell'ordine
  dell'esame — carteggio, base, vela, pratica —, anche vuoto: la pagina accende
  la domanda solo se c'è. `tipi_riga` è `TIPI_RIGA` del motore, esportato da
  P-72, quindi oggi `['q', 'c', 't', 's', 'g', 'a']`: la pagina scrive una riga
  d'avvio solo se c'è `'a'`. Il server di `v0.30.0` non manda né l'uno né
  l'altro, misurato, e la pagina nuova accanto a lui resta spenta.
- **Un campo che il server non conosce è un `422`, non un `200` che lo
  butta**: nel corpo, in una prova, o una prova che non esiste. È la prima
  misura del §2 di quel progetto rivolta contro la rotta nuova: un esito messo
  nel profilo spariva così.
- **I limiti degli errori non sono scritti a mano**: il carteggio da
  `PROVA_CARTEGGIO` del motore (4, superata con al più 1), i quiz da
  `meta.prove` della banca (base 20 e 4, vela 5 e 1), gli stessi numeri della
  simulazione. Oltre a «superata» con troppi errori, sono un `422` anche gli
  errori su una prova `non_sostenuta` — il progetto lo diceva solo di
  `non_detto` — e sulla pratica.
- **Il `422` ha una forma sola**, `{errore: 'esito', campo, messaggio}`, con il
  campo per esteso: `giorno`, `prove`, `prove.base`, `prove.base.esito`,
  `prove.base.errori`, o `corpo`.
- **Togliere una prova sola con `null` passa dal file delle cancellazioni**,
  come il `DELETE` di un giorno, con le prove nominate nella voce: senza, un
  ripristino la riporterebbe. E solo se c'era: togliere una prova che non c'è
  non scrive niente, nemmeno nel file.
- **Il tetto dei 20 giorni** si conta sugli esiti dell'account in JavaScript,
  dall'elenco che `esitiDi()` già legge: niente aggregato in SQL, quindi
  niente da dichiarare nel controllo delle statistiche (§15.2).
- **Una data impossibile dava `500`, e nel profilo lo dà dalla v0.28.0.**
  `new Date('2026-13-01T00:00:00Z').toISOString()` lancia, e la data d'esame
  `2026-13-01` riceveva un `500` invece di un `422`. Trovato scrivendo il
  controllo del giorno dell'esito, riprodotto sul profilo prima di correggerlo:
  ora tutti e due guardano che la data esista prima di confrontarla. Non era
  muto — un `500` si vede —, ma era l'errore sbagliato.

**Fatto il 15 ottobre 2026 (P-83)**, in `server/conti.mjs`: le scelte di
preparazione nel profilo, il punto D.3 del §10.1 di `docs/ridisegno-progetto.md`,
con la decisione A-5 dell'autore (§20). Quello che il contratto non diceva, o
diceva diversamente:

- **`abilitazione`** è `'motore'`, `'vela'` o `null`; **`conseguimento`** è
  `'prima'`, `'estensione_e12'` o `null`. Esattamente così: niente maiuscole,
  niente stringa vuota, niente valore dell'altro campo — `'prima'` per
  l'abilitazione è un `422` —, niente booleani o numeri. Sono in
  `SCELTE_PROFILO`, esportato. Nessuno si deduce dall'altro e nessuno ha un
  valore predefinito: un account nuovo li ha tutti e due `null`, «non detto».
- **Separati dalla data d'esame**: si scrivono uno alla volta o insieme, e
  ognuno assente resta com'è. Un `PUT` con la sola data non tocca le scelte, e
  viceversa. Un azzeramento dei progressi non le tocca, come la data: azzerare è
  ricominciare a studiare, non cambiare patente.
- **Un campo che il server non conosce, nel profilo, è un `422`** con
  `{errore: 'profilo', campo: <il suo nome>, messaggio}`, e niente scritto —
  nemmeno i campi buoni accanto. Fino al P-83 il profilo lo ignorava con un
  `200`: nessuna pagina mandava altro che `data_esame` e `segnali`, quindi
  nessuno se ne accorgeva, ed è il «200 che ignora un valore mandato» che D.3
  vieta. Ora il profilo fa come `PUT /v1/esito` (P-73). Ogni `422` del profilo
  porta `campo`, anche quelli di `data_esame` e `segnali`, che prima avevano il
  solo `errore`, uguale al nome del campo, e lo tengono.
- **`campi_profilo`**, nella descrizione — `GET /v1/io` e ogni risposta nella
  sua forma —, è l'elenco dei campi che `PUT /v1/profilo` conserva: oggi
  `['data_esame', 'segnali', 'abilitazione', 'conseguimento']`, da
  `CAMPI_PROFILO`. È la capability, dichiarata e non dedotta dalla versione: la
  pagina manda le scelte e dice «Scelte salvate» solo a un server che le
  nomina lì. **Il server di `v0.30.0` non la manda, e le scelte le butta con un
  `200`, misurato**: un `PUT {data_esame, abilitazione}` scrive la data e
  risponde `200` senza toccare la colonna. È la stessa ragione per cui gli
  esiti hanno `esiti` in `GET /v1/io`. Un valore nuovo, il giorno che servisse,
  sarebbe un campo nuovo o una decisione su questo elenco: oggi la capability
  dice i campi, e i valori sono quelli scritti qui.
- **Il registro di sicurezza non le annota**, come la data d'esame: non sono
  un evento di sicurezza.

### 7.2 Le righe

| Rotta | Che cosa | Risposte |
|---|---|---|
| `POST /v1/righe` `{generazione, righe: [...]}` | aggiunge, per `uid` | `200 {nuove: [uid], gia: [uid], scartate: [{uid, motivo, indice}], ultima_seq, epoca, generazione}` — dal P-86 una riga d'avvio a raccolta spenta è fra le `scartate`, «riga d'avvio non raccolta» (§2.7-bis); `409 {generazione, azzerato_il, epoca}` generazione vecchia; `413` oltre 2.000 righe o 2 MiB; `422` senza generazione o senza righe |
| `GET /v1/righe?dopo=<seq>` | le righe arrivate dopo il cursore, al più 5.000 | `200 {righe, ultima_seq, altre: bool, epoca, generazione, azzerato_il}`; `422` se `dopo` non è un intero da zero in su |
| `GET /v1/esporta` | **il file dei progressi**, nella forma di `esporta()`, con `segPunti`, dal P-73 `esiti` e dal P-83 `abilitazione` e `conseguimento` | `200`, `Content-Disposition: attachment` |

**`/v1/righe` risponde con gli `uid`, non con i conteggi soli.** I conteggi
sono quello che la schermata scrive; gli `uid` sono quello che serve al client
per togliere dalla coda esattamente le righe accolte (regola 3). Una risposta
con i soli numeri è la forma che nella 0.4.6 ha fatto sparire risposte.

**`/v1/esporta` è la portabilità dell'art. 20 senza una riga di codice nuovo**
dal lato di chi riceve: il file si ricarica con `importa()`, identico a oggi.
Si scarica dal server, non da `S.archivio`, e questo chiude per chi ha un
account il difetto aperto dalla 0.19.2 — con due schede aperte l'export scriveva
95 righe su 101.

**Fatto il 26 settembre 2026 (P-10)**, in `server/righe.mjs`, con
`POST /v1/azzera` in `server/conti.mjs`. Le scelte che la tabella non diceva:

- **Ogni risposta delle righe dice `epoca` e `generazione`**, anche il `409`, e
  la ricezione anche `azzerato_il`: chi riceve soltanto scopre così un
  azzeramento fatto altrove, senza aspettare di avere qualcosa da inviare.
  `GET /v1/io` le dice anche lui.
- **Una scartata porta `indice`**, la sua posizione nell'invio. Con un `uid` che
  non è una stringa il server risponde `uid: null`, e senza la posizione il
  client non saprebbe quale riga togliere dalla coda: la rimanderebbe a ogni
  giro, in silenzio.
- **L'`ultima_seq` di un invio non è un cursore.** È l'ultima riga
  dell'account, comprese quelle di un altro dispositivo arrivate nel frattempo:
  un client che ci spostasse il cursore le salterebbe per sempre. Il cursore lo
  sposta solo la ricezione (R-ACC-31).
- **Il confronto della generazione sta nella transazione che scrive**, non
  nella lettura della sessione: fra le due c'è la lettura del corpo, e un
  azzeramento da un'altra scheda può arrivare lì in mezzo.
- **Il server passa la banca a `validaRiga()`** — gli id di `quiz.json` e di
  `carteggio.json`, perché le righe di tecnica portano l'id di un esercizio —,
  quindi un `item_id` che non esiste è rifiutato come «quesito sconosciuto».
- **I limiti di un invio vengono dal motore**, `INVIO_MAX_RIGHE` e
  `INVIO_MAX_BYTE`: il server li importa da `site/engine.js`, lo stesso file con
  cui il client prepara il lotto. Due numeri scritti in due posti sono il
  difetto di casa.
- **Il `413` si legge.** La prima stesura rispondeva prima di leggere un corpo
  dichiarato troppo grande e chiudeva la connessione: misurato, il client
  riceveva `ECONNRESET`, un errore di rete che non dice che cosa rimandare.
  Ora il corpo oltre il limite scorre senza essere tenuto, e la risposta arriva;
  oltre quattro volte il limite la connessione si chiude comunque.
- **L'export non porta ancora `segPunti`**: i punteggi dei Segnali arrivano con
  il profilo (P-11). Il campo manca invece di essere `{}`, perché `importa()`
  salta un campo assente, mentre uno vuoto direbbe «nessun punteggio».
- **Azzerare chiede la password**, e un tentativo sbagliato conta come un
  accesso fallito (§6.5). L'azzeramento si scrive nel file delle cancellazioni
  prima che nel database (§2.7), con l'orologio del server.

### 7.3 CORS

Quello di `recupero-progetto.md` §5, con i cookie al posto di `Authorization`:

```
Access-Control-Allow-Origin: https://rottagiusta.it
Access-Control-Allow-Credentials: true
Access-Control-Allow-Methods: GET, POST, PUT, DELETE
Access-Control-Allow-Headers: Content-Type
Access-Control-Max-Age: 86400
Access-Control-Expose-Headers: Retry-After
Vary: Origin
```

`open-patente-nautica.pages.dev` resta fuori, per la ragione già scritta lì.

**`Expose-Headers` l'ha aggiunto P-43 il 29 settembre 2026**, misurando:
senza, una pagina su un'altra origine legge `Retry-After` come `null`, e
l'attesa di un `429` che il §5.1 del progetto del client vuole scrivere non si
può sapere (R-ACC-49).

### 7.4 In quale pagina l'API esiste

**Proposto:** la pagina ricava l'indirizzo dell'API dal proprio. Su
`rottagiusta.it`, `https://api.rottagiusta.it`; in locale, il server di sviluppo
(§16.3); **altrove, nessuno** — e la pagina lo dice invece di mostrare un modulo
di accesso che fallirà. È il caso di `.pages.dev` finché resta acceso, ed è lo
stesso rilevamento che oggi accende l'avviso del trasloco (R-STA-09).

---

## 8. La sincronia delle righe

### 8.1 Nel browser, per chi ha un account — Proposto

- **Un database IndexedDB per account**, `rg-account-<chiave>`, con `<chiave>`
  la `chiave_locale` che `GET /v1/io` restituisce: casuale, fissata alla
  creazione dell'account e buona solo a questo. Non l'`id`, che non si espone
  (§3); non un hash dell'email, che cambierebbe con l'indirizzo e lascerebbe
  l'archivio locale sotto un nome che nessuno cerca più. Mai
  `open-patente-nautica`, che resta l'archivio di prima degli account ed è
  oggetto del §12 — dall'ADR-005, il 3 ottobre 2026, un archivio che la pagina
  non legge e non cancella.
- **Perché uno per account e non uno solo:** su un dispositivo condiviso, se B
  entra dove A è appena uscito e trova le righe di A nell'archivio, la prima
  sincronia le carica nell'account di B. Unione per `uid`, nessun conflitto,
  nessun errore — e due persone mescolate per sempre.
- Ogni riga porta in locale un segno **«da inviare»**, che si toglie solo quando
  il suo `uid` torna in `nuove` o in `gia`.
- Le righe **scartate** restano, con il motivo, e compaiono nella scheda
  Archivio di Info e sul pallino ambra: non si ritentano all'infinito in
  silenzio e non si buttano.

### 8.2 Quando

- **Invio:** dopo ogni risposta (con un breve ritardo che raccoglie quelle
  vicine), al ritorno della rete, all'apertura, prima dell'uscita.
- **Ricezione:** all'apertura e dopo ogni invio, con `?dopo=<ultima_seq>`
  finché `altre` è vero. Le righe ricevute entrano con `put` per `uid`:
  riceverne una che si ha già non cambia niente.
- **Poi `ripiega()`.** Lo specchio si ricalcola, sempre in locale.

**Offline** tutto funziona come oggi, sull'archivio del dispositivo. La coda
cresce e parte al ritorno della rete.

### 8.3 Due schede

Inviano le stesse righe due volte: il server le mette in `gia` la seconda.
Ricevono le stesse righe due volte: `put` per `uid`. L'unione è idempotente, e
due schede non possono farle danni.

### 8.4 La generazione: perché un azzeramento resti un azzeramento

`account.generazione` parte da 1 e sale di uno a ogni «azzera i progressi». Il
client la ricorda accanto all'archivio e la manda con ogni invio.

Un invio con una generazione vecchia riceve `409` con la generazione attuale e
la data dell'azzeramento. Il client **non** rimanda le righe e **non** le
butta: dice «il 12 ottobre hai azzerato i progressi da un altro dispositivo; qui
ci sono 37 risposte di prima che non sono mai state salvate» e offre
**scaricale** o **scartale**. Solo dopo la scelta svuota l'archivio locale e
riceve dall'inizio.

Senza la generazione, un telefono rimasto in un cassetto rimanderebbe, alla
prima connessione, tutte le righe cancellate: una cancellazione che non cancella
è anche un problema del GDPR, non solo di interfaccia.

### 8.5 All'uscita

**Proposto:** uscendo, l'archivio locale di quell'account **si cancella**: sta
sul server, e rientrando si riscarica. Il dispositivo condiviso è il caso che
conta, ed è l'ADR-004 a chiederlo.

**Tranne se ci sono righe da inviare.** Allora l'uscita si ferma e dice
«3 risposte non sono ancora sul server: collegati alla rete, o scaricale», con
i due pulsanti. Un'uscita che le cancellasse sarebbe una perdita scoperta dopo.

Lo stesso vale quando il server risponde `401` perché la sessione è scaduta o
l'account è stato cancellato da un altro dispositivo: le righe da inviare non
si toccano finché chi studia non ha scelto.

---

## 9. La verifica dell'email

### 9.1 I gettoni

32 byte casuali, in base64url nel link, **SHA-256** nel database. Monouso.
Validità: **24 ore** per la verifica e il cambio d'indirizzo — il limite di
NIST SP 800-63A-4 §3.8 per un codice di conferma mandato a un indirizzo email;
la prima stesura diceva 48, che è il predefinito di Discourse e non una norma —
e **1 ora** per la reimpostazione della password. Un link scaduto non è un
vicolo cieco: «rimandami la mail» è sempre a un tocco, e l'account intanto
funziona (§9.6). Un gettone nuovo dello stesso scopo annulla i
precedenti.

### 9.2 Il link

```
https://rottagiusta.it/app#verifica=<gettone>
https://rottagiusta.it/app#password=<gettone>
https://rottagiusta.it/app#email=<gettone>
```

**Nel frammento, dopo `#`, e non nella query.** Il frammento non parte mai verso
il server che serve la pagina: statichost.eu non lo vede e non lo scrive in
nessun log. La pagina lo legge, lo manda con `POST` all'API, e **lo toglie
dall'indirizzo** con `history.replaceState` prima di fare qualunque altra cosa,
così non resta nella cronologia né in una cattura di schermo condivisa.
`/app` è nel guscio: il link si apre anche con la rete debole, e la conferma
parte appena c'è.

### 9.3 Una mail che non parte si dice

Scaleway Transactional Email risponde a ogni richiesta di invio. **Se non
accetta la mail, la registrazione risponde `503`** e la schermata dice «non
siamo riusciti a spedire la mail di conferma: riprova fra qualche minuto» —
l'account esiste, la sessione pure, niente è perso. Un «ti abbiamo scritto» con
la mail mai partita è il guasto muto nella sua forma più ordinaria.

**Il tetto gratuito dichiarato dall'ADR-003 è di 300 mail al mese**, e le spende
tutto: verifiche, reimpostazioni, avvisi dei due anni. Si conta, il conto sta
nella diagnostica del titolare (§15), e il superamento è un `503` dichiarato,
non una mail che sparisce.

*(26 settembre 2026, letto nella console: **non è un tetto.** Il piano
«Essential» è a consumo, 0 € fissi, 300 mail comprese e poi **0,25 € ogni
1.000**; Scaleway non rifiuta la trecentunesima, la fa pagare. Rispondere `503`
alla trecentunesima registrazione del mese vorrebbe dire rifiutare una persona
per risparmiare 0,00025 €. **Proposto:** il conto resta nella diagnostica, con
un avviso al titolare quando supera le 300, e il `503` resta solo per quando il
fornitore rifiuta davvero una mail — che è R-ACC-21, e non cambia.)*

*(26 settembre 2026, P-09: fatto per la registrazione e per il rinvio della
verifica, che rispondono `503` con il motivo. **La password dimenticata no:**
risponde `202` anche quando il fornitore rifiuta, perché un `503` solo per le
email iscritte direbbe chi lo è (§5.3); il rifiuto va nel registro e nel log,
dove lo vede il titolare. Senza la chiave di Scaleway il server parte con un
fornitore che rifiuta tutto, e lo stampa all'avvio: meglio un `503` dichiarato
di un «ti abbiamo scritto» falso. Il conto delle 300 e l'avviso al titolare sono
del pezzo degli allarmi.)*

*(26 settembre 2026, P-11: fatto. Le mail si contano **dal registro**, una
riga «mail spedita» per ognuna che il fornitore ha accettato, per mese di
calendario in UTC; raggiunte le 300 comprese, il titolare riceve un avviso, uno
al mese (§15.4). Nessuna mail si blocca. Contano anche le mail al titolare,
perché costano come le altre. R-ACC-38.)*

### 9.4 Il mittente, e la posta che c'è già

Misurato oggi sul dominio:

```
rottagiusta.it          TXT  "v=spf1 include:_spf-eu.ionos.com ~all"
rottagiusta.it          MX   mx00.ionos.it, mx01.ionos.it
_dmarc.rottagiusta.it   → dmarc.ionos.it   "v=DMARC1; p=none;"
```

Il dominio ha già una posta, su IONOS, e **un SPF solo**. Aggiungere un secondo
record SPF per Scaleway accanto a questo invaliderebbe entrambi (due record SPF
sono un errore permanente per chi riceve), cioè romperebbe **la posta
dell'autore**, in silenzio, per aggiungere quella del sito.

**Proposto:** il sito spedisce da un sottodominio suo,
`noreply@posta.rottagiusta.it`, con SPF e DKIM su `posta.` soltanto. Il record
dell'apice non si tocca. L'allineamento DMARC regge sul sottodominio, e la
politica `p=none` si eredita dall'apice. I nomi esatti dei record di Scaleway
sono **da misurare** nel pannello.

**Misurato il 26 settembre 2026.** `posta.rottagiusta.it` è registrato in
Transactional Email (`fr-par`, piano «Essential»), stato «Unchecked» finché i
record non ci sono. Sono quattro, tutti sul sottodominio, **nessuno sull'apice**,
e confermano la proposta:

| Nome | Tipo | Valore |
|---|---|---|
| `posta.rottagiusta.it` | TXT | `v=spf1 include:_spf.tem.scaleway.com -all` |
| `<selettore>._domainkey.posta.rottagiusta.it` | TXT | `v=DKIM1; h=sha256; k=rsa; p=…` — selettore e chiave si copiano dalla console, scheda «DNS Records» |
| `_dmarc.posta.rottagiusta.it` | TXT | `v=DMARC1; p=none` |
| `posta.rottagiusta.it` | MX | `10 blackhole.tem.scaleway.com.` |

L'MX non era previsto: Scaleway lo chiede su un dominio di invio, e punta a una
casella che scarta. Il DMARC di `posta.` è suo e non si eredita più dall'apice,
con la stessa politica. Li mette l'autore su IONOS; l'autoconfigurazione della
console vale solo per i domini con i DNS da Scaleway. Letti il giorno stesso sui
resolver pubblici, `posta.` e `api.` non hanno ancora nessun record, e l'apice
ha ancora il suo SPF solo.

**Fatto il 26 settembre 2026 (P-08).** I quattro record sono su IONOS, con i
valori letti nella console quel giorno, uguali a quelli della tabella. Verificati
con `dig` sul nameserver autorevole (`ns1039.ui-dns.org`) e su 1.1.1.1, 8.8.8.8
e 9.9.9.9: SPF, DMARC e MX come sopra, il DKIM **identico carattere per
carattere** a quello della console (417 caratteri; selettore
`e108b686-1952-408c-ae7b-bc21f2b7acae`). L'apice è intatto: stesso SPF, stessi
due MX. Scaleway, dopo qualche minuto, dà il dominio **«Verified — All DNS
records are verified»**. Nel pannello di IONOS i record sono passati da 11 a 15,
e gli 11 di prima sono invariati.

**Una correzione a questa sezione, misurata lo stesso giorno:** sul dominio
**non c'era nessuna casella di posta**. Il pannello di IONOS non elencava nessun
indirizzo `@rottagiusta.it`, quindi l'SPF e gli MX dell'apice sono quelli che
IONOS mette di default su ogni dominio, e non reggevano una posta in uso.
«Romperebbe la posta dell'autore» era quindi un rischio per una posta che non
esisteva. La scelta di `posta.` non cambia: resta quella giusta, perché l'apice
non si tocca per un servizio che può vivere su un sottodominio, e da oggi
sull'apice c'è davvero un indirizzo, quello del titolare (§15.4).

### 9.5 Le mail

Testo semplice più un HTML minimo, **nessun pixel di tracciamento e nessun
link riscritto** per contare i clic: se il servizio lo offre, spento, e
verificato leggendo il sorgente della mail arrivata. *(26 settembre 2026: il
servizio non lo offre. Le impostazioni del dominio non hanno nessuna opzione di
tracciamento, e la documentazione di Anymail sul fornitore dice che aperture e
clic non sono supportati. Il sorgente di una mail vera resta da leggere, e si
può solo dopo i record del §9.4.)* *(1° ottobre 2026, P-15: letto. Una mail di
conferma composta con `mailVerifica()` di `v0.28.0`, spedita dalla macchina con
la chiave vera a `privacy@rottagiusta.it`, con l'oggetto preceduto da «[prova
P-15]» e un link finto: arrivata in Gmail attraverso l'inoltro in 2 secondi, in
Posta in arrivo e non nello spam; `dkim=pass` per `@posta.rottagiusta.it`,
`spf=pass` riscritto con SRS da IONOS, `dmarc=pass`. Il link, nel testo e
nell'HTML, è quello scritto, senza redirect; l'HTML è un `<pre>` con due `<a>`,
nessun `<img>`. Scaleway aggiunge solo `X-Scw-Tem-Message-Id`. Nessun account
creato per spedirla.)* Nessuna mail contiene dati
di studio. Ogni mail dice perché è arrivata e che cosa fare se non l'hai chiesta.

La schermata dopo l'invio nomina il mittente e dice di guardare nello spam dopo
cinque minuti: è il modo in cui il flusso di reimpostazione «fallisce in
silenzio», scritto dall'ADR-002 fra le ragioni contro gli account, e non si
toglie — si dichiara.

### 9.6 Prima della conferma — la domanda dell'ADR-004

**Proposto:** l'account non confermato **funziona**: salva, sincronizza, mostra
i Progressi. Chiedere la conferma prima di salvare vorrebbe dire tenere le
risposte della pagina aperta in bilico dietro una mail che magari è nello spam,
cioè il momento peggiore per perderle.

Due limiti, entrambi dichiarati in schermata dal primo momento:

- **Sette giorni.** Un account non confermato entro sette giorni si cancella,
  con le sue righe. La schermata dice la data, e la ripete finché la conferma
  non arriva. Protegge chi è iscritto a sua insaputa con un indirizzo non suo, e
  toglie gli account scritti con un refuso, che nessuno potrebbe mai più
  recuperare.

  **Non c'è uno standard**, e l'autore ha chiesto dei riferimenti. NIST regola
  quanto vale il *codice* (24 ore, §9.1), non quanto vive l'account che lo
  aspetta. Due software molto diffusi lo scrivono nel codice: **Mastodon**
  cancella gli utenti non confermati dopo **7 giorni**
  (`UNCONFIRMED_ACCOUNTS_MAX_AGE_DAYS = 7`), **Discourse** dopo **14**
  (`purge_unactivated_users_grace_period_days`). Qui sette, il più corto dei
  due, perché un account non confermato può contenere risposte legate
  all'indirizzo di qualcun altro, e meno a lungo restano meglio è.
  **Deciso il 26 settembre 2026, dall'autore**, sui riferimenti. R-ACC-11.
- **Niente cambio d'indirizzo** prima della conferma: si corregge l'email solo
  dopo aver dimostrato di possederne una.

**Il caso dell'indirizzo preso da un altro.** Se qualcuno si iscrive con
l'email di X e X, poi, chiede di reimpostare la password: la reimpostazione
conferma l'indirizzo **e** mostra «questo account non era confermato e contiene
42 risposte registrate il 3 ottobre: tienile o cancellale». La scelta è di X,
detta prima.

---

## 10. Registrarsi alla fine di un'attività

È il momento che l'ADR-004 sceglie per raccomandare l'account, ed è l'unico in
cui c'è davvero qualcosa da perdere.

**Proposto:**

1. La pagina ha le risposte dell'attività **in memoria** (`S.archivio`, nel modo
   «pagina» che l'ADR-004 richiede: niente IndexedDB senza account).
2. Registrazione o accesso riusciti → **`POST /v1/righe`** con quelle righe,
   subito, prima di qualunque altra cosa.
3. Solo quando tutti gli `uid` tornano in `nuove` o `gia`: si aprono l'archivio
   dell'account e i Progressi, e la schermata scrive «42 risposte salvate».
4. Finché non tornano, la schermata dice **«non chiudere la pagina: le risposte
   non sono ancora salvate»** e ritenta. Senza rete per registrarsi non si
   arriva nemmeno qui: la registrazione stessa la chiede.

**All'accesso a un account che esiste già**, le righe della pagina salgono lo
stesso — ma con una domanda, non in silenzio: «porta nel tuo account le 42
risposte di adesso?», con il «sì» già scelto. Su un dispositivo condiviso
l'attività appena fatta potrebbe non essere di chi sta entrando.

La conversione e questo passaggio sono **la stessa porta**: `fondiArchivio()`
nel browser, `/v1/righe` sul server, `validaRiga()` in entrambi.

---

## 11. La conversione di un file esportato

La terza aspettativa dell'ADR-003: chi ha già studiato porta il proprio file.

**Proposto:** da registrati, «carica un file di progressi» in Info.

- Il file si legge **nel browser**, come oggi `importa()`: `righe` e `segPunti`.
  Il campo `app` non si guarda — oggi `importa()` non lo legge, e i file
  scaricati prima della 0.20.0 dicono ancora `open-patente-nautica`.
- Le righe partono a **lotti da 2.000**, ognuno idempotente. Un file da 30.000
  risposte sono 15 richieste, con l'avanzamento in schermata; un lotto fallito
  si ritenta, e un lotto ripetuto finisce tutto in `gia`.
- Alla fine **un solo** riepilogo, sommato: «2.087 nuove · 13 già presenti ·
  0 scartate». Se ce ne sono di scartate, **i motivi**, raggruppati: «12 righe
  senza data». È R-STA-03 con la ragione accanto al numero.
- I punteggi dei Segnali si fondono con il **massimo** per modo, sia `migliore`
  sia `giocate` (§13.2).
- Caricare due volte lo stesso file non fa niente, ed è giusto.

Quello che il server non può sapere: se il file è davvero di chi lo carica. Il
file non ha un proprietario scritto dentro, e inventarne uno ora non
proteggerebbe i file che esistono già. Lo si dichiara nell'informativa, come
responsabilità di chi carica.

---

## 12. Chi ha già un archivio nel browser — la condizione 4

**Superato il 3 ottobre 2026 dall'ADR-005**, che sostituisce la condizione 4:
il passaggio qui sotto è uscito dalla pagina, e la pagina non legge e non
cancella l'archivio di prima, che resta nel browser di chi lo ha. Il prezzo è
scritto lì. Il testo resta com'era, come traccia di che cosa si è fatto e
perché; non va realizzato.

«Un archivio che esiste già non sparisce in silenzio.» Il *come* è lasciato a
questo documento.

### 12.1 Che cosa c'è da trovare

L'archivio di prima può essere in **due** posti, e il passaggio li guarda
entrambi: il database IndexedDB `open-patente-nautica`, oppure la chiave
`localStorage` `pn.archivio`, dove l'app ripiega quando IndexedDB non si apre
(`app.html:1261`). Guardarne uno solo lascerebbe indietro chi usa Safari in
navigazione privata — cioè esattamente chi ha già un archivio fragile.

### 12.2 Proposto

- Dalla versione con gli account, quell'archivio **non si scrive più** e **non
  alimenta più i Progressi** di chi non ha un account: farlo sarebbe la variante
  «risposte nel browser, Progressi senza account» che l'ADR-004 ha scartato.
- **Si legge per due cose soltanto**: contarne le righe e portarle altrove.
- Finché contiene righe non portate, **il primo stato della Rotta** è un avviso,
  sul modello di quello del trasloco (R-STA-09): «In questo browser ci sono 2.087
  risposte salvate prima degli account. Da questa versione, senza account non si
  salva più niente. Portale nel tuo account, oppure scaricale.» Due pulsanti:
  **Registrati o entra e portale** · **Scarica il file**. «Più tardi» nasconde
  l'avviso per la pagina aperta, non per sempre.
- Portarle è il §11 con l'archivio al posto del file: lotti, conteggi, motivi.
  Si leggono **da IndexedDB**, non da `S.archivio` — per non ripetere il difetto
  delle due schede della 0.19.2.
- **Dopo il trasferimento** l'app scrive nel `localStorage` un segno —
  quante righe, verso quale account (la chiave locale del §8.1), in che data —
  e l'avviso diventa una riga in Info: «2.087 risposte portate nel tuo account il
  3 novembre». Il segno si scrive solo se il server ha confermato **tutti** gli
  `uid`.
- **Il database vecchio non si cancella da solo.** Dopo il trasferimento, Info
  offre «cancella la copia rimasta in questo browser». Cancellarla prima che
  chi studia l'abbia chiesto è il tipo di pulizia che questo progetto non fa.

### 12.3 Sul vecchio indirizzo

Su `open-patente-nautica.pages.dev` l'API non c'è (§7.3, §7.4). Lì la strada è
quella che l'avviso del trasloco indica già: scaricare il file, e caricarlo su
`rottagiusta.it` con il §11. Il redirect di Pages (D2) non prima del 16 ottobre
2026 congela sul vecchio indirizzo la versione che c'è in quel momento
(`docs/migrazione-hosting.md`): se gli account escono dopo, chi è rimasto lì
vede solo l'avviso del trasloco, ed è giusto così.

---

## 13. L'onboarding e le impostazioni

### 13.1 La data d'esame

Colonna `data_esame` dell'account, **facoltativa** (specifica §2.4, R-STA-01).
L'onboarding la chiede dopo la registrazione e si può saltare. Il resto del
contenuto dell'onboarding è **Q-ONBOARD**, e questo progetto non lo anticipa:
quando sarà deciso, ogni domanda nuova diventa una colonna con la sua
validazione (§3).

### 13.2 I punteggi dei Segnali

Con l'account, tabella `segnali`, fusa con il **massimo** sia su `migliore` sia
su `giocate`. Il massimo è idempotente: rimandare gli stessi valori non cambia
niente. Il prezzo, dichiarato: due dispositivi che giocano in parallelo contano
le partite di uno solo. **Oggi `importa()` somma `giocate`**, quindi caricare due
volte lo stesso file raddoppia le partite: è un difetto piccolo, esistente, e il
server non lo eredita.

*(26 settembre 2026, P-11: fatto, con lo schema 3 — la tabella `segnali`,
una migrazione additiva. Si scrivono con `PUT /v1/profilo`, si leggono in
`GET /v1/io` e l'export li porta in `segPunti`, dove `importa()` li trova. Con il
server che li conosce, un `segPunti: {}` nell'export vuol dire davvero «nessuna
partita».)*

### 13.3 Senza account — la domanda dell'ADR-004

**Deciso il 26 settembre 2026, dall'autore: senza account nel browser non resta
niente, nemmeno le preferenze.** La proposta era di tenere i filtri, perché non
sono risposte; l'autore ha letto la promessa dell'ADR-004 alla lettera, ed è la
lettura che non ha bisogno di una nota a piè di pagina. R-ACC-09 della
specifica.

| Oggi in `localStorage` | Senza account | Con l'account |
|---|---|---|
| `pn.esame` (la data) | vale per la pagina aperta | sul server |
| `pn.segPunti` | vale per la pagina aperta | sul server |
| `pn.filtro`, `pn.auto`, `pn.segModo`, `pn.diagOrdine`, `pn.prep` | valgono per la pagina aperta | nel dispositivo, legate all'account, e si cancellano all'uscita con l'archivio locale (§8.5) |

Due cose restano nel browser anche senza account, e l'informativa le nomina:
**la cache del service worker**, che contiene il sito e la banca e non una riga
di chi studia — è ciò che fa funzionare l'offline dalla prima visita —, e
**l'archivio di prima degli account**, finché chi l'ha non sceglie che cosa
farne (§12). Nessuna delle due è scritta dalla versione con gli account. *Dal 3
ottobre 2026 (ADR-005) l'archivio di prima resta nel browser senza che la
pagina lo legga o lo cancelli; l'informativa non lo nomina, cercato quel
giorno.*

Come per i testi di `site/`, il cambiamento entra **nella stessa versione** degli
account: oggi quelle chiavi sono vere, perché oggi il sito salva nel browser.

### 13.4 Le scelte di preparazione — fatto il 15 ottobre 2026 (P-83)

L'onboarding del ridisegno chiede «Che cosa stai preparando?»
(`docs/ridisegno-progetto.md` §6.1, decisione 13 di P-59), e l'autore ha deciso
il 15 ottobre 2026 (A-5) che con l'account la risposta si conserva. Due colonne
dell'account, con lo schema 6:

| Campo | Valori | Che cosa dice |
|---|---|---|
| `abilitazione` | `'motore'`, `'vela'`, `null` | «Solo motore» o «Anche vela» |
| `conseguimento` | `'prima'`, `'estensione_e12'`, `null` | «Prima patente» o «Estensione dalla entro 12 miglia» |

- **Facoltative e nulle**: `null` è «non detto», e un account nuovo le ha nulle.
  Si scrivono con `PUT /v1/profilo`, si leggono nella descrizione, l'export le
  porta (§7.1, §7.2). La validazione è quella del §7.1, atomica.
- **Non sono un obiettivo, una fase, un piano né «oggi».** Non limitano le
  attività e il motore non le legge: la pagina le usa per dire quali prove
  servono in Esame. L'obiettivo prospettico e le fasi aspettano P-76.
- **L'import non le carica da un file in un altro account**, come gli esiti
  (R-ESITO-08): il file si ricarica in qualunque account, e le scelte sono di
  chi le ha dette. Dal lato del server è vero per costruzione — l'import manda
  le righe a `/v1/righe` e i punteggi a `/v1/profilo` —, e il controllo lo
  prova facendo come la pagina; che la pagina non le copi dal file in un `PUT`
  è del client (`account-client-progetto.md` §8).
- **Le statistiche non le vedono**: la fonte `iscritti` non le porta (§15.2).
- **L'informativa le nomina** fra i dati del profilo: è il lavoro di P-81
  nella pagina, nella stessa versione in cui l'onboarding le chiede.

Che cosa regge e che cosa no, misurato con i loro controlli: una copia dello
schema 5, quella che `rg-aggiorna` fa prima di portare la macchina allo
schema 6, si ripristina e si porta allo schema 6, e chi aveva detto le scelte
dopo la copia ritrova `null` — si perdono, come un esito detto dopo una copia
(§14.4), e non si inventano; una copia dello schema 6 le riporta. Il rilascio
di prima, `v0.30.0`, sul database dello schema 6 parte, non dichiara
`campi_profilo` e cancellando un account le porta via anche dai byte (§14.4).

---

## 14. La cancellazione

### 14.1 Chiesta da chi studia

`DELETE /v1/account`, con la password: righe, sessioni, gettoni, segnali e
l'account, **in una transazione**, adesso. Prima, la schermata offre di scaricare
il file (`/v1/esporta`). Una mail conferma che è successo. Nel `registro` resta
«account cancellato» con l'`id` interno e la data, **senza l'email** (§15.3).

«Azzera i progressi» è un'altra cosa — toglie le righe e tiene l'account — e
passa dalla generazione (§8.4).

*(26 settembre 2026, P-11: fatto. La mail di conferma parte dopo la
cancellazione, all'indirizzo che non c'è più nel database, e dice che dalle
copie il dato sparisce entro 30 giorni. Le tre strade che cancellano un
account — chiesta, non confermato, inattivo — passano dalla stessa funzione, e
quindi dal file del §2.7. R-ACC-19.)*

*(4 ottobre 2026, P-73: con l'account se ne vanno anche gli esiti dell'esame,
per la chiave esterna, anche con il codice di `v0.30.0` che non conosce la
tabella — provato, §14.4. Un azzeramento invece non li tocca, né chiesto né
rifatto da un ripristino: azzerare è ricominciare a studiare, l'esame resta
sostenuto — confermato dall'autore il 4 ottobre 2026, `esito-esame-progetto.md`
§11, punto 7. R-ESITO-06, R-ESITO-09.)*

### 14.2 Due anni di inattività — l'ADR-003

- **Attività** è qualunque richiesta con una sessione valida, sincronia
  compresa: chi studia offline e si collega una volta al mese è attivo.
  `ultimo_accesso_il` è il **giorno**, non l'ora: basta a contare due anni e
  dice meno di come si studia.
- Un lavoro quotidiano sul server.
- A **730 − 30 giorni** senza attività parte l'avviso: «il tuo account e le tue
  risposte si cancellano il …; per tenerle basta entrare», con il link al file
  dei progressi da scaricare prima.
- A **730 giorni**, se non c'è stata attività dopo l'avviso, si cancella come al
  §14.1.
- **Una mail d'avviso che rimbalza non ferma la cancellazione.** Non si può fare
  di meglio senza tenere i dati di più, e l'informativa lo dice.

*(26 settembre 2026, P-11: fatto nel lavoro quotidiano. Due scelte che il
testo non diceva. **La cancellazione arriva trenta giorni dopo l'avviso, non a
730 giorni esatti:** se il lavoro quotidiano è rimasto fermo, nessuno si
cancella senza essere stato avvisato; la data scritta nella mail è la più
lontana delle due. **Un avviso che il fornitore rifiuta non conta come
partito:** si riprova il giorno dopo, e il rifiuto è un allarme al titolare
(§15.4). Un rimbalzo, che arriva dopo che il fornitore ha accettato, invece non
si vede. Il segno dell'avviso sta in `avviso_inattivita_il`, nel database, e
decade con qualunque attività, compreso un accesso. R-ACC-36.)*

### 14.3 Gli account non confermati

Sette giorni (§9.6), stesso lavoro quotidiano, nessun avviso oltre a quello già
in schermata.

### 14.4 «Deve cancellare davvero» — l'ADR-003

- **`PRAGMA secure_delete = ON`**: SQLite sovrascrive con zeri il contenuto
  cancellato invece di lasciarlo nelle pagine libere del file.
- **Le copie di sicurezza** contengono i dati cancellati finché non scadono:
  30 giorni (§2.5). L'informativa dice «un dato cancellato sparisce dalle copie
  di sicurezza entro 30 giorni», che è vero, invece di «sparisce subito», che
  non lo sarebbe.
- **Il ripristino da una copia** riporterebbe in vita account cancellati dopo
  quella copia. Il `registro` tiene gli `id` degli account cancellati, e il
  ripristino **li ricancella** prima di riaprire il servizio. Fa parte di
  `ripristina --prova`. *(26 settembre 2026: il `registro` sta nello stesso
  database, quindi dopo un ripristino è quello della copia e le cancellazioni
  successive non le ha. L'elenco da rileggere sta in un file a parte, §2.7.)*
- **Il WAL si svuota dopo ogni cancellazione.** *Trovato misurando, 26
  settembre 2026 (P-11).* Con `secure_delete` la pagina si azzera, ma il
  database è in WAL, e la versione di prima della pagina — con l'email e le
  risposte leggibili — resta nei frame vecchi del file `-wal`. Misurato su un
  account appena cancellato: l'email e una riga ancora nel `-wal` dopo la
  cancellazione, **ancora dopo un checkpoint normale** (che copia le pagine
  azzerate nel file e lascia il `-wal` com'è), e sparite solo con
  `PRAGMA wal_checkpoint(TRUNCATE)`. Ora ogni cancellazione e ogni azzeramento
  lo fanno; se un lettore aperto accanto — una copia in corso — lo impedisce,
  lo scrive nel log e ci riprova il lavoro quotidiano. Il controllo di R-ACC-19
  cerca l'email nei byte del database e del `-wal`, non nelle righe.
- **L'esito dell'esame tolto cancella anche lui davvero** (P-73). `DELETE
  /v1/esito`, e una prova tolta con `null`: prima la voce «esito tolto» nel file
  delle cancellazioni, poi la riga con `secure_delete`, poi il WAL svuotato. Il
  controllo cerca il giorno dell'esito nei byte del database e del `-wal`, dopo
  un ritiro e dopo una cancellazione dell'account, e prima di tutto guarda che
  la sonda lo trovi quando c'è. Un ripristino non lo riporta: lo rilegge il
  ripristino, e lo rilegge il server a ogni avvio, perché il `ripristina.mjs`
  di `v0.30.0` non lo conosce e lascia gli esiti della copia — misurato con il
  codice del tag. **Il rilascio di prima, `v0.30.0`, estratto dal tag e avviato
  sul database a schema 5** parte, lo scrive nel log — «schema del database 5,
  del codice 4» —, non manda `esiti` in `GET /v1/io`, risponde `404` a
  `/v1/esito`, e cancellando un account ne porta via gli esiti, anche dai byte.
  R-ESITO-05, R-ESITO-06.
- **Che cosa non regge, e si dice: un esito scritto o corretto dopo una copia
  si perde con un ripristino.** Non passa dalla coda, quindi l'epoca non lo fa
  tornare (§2.7). Un esito nuovo si ripara da sé, perché la pagina lo richiede;
  una correzione no, e chi studia vede in Profilo il valore di prima. La
  finestra è di dodici ore al più. E il ritiro si confronta con `cambiato_il`,
  che è l'orologio del server: un orologio tornato indietro di più del tempo
  fra un ritiro e un esito detto di nuovo farebbe togliere quest'ultimo al
  primo avvio. Lo stesso orologio decide le sessioni e i gettoni.
- **Le scelte di preparazione se ne vanno con l'account, anche dai byte**
  (P-83). Sono due colonne della riga dell'account, che la cancellazione toglie
  con `secure_delete` e il WAL svuotato: il controllo di R-ACC-19 cerca
  `estensione_e12`, che nel database non sta altrove, prima e dopo. E con il
  codice di prima: `v0.30.0`, estratto dal tag e avviato sul database dello
  schema 6, non conosce le colonne ma cancella la riga intera, e il valore
  sparisce dal database e dal `-wal` — misurato. Una scelta non si ritira da
  sola: si toglie con `null`, che riscrive la colonna, e non passa dal file
  delle cancellazioni, perché non è un dato che un ripristino debba ritogliere —
  una copia di prima porta il valore di prima, o `null` se è dello schema 5,
  come la data d'esame (§13.4).

---

## 15. Il titolare che legge

L'ADR-003 esiste perché i dati servono leggibili, per il supporto e per le
statistiche. Leggerli è quindi una funzione del prodotto, e ha le sue regole.

### 15.1 Il supporto

Nessuna pagina di amministrazione sul web. Il titolare legge sulla macchina,
con uno strumento a riga di comando che mostra l'account e le sue attività e
**scrive nel registro** quando, quale account e perché. Una lettura che non
lascia traccia è una lettura che nessuno potrà mai rendicontare.

**Fatto il 2 ottobre 2026 (P-55).** Fino a quel giorno questa sezione era
«Proposto», e l'informativa prometteva già che «ogni lettura è annotata nel
registro di sicurezza»: lo strumento non c'era, e il titolare avrebbe potuto
leggere solo con `sqlite3`, senza traccia. Com'è fatto:

- **Lo strumento.** `server/leggi.mjs`, con il servizio acceso:

  ```
  sudo -u rg /opt/node/bin/node /srv/rg/attuale/server/leggi.mjs \
       --email chi@esempio.it --motivo "richiesta di supporto a privacy@ del 3 ottobre"
  ```

  A schermo: l'account — email e conferma, date, generazione, stato della
  password, sessioni aperte, se è fuori dalle statistiche, punteggi dei Segnali
  —, quante righe ha e quante sono risposte, la copertura nei tre stati, le attività dei quiz,
  del carteggio e delle tecniche, l'esito dell'esame che ha detto, un giorno per
  riga (dal P-73), e gli eventi di quell'account nel registro, comprese le
  letture di prima. `--attivita <id>` aggiunge le righe di una
  attività, com'erano; `--json` dà tutto in JSON, righe comprese, così non c'è
  una domanda di supporto per cui serva `sqlite3`. **Non mostra mai** la
  password, la chiave della copia locale, le impronte di sessioni e gettoni.
  **Il comando qui sopra non è stato provato sulla macchina**, che gira
  `v0.28.0` e non si tocca da una sessione di sviluppo: in locale è provato con
  il servizio acceso e lanciato attraverso un collegamento, come
  `/srv/rg/attuale`; l'utente `rg` e i permessi di `/var/lib/rg` si provano al
  traguardo (P-27), con `opposizione.mjs` e `statistica.mjs`.
- **Le funzioni del motore, non una seconda contabilità.** Le attività dei quiz
  sono `sessioni()` con il confine dell'attività; carta e tecniche
  `attivitaCarteggio()` e `dettaglioCarteggio()`; la copertura `traccia()` sullo
  specchio di `ripiega()`; i tag `tagPerTentativo()`. Chi aiuta vede quello che
  vede chi chiede aiuto, calcolato dalla stessa funzione, sulla banca di questo
  rilascio. Il codice sta in `server/letture.mjs`, `leggiAccount()`.
- **Le risposte, e quello che risposta non è** (P-78, 13 ottobre 2026). Il
  server accoglie anche le righe d'avvio delle prove (`_t: 'a'`, P-72) e i
  segnalibri (`_t: 'b'`, P-71), perché importa `validaRiga()`; fino a P-78
  lo strumento li contava fra le righe e non li nominava, così un conteggio
  per tipo non arrivava al totale e chi aiutava non li vedeva. Ora le
  **risposte** si contano con `rigaDiRisposta()` del motore — la stessa
  funzione con cui la pagina scrive «N risposte» —, divise in quiz, carteggio,
  tecniche e prove sostenute; accanto, a parte e con il loro nome, le **prove
  avviate** (le righe `'a'` com'erano, con il motore e le stime registrate a
  Inizia, che chi studia non vede), i **segnalibri** (i quesiti segnati adesso
  secondo `segnalibri()` del motore, cioè l'ultimo gesto per quesito, e quanti
  gesti) e i **tag**. Nessun conto è dello strumento: anche qui le funzioni sono
  quelle della pagina, e il controllo di R-ACC-74 resta senza dichiarazioni
  nuove, perché `letture.mjs` non ha query nuove.
- **La riga nel registro.** Evento `lettura del titolare`, il numero
  dell'account, nessun indirizzo IP — il titolare è sulla macchina —, e il
  motivo. **Il motivo è obbligatorio e non porta email**, come per
  l'opposizione (§15.2) e per la stessa ragione, con la stessa funzione,
  `motivoPerIlRegistro()`: il registro vive un anno e sopravvive all'account.
  **Ogni lettura è una riga**, anche la seconda dello stesso account con lo
  stesso motivo: qui «niente è cambiato» non esiste.
- **Leggere e annotare sono una transazione sola**, e la riga si scrive prima.
  Quello che si è letto esce solo dopo che la riga è al sicuro; se il registro
  non si può scrivere — un database in sola lettura, o di prima dello schema 2
  — non si legge niente; se la lettura si rompe a metà non resta la traccia di
  una lettura che non c'è stata. Lo strumento apre il database in scrittura,
  ma senza `apri()`: **non crea e non migra niente**. Un percorso che non
  esiste, un file vuoto, un file che non è un database di questo server e
  un'email che nessun account ha escono con 1, senza mostrare niente e senza
  annotare niente.
- **Non cambia niente dell'account.** Nessuna colonna e nessuna riga, nemmeno
  «ultimo accesso»: una lettura del titolare non è attività di chi studia, e
  non deve rimandare la cancellazione dopo due anni (§14.2). Niente nel file
  delle cancellazioni. Chi studia non vede niente di diverso: la conferma che
  il suo account è stato letto è la risposta alla sua richiesta, e le letture si
  rendicontano dal registro.
- **I controlli.** R-ACC-71…74 nel §9.9 della specifica. L'ultimo è statico: i
  file di `server/` e di `strumenti/macchina/` che leggono le righe di un
  account sono dichiarati uno per uno con il motivo, solo `leggi.mjs` importa
  `letture.mjs`, e lo strumento non ha query sue. La lettura di un account
  passa il controllo delle statistiche (R-ACC-69) **senza una dichiarazione**,
  ed è misurato, non aggirato: quel controllo lascia passare per costruzione
  una query che si ferma a un account (`account_id = ?`), e `letture.mjs` non
  aggrega niente in SQL. Per questo un secondo strumento che leggesse un
  account senza annotare non lo vedrebbe lui: lo vede l'elenco di R-ACC-74.

**Che cosa non regge, e lo si dice.**

1. **Una lettura fatta con `sqlite3` sulla macchina non lascia traccia**, e
   nessun controllo del repo la vede. È della procedura del titolare, fuori dal
   repo: **gli account si leggono con `leggi.mjs`, mai con `sqlite3`** — come
   le statistiche con `statistica.mjs` (§15.2).
2. **Il ripristino di una copia perde le letture annotate dopo la copia**,
   misurato: una lettura prima della copia e una dopo, e dopo il ripristino nel
   registro c'è solo la prima. Vale per ogni evento del registro, che sta nel
   database (§2.7); le copie sono due al giorno, quindi la finestra è di dodici
   ore al più. A differenza dell'opposizione, la lettura **non** va nel file
   delle cancellazioni: non è uno stato da rimettere, è una traccia. Dopo un
   ripristino il titolare rilancia lo strumento per le letture fatte in quella
   finestra, con un motivo che lo dica — «rifatta dopo il ripristino del …:
   lettura del …» —, e la traccia torna. Se debba invece sopravvivere da sola
   è nel §20.
3. **Chi legge è «il titolare», non una persona.** Il titolare è uno solo, e
   la riga non dice chi ha lanciato il comando. Con un secondo amministratore
   non basterebbe.
4. **La riga dice che l'account è stato letto, non che cosa è stato guardato.**
   Lo strumento carica comunque tutte le righe dell'account, per ricostruirne
   le attività: ogni lettura è, per il registro, una lettura dell'account
   intero.

### 15.2 Le statistiche

Query aggregate sulle colonne di `riga` — quante risposte, quali quesiti si
sbagliano di più, quanti account attivi — senza email e senza `id` nell'uscita.
**Mostrarle a chi studia** («questo quesito lo sbaglia il 60 % di chi lo vede»)
rompe il §4.6 della specifica, «il motore non sa niente degli altri utenti», e
richiede soglie e decisioni che qui non ci sono: **Aperto — decide l'autore, in
un documento suo.** Questo progetto si ferma al titolare.

**Chi si oppone esce da ogni conteggio — fatto il 1° ottobre 2026 (P-54).**
L'informativa mette le statistiche sotto il legittimo interesse (art. 6.1.f) e
dice che chi si oppone scrivendo a `privacy@` resta con le sue risposte nel suo
account ed esce dai conteggi (§15.4, primo parere, punto 4). Oggi nessuna
statistica si calcola; il giorno della prima, la promessa deve essere già vera.
Com'è fatto:

- **Il segno.** Una colonna sull'account, `fuori_statistiche_dal`: `NULL`, o la
  data da cui l'account è fuori. Schema 4, una migrazione additiva: chi c'era
  prima resta `NULL`, perché nessuno si era opposto.
- **Chi lo mette e lo toglie.** Il titolare, dalla macchina, con il servizio
  acceso — nessuna pagina di amministrazione, come nel §15.1:

  ```
  sudo -u rg /opt/node/bin/node /srv/rg/attuale/server/opposizione.mjs \
       --email chi@esempio.it --metti --motivo "richiesta a privacy@ del 3 ottobre"
  ```

  `--togli` lo toglie, perché un'opposizione si può ritirare; senza nessuno dei
  due dice lo stato e non scrive niente. **Il comando qui sopra non è stato
  provato sulla macchina**, che gira `v0.28.0` e non si tocca da una sessione
  di sviluppo: in locale lo strumento è provato con il servizio acceso e
  lanciato attraverso un collegamento, come `/srv/rg/attuale`; l'utente `rg` e
  i permessi di `/var/lib/rg` si provano al traguardo (P-27). Ogni cambio è una riga del `registro` —
  `opposizione alle statistiche`, o `… ritirata` — con il numero dell'account e
  il motivo. **Il motivo è obbligatorio e non porta email**: il registro vive un
  anno e sopravvive alla cancellazione dell'account, che lì dentro è un numero.
  Rimettere un segno che c'è già non scrive niente, e lo dice. Un percorso del
  database sbagliato si rifiuta: non crea un database vuoto per poi dire
  «nessun account». *(Fino al 2 ottobre 2026 non era vero per un file che
  esiste ed è vuoto: misurato da P-55, `apri()` ne faceva un database di
  69.632 byte e lo strumento rispondeva «nessun account». Ora lo rifiuta.)*
- **Il posto solo.** `server/statistiche.mjs`. Una statistica non vede le
  tabelle: vede tre **fonti** già filtrate — `iscritti`, gli account che non si
  sono opposti; `risposte`, le loro righe; `punteggi`, i loro punteggi dei
  Segnali —, e il segno si legge in un punto solo, la definizione di
  `iscritti`, da cui le altre due passano. *(Dal P-73 le fonti sono quattro: la
  sezione «Gli esiti dell'esame», qui sotto. Dal P-78 cinque: `risposte` ha le
  sole risposte e `righe` tutto, nella sezione «Le risposte e le righe».)* `statistica(db, sql, parametri)`
  esegue una `SELECT` sulle fonti e **rifiuta, prima di eseguirla, una query
  che nomina una tabella vera**. L'email, la password e la chiave dell'account
  non sono in nessuna fonte, quindi non possono uscire; `chi`, il numero
  interno che serve a contare le persone distinte, e `dati`, la riga intera,
  non possono stare fra le colonne del risultato. Il titolare la lancia con
  `node server/statistica.mjs "SELECT …"`, che apre il database **in sola
  lettura** e dice quanti account sono fuori dai conteggi, senza dire chi.
  Nessuna rotta HTTP espone una statistica.
- **Il controllo.** `tests/test_server.mjs` legge ogni file di `server/` e di
  `strumenti/macchina/` ed è rosso se, fuori da `server/statistiche.mjs`, una
  riga usa una funzione di aggregazione di SQL o un `GROUP BY`, o legge la
  tabella `riga` senza fermarsi a un account (`account_id = ?`); una riga che
  chiama `statistica(` passa dal posto solo, e non conta. Le undici query di
  oggi che aggregano e **non sono statistiche** sono dichiarate lì una per una,
  con il motivo, e una dichiarazione che non serve più è rossa anche lei.
  Tre meritano di essere dette: **la copia di sicurezza conta tutte le righe e
  tutti gli account**, anche di chi si è opposto, e scrive i due numeri nel
  registro (`copia fatta`): non è una statistica sull'uso, è il controllo che
  una copia sia intera, e senza chi si è opposto un'opposizione sembrerebbe un
  calo di righe; **gli allarmi contano gli accessi falliti e le mail** nel
  registro di sicurezza, che ha la sua base e la sua opposizione (§15.3); e
  `GET /v1/io` dice a ognuno quante righe ha lui.
- **Un ripristino non lo perde.** Il segno sta nel database, e il database di
  una copia è quello di ieri: come per le cancellazioni (§2.7), ogni
  opposizione e ogni ritiro si scrivono **anche** nel file delle cancellazioni,
  prima del database e con `fsync` — numero dell'account, chiave casuale, data,
  nessuna email —, e il ripristino li rilegge: vale l'ultima voce di ogni
  account, per `id` **e** chiave, e il `registro` ripristinato, che non sapeva
  dell'opposizione, la annota di nuovo. Una copia di prima dello schema 4 —
  quella che `rg-aggiorna` fa prima di aggiornare — si porta allo schema del
  codice prima di rileggere il file, invece di fermare il ripristino.
  Un'opposizione **non spiega un calo di righe** nel confronto fra due copie:
  `leggiCancellazioni()` la restituisce a parte.

**Le risposte e le righe — deciso il 13 ottobre 2026 (P-78).** Il server
accoglie ogni tipo di riga che `validaRiga()` accetta: oltre alle risposte —
quiz, carta, tecniche, prove sostenute —, i tag (`'g'`), le righe d'avvio delle
prove (`'a'`, P-72) e i segnalibri (`'b'`, P-71). Fino a P-78 la fonte
`risposte` le comprendeva tutte, con una colonna `tipo`: `SELECT count(*) FROM
risposte` contava anche un avvio e un segnalibro, e per non contarli bisognava
ricordarsi di filtrare per tipo. È proprio la regola da ricordare che il posto
solo esiste per togliere. Ora le fonti di righe sono due:

- **`risposte`** ha soltanto le righe per cui `rigaDiRisposta()` del motore
  dice vero. Il filtro non è un elenco scritto in `statistiche.mjs`: si
  costruisce da `TIPI_RIGA` e `rigaDiRisposta()`, così un tipo nuovo che il
  motore chiama risposta entra da sé, e uno che non lo è resta fuori da sé.
  Contare risposte è la cosa che si fa di più, e qui non si sbaglia.
- **`righe`** ha tutte le righe, con il loro `tipo`, filtrata dagli iscritti
  come le altre. Da qui si leggono gli avvii, i segnalibri e i tag. Le colonne
  sono le stesse di `risposte`.

**Perché non una colonna `tipo` documentata**, l'altra strada: la colonna c'è
già, e documentarla non toglie la regola, la scrive. La prima statistica sulle
risposte scritta di fretta conterebbe gli avvii, e niente lo direbbe.
**Perché non cambiare il nome di `risposte` in `righe` e basta**: le statistiche
già scritte su `risposte` — compresa la prova del ripristino in `copie.mjs` —
contano risposte, e con il nome nuovo continuerebbero a contare tutto.

**E una guardia, per le statistiche scritte prima.** Una query che legge
`risposte` e cerca un tipo che `risposte` non ha — `tipo = 'a'`, `tipo IN ('q',
'b')` — conterebbe zero in silenzio: è il caso della statistica di
validazione delle previsioni nel §4.7 di `esito-esame-progetto.md`, scritta il
4 ottobre su `risposte a … WHERE a.tipo = 'a'`. `statistica()` la rifiuta,
e dice che quelle righe si leggono dalla fonte `righe`; una query che legge
anche `righe` passa, perché il tipo cercato può essere suo. La guardia è sul
testo, come il controllo dei nomi: non vede un tipo passato come parametro
(`tipo = ?`). La query del §4.7 va scritta `FROM righe a LEFT JOIN risposte s`.

**Gli esiti dell'esame — fatto il 4 ottobre 2026 (P-73).** Una quarta fonte,
`esiti`, filtrata dagli iscritti come le altre: chi si è opposto esce anche da
qui, senza una riga nuova da ricordare. Le sue colonne sono `chi`, `giorno`,
`prova`, **`risultato`**, `errori`, `detto_il`: `risultato` e non `esito`,
come scriveva il §3.6 di `esito-esame-progetto.md`, perché `esito` è il nome
della tabella vera, che una statistica non nomina — una colonna con quel nome
sarebbe stata rifiutata anche lei. Il controllo statico di R-ACC-69 è rosso
anche per una lettura di `esito` che non si ferma a un account, e
quello di R-ACC-74 dichiara chi legge la tabella. Su un database di prima dello
schema 5 una statistica che usa `esiti` si ferma con un errore, invece di
contare zero esiti che non sarebbe vero.

**Le scelte di preparazione non sono in nessuna fonte (P-83).** La fonte
`iscritti` porta `data_esame` e non `abilitazione` né `conseguimento`: oggi
nessuna statistica le chiede, e il controllo di R-ACC-69 è rosso per una query
che le contasse fuori da qui. Metterle fra le colonne di `iscritti` è una riga
in `server/statistiche.mjs`, ed è una decisione: quella che oggi l'informativa
chiama statistiche sono sulle risposte.

**La soglia delle venti persone**, decisa dall'autore il 4 ottobre 2026
(`esito-esame-progetto.md` §11, punto 11): un conteggio sugli esiti di un
gruppo di meno di 20 persone **non esce dalla macchina** — non in un documento
del repo, non in un messaggio —, perché con tre persone che hanno detto «non
superata» un aggregato dice qualcosa di loro. È una regola per chi copia un
numero fuori dal terminale, e nessun controllo la può eseguire: la tiene il
titolare. `server/statistica.mjs` gliela ricorda a ogni statistica che legge gli
esiti, su stderr, con quante persone hanno detto un esito
(`personeConEsito()`); `SOGLIA_PERSONE` sta in `server/statistiche.mjs`. Va
nella procedura del titolare accanto a «le statistiche si lanciano con
`statistica.mjs`». E con il numero va sempre il tasso di risposta: nessun
risultato sugli esiti si legge senza sapere quanti hanno risposto (§3.7 del
progetto, punto 1).

**Tre scelte, con il loro perché.**

1. **Il segno non viaggia nell'export**, e nemmeno in `GET /v1/io`. Il file dei
   progressi è righe e punteggi, e si ricarica con `importa()` in qualunque
   account, anche in quello di un'altra persona: un segno nel file sarebbe o
   ignorato all'import, e allora non serve, o applicato, e allora chiunque
   cambierebbe con un editor di testo l'annotazione che il titolare tiene di una
   richiesta, e la porterebbe sull'account di un altro. L'opposizione riguarda
   il rapporto fra una persona e il titolare, non le risposte; la conferma che è
   stata accolta è la risposta alla sua mail. E il file resta quello di
   `esporta()`, byte per byte nella forma (R-ACC-18). Che la pagina mostri
   «sei fuori dalle statistiche dal …» sarebbe un campo in più in `/v1/io` e un
   testo dell'interfaccia: non è stato chiesto, ed è dell'autore.
2. **L'opposizione vale per l'account, non per la persona.** Un azzeramento e un
   cambio d'indirizzo la tengono; la cancellazione dell'account la porta via,
   perché non resta niente da contare. Chi cancella e si riscrive è un account
   nuovo, nei conteggi, e deve opporsi di nuovo: tenere l'elenco di chi si è
   opposto oltre la cancellazione vorrebbe dire conservare l'email di chi ha
   chiesto di cancellarla. **È un punto per il parere** (§15.4): se la risposta
   alla richiesta lo debba dire.
3. **Il controllo dei nomi è sul testo, e prende lo sbaglio, non la malizia.**
   Un alias fa uscire `chi`; una query scritta a mano in `sqlite3` sulla
   macchina, fuori dal repo, non la vede nessun controllo. Chi lancia una
   statistica è il titolare: il posto solo esiste perché una query scritta di
   fretta non conti chi ha chiesto di non essere contato, non per difendersi
   da lui. Nella procedura del titolare va scritto: **le statistiche si
   lanciano con `statistica.mjs`, mai con `sqlite3`**.

**Misurato, non dedotto: il rilascio di prima sul database di dopo** (§2.7,
regola 3). Il server di `v0.28.0`, estratto dal tag, su un database a schema 4
con un account segnato: parte, scrive nel log «schema del database 4, del
codice 3», la salute dice `{ codice: 3, database: 4 }`, e accesso, invio,
ricezione, export e registrazione funzionano; il segno resta dov'era. **Il suo
`ripristina.mjs` invece non conosce le opposizioni**: le conta fra le righe
illeggibili del file — «1 righe ILLEGGIBILI — guardale prima di riaprire» — e
lascia nei conteggi chi si era opposto dopo la copia. Per questo il server, a
ogni avvio, rilegge le opposizioni dal file e rimette il segno dove il database
non lo ha, annotandolo nel registro e nel log: dopo un ripristino fatto con il
rilascio di prima, al primo avvio del rilascio che sa contare il segno è di
nuovo al suo posto, prima che una statistica possa girare — `statistiche.mjs`
in `v0.28.0` non c'è. Lo stesso passo chiude il caso del processo caduto fra la
scrittura del file e quella del database.

### 15.3 Il registro, e gli indirizzi IP

L'ADR-003: una violazione si notifica entro 72 ore, e accorgersene richiede log.

Il `registro` tiene accessi riusciti e falliti, registrazioni,
reimpostazioni, cambi di password e d'indirizzo, azzeramenti, cancellazioni,
letture del titolare, e le mail rifiutate dal fornitore. **Nessun log di accesso
HTTP** con indirizzi o intestazioni. Mai password, gettoni o cookie, in nessun
log: c'è un test (R-ACC-16, §17).

**Deciso il 26 settembre 2026, su delega dell'autore: l'IP per 6 mesi, l'evento
per un anno.** Il riferimento è la raccomandazione della CNIL sulla
journalisation (delibera n. 2021-122 del 14 ottobre 2021): i log che tracciano
gli accessi a un sistema si conservano **fra sei mesi e un anno**. Qui si prende
il minimo per l'indirizzo, che è il dato più personale della riga, e il massimo
per l'evento senza indirizzo. Sei mesi e non trenta giorni, come diceva la prima
stesura, perché una violazione si scopre spesso tardi, e le 72 ore dell'art. 33
cominciano da quando te ne accorgi: trenta giorni di storia non bastano a capire
da quando qualcuno provava. Le letture del titolare stanno nello stesso registro,
per un anno: il provvedimento del Garante del 27 novembre 2008 sugli amministratori di
sistema chiede di conservarne gli accessi «non meno di sei mesi».

*(2 ottobre 2026, P-55: la riga c'è, ed è l'evento `lettura del titolare` del
§15.1. Nasce senza indirizzo IP, quindi dei due tempi le tocca solo il secondo:
il lavoro quotidiano la toglie dopo un anno, con gli altri eventi, senza una
regola sua. Non ha un vincolo sull'account, e resta — con il numero, senza
email — anche se l'account intanto si cancella. Un test lo tiene fermo: c'è a
364 giorni, non c'è a 366, e la cancellazione dell'account non la tocca.)*

`recupero-progetto.md` proponeva di non tenere affatto gli IP. Lì non c'erano
identità da proteggere da tentativi di accesso; qui ci sono, e senza IP un
attacco a molti account dallo stesso indirizzo non si vede.

L'informativa scrive i due numeri.

### 15.4 Gli adempimenti del titolare — l'ADR-003

La tabella «Il GDPR, per intero» dell'ADR-003 elenca obblighi che nessuna
sessione può assolvere al posto dell'autore. Qui c'è lo stato di ciascuno.
**I documenti che li assolvono non stanno nel repo**, perché portano i dati
personali del titolare (`strumenti/controlla.py`): li tiene l'autore, e qui si
scrive che cosa è fatto, quando e dove.

| Adempimento | Stato | Dove |
|---|---|---|
| **Accordo con Scaleway come responsabile** (art. 28) | **Fatto.** Il DPA di Scaleway, versione del 1° giugno 2024, dice di sé che *«forms an integral part of the contract»*: si accetta insieme alle condizioni generali, e non si firma a parte. Verificato nella console il 26 settembre 2026: fra i contratti dell'organizzazione `rottagiusta` c'è il «Data Processing Agreement» 10/2024. Il DPA copre l'avviso scritto al cliente in caso di violazione (art. 9), la cancellazione a fine contratto (art. 13) e i sub-responsabili con autorizzazione generale (art. 7). | Console Scaleway, Organization → Settings → Organization contracts. Una copia in PDF la scarica l'autore e la tiene accanto al registro |
| **Contatto del titolare**, che non sia un canale pubblico | **Dal 1° ottobre 2026 `privacy@rottagiusta.it` è una casella OVHcloud** (Zimbra Starter), e l'informativa lo dice; l'inoltro IONOS verso la casella personale del titolare, che c'era dal 26 settembre, è eliminato dal 2 ottobre (sotto, punto 2). La firma DKIM della casella è attiva dal 2 ottobre (sotto, punto 10). | `site/privacy.html` |
| **Registro dei trattamenti** (art. 30) | **Bozza del 26 settembre 2026**, con tre trattamenti: account e salvataggio, registro di sicurezza, richieste a privacy@. Descrive il prodotto deciso: va riletto il giorno in cui il server risponde ai visitatori. | Documento dell'autore, fuori dal repo |
| **Tenere i registri aggiornati** | **Un'attività programmata dal 26 settembre 2026**, «Registro privacy — Rotta Giusta», nell'app Claude dell'autore: due volte al giorno (8 e 20) legge la casella in **sola lettura** — le mail a privacy@, gli avvisi di sicurezza di Scaleway, IONOS e statichost.eu, e gli allarmi del server da `posta.` quando ci saranno —; apre le righe nel registro delle richieste (scadenza a un mese, art. 12.3) e in quello delle violazioni (T0 e scadenza a 72 ore), prepara per ogni possibile violazione una bozza della notifica al Garante e ricalcola le scadenze aperte. Non spedisce, non risponde e non notifica: la decisione resta dell'autore. Segnala anche quando un commit su questo documento o sugli ADR rende da rileggere il registro dei trattamenti. **Gira solo con l'app aperta**; alla prima apertura recupera i passaggi saltati. | La cartella «Rotta Giusta - titolare» in iCloud Drive, con un `LEGGIMI.md` |
| **Accorgersi di una violazione, e notificarla entro 72 ore** (art. 33) | **Procedura scritta** nella stessa cartella: le 72 ore partono da quando ce se ne accorge; la notifica si fa **solo** con la procedura telematica del Garante (`servizi.gpdp.it/databreach`, dal 1° luglio 2021: non per email né per PEC), e c'è una bozza che ricalca il modulo, sezioni A–O della versione V.2021-04, con già scritto quello che vale per ogni caso (titolare, responsabile, sistemi e regioni, misure in essere, categorie di dati); si documenta ogni violazione (art. 33.5), anche quelle non notificate. Gli allarmi del server sono **fatti** (P-11, `server/allarmi.mjs`), vedi sotto. | Bozza dell'autore; gli allarmi in `server/allarmi.mjs` |

**Gli allarmi — fatto il 26 settembre 2026 (P-11).** Il server guarda il
registro **ogni ora** e avvisa il titolare di quattro cose: almeno **100 accessi
falliti in 24 ore**, su tutti gli account, o una password disattivata dopo
cento tentativi (§6.5); **una copia con meno righe** della precedente senza
cancellazioni che lo spieghino, che `server/copia.mjs` ora scrive nel registro
del database vivo; **una mail rifiutata** dal fornitore; e **le 300 mail del
mese** raggiunte (§9.3). Scelte, con il loro perché:

- **Lo stato sta nel registro.** Ogni allarme è una riga `allarme`, e da quelle
  righe si sa che cosa è già stato detto: un riavvio non ripete un allarme e non
  ne perde uno. Gli accessi falliti si dicono al più una volta ogni 24 ore, gli
  eventi uno per uno una volta sola, le mail una volta al mese.
- **La mail al titolare dice che cosa e quanto, senza email e senza indirizzi
  IP.** La casella del titolare oggi è un inoltro verso Gmail (sotto), e il
  dettaglio sta nel registro, sulla macchina, dove si legge.
- **Dove va:** `RG_TITOLARE` nell'ambiente della macchina. Senza, l'allarme resta
  nel registro e nel log con la parola `ALLARME`, e il server lo dice all'avvio.
  *(1° ottobre 2026, P-15: `RG_TITOLARE=privacy@rottagiusta.it`, scelto
  dall'autore, in `/etc/rg/ambiente`; §2.8.)*
- **Una mail al titolare rifiutata non è un allarme**, ha un evento suo: se lo
  fosse, l'allarme per la mail rifiutata rifiuterebbe la sua mail a ogni giro.
  Resta il log.
- **La soglia di 100 — decisa dalla regia il 26 settembre 2026, su delega
  dell'autore.** Non è una norma: è il numero dello standard per un account solo
  (§6.5), preso qui per tutti gli account insieme. Resta 100, perché con pochi
  iscritti è già molto e la password disattivata di un account solo fa scattare
  l'allarme comunque. **Si rilegge dopo trenta giorni di esercizio**, sul
  registro vero: quanti fallimenti fa un giorno normale. È nella coda, dentro il
  traguardo (P-27), per non restare un'intenzione.
  **Il criterio della rilettura, deciso dall'autore il 17 ottobre 2026, prima
  di guardare i numeri:** la soglia **resta 100, salvo falsi allarmi
  documentati dovuti all'uso legittimo**. La rilettura, dal 2 novembre 2026,
  conta sulle **finestre mobili di 24 ore** che il controllo usa davvero
  (`server/allarmi.mjs`, `controlla()`), non sui giorni di calendario: sessanta
  fallimenti prima di mezzanotte e sessanta dopo fanno scattare l'allarme e
  lasciano sotto 100 tutti e due i giorni. **Un picco apre un'indagine, non alza
  la soglia**: un massimo osservato può essere un attacco, e una soglia ricavata
  da lui renderebbe il sistema meno sensibile proprio dopo l'episodio. Scartata
  la proposta della regia, «cinque volte il massimo», per questo motivo (parere
  di ChatGPT del 17 ottobre). Le righe delle prove del traguardo si escludono
  con criteri che si possano dire — l'evento, il motivo che le nomina —, senza
  cancellarle dal registro e senza scartare giornate intere. L'allarme della
  password disattivata resta indipendente dalla soglia.

**Deciso dall'autore il 1° ottobre 2026** — i punti che la bozza del registro
lasciava in sospeso. Sono nella privacy di `ui/main` (`ee4753a`), che resta
**bozza** finché le tre cose da fare qui sotto non sono fatte:

- **Il titolare si nomina nell'informativa, con nome e cognome**, persona
  fisica, e `privacy@` come recapito. **Nessun indirizzo postale**: l'autore è
  un privato senza partita IVA, e l'art. 13.1.a chiede «l'identità e i dati di
  contatto», che l'email può dare — da far confermare con il punto sotto. Il
  nome entra nel repo solo in `site/privacy.html`: il guardiano lo ammette lì e
  in nessun altro file (`strumenti/controlla.py`, `test_titolare`, `2a040fd`).
- **La base giuridica del registro di sicurezza: legittimo interesse** (art.
  6.1.f, considerando 49), con il diritto di opporsi detto nell'informativa.
  **Da far confermare** a chi può dare un parere, insieme a tre cose che lo
  stesso parere copre: il recapito senza indirizzo postale; `privacy@` su un
  Gmail personale, senza accordo art. 28; le statistiche,
  che l'informativa mette sotto l'esecuzione del contratto (6.1.b) ma
  somigliano più a un legittimo interesse; e il paragrafo su statichost.eu.
- ~~**`privacy@` resta un inoltro verso Gmail**~~ — **superato lo stesso giorno**: dopo il primo parere (punto 5) `privacy@` è una casella OVHcloud nell'UE, e l'informativa lo dice (`8120d4b`); l'inoltro IONOS è stato eliminato il 2 ottobre 2026. Il testo di prima, per la storia: le
  mail a `privacy@` possono essere trattate negli Stati Uniti, sulla decisione
  di adeguatezza del Data Privacy Framework (art. 45), a cui Google aderisce
  (`793ddc6`). La prima scelta era una casella nell'UE; misurata nel pannello
  IONOS il 1° ottobre 2026, costa 6 €/mese (Mail Business, una licenza, minimo
  un mese), e l'autore ha tenuto Gmail. Il trasferimento non è vietato: il GDPR
  chiede una base e che l'informativa lo dica (art. 13.1.f). **Resta un punto
  per il parere:** un Gmail personale non ha un accordo art. 28 con Google, che
  lo offre solo con Workspace. L'attività programmata che legge Gmail resta
  com'è. Se il confronto dei costi chiesto lo stesso giorno indica uno stack
  che comprende una casella UE, si riapre.
- **Le richieste evase si tengono due anni dalla chiusura**, per dimostrare come
  sono state trattate. Scritto nell'informativa.
- **Il DPA di statichost.eu si firma.** Misurato il 1° ottobre 2026 su
  `statichost.eu/dpa/`: è un modulo da stampare, compilare (nome, qualifica,
  firma, luogo e data) e mandare firmato a `eric@statichost.eu`, che rimanda la
  copia firmata da tutte e due le parti. Sub-responsabili: Hetzner (Germania) e
  BunnyWay (Slovenia), tutti nell'UE. L'informativa dice già «responsabile del
  trattamento con un accordo scritto»: **vero solo dopo la firma**.

**Il primo parere — 1° ottobre 2026.** Chiesto con un prompt su undici punti e
ottenuto da un modello, **non firmato**: non chiude il «da far confermare», ma ha
cambiato il testo. Gli esiti e le decisioni dell'autore dello stesso giorno:

| # | Punto | Esito | Deciso |
|---|---|---|---|
| 1 | Il GDPR si applica a un privato con un sito pubblico | regge (*Lindqvist*, *Ryneš*) | — |
| 2 | Titolare con nome ed email, senza indirizzo postale | regge | una **PEC** nell'informativa, quando l'autore la dà |
| 3 | Registro di sicurezza sul 6.1.f, IP 6 mesi, evento 1 anno | regge con correzioni | testo dell'opposizione corretto; serve una LIA di una pagina |
| 4 | Statistiche sotto il 6.1.b | **non regge** | 6.1.f con opposizione, e **un'esclusione dai conteggi sul server** |
| 5 | `privacy@` su un Gmail personale | trasferimento sì; **ruolo no**: Google è un responsabile senza art. 28 | **chiuso:** casella OVH Zimbra Starter, in esercizio dal 1° ottobre 2026 (sotto) |
| 6 | statichost.eu | responsabile; l'informativa è falsa finché il DPA non è firmato, e il sito lo usa dal 25 settembre | firmare subito; sub-responsabili nominati |
| 7 | Richieste evase, due anni | regge con correzioni | base scritta (6.1.c e 6.1.f) |
| 8 | Registro art. 30 | va tenuto | un quarto trattamento: l'erogazione del sito |
| 9 | Cookie tecnico senza banner | regge | «dura al massimo trenta giorni», non «di sessione» |
| 10 | Lettura in chiaro | regge con correzioni | lettura limitata a un problema chiesto o di sicurezza |
| 11 | Altro | due cose serie | **Google Fonts** nella vetrina; l'attività programmata che legge `privacy@` |

Verificati nel repo i fatti che il parere non aveva visto: `site/index.html`
carica Manrope da `fonts.googleapis.com` (vero: ogni visita alla vetrina manda
l'IP a Google); un accesso fallito con un'email che non esiste si registra
senza l'email, solo con l'IP (`server/conti.mjs`, il dubbio non regge); il
cookie ha `Max-Age` di trenta giorni; le copie verso `nl-ams` partono senza una
cifratura nostra. In testo, su `ui/main` (`7d90d7d`): le basi divise, l'art.
13.2.e, i 18 anni, la proroga dell'art. 12.3, e le **condizioni per l'account**
nell'avvertenza (`/avvertenza#condizioni`), su cui poggia il 6.1.b. Trovata
per traverso, e corretta: l'avvertenza diceva ancora che la composizione delle
20 domande «non è nel decreto».

**Da fare, prima del rilascio (P-27).** Dell'autore:

1. firmare e spedire il DPA di statichost.eu, **subito**: il trattamento c'è dal
   25 settembre, e tenere la copia firmata accanto al registro. **Firmato e
   spedito dall'autore**, detto alla regia il 2 ottobre 2026 (la data di
   spedizione non è scritta); **la copia controfirmata è attesa**. Deciso
   dall'autore lo stesso giorno: il rilascio non la aspetta, e l'informativa
   esce dicendo «con un accordo scritto» con la sola sua firma spedita. Quando
   la copia torna: accanto al registro, e questa riga si chiude;
2. ~~la casella di `privacy@` su OVH Zimbra Starter~~ — **in esercizio dal 1°
   ottobre 2026**, il resoconto in fondo al punto. **Verificata il 1° ottobre
   2026 sui contratti e le guide ufficiali OVHcloud:** si vende a privati
   (0,37 €/mese IVA inclusa, rinnovo automatico, recesso di 14 giorni); accetta
   un dominio registrato altrove, convalidato con un CNAME; il DPA art. 28 fa
   parte delle condizioni generali, senza firma a parte; IMAP e SMTP per Mail
   di Apple. **Non verificati:** il Paese delle caselle — la pagina dice «in
   Europa», la Francia è scritta solo per le migrazioni da MX Plan —, i
   sub-responsabili, la durata minima, i limiti d'invio. Le condizioni
   chiedono i due fattori sull'account OVHcloud. Poi, su IONOS: MX dell'apice a
   `mx0`…`mx4.mail.ovh.net` (priorità 1, 5, 50, 100, 200), l'SPF dell'apice
   **sostituito** con `v=spf1 include:mx.ovh.com ~all` (un solo record), i due
   CNAME del DKIM che il pannello Zimbra mostra; i record di `posta.` non si
   toccano, e l'inoltro IONOS smette di servire. La privacy nomina OVH e il
   Paese che l'assistenza conferma, o «Unione europea».
   **Ordinata il 1° ottobre 2026** (ordine OVHcloud 259758983, Zimbra Starter,
   «Utilizza il tuo dominio», senza impegno: 0,30 € + IVA al mese, lo stesso
   prezzo che con 12 mesi); alla sera era ancora «in convalida» da OVHcloud.
   L'ordine dei passi, perché nessuna mail vada persa: il dominio nel pannello
   Zimbra e il suo CNAME su IONOS; la casella `privacy@`, con la password
   dell'autore; i due CNAME del DKIM; **solo allora** MX e SPF dell'apice, e
   via l'inoltro. Due cose viste nel pannello, per dopo: il dominio a OVH
   costerebbe 6,99 € + IVA il primo anno e 8,99 € + IVA dopo, contro i 10 € +
   IVA di IONOS dal rinnovo di settembre 2027 (il primo anno IONOS è stato
   1,22 €); e la pagina d'ordine dice che la casella «è gratuita finché il
   dominio resta registrato in OVHcloud». **Deciso:** il dominio resta su
   IONOS fino al traguardo; il trasferimento si rivaluta prima del rinnovo,
   nell'estate 2027, verificando quella clausola. E il server resta su
   Scaleway: OVH VPS-1 a Varsavia costa 4,49 € + IVA senza impegno (3,81 € con
   12 mesi anticipati), cioè 8–18 € l'anno in meno, che non pagano il rifare
   P-15; è il ripiego se la STARDUST1-S mancasse.
   **Fatto, la sera stessa:** ordine convalidato; organizzazione «Rotta
   Giusta», dominio `rottagiusta.it` aggiunto come esterno e convalidato con il
   CNAME `ovh-zimbra-2w0pg9ds → ovh.com`; casella `privacy@` creata (nome
   visualizzato «Privacy Rotta Giusta», password dell'autore) — la prima
   creazione, fatta prima della convalida, non era partita, e si è rifatta.
   Su IONOS, con il sì dell'autore: i due CNAME del DKIM
   (`ovhmo-selector-1/2._domainkey`), l'SRV `_autodiscover._tcp 0 0 443
   zimbra1.mail.ovh.net`, i quattro MX che la diagnostica di Zimbra chiede —
   `mx0`…`mx3` con priorità 1, 5, 50, 100, non cinque come diceva la guida —
   e l'SPF `v=spf1 include:mx.ovh.com ~all`. Al primo MX esterno IONOS ha
   **disattivato in blocco** i record del suo servizio di posta: i due MX, il
   vecchio SPF, `autodiscover`, i DKIM `s1/s2-ionos` e il `_dmarc` verso
   `dmarc.ionos.it`. Verificato con `dig` sui quattro nameserver IONOS e su
   1.1.1.1 e 8.8.8.8; il sito e `api.` rispondono 200, i record di `posta.`
   sono intatti; una mail vera da Gmail è arrivata nella casella. La webmail di
   Zimbra Starter è `https://zimbra1.mail.ovh.net/`: `webmail.mail.ovh.net`,
   che il pannello indica, rifiuta l'indirizzo con «Please verify your email
   address». La privacy dice OVHcloud al posto di Gmail (`8120d4b`).
   **Fatte, con il sì dell'autore:** il DMARC sull'apice (`p=none`), il 1°
   ottobre; l'attività programmata riscritta per non leggere `privacy@`, il 1°
   ottobre; **l'inoltro IONOS eliminato il 2 ottobre 2026**, dalla regia,
   verificato nel pannello (nessun indirizzo resta) e sul DNS (MX e SPF ancora
   su OVH, sui quattro nameserver). Annotato: gli MX sono quattro, `mx0`…`mx3`,
   non i cinque fino a `mx4` scritti sopra — da confrontare con la guida OVH.
   **Confrontato il 2 ottobre 2026, e portati a cinque:** la guida OVHcloud
   «Configure an MX record» elenca `mx0`…`mx4` con priorità 1, 5, 50, 100 e
   200, «comuni a tutte le soluzioni», Zimbra compresa; la diagnostica di
   Zimbra dà «Configurazione OK» anche con quattro. `mx4.mail.ovh.net` risolve
   e risponde sulla porta 25. Aggiunto su IONOS dalla regia, con il sì
   dell'autore: `MX @ mx4.mail.ovh.net`, priorità 200, TTL un'ora; verificato
   con `dig` sui quattro nameserver IONOS e su 1.1.1.1 e 8.8.8.8, con SPF,
   DMARC e i record di `posta.` intatti. Con la casella nuova l'attività
   programmata non legge più le mail degli interessati: va decisa che cosa
   legge, perché un'attività che legge `privacy@` con un piano senza DPA
   ripete il problema del punto 5;
3. ~~la PEC, se si mette: l'indirizzo all'informativa~~ — **deciso dall'autore
   il 2 ottobre 2026: niente PEC**;
4. ~~le due LIA e la nota sulla DPIA~~ — **scritte il 2 ottobre 2026**, con
   la regia, nella cartella del titolare: `lia-registro-sicurezza.md`,
   `lia-statistiche.md`, `nota-dpia.md`, ognuna con i punti da far
   confermare;
5. ~~il registro dei trattamenti~~ — **riletto il 2 ottobre 2026** contro la privacy nuova: **cinque** trattamenti, non quattro — le statistiche hanno una base loro (6.1.f) oltre all'erogazione del sito chiesta dal parere —; il PDF del DPA di Scaleway accanto; la stesura del 26 settembre in «RottaGiusta Privacy» marcata superata;
6. ~~i due fattori sulla casella del titolare, su Scaleway e su IONOS~~ —
   **fatti, verificati nei tre pannelli il 1° ottobre 2026**: Gmail con la
   verifica in due passaggi (due passkey, richiesta sui dispositivi, codici di
   backup); Scaleway con una passkey abilitata come secondo fattore, dal 26
   settembre, e senza TOTP — un secondo metodo, TOTP o una passkey sul Mac,
   eviterebbe di dipendere dal solo telefono; IONOS con l'app Authenticator,
   attivata quel giorno. Resta il PDF del DPA di Scaleway, da scaricare e
   tenere accanto al registro;
7. ~~un parere firmato, se lo si vuole, prima di togliere «Bozza»~~ —
   **deciso dall'autore il 2 ottobre 2026: niente parere firmato, si
   pubblica** sul primo parere del 1° ottobre, non firmato. «Bozza» esce da
   `site/privacy.html` nel commit di rilascio, con la data del rilascio
   (P-27, passo 1). I punti «da far confermare» qui sopra restano non
   confermati da un professionista: è il prezzo che l'autore accetta.

Del codice:

8. ~~**l'esclusione dalle statistiche**~~ — **fatta il 1° ottobre 2026 (P-54)**,
   su `main`: il segno sull'account, `server/opposizione.mjs` con cui il
   titolare lo mette e lo toglie, `server/statistiche.mjs` come posto solo, e
   il controllo che è rosso se una query aggregata nasce fuori di lì (§15.2,
   R-ACC-67…70). **Arriva sulla macchina con il traguardo** (P-27): il server in
   esercizio è `v0.28.0`, che non ha né il segno né una statistica. Restano
   dell'autore, nella sua procedura fuori dal repo: il comando da lanciare
   quando arriva un'opposizione, e la regola che le statistiche si lanciano con
   `statistica.mjs` e non con `sqlite3`; e, per il parere, il punto 2 del
   §15.2 — l'opposizione vale per l'account, e chi si cancella e si riscrive
   deve chiederla di nuovo;
9. ~~**Manrope servito da `site/`**~~ — **fatto il 1° ottobre 2026**
   (`dbb27c4`, `6a44aee`): il file in `site/caratteri/` con la sua licenza OFL,
   la provenienza nel README, nessuna richiesta a un altro host misurata nel
   browser, e `test_nessuna_risorsa_di_terzi` che lo tiene fermo.

Trovato il 2 ottobre 2026, dell'autore:

10. **la firma DKIM di `privacy@` non è attiva.** Nella diagnostica di Zimbra
    del dominio, MX, SRV e SPF sono «Configurazione OK»; la scheda DKIM dice
    «La firma DKIM non è attiva e potrebbero quindi verificarsi problemi di
    consegna per alcune delle tue email», con il pulsante «Attivare la firma
    DKIM». Sul DNS i due CNAME `ovhmo-selector-1/2._domainkey` messi il 1°
    ottobre ci sono, ma le destinazioni
    (`…4951182.om.dkim.mail.ovh.net`, `…4951183…`) rispondono `NXDOMAIN`: le
    chiavi non sono mai state generate. Riguarda la posta **spedita da**
    `privacy@`, cioè le risposte agli interessati: senza firma, con il DMARC a
    `p=none`, passano per il solo SPF. Le mail del sito partono da `posta.`
    con il DKIM di Scaleway e non c'entrano. Si attiva dal pannello OVHcloud,
    e poi si riguarda che i CNAME siano quelli che il pannello chiede.
    **Attivata lo stesso giorno**, dalla regia con il sì dell'autore: premuto
    «Attivare la firma DKIM», il pannello ha risposto «La tua richiesta di
    attivazione è stata presa in carico», e un minuto dopo la scheda DKIM dice
    «Configurazione OK», con il pulsante diventato «Disattivare la firma DKIM».
    Sul DNS, da 1.1.1.1 e 8.8.8.8, le destinazioni dei due CNAME rispondono ora
    con una chiave `v=DKIM1; k=rsa`: i CNAME del 1° ottobre erano quelli giusti
    e non sono stati toccati. **Non provato:** una mail vera spedita da
    `privacy@` e guardata nel sorgente (`dkim=pass`); la spedisce l'autore
    dalla webmail, alla prima occasione.

Trovato dal controllo del 2 ottobre 2026, del codice:

11. ~~**lo strumento che annota le letture del titolare**~~ — **fatto il 2
    ottobre 2026 (P-55)**, su `main`. L'informativa diceva già «ogni lettura è
    annotata nel registro di sicurezza», e il §15.1 era ancora «Proposto»: ora
    c'è `server/leggi.mjs`, che legge e annota nella stessa transazione
    (§15.1, R-ACC-71…74). **Arriva sulla macchina con il traguardo** (P-27):
    il server in esercizio è `v0.28.0`, che non ce l'ha. Resta dell'autore,
    nella sua procedura fuori dal repo: gli account si leggono con `leggi.mjs`,
    mai con `sqlite3`; e, nel §20, se le letture debbano sopravvivere da sole
    al ripristino di una copia.

---

## 16. Dove vive il codice

`recupero-progetto.md` §8 vale: logica pura in un modulo testabile sotto
`node --test`, il trasporto e le schermate nella pagina. Qui cambiano i nomi e
arriva il server.

### 16.1 Il client

- **`validaRiga()` in `site/engine.js`**, con i suoi test in
  `tests/test_engine.mjs`. È del motore, e può entrare **subito**, prima di ogni
  schermata.
- **La contabilità della coda** — quali righe inviare, che cosa togliere dopo
  una risposta del server, il `409` della generazione — è logica pura e va nel
  motore anch'essa, non in `app.html`, per la ragione di sempre: in `app.html`
  nessun test arriva.
- Il trasporto (`fetch`), l'archivio per account e le schermate stanno in
  `app.html`, sul ramo `ui/*`, dentro una fetta del ridisegno.

*(26 settembre 2026, P-10: la contabilità della coda è nel motore.* Sei
funzioni pure — `nuovaCoda`, `accoda`, `lottoDaInviare`, `dopoInvio`,
`dopoRicezione`, `risolviConflitto` — su una coda che è un oggetto semplice,
`{ generazione, epocaDb, cursore, daInviare, scartate }`, da salvare accanto
all'archivio; nessuna modifica quello che riceve. L'epoca del database si
chiama `epocaDb`, perché `epoca(ts)` nel motore è un istante. Tre regole: una
riga esce dalla coda solo se il server la nomina, accolta, già presente o
arrivata in una ricezione; il cursore lo sposta solo la ricezione; una
generazione diversa non rimanda e non butta, e dice quante risposte non sono
salvate. Un'epoca cambiata azzera il cursore e rimette in coda tutto
l'archivio, tranne quello che la stessa risposta dice presente e le scartate.
Senza chiamanti nella pagina finché il client non c'è: dichiarate in
`docs/eccezioni-interfaccia.md`.)*
*(26 settembre 2026, P-28: il trasferimento.* Le sei funzioni non bastavano a
dire «salvate» per un insieme di righe portato nell'account — registrazione,
file, archivio di prima —: dall'assenza dalla coda non si sa se una riga è sul
server. Quattro funzioni in più — `nuovoTrasferimento`, `registraEsito`,
`riepilogoTrasferimento`, `nonInviabili` — tengono le conferme per nome, con
generazione ed epoca, e nominano le righe che non partono; `lottoDaInviare`
salta la riga che da sola supera il limite invece di fermare quelle dietro.
Il contratto e l'esempio d'uso sono nel §9.3 di `account-client-progetto.md`.)*
- Nessun modulo nuovo in `site/`, quindi nessuna voce nuova nel guscio.

### 16.2 Il server

**Proposto: in questo repo, in `server/`**, e non in un repo a parte: importa
`site/engine.js` con un percorso relativo, e la suite lo prova insieme al motore
che usa. Un repo separato avrebbe una copia di `engine.js`, cioè la seconda
implementazione che il §2.2 esiste per evitare.

Le tre cose che `prossime-sessioni.md` chiede prima della prima riga, e come:

1. **Il territorio.** `server/**` nel territorio `motore`, rivendicato da
   `main`. `territori.yaml` è delle regole: la modifica la fa Claude su `main`,
   nello stesso commit che crea la cartella.
2. **La quinta suite.** `tests/test_server.mjs`, sotto `node --test`: avvia il
   server nello stesso processo su un database temporaneo e lo interroga con
   `fetch`. Così i requisiti del server non sono «scoperti»: si eseguono.
3. **Il backup con il ripristino provato**, §2.5, dentro la stessa suite.

E in più: `strumenti/controlla.py` passa anche su `server/`, e impara a fallire
su una chiave dell'API di Scaleway scritta in un file. I segreti stanno nella
macchina, mai nel repo.

*(26 settembre 2026, P-03: fatti tutti e tre, più il guardiano. `server/**` è
nel territorio `motore`; `tests/test_server.mjs` avvia nello stesso processo un
server che risponde solo a `GET /v1/salute` — versione, schema, epoca — e passa
con Node 25.3 e con la 24.21.0 LTS della macchina, che con `node:sqlite` non
stampa nemmeno l'avviso; il database nasce con `PRAGMA user_version = 1`,
l'epoca e `secure_delete`. `controlla.py` riconosce una access key di Scaleway
dalla forma, e una secret key — che è un UUID, e un UUID da solo non è un
segreto — da quello che le sta accanto sulla riga. Delle tabelle del §3 ci sono
`account` e `riga`, più `impianto` per l'epoca e il cursore: le altre arrivano
con i pezzi che le usano, ed è una migrazione additiva.)*

*(26 settembre 2026, P-09: l'account. Lo schema passa a 2 con una migrazione
additiva — `sessione`, `gettone`, `registro`, e due colonne su `account` per il
limite dei tentativi —, e un database nuovo esegue le stesse migrazioni di uno
vecchio, così le strade sono una. Il server risponde alle rotte del §7.1 da
`registrazione` a `password/cambia`; restano per i pezzi dopo il cambio
d'indirizzo, il profilo, l'azzeramento e la cancellazione dal web, che toccano
le righe o la generazione. Il codice sta in cinque moduli: `password.mjs`
(Argon2id e le regole del §5.2), `limiti.mjs` (§6.5), `posta.mjs` (il fornitore
e i testi delle mail, §9.5), `conti.mjs` (l'account, senza HTTP) e `server.mjs`
(le rotte, i cookie, l'`Origin` e il CORS del §6.4 e §7.3). La manutenzione del
§14.3 e del §15.3 — account non confermati, sessioni e gettoni scaduti, IP del
registro dopo sei mesi, eventi dopo un anno — gira all'avvio e poi ogni giorno.
L'elenco del §5.2 è `server/password-comuni.txt`, generato da
`strumenti/password_comuni.py`, dichiarato nel README; il guardiano fallisce se
un file di `server/` che non è un modulo non ha nel README il suo percorso e la
sua impronta.)*

*(26 settembre 2026, P-10: le righe. `POST` e `GET /v1/righe`, `GET
/v1/esporta` e `POST /v1/azzera`, in un modulo nuovo, `server/righe.mjs`, più
l'azzeramento in `conti.mjs`. Nessuna migrazione: le tabelle del §3 che servono
alle righe c'erano dal P-03. Restano per il pezzo dopo il cambio d'indirizzo, il
profilo e `DELETE /v1/account`.)*

*(26 settembre 2026, P-11: le rotte sono tutte. Il cambio d'indirizzo con la
sua conferma, il profilo, la cancellazione e i due anni in `conti.mjs`; gli
allarmi in un modulo nuovo, `server/allarmi.mjs`, che il server chiama ogni
ora mentre il lavoro quotidiano resta quotidiano. Lo schema passa a 3 con la
tabella `segnali`, additiva. Tutte le tabelle del §3 ci sono.)*

*(1° ottobre 2026, P-54: le statistiche e chi si oppone. Lo schema passa a 4
con una colonna, `fuori_statistiche_dal`, additiva. Un modulo nuovo,
`server/statistiche.mjs`, è il posto solo da cui passa ogni conteggio, e due
strumenti della macchina lo usano: `server/statistica.mjs`, che lancia una
statistica in sola lettura, e `server/opposizione.mjs`, che mette e toglie il
segno. `opponi()`, `migra()` e `rileggiOpposizioni()` stanno in `db.mjs`.
Nessuna rotta nuova. §15.2.)*

*(2 ottobre 2026, P-55: le letture del titolare. Nessuna migrazione: il
`registro` c'è dallo schema 2. Un modulo nuovo, `server/letture.mjs`, con
`leggiAccount()`, che legge un account e lo annota nella stessa transazione, e
lo strumento della macchina che lo chiama, `server/leggi.mjs`.
`motivoPerIlRegistro()` sta in `db.mjs`, e la usa anche `opponi()`. Nessuna
rotta nuova. §15.1.)*

*(4 ottobre 2026, P-73: l'esito dell'esame. Lo schema passa a 5 con la tabella
`esito`, additiva. Un modulo nuovo, `server/esiti.mjs`, con `PUT` e `DELETE
/v1/esito` e le regole; in `db.mjs` `esitiDi()`, `scriviEsiti()`,
`togliEsiti()` e `rileggiRitiri()`, che il server chiama all'avvio accanto a
`rileggiOpposizioni()`. `GET /v1/io` porta `esiti` e `tipi_riga`, l'export
`esiti`; la quarta fonte in `statistiche.mjs`; `leggi.mjs` mostra gli esiti.
§3, §7.1, §14.4, §15.2.)*

### 16.3 In locale

`strumenti/serve.py` serve il sito come oggi; il server gira accanto su un'altra
porta dello stesso `localhost`. Le due porte sono lo stesso sito, quindi il
cookie viaggia come in produzione. **Da misurare:** che il prefisso `__Host-` e
`Secure` reggano su `http://localhost` nei tre browser — Chrome lo documenta, per
Safari non è detto.

---

## 17. I requisiti

Si aggiungono a R-ACC-01…06. **Cinque sono entrati nel §9.9 della specifica il
26 settembre 2026**, con le decisioni dell'autore e con `validaRiga()`:

| ID | Requisito | Controllo |
|---|---|---|
| R-ACC-07 | Una riga si accetta o si rifiuta con una regola sola, `validaRiga()`, e il rifiuto dice il motivo | `test_engine.mjs` — la metà del browser; la metà del server si aggiunge con `test_server.mjs` |
| R-ACC-08 | Le righe dei tag N/L/C, che nascono senza data, si importano | `test_engine.mjs` — l'import; che ritaggare non cancelli righe è della pagina, e resta scoperto |
| R-ACC-09 | Senza account la pagina non conserva niente nel browser, nemmeno le preferenze | scoperto — è la pagina |
| R-ACC-10 | Una password più corta di 15 caratteri è rifiutata, senza regole di composizione | scoperto — il server non c'è ancora |
| R-ACC-11 | Un account non confermato entro sette giorni si cancella con le sue righe, e la schermata dice la data dal primo momento | scoperto — il server non c'è ancora; il controllo andrà in `test_server.mjs`, la schermata resta della pagina |

**R-ACC-20 e R-ACC-24 sono entrati il 26 settembre 2026** (P-03), con i loro
test in `test_server.mjs`; di R-ACC-24 manca la metà del client, la contabilità
della coda nel motore.

**Con l'account (P-09, 26 settembre 2026) sono entrati R-ACC-16, 17, 21, 25 e
26**, e **R-ACC-10 e 11 hanno ora il loro controllo** in `test_server.mjs`, di
R-ACC-11 per la metà del server. Tre sono nuovi, nati scrivendo il codice, ed
entrati con lui: R-ACC-27, il limite dei cento tentativi deciso nel §6.5;
R-ACC-28, la password dimenticata che non dice chi è iscritto; R-ACC-29, i
gettoni monouso e a tempo del §9.1. Un requisito entra solo con il suo test, e
ognuno dei nove è stato provato al contrario — il codice rotto apposta, e il
test giusto rosso.

**Con le righe (P-10, 26 settembre 2026) sono entrati R-ACC-12, 13, 14, 15 e
18**, e R-ACC-24 ha ora anche la metà del client. Tre sono nuovi, nati scrivendo
il codice: R-ACC-31, il cursore che un invio non sposta; R-ACC-32, il `413` che
si legge; R-ACC-33, le pagine della ricezione che non perdono e non ripetono.

**Con il pezzo che chiude le rotte (P-11, 26 settembre 2026) sono entrati
R-ACC-19 e R-ACC-30**, e cinque nuovi: R-ACC-34, il cambio d'indirizzo;
R-ACC-35, il profilo con i punteggi dei Segnali; R-ACC-36, i due anni;
R-ACC-37, gli allarmi al titolare; R-ACC-38, il conto delle 300 mail. Il loro
testo sta nel §9.9 della specifica.

**Con l'esclusione dalle statistiche (P-54, 1° ottobre 2026) sono entrati
R-ACC-67…70**: chi si è opposto fuori da ogni conteggio; il segno messo e tolto
dal titolare, con il registro; il posto solo, con il controllo sulle query
aggregate; il segno che regge un ripristino. Il loro testo sta nel §9.9 della
specifica.

Gli altri sono **proposti** ed entrano nella specifica con il codice che li
controlla. Con il server nella suite, la maggior parte smette di essere
scoperta.

| ID | Requisito | Controllo proposto |
|---|---|---|
| R-ACC-12 | Una riga accolta torna dal server byte per byte com'era, campi sconosciuti compresi | `test_server.mjs` — entrato |
| R-ACC-13 | La risposta a un invio nomina gli `uid` accolti, già presenti e scartati, e il client toglie dalla coda solo i primi due | `test_engine.mjs` sulla contabilità della coda — entrato |
| R-ACC-14 | Una riga arrivata tardi con un `ts` vecchio compare nella ricezione successiva | `test_server.mjs` — entrato |
| R-ACC-15 | Dopo un azzeramento, un invio con la generazione vecchia è rifiutato e le sue righe non rientrano | `test_server.mjs` — entrato |
| R-ACC-16 | Nessuna password, gettone o cookie compare nel database in chiaro né nel registro | `test_server.mjs` |
| R-ACC-17 | L'accesso con un'email inesistente e con una password sbagliata danno la stessa risposta | `test_server.mjs` |
| R-ACC-18 | L'export dal server si ricarica con `importa()` e dà le stesse righe | `test_server.mjs` più `test_engine.mjs` — entrato |
| R-ACC-19 | Una cancellazione toglie tutte le righe dell'account, e un ripristino da una copia precedente non le riporta | `test_server.mjs` — entrato, e misura i byte del database e del WAL (§14.4) |
| R-ACC-20 | Una copia di sicurezza si ripristina e ha le stesse righe dell'originale | `test_server.mjs` |
| R-ACC-21 | Una mail che il fornitore non accetta produce un errore dichiarato, mai «ti abbiamo scritto» | `test_server.mjs`, con il fornitore finto che rifiuta |
| R-ACC-22 | All'uscita, righe non inviate fermano la cancellazione dell'archivio locale | scoperto — è la pagina |
| R-ACC-23 | Un archivio di prima degli account, in IndexedDB o in `pn.archivio`, produce l'avviso finché non è portato o scaricato | scoperto — è la pagina, e va provato su un browser con un archivio vero (è R-ACC-05 reso concreto) |
| R-ACC-24 | Dopo il ripristino di una copia, una riga accolta dopo la copia torna sul server dal dispositivo che la ha, e ogni altro dispositivo la riceve | `test_server.mjs` con `ripristina --prova`, più `test_engine.mjs` sull'epoca nella contabilità della coda (§2.7) — entrato |
| R-ACC-25 | Una password dell'elenco delle comuni, in qualunque combinazione di maiuscole, o uguale all'email o alla sua parte prima della `@`, è rifiutata, e il rifiuto dice perché; il file dell'elenco è quello che lo script rigenera dalla fonte dichiarata (§5.2) | `test_server.mjs` sul rifiuto; sul file, un controllo che ne confronti l'impronta con quella che lo script produce |
| R-ACC-26 | Una sessione vale 30 giorni dall'accesso e l'uso non la allunga: il trentunesimo giorno la stessa richiesta risponde `401` (§6.2) | `test_server.mjs`, con l'orologio del server passato dal test |
| R-ACC-27 | Al centesimo accesso fallito di fila la password si disattiva, anche attraverso un riavvio, finché non arriva una reimpostazione; un'email che non esiste riceve gli stessi codici (§6.5) | `test_server.mjs` — entrato |
| R-ACC-28 | La password dimenticata risponde allo stesso modo per un'email iscritta e una no (§5.3) | `test_server.mjs` — entrato |
| R-ACC-29 | Un gettone vale una volta sola e per il suo tempo, e uno nuovo dello stesso scopo annulla i precedenti (§9.1) | `test_server.mjs` — entrato |
| R-ACC-31 | Il cursore della ricezione lo sposta solo una ricezione: l'`ultima_seq` di un invio non lo tocca (§7.2) | `test_engine.mjs` — entrato |
| R-ACC-32 | Un invio oltre 2.000 righe o 2 MiB riceve un `413` che si legge, e niente entra (§7.2) | `test_server.mjs` — entrato |
| R-ACC-33 | La ricezione va a pagine di 5.000 righe, che insieme non perdono e non ripetono (§7.2) | `test_server.mjs` — entrato |

**L'esito dell'esame (P-73, 4 ottobre 2026).** R-ESITO-01 e R-ESITO-05…09 sono
proposti nel §9 di `docs/esito-esame-progetto.md`, e hanno il loro test in
`test_server.mjs`, con i nomi che quel §9 proponeva; li porta nel §9 della
specifica P-74, con R-ESITO-02…04, che sono della pagina. Di R-ESITO-08 il
server prova la sua metà — l'export porta gli esiti, e le righe del file,
caricate in un altro account, non ne portano —; che l'anteprima dell'import lo
dica è della pagina.

**Le scelte di preparazione (P-83, 15 ottobre 2026).** Quattro proposti, con il
loro test in `test_server.mjs`; li porta nel §9.9 della specifica chi tiene la
specifica, con la pagina che li consuma (P-81, P-82):

| ID | Requisito | Controllo proposto |
|---|---|---|
| R-ACC-78 | `abilitazione` e `conseguimento` sono facoltativi e nulli, ognuno uno dei suoi valori o `null`; assente non modifica, `null` azzera; un valore estraneo o un campo che il profilo non conosce è un `422` con il campo, e non lascia scritti gli altri; la descrizione li porta con `campi_profilo`; un azzeramento non li tocca | `test_server.mjs::profilo: abilitazione e conseguimento, facoltativi e nulli, assente non modifica, null azzera, e un valore estraneo e un 422 che non scrive niente` |
| R-ACC-79 | L'export porta le scelte, e un altro account che carica il file come la pagina — righe e punteggi — resta con le sue | `test_server.mjs::esporta: il file porta le scelte di preparazione, e un altro account che lo carica non le riceve` |
| R-ACC-80 | Una copia dello schema 5 si ripristina allo schema 6 con le scelte nulle, non inventate; una dello schema 6 le riporta; lo strumento del titolare le dice `null` su un database di prima | `test_server.mjs::ripristino: una copia dello schema 5 si porta allo schema 6, e le scelte dette dopo la copia si perdono, non si inventano` |
| R-ACC-81 | Il rilascio di prima sul database di dopo parte, non dichiara `campi_profilo`, butta le scelte con un `200` — la ragione della capability —, e cancellando un account le porta via anche dai byte | `test_server.mjs::profilo: il rilascio di prima sul database di dopo non dice campi_profilo, butta le scelte con un 200, e cancellando le porta via dai byte` |

R-ACC-19 e R-ACC-71 si estendono: la cancellazione cerca anche la scelta nei
byte, e la lettura del titolare mostra le scelte, in JSON e a schermo.

**Le raccolte spente (P-86, 18 ottobre 2026, §2.7-bis).** Cinque, entrati nel
§9.9 della specifica con il loro controllo: R-ACC-82, l'interruttore nel
codice e la salute che lo dice; R-ACC-83, esiti e previsioni spenti; R-ACC-84,
le scelte spente; R-ACC-85, lo spegnimento dopo l'accensione con i dati ancora
lì; R-ACC-86, l'import di un file con una riga d'avvio visto dalla pagina vera
(C-10:avvio). I test di P-72, P-73, P-78 e P-83 girano con le raccolte accese,
e tengono quello che il server fa quando lo saranno.

---

## 18. Che cosa diventa falso — le aggiunte

L'elenco di `site/` è in `docs/prossime-sessioni.md` §1, più completo di
`recupero-progetto.md` §9, e vale. Mancano i testi che un **server** — non un
account — rende falsi, e stanno fuori da `site/`:

| File | Che cosa dice | Territorio |
|---|---|---|
| `AGENTS.md`, «Comandi» | «Non c'è nessun servizio da riavviare, nessuna macchina remota, nessun database.» | regole |
| `AGENTS.md`, «Architettura» | «`site/` è l'unica cosa pubblicata» — resta vero per statichost.eu, ma `server/` gira altrove e va nominato | regole |
| `AGENTS.md` e `docs/specifica.md` §11 | l'elenco dei comandi di test, senza la quinta suite | regole, motore |
| `docs/specifica.md` §3 | il titolo, «non c'è un backend» — già in §2.5 della specifica fra le parti da riscrivere | motore |
| `README.md`, «Come funziona» e «Struttura del repo» | nessun backend; nessuna cartella `server/` | regole |

Come per il resto: **nella stessa versione in cui il server risponde ai
visitatori**, non prima.

*(30 settembre 2026, P-26: riscritti tutti, su `main`, e con loro `README.md`
all'inizio, la skill del progetto e le parti della specifica che il suo §2.5
elencava. `docs/filosofia.md` tiene la nota in testa finché il rilascio non c'è.
Dicono il vero dal giorno del rilascio: fino ad allora `main` non si pusha.)*

---

## 19. Che cosa non è misurato

Vale `recupero-progetto.md` §10, per la parte che riguarda ancora il prodotto
(nessuna prova su un dispositivo Apple). In più:

- ~~**Tutto ciò che è di Scaleway**, perché l'account non c'è ancora~~ —
  **misurato il 26 settembre 2026** (§2.6, §2.7, §9.4): il tempo di Argon2id su
  due macchine, i record DNS di `posta.`, l'assenza di tracciamento nelle
  impostazioni, il giro di aggiornamento e ritorno. ~~**Resta, e aspetta un passo
  dell'autore:**~~ — **misurato il 1° ottobre 2026, alla messa in esercizio
  (P-15, §2.8):**
  - ~~il sorgente di una mail vera~~ — letto: link non riscritti, nessun pixel,
    DKIM, SPF e DMARC che passano (§9.5);
  - ~~il certificato per `api.rottagiusta.it`~~ — Let's Encrypt, preso da Caddy
    con la sfida TLS-ALPN sulla 443;
  - ~~la copia verso `nl-ams`~~ — due copie arrivate con l'MD5 confermato, una
    scaricata e ripristinata; la chiave non legge e non cancella;
  - ~~il riavvio della macchina dopo un aggiornamento del kernel, e il gruppo di
    sicurezza~~ — 32,5 s, e tutto riparte da solo; il gruppo era tutto aperto,
    ora in entrata passano solo 22, 443 e ICMP.
  - **Resta:** ~~le regole `::/0` del gruppo di sicurezza provate da una rete
    IPv6~~ — **provate il 3 ottobre 2026**: la registrazione dell'autore è
    arrivata in IPv6 sulla 443 (§2.8, «Al traguardo»); la 22 in IPv6 non è
    provata —, e le istantanee del disco come ritorno indietro del sistema
    (§2.7).
- **Le regole di `validaRiga()` su archivi diversi da quello dell'autore.**
  Misurate su uno solo (§4.1): 2.341 righe su 2.341. Un archivio che ha
  attraversato versioni diverse, o importato da altrove, può avere forme che
  quello non ha; per questo il rifiuto dice il motivo invece di un numero.
- ~~**Il cookie fra `rottagiusta.it` e `api.rottagiusta.it` su Safari**, con la
  prevenzione del tracciamento attiva (§6.1). È Q-PROVE.~~ — **provato il 3
  ottobre 2026 su Safari 27.0.1, macOS 27.0.1**, dall'autore: accesso e due
  risposte date lì, che la pagina conta nella copia IndexedDB dell'account «più
  server» e che il server ha. Le impostazioni di Safari non sono state lette,
  quindi che la prevenzione del tracciamento fosse attiva è il predefinito, non
  una misura. **Resta:** iPhone, e la navigazione privata (R-ACC-59, Q-PROVE).
- **Il peso reale sul server**: i 347 byte a riga del §2.4 vengono da righe
  sintetiche.
- ~~**`crypto.argon2` nella versione di Node che girerà sulla macchina**~~ —
  misurato il 26 settembre 2026: c'è in Node 24.21.0 e 26.10.0 su Ubuntu
  26.04, e **non** c'è nella 22 che Ubuntu installa da sé (§2.6).

---

## 20. Aperto, con chi decide

| Questione | Decide | Proposta |
|---|---|---|
| ~~Le scelte di preparazione nel profilo~~ | — | **deciso dall'autore il 15 ottobre 2026** (A-5 del §11 di `docs/ridisegno-progetto.md`): due campi facoltativi e nulli nel profilo, `abilitazione` (`motore` o `vela`) e `conseguimento` (`prima` o `estensione_e12`), separati dalla data d'esame, in `GET /v1/io`, nella risposta del profilo e nell'export, con la capability `campi_profilo` dichiarata; valore estraneo `422` con il campo; migrazione additiva. Non sono un obiettivo prospettico né una fase: quelli aspettano P-76. **Fatti da P-83 il 15 ottobre 2026** (§7.1, §13.4, schema 6); l'informativa li nomina fra i dati del profilo con P-81 |
| Le statistiche vedono le scelte di preparazione? | l'autore | Oggi la fonte `iscritti` porta `data_esame` e non `abilitazione` né `conseguimento` (§15.2, P-83): nessuna statistica le chiede, e una query che le contasse fuori da `statistiche.mjs` è rossa. Metterle è una riga, ma è un uso nuovo di un dato personale e tocca l'informativa, che oggi dice statistiche sulle risposte. *Proposta della regia: no finché non c'è una domanda che le richieda; quel giorno si decide con la riga dell'informativa accanto* |
| L'export porta anche la data d'esame? | l'autore | Trovato da P-83: `GET /v1/esporta` porta `segPunti`, dal P-73 `esiti` e dal P-83 le due scelte, ma **non** `data_esame`, che sta nel profilo dalla v0.28.0 (§13). È fuori da D.3 e P-83 non l'ha cambiato. Il file è una portabilità (§13), e una data che non viaggia è una cosa in meno da ritrovare su un altro account; l'import non la caricherebbe comunque, come le scelte. *Proposta della regia: sì, nella prima sessione che tocca l'export, con un test come R-ACC-79* |
| ~~Le raccolte nuove prima della loro decisione~~ | — | **deciso dall'autore il 17 ottobre 2026** (§2.7-bis): spente sul server finché non si decidono — esiti e previsioni con P-75, le scelte di preparazione con P-81 —, con le scritture impedite e non soltanto taciute; quello che c'è resta accessibile, esportabile e cancellabile. La v0.31.0 esce così. **Fatto da P-86 il 18 ottobre 2026**: l'interruttore in `server/raccolte.mjs`, `GET /v1/salute` che lo dice (§2.7-bis) |
| ~~Il segnalibro (`_t: 'b'`) e il tag «Svista» (`S`), nuovi anche loro dopo la v0.30.0 (P-71), sono coperti da quello che l'informativa dice?~~ | — | **Deciso dall'autore il 18 ottobre 2026, e rivisto lo stesso giorno** (§2.7-bis): il segnalibro **resta acceso**, «perché non abbiamo iscritti» e per la strada più semplice; «Svista» acceso; la riga dell'informativa con P-81. Prima versione, sostituita: il segnalibro è una terza voce di `RACCOLTE`, spenta fino al rilascio di P-81; il tag «Svista» resta acceso; la riga dell'informativa di P-81 nomina le classificazioni degli errori e i segnalibri (§11.2 del progetto del client). Lo fa P-88. Il testo di prima: Letto il 18 ottobre 2026 (P-86): `site/privacy.html` nomina «le risposte ai quiz e agli esercizi legate all'account, i risultati delle attività e dei Segnali, la data d'esame». **Il tag «Svista»** è della stessa natura dei tag «Non lo sapevo», «Letto male» e «Calcolo» che il server tiene dalla v0.29.0 — una classificazione che chi studia mette su una sua risposta sbagliata —, e l'informativa non nomina nemmeno quelli: è coperto quanto loro, cioè dentro «le risposte» per chi le legge larghe, non per nome. **Il segnalibro** non è una risposta né un risultato: è un segno su un quesito, e l'informativa non dice niente che lo comprenda. Oggi nessuna pagina li scrive — la pagina di oggi ha i tag N/L/C e niente segnalibro —, ma il server li accoglie dalla v0.31.0, anche da un import, come la riga d'avvio prima di P-86. Non sono stati spenti: lo chiede il prompt di P-86. *Proposta: aggiungere all'informativa, con P-81 che li porta nella pagina, «i tag che metti sugli errori e i segnalibri sui quesiti», con la base del salvataggio (6.1.b); oppure spegnerli come le altre tre fino a quella riga, con una voce in più in `RACCOLTE`* |
| ~~Macchina con SQLite, o container con PostgreSQL gestito~~ | — | **deciso** su delega: macchina, SQLite, Node senza dipendenze (§2.2) |
| ~~Quale macchina~~ | — | **deciso dall'autore il 26 settembre 2026: STARDUST1-S a `pl-waw-2`**, 5,04 € al mese. Il prezzo che si accetta: i dati stanno a Varsavia (UE), e dopo un guasto la macchina potrebbe non essere ricreabile subito perché le scorte sono incerte. Le copie restano a `nl-ams` (§2.6). L'informativa dirà Polonia. **Si crea alla messa in esercizio, non prima** (dall'autore, il 26 settembre 2026): accesa da subito costerebbe 5,04 € al mese per settimane senza niente sopra, e andrebbe comunque tenuta aggiornata. Il prezzo che si accetta è di trovarla esaurita quel giorno; allora si sceglie fra la DEV1-S a `fr-par` e un'altra zona |
| ~~Gli adempimenti rimasti del titolare: indirizzo postale, base giuridica del registro di sicurezza, inoltro verso Gmail, conservazione delle richieste, DPA di statichost.eu, due fattori~~ | — | **decisi fra il 1° e il 2 ottobre 2026** (§15.4): nessun indirizzo postale e nessuna PEC, legittimo interesse, `privacy@` su OVHcloud, due anni, DPA firmato e spedito, due fattori fatti; niente parere firmato. Resta la copia controfirmata del DPA (§15.4, punto 1); la firma DKIM è attiva dal 2 ottobre (punto 10) |
| ~~Parametri di Argon2id~~ | — | **deciso su delega il 26 settembre 2026, dalla regia**: `m=65536, t=2, p=1`, la proposta di P-02, misurata sotto i 250 ms su tutte e due le macchine (§5.1). Con 1 GB di memoria sulla STARDUST, 64 MiB per verifica reggono i limiti di frequenza del §6.5; va rimisurato sulla macchina di produzione |
| ~~Il tetto delle 300 mail~~ | — | **deciso dall'autore il 26 settembre 2026: 300 al mese, per il momento.** Oltre non si blocca: si paga 0,25 € ogni 1.000, e il titolare riceve un avviso, non chi si registra un `503` (§9.3) |
| ~~Lunghezza minima della password~~ | — | **deciso**: 15, come NIST (§5.2) |
| ~~Elenco delle password comuni: quale, con che licenza~~ | — | **scelto da P-07 il 26 settembre 2026, sulla delega dell'autore a uno standard**: NIST SP 800-63B-4 §3.1.1.2 e appendice A. Fonte: i «ten million passwords» di Burnett (pubblico dominio) nel file da un milione di SecLists (MIT), tenute le 10.898 voci da almeno 15 caratteri, 192 KB, rigenerate da uno script con l'impronta della fonte (§5.2). R-ACC-25 |
| ~~Durata della sessione~~ | — | **scelto da P-07 il 26 settembre 2026, sulla delega dell'autore a uno standard**: NIST SP 800-63B-4 §2.1.3, livello AAL1 — **30 giorni dall'accesso**, l'uso non la allunga, nessuna scadenza per inattività. Sostituisce la proposta di 60 giorni senza uso e un anno al massimo (§6.2). R-ACC-26 |
| ~~Il limite dei tentativi falliti (§6.5)~~ | — | **deciso dalla regia il 26 settembre 2026, dentro la delega dell'autore a uno standard**: è un obbligo dello stesso NIST SP 800-63B-4 scelto per la password (§3.2.2). Al centesimo fallimento consecutivo la password si disattiva fino a una reimpostazione per email; le attese che raddoppiano restano (§6.5) |
| ~~Account non confermato: quanto vive~~ | — | **deciso**: sette giorni, funzionante — Mastodon 7, Discourse 14, nessuno standard (§9.6) |
| ~~Preferenze dell'interfaccia senza account~~ | — | **deciso**: non si conservano nemmeno quelle (§13.3) |
| ~~IP nel registro di sicurezza~~ | — | **deciso** su delega: 6 mesi l'IP, un anno l'evento, dalla CNIL (§15.3) |
| ~~Il riavvio della macchina dopo un aggiornamento del kernel~~ | — | **deciso dall'autore il 1° ottobre 2026: sì, alle 03:30 UTC.** `unattended-upgrades` con `Automatic-Reboot` e `Automatic-Reboot-Time "03:30"`, in `/etc/apt/apt.conf.d/52rg-riavvio` (da `strumenti/macchina/`). Costa circa 32 s di servizio fermo, misurati, e il server riparte da solo (§2.8) |
| Statistiche mostrate a chi studia | l'autore, in un documento suo | fuori da qui (§15.2) |
| L'opposizione alle statistiche vale per l'account: chi si cancella e si riscrive deve chiederla di nuovo | l'autore, con il parere | tenerla così, e dirlo nella risposta a chi si oppone: l'alternativa è conservare l'email di chi ha chiesto di cancellarla (§15.2, scelta 2) |
| La pagina mostra a chi si è opposto che è fuori dalle statistiche | l'autore | no, per ora: la conferma è la risposta alla sua mail; servirebbero un campo in `GET /v1/io` e un testo dell'interfaccia (§15.2, scelta 1) |
| Le letture del titolare annotate dopo una copia si perdono con un ripristino, come ogni evento del registro (§15.1, misurato da P-55) | l'autore | tenerla così: dopo un ripristino il titolare rilancia `leggi.mjs` per le letture di quella finestra, al più dodici ore, con un motivo che lo dica. L'alternativa è scriverle anche nel file delle cancellazioni e farle rileggere al ripristino, come le opposizioni: più meccanismo, e il `ripristina.mjs` di `v0.28.0` le direbbe illeggibili |
| Nella procedura del titolare, fuori dal repo: gli account si leggono con `server/leggi.mjs`, mai con `sqlite3` | l'autore | scriverla accanto a quella delle statistiche (§15.1, punto 1): è la sola cosa che tiene vera «ogni lettura è annotata» sulla macchina |
| ~~Gli errori dell'esito si chiedono; l'azzeramento non tocca l'esito; la soglia di 20 persone~~ | — | **decisi dall'autore il 4 ottobre 2026** (`esito-esame-progetto.md` §11, punti 4, 7 e 11), realizzati da P-73 (§7.1, §14.1, §15.2) |
| Nella procedura del titolare, fuori dal repo: un conteggio sugli esiti di meno di 20 persone non esce dalla macchina, e con ogni numero va il tasso di risposta | l'autore | scriverla accanto alle altre due (§15.2, «La soglia delle venti persone»): `statistica.mjs` la ricorda, ma non la può far rispettare |
| Un esito scritto o corretto dopo una copia si perde con un ripristino (§14.4) | l'autore | tenerla così, come per le letture del titolare: dodici ore al più, e un esito nuovo la pagina lo richiede da sé. L'alternativa è scriverli nel file come i ritiri, cioè il valore dell'esito fuori dal database, in un file che le copie non governano |
| ~~Cosa chiede l'onboarding oltre alla data~~ | — | **deciso dall'autore il 1° ottobre 2026**: solo la data, facoltativa; Q-ONBOARD è fra le chiuse del §10 della specifica |
| ~~Chiudere il difetto dei tag che resta (§4.2)~~ | — | **chiuso** da P-01 il 26 settembre (merge `6e07525`): i tag nascono con la data, ritaggare aggiunge |
| ~~La registrazione dice chi è iscritto (§5.3)~~ | — | **deciso dall'autore il 26 settembre 2026**: si dice apertamente, «Questa email è già registrata», con `409` e senza mail; accesso e password dimenticata restano come sono (§5.3). Il server lo fa con P-11 |

---

## Registro

- **25 settembre 2026 — prima stesura.** Dall'ADR-003 e dall'ADR-004, sulle
  sezioni 5, 8, 9 e 10 di `recupero-progetto.md`, senza l'account Scaleway.
  Cinque misure l'hanno orientata: l'HSTS con `includeSubDomains` sul dominio,
  che rende `api.` HTTPS dal primo giorno; il record SPF unico della posta
  IONOS, che non si può affiancare e porta al sottodominio `posta.`; Argon2id
  presente in Node 25.3 e a 27 ms con i parametri OWASP; 347 byte a riga in
  SQLite; e **le righe dei tag N/L/C, che non hanno `ts` e che ogni import
  scarta** — misurato con `fondiArchivio()`: una risposta e il suo tag danno
  una riga nuova e una scartata. Insieme al tag che ritaggando si cancella, è
  l'unico punto in cui l'archivio non è append-only, ed è il primo che l'unione
  per `uid` avrebbe tradito.
- **26 settembre 2026 — `validaRiga()` e le decisioni dell'autore.**
  `validaRiga()` è nel motore, con quattro test scritti prima e rossi finché la
  funzione non c'era; provati al contrario cinque volte. Le regole sono state
  misurate sull'archivio vero prima di fissarle: 135 date con la `Z` hanno
  allargato «con offset», e alla fine 2.341 righe su 2.341 accettate. L'import
  accetta ora i tag senza data. Decisi dall'autore i 15 caratteri e le
  preferenze che senza account non restano; decisi su sua delega la macchina
  con SQLite e i tempi del registro, sei mesi l'IP e un anno l'evento, sulla
  CNIL. Il link di conferma passa da 48 a 24 ore, il numero di NIST. Per
  l'account non confermato non c'è uno standard: sette giorni come Mastodon,
  in attesa della conferma dell'autore *(confermati poche ore dopo: vedi la
  voce successiva)*. I requisiti proposti sono rinumerati da R-ACC-11, perché
  quattro sono entrati nella specifica *(da R-ACC-12 dopo la conferma: vedi la
  voce successiva)*.
- **26 settembre 2026 — l'account non confermato.** L'autore conferma i sette
  giorni. Entra R-ACC-11 nella specifica, e i requisiti proposti scalano di
  uno: da R-ACC-12 a R-ACC-23. Il §20 non ha più decisioni dell'autore aperte
  fuori da Q-ONBOARD e dalle statistiche mostrate a chi studia.
- **26 settembre 2026 — le misure su Scaleway, e come si aggiorna (P-02).**
  Due macchine di prova, DEV1-S a Parigi e STARDUST1-S a Varsavia, poi
  cancellate. Argon2id a 37 e 35 ms con i parametri OWASP, e la proposta di
  alzarli a 64 MiB (§5.1). Una misura ha smentito il §2.2: in `fr-par` la
  macchina più piccola costa 11,15 € al mese, sopra il tetto di 10 € dato
  dall'autore, e quella che ci starebbe è esaurita — la scelta è tornata a lui
  (§20). Node viene dal pacchetto ufficiale, LTS: quello di Ubuntu non ha
  Argon2, e la 25 del Mac è senza supporto. `posta.` registrato in
  Transactional Email, con quattro record che non toccano l'apice e che mette
  l'autore; il tetto delle 300 mail non è un tetto. Il bucket delle copie c'è,
  con la scadenza a 30 giorni. Il §2.7 è nuovo: aggiornare e tornare indietro,
  provati sulla macchina con due tag veri, 1,5 e 1,1 secondi, 105 ms di
  servizio muto. E ripristinare una copia ha due trappole trovate pensando a chi
  è collegato: il cursore che torna indietro — misurato, la riga nuova prende
  `seq` 1001 e un client a 1050 non la vede mai — e il registro delle
  cancellazioni che sta dentro il database ripristinato. R-ACC-24.
- **26 settembre 2026 — le decisioni dopo P-02.** Dall'autore, nella sessione di
  regia: sì all'epoca del database e al file delle cancellazioni (§2.7), la
  STARDUST1-S a Varsavia, 300 mail al mese per il momento. Su sua delega, la
  regia ha preso i parametri di Argon2id proposti da P-02. Per la durata della
  sessione e l'elenco delle password comuni l'autore ha chiesto uno standard:
  li sceglie P-07.
- **26 settembre 2026 — i tre prerequisiti del server (P-03).** `server/` nel
  territorio `motore`, la quinta suite con un server che risponde alla salute,
  e la copia con il ripristino provato: epoca, file delle cancellazioni e
  numero dello schema, esercitati da `ripristina --prova`. Tre cose trovate
  scrivendolo, nel §2.7: l'`id` che si riusa dopo un ripristino, l'azzeramento
  da non rifare quando la copia lo contiene già, e il cursore da un contatore.
  R-ACC-20 e R-ACC-24 entrano nella specifica.

- **26 settembre 2026 — i due standard (P-07).** Per l'elenco delle password
  comuni e la durata della sessione l'autore aveva chiesto uno standard: per
  tutte e due è **NIST SP 800-63B-4**, lo stesso dei 15 caratteri. La sessione
  vale **30 giorni dall'accesso**, il massimo che lo standard indica per AAL1 —
  il livello di una password da sola —, senza rinnovo e senza scadenza per
  inattività; sostituisce i 60 giorni rinnovabili e l'anno della proposta. Per
  l'elenco lo standard dice di tenere solo le voci lunghe quanto il minimo, e la
  misura gli dà ragione: del milione di password più frequenti della raccolta di
  Burnett, in pubblico dominio e presa dal file di SecLists (MIT), ne restano
  10.898, 192 KB. Scartate Pwned Passwords, che esiste solo come impronte e non
  si filtra per lunghezza, e l'elenco del NCSC, la cui fonte risponde `404`. Il
  cookie, lo schema della sessione e i requisiti seguono (R-ACC-25, R-ACC-26).
  Trovata una contraddizione con una proposta, non con una decisione: il «mai un
  blocco» del §6.5 contro il limite di 100 tentativi dello standard, aperta nel
  §20.

- **26 settembre 2026 — i passi a mano dell'autore (P-08).** I quattro record
  di `posta.` sono su IONOS: verificati con `dig`, il DKIM identico a quello
  della console, e il dominio «Verified» su Scaleway (§9.4). La stessa misura ha
  corretto il §9.4: sull'apice non c'era nessuna casella, quindi l'SPF unico
  proteggeva una posta che non esisteva; `posta.` resta comunque la scelta
  giusta. La chiave SSH delle prove di P-02 non c'è più, né su Scaleway né sul
  Mac (§2.6). Il nuovo §15.4 dà lo stato degli adempimenti dell'ADR-003: il DPA
  di Scaleway è già parte del contratto, verificato nella console; il contatto
  del titolare è `privacy@rottagiusta.it`, provato; il registro dei trattamenti
  e la procedura per le violazioni sono una bozza dell'autore, fuori dal repo.
  Sei punti restano aperti, e ognuno ha l'autore come decidente. La STARDUST1-S
  si crea alla messa in esercizio (§20).
- **26 settembre 2026 — il limite dei tentativi.** La regia ha chiuso la riga
  del §20 aperta da P-07: l'autore aveva affidato la password a uno standard, e
  il limite di 100 tentativi è un obbligo di quello stesso standard. Il «mai un
  blocco» del §6.5 resta vero nel senso che conta — il proprietario rientra
  sempre con la reimpostazione — e cade nella lettera.
- **26 settembre 2026 — il server, pezzo 1: l'account (P-09).** Registrazione,
  accesso, sessione di trenta giorni, verifica dell'email, password dimenticata,
  nuova e cambiata, con Argon2id ai parametri del §20 e l'elenco delle password
  comuni generato dalla fonte. Nove requisiti con il loro test, fra cui tre nuovi
  (R-ACC-27…29), e ogni test provato al contrario su diciotto rotture: una è
  passata verde — il conto dei fallimenti tenuto solo in memoria — e il test ora
  riavvia il server a metà (§6.5). Trovato: la registrazione dice chi è iscritto,
  per il codice di risposta; il §5.3 lo dice, e la scelta è dell'autore (§20).
  Restano per i pezzi dopo le rotte che toccano le righe o la generazione, gli
  allarmi al titolare e il client.
- **26 settembre 2026 — «email già registrata».** L'autore ha chiuso la riga
  del §20 aperta da P-09: la registrazione dice apertamente se un'email è
  iscritta. §5.3 e §7.1 riscritti, R-ACC-30 proposto; il server cambia con
  P-11.
- **26 settembre 2026 — le righe (P-10).** Il §7.2 e la metà del client del
  §16.1: `POST` e `GET /v1/righe`, `GET /v1/esporta`, `POST /v1/azzera`, e la
  contabilità della coda nel motore. Sette scelte che la tabella non diceva,
  scritte sotto il §7.2; la più importante è che l'`ultima_seq` di un invio non
  è un cursore. Una trovata misurando: il `413` anticipato chiudeva la
  connessione, e il client riceveva `ECONNRESET` invece di un errore da leggere.
  Una trovata rompendo il codice apposta: il test del ripristino con due
  dispositivi non prendeva un client che scopriva l'epoca nuova solo in uno dei
  due modi, inviando o ricevendo; ora i dispositivi sono tre.
- **26 settembre 2026 — il pezzo che chiude le rotte (P-11).** «Email già
  registrata» con `409` (§5.3), il cambio d'indirizzo con la sua conferma e
  l'avviso al vecchio, il profilo con la data d'esame e i punteggi dei Segnali
  nell'export (§13), `DELETE /v1/account` e i due anni (§14), gli allarmi al
  titolare letti dal registro e il conto delle 300 mail (§15.4, §9.3). Due
  cose trovate: **l'ordine dei controlli della registrazione è il freno** che
  resta contro chi vuole sapere chi è iscritto (§5.3); e, misurando, **una
  cancellazione non cancellava davvero** — l'email e le risposte restavano nei
  frame vecchi del WAL anche dopo un checkpoint normale (§14.4). Sette
  requisiti con il loro test, ventisei rotture, ognuna rossa nel suo.
- **26 settembre 2026 — la soglia degli allarmi.** La regia, su delega
  dell'autore, tiene 100 accessi falliti in 24 ore e la fa rileggere dopo trenta
  giorni di esercizio.
- **1° ottobre 2026 — in esercizio (P-15).** Nuovo §2.8: la STARDUST1-S a
  `pl-waw-2`, `api.rottagiusta.it` in HTTPS dietro Caddy, il server da
  `v0.28.0`, le copie due volte al giorno verso `nl-ams` con una chiave che
  scrive e basta, e le misure che il §19 lasciava a questo giorno. Trovati: il
  gruppo di sicurezza tutto aperto, e il server di `v0.28.0` che, lanciato dal
  collegamento del §2.7, usciva con 0 senza partire. Una decisione nuova per
  l'autore nel §20: il riavvio automatico dopo un kernel di sicurezza.
- **1° ottobre 2026 — l'esclusione dalle statistiche (P-54).** Il punto 8 del
  §15.4: schema 4 con `fuori_statistiche_dal`, `opponi()` e lo strumento del
  titolare, `server/statistiche.mjs` come posto solo con le sue tre fonti, e un
  controllo rosso se una query aggregata nasce fuori di lì (§15.2). Due cose
  trovate, tutte e due sul ripristino: **una copia di prima rimetterebbe nei
  conteggi chi si è opposto dopo**, quindi il segno va anche nel file delle
  cancellazioni, e una copia di prima dello schema 4 si migra prima di
  rileggerlo; e, misurato con il codice del tag, **il `ripristina.mjs` di
  `v0.28.0` non conosce quelle voci**, le dice illeggibili e perde il segno —
  per questo il server lo rilegge dal file a ogni avvio. Il rilascio di prima
  gira sul database di dopo: misurato. Quattro requisiti con il loro test,
  quarantatré rotture, tutte rosse; una era passata verde.
- **2 ottobre 2026 — le letture del titolare (P-55).** Il §15.1 passa da
  «Proposto» a quello che c'è: `server/leggi.mjs` e `leggiAccount()` in
  `server/letture.mjs`, che legge un account con le funzioni del motore e lo
  annota nel registro nella stessa transazione, la riga per prima. Nessuna
  migrazione. Il §15.3 dice quanto vive la riga: un anno, senza IP, oltre la
  cancellazione dell'account. Tre cose trovate: **il controllo delle
  statistiche non vede la lettura di un account**, per costruzione, e serve un
  elenco suo di chi legge le righe (R-ACC-74); **un ripristino perde le letture
  annotate dopo la copia**, misurato, ed è nel §20 per l'autore; e
  **`opposizione.mjs` su un file vuoto ne faceva un database** e rispondeva
  «nessun account», corretto con il suo test. Quattro requisiti, quaranta
  rotture, tutte rosse; una era passata verde per una coincidenza di date, e
  il test che non la vedeva è stato corretto.
- **15 ottobre 2026 — le scelte di preparazione (P-83).** Il punto D.3 del
  §10.1 di `docs/ridisegno-progetto.md`, con A-5: schema 6 con `abilitazione` e
  `conseguimento`, facoltativi e nulli, nella descrizione con `campi_profilo`,
  nella risposta del profilo e nell'export (§7.1, §13.4). Il profilo smette di
  ignorare un campo che non conosce: è un `422` con il suo nome. Misurato con il
  codice del tag: `v0.30.0` sul database dello schema 6 parte, non dichiara
  `campi_profilo`, butta le scelte con un `200`, e cancellando un account le
  porta via dai byte. Una copia dello schema 5 si ripristina con le scelte
  nulle. Quattro requisiti proposti (§17), diciotto rotture, tutte rosse.
- **17 ottobre 2026 — le raccolte spente e la soglia degli allarmi.**
  L'autore ha deciso, dopo un parere di ChatGPT: le tre raccolte nuove dalla
  v0.30.0 — previsioni, esiti, scelte di preparazione — restano spente sul
  server, con le scritture impedite, finché non si decide ciascuna (§2.7-bis,
  §20); e la rilettura della soglia dal 2 novembre ha il suo criterio scritto
  prima: resta 100 salvo falsi allarmi documentati, sulle finestre mobili del
  controllo (§15.4).
- **18 ottobre 2026 — i segnalibri, terza raccolta spenta.** Dal resoconto di
  P-86 l'autore ha deciso: il segnalibro spento sul server fino al rilascio di
  P-81, il tag «Svista» acceso, e la riga dell'informativa di P-81 che nomina
  classificazioni e segnalibri (§2.7-bis, §20). E dal fermo di P-81 la regia ha
  corretto il banco del §2.7-bis: le raccolte si accendono per parte, non per
  pagina. Tutte e due con P-88.
- **18 ottobre 2026 — i segnalibri restano accesi.** Rivista dall'autore la
  decisione di poche ore prima: «ancora non abbiamo iscritti», e la strada più
  semplice. Il segnalibro non è spento sul server; la riga dell'informativa
  arriva con P-81 (§2.7-bis, §20). Il banco per parte resta, con P-88.
- **18 ottobre 2026 — la v0.31.0 in esercizio.** `rg-aggiorna v0.31.0
  6a61436…` dalla regia, con il sì dell'autore: copia di prima
  `aggiorna-20261018T133127Z.db` con `integrity_check` ok, schema portato da 4
  a 6, «raccolte accese: nessuna»; `GET /v1/salute` dice 0.31.0, schema 6/6, la
  stessa epoca e le raccolte spente. `/var/lib/rg/precedente` dice `v0.30.0`.
- **20 ottobre 2026 — la v0.32.0 in esercizio.** `rg-aggiorna v0.32.0
  e281865…` dalla regia, con il sì dell'autore: copia di prima
  `aggiorna-20261020T173549Z.db` con `integrity_check` ok, schema 6 invariato,
  «raccolte accese: scelte_di_preparazione»; `GET /v1/salute` dice 0.32.0,
  schema 6/6, la stessa epoca e le sole scelte di preparazione accese. Esiti e
  previsioni restano spenti fino a P-75 (§2.7-bis). `/var/lib/rg/precedente`
  dice `v0.31.0`.
- **24 ottobre 2026 — la v0.34.0 in esercizio.** `rg-aggiorna v0.34.0
  1af43f6…` dalla regia, su richiesta dell'autore, con `rg-aggiorna` e
  `rg-torna` uguali a quelli del repo (SHA-256): copia di prima
  `aggiorna-20261024T072711Z.db` con `integrity_check` ok, 2 righe, 1 account,
  schema 6 invariato, «raccolte accese: scelte_di_preparazione»;
  `GET /v1/salute` dice 0.34.0, schema 6/6, la stessa epoca. Il server non
  cambia dalla v0.33.0. `/var/lib/rg/precedente` dice `v0.33.0`.
- **28 ottobre 2026 — la v0.35.0 in esercizio.** `rg-aggiorna v0.35.0
  8583aaf…` dalla regia, con il sì dell'autore e con `rg-aggiorna` e
  `rg-torna` uguali a quelli del repo (SHA-256). Copia di prima
  `aggiorna-20261028T184906Z.db` con `integrity_check` ok, 2 righe, 1 account,
  schema 6 invariato. `GET /v1/salute` dice 0.35.0, schema 6/6, la stessa
  epoca. Il server non cambia dalla v0.33.0. `/var/lib/rg/precedente` dice
  `v0.34.0`.
- **6 dicembre 2026 — la v0.36.0 in esercizio.** `rg-aggiorna v0.36.0
  a8182f2…` dalla regia, con il sì dell'autore e con `rg-aggiorna` e
  `rg-torna` uguali a quelli del repo (SHA-256). Copia di prima
  `aggiorna-20261206T210823Z.db` con `integrity_check` ok, 235 righe,
  2 account, schema 6 invariato. `GET /v1/salute` dice 0.36.0, schema 6/6, la
  stessa epoca, le sole scelte di preparazione accese. Il codice del server non
  cambia dalla v0.33.0; cambia `engine.js`, che importa.
  `/var/lib/rg/precedente` dice `v0.35.1` (la v0.35.1 era andata in esercizio
  il 29 ottobre, annotata solo nel CHANGELOG).
- **12 dicembre 2026 — la v0.37.0 in esercizio.** `rg-aggiorna v0.37.0
  40caf9b…` dalla regia, con il sì dell'autore e con `rg-aggiorna` e
  `rg-torna` uguali a quelli del repo (SHA-256). Copia di prima
  `aggiorna-20261212T204649Z.db` con `integrity_check` ok, 235 righe,
  2 account, schema 6 invariato. `GET /v1/salute` dice 0.37.0, schema 6/6, la
  stessa epoca, le sole scelte di preparazione accese. Il codice del server non
  cambia dalla v0.33.0; cambia `engine.js`, che importa, con il modo `'scelta'`
  della bozza del Carteggio. `/var/lib/rg/precedente` dice `v0.36.0`.
