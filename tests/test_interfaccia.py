#!/usr/bin/env python3
"""La struttura dell'interfaccia: che cosa esiste, e come ci si arriva.

Perche' esiste. Il 9 settembre 2026, durante il ridisegno della navigazione, la
schermata «Che tecnica serve?» ha perso il suo unico ingresso: la vista era
ancora nel file, la sua logica pure, e nessun elemento della pagina la apriva
piu'. Nello stesso ridisegno `E.peggiori()` e' rimasta senza chiamanti. Nessuna
delle due cose ha fatto fallire un test, perche' non esisteva da nessuna parte
un elenco di che cosa deve esistere e di come ci si arriva.

Questi controlli sono quell'elenco, in forma eseguibile. Sono la traduzione dei
requisiti R-NAV-* di `docs/specifica.md`, §9.4.

**Che cosa NON fanno.** Non decidono la struttura della navigazione: quante
voci abbia la barra e come si chiamino e' la questione Q-NAV, che decide
l'autore (specifica, §10). Un test che fissasse la composizione della barra
prenderebbe quella decisione al posto suo. Qui si controllano gli invarianti che
valgono con quattro destinazioni, con sette e con qualunque altra scelta.

    python3 tests/test_interfaccia.py
"""

import html
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
from regime_pagina import (regime_della_pagina, canonico as _canonico, e_porta, senza_commenti,  # noqa: E402
                           cartella_del_sito, VISTE_PORTE, VISTE_DEL_RIDISEGNO, ALIAS_PORTE)

RADICE = Path(__file__).resolve().parent.parent
# RG_SITO=<cartella> (P-84) fa leggere e servire quella cartella al posto di
# site/, tutta: canonico, porta, manifest, pagine legali, dati, figure — qui, nel
# banco del client in Chrome (che eredita la variabile, tests/sito.mjs) e nei
# banchi sotto Node. Serve a P-81, che costruisce il ridisegno in una copia e
# deve avere il verde prima di sostituire. RG_PAGINA resta com'e'; le due
# insieme, una cartella che non c'e' o senza index.html sono un rosso detto
# (fermati_se_il_sito_manca(), la prima cosa di main()). La riga finale dice
# che si e' misurata una copia, e quale.
SITE, SITO, ERRORE_SITO = cartella_del_sito(RADICE)

fatti = 0
falliti = []


def check(nome, cond, extra=''):
    global fatti
    fatti += 1
    if not cond:
        falliti.append(nome + (' — ' + (extra if isinstance(extra, str) else repr(extra)) if extra else ''))


# RG_PAGINA=<file> fa girare la suite su una copia del documento di studio al
# posto di quello di site/ (P-51): serve a misurare una bozza — quella di un
# altro worktree, o una copia con una modifica — senza toccare la pagina vera,
# anche nel browser, perche' il banco del client prende la pagina da qui. Il
# resto del sito resta quello del repo. La riga finale lo dice, verde o rossa:
# un verde su una copia non e' un verde di main. La copia sta per il canonico,
# `index.html`.
PAGINA = os.environ.get('RG_PAGINA')

# ── Il regime della pagina di studio: uno solo, dal 12 dicembre 2026 (P-118) ──
#
# Il documento di studio e' `site/index.html`, un documento solo con le cinque
# sezioni del menu nuovo — Home · Esame · Allenati · Carteggio · Statistiche —,
# e `site/app.html` e' la porta di compatibilita'. Il regime si **legge** dalla
# pagina, con la lezione di P-51 — da due dichiarazioni insieme,
# `navigazioneSito()` e `VISTE_RIDISEGNO`, mai dal nome di un pulsante —, e la
# regola sta in tests/regime_pagina.py, che anche test_dati.py importa.
#
# I regimi sono stati due due volte, e due volte uno solo. Dal 15 al 20 ottobre
# (P-80) accanto al ridisegno c'era la pagina di prima, che P-89 ha tolto alla
# merge di P-81. Dal 7 dicembre (P-113, B-4a) accanto al menu nuovo c'era il
# ridisegno di ottobre, a quattro sezioni, perche' `main` restasse verde mentre
# il menu nuovo si realizzava; P-116 (B-5a) e' fuso con `5aad4e3`, e con P-118
# quel ramo non c'e' piu'. La pagina di v0.36.0, l'ultimo rilascio del
# ridisegno, e' rossa, e il rosso dice perche'; le pagine di riferimento del
# ridisegno sono uscite, con le loro rotture portate su quelle del menu nuovo
# (CHANGELOG, P-118). Le porte dei quiz e della carta sono un'altra cosa: la
# pagina vera ha ancora quelle di ieri fino a B-5b, e i loro controlli restano.
_CANONICO = None


def canonico():
    """{nome, testo, regime, motivo, copia} del documento di studio, letto una volta."""
    global _CANONICO
    if _CANONICO is None:
        _CANONICO = _canonico(SITE, PAGINA)
    return _CANONICO


def pagina():
    """Il testo del documento di studio: index.html, o la copia di RG_PAGINA."""
    return canonico()['testo']


def regime():
    return canonico()['regime']


def nome_canonico():
    return canonico()['nome']


def pagine_del_sito():
    """[(nome, testo)] delle due pagine che portano testo e stile: il canonico per primo, poi la porta."""
    return [('index.html', pagina()), ('app.html', leggi('app.html'))]


def leggi(p):
    return (SITE / p).read_text(encoding='utf-8')


# --- il censimento, che e' anche la documentazione -----------------------------
#
# Aggiungere una schermata significa aggiungere una riga qui. E' voluto: e' il
# punto in cui qualcuno deve dire ad alta voce che cosa sta aggiungendo, e con
# quale ingresso.

# Le cinque sezioni del menu nuovo (porte-progetto §2.1, §7.1), le stesse che la
# statica di tests/ridisegno.mjs pretende (P-113): esattamente queste, e nessuna
# vista di ieri lasciata vuota per tenere verde un censimento. Le preparazioni,
# gli ambienti e i pannelli sono superfici interne. Fino a P-118 accanto c'era il
# censimento delle quattro sezioni del ridisegno, con #v-progressi; fino a P-89
# quello delle sette viste di app.html.
VISTE_CENSITE = {
    'v-home': 'la Home',
    'v-esame': 'Esame: la simulazione del quiz base',
    'v-allenati': 'Allenati: le porte dei quiz e i Segnali',
    'v-carteggio': 'il Carteggio',
    'v-statistiche': 'le Statistiche',
}


def viste_attese():
    """Il censimento delle sezioni del menu nuovo."""
    return VISTE_CENSITE


# Viste che si aprono per una via diversa da un `data-v`. Ogni riga porta il
# perche': una vista senza porta e senza eccezione dichiarata e' codice morto
# che sembra vivo.
PORTE_FUORI_DAL_DOM = {}

# I quiz hanno le due porte di Allenati dal B-5b (P-119, docs/porte-progetto.md
# §4): li tiene il banco di tests/quiz_porte.mjs (sezione 5-bis). Fino ad allora
# c'erano le cinque intenzioni dell'area 2, con MODI e selezioneQuiz(), tenute da
# tests/quiz_intenzioni.mjs e dalla sua pagina di riferimento: sono usciti con la
# loro porta, e le loro sedici rotture sono contate nel CHANGELOG (P-119).

# Il ciclo dei quiz ha un regime solo, dal 30 settembre 2026 (P-37): quello
# dell'area 3 (docs/area-3-progetto.md). Riepilogo, anteprima e avvio della
# riprova passano da tre funzioni di raccordo, e il §10.1 di quel progetto chiede
# che il controllo le **esegua** — riepilogo → anteprima → avvio, con i dati che
# cambiano fra un clic e l'altro — invece di cercare un nome o un pulsante.
#
# Fino a P-37 i regimi erano due, con il meccanismo dei quiz: accanto a questo
# c'era quello della pagina di prima di P-19, riconosciuto da `fine()` e
# `rivediQuiz()` senza il raccordo, perche' `main` restasse verde nel passaggio.
# P-19 e' fuso dal 26 settembre 2026, e con P-37 quel ramo non c'e' piu': una
# pagina senza il raccordo — misurata su quella di `4129dfc^1`, che passava con
# 3 verifiche e zero rossi — e' rossa, e il rosso nomina la funzione che manca.
BANCO_CICLO = RADICE / 'tests' / 'ciclo_quiz.mjs'
RIFERIMENTO_CICLO = RADICE / 'tests' / 'pagina-ciclo-quiz.html'

# La mappa di Progressi ha un regime solo, dal 30 settembre 2026 (P-47).
#
# Fino a P-23 erano due, con il meccanismo dei quiz e del ciclo: la diagnosi a
# due tabelle ordinate per «Punti persi», da `E.diagnosi()`, con la lista «Cosa
# studiare adesso» da `E.consigli()`; e la mappa per tema di Q-DUE
# (docs/area-5-progetto.md), da `E.quadro()` e `E.dovePesa()` attraverso tre
# funzioni di raccordo che il §10.1 di quel progetto chiede di **eseguire** —
# righe, frase e selezioni contro il motore vero, con i dati che cambiano fra
# un clic e l'altro — invece di cercare un nome o un pulsante.
#
# P-23 ha portato la mappa nella pagina vera. Da qui il banco gira su ogni
# pagina come su una pagina con la mappa: una pagina senza il raccordo e' rossa
# — quella di prima di P-23 lo e', provato —, e anche una che tiene la diagnosi
# di prima accanto alla mappa, perche' sarebbero due classifiche.
BANCO_MAPPA = RADICE / 'tests' / 'mappa_progressi.mjs'
# Dal B-5b (P-119) la pagina di riferimento e' quella delle due porte: la mappa
# di prima, tests/pagina-mappa-progressi.html, e' uscita con le porte di ieri, e
# le sue trentatre' rotture valgono tutte su questa (CHANGELOG, P-119).
RIFERIMENTO_MAPPA = RADICE / 'tests' / 'pagina-mappa-progressi-porte.html'

# Il Carteggio ha un regime solo, dal 1° ottobre 2026 (P-50): quello dell'area 4
# (docs/area-4-progetto.md). Preparazione, avvio, conclusione, riconoscimento e
# riepilogo passano da cinque funzioni di raccordo, e il §10.1 di quel progetto
# (D-04) chiede che il controllo le **esegua** con le banche vere e i dati che
# cambiano fra un clic e l'altro, invece di cercare un nome o un pulsante.
#
# Fino a P-50 i regimi erano due, con il meccanismo dei quiz, del ciclo e della
# mappa: accanto a questo c'era quello della pagina di prima di P-21, che
# componeva la prova con la sua `componiProva()`, scriveva le righe con
# `salvaCart()` e `correggiTec()` e rileggeva con `dipingiCorrezione()` e
# `rivediCarteggio()`. P-21 e' fuso dal 30 settembre 2026, e con P-50 quel ramo
# non c'e' piu': una pagina senza il raccordo — misurata su quella di
# `1bb916a^1`, che passava con 8 verifiche e zero rossi — e' rossa, e il rosso
# nomina la funzione che manca. Con il ramo sono usciti anche il riconoscimento
# del regime (`riconosci_carteggio()`, P-51) e l'innesto del raccordo che lo
# provava: con un regime solo non c'e' niente da riconoscere.
BANCO_CARTEGGIO = RADICE / 'tests' / 'ciclo_carteggio.mjs'
# Dal B-5b (P-119) la pagina di riferimento e' quella delle due porte della carta:
# tests/pagina-ciclo-carteggio.html, con il giro delle tecniche e il tappeto di
# ieri, e' uscita con loro; delle sue trentanove rotture trentotto valgono qui, e
# «il tappeto a cinque esercizi» e' uscita, perche' il tappeto non ha piu' un
# ramo suo: il numero di Scegli tu sulla carta lo tiene «Scegli tu apre sempre
# quattro esercizi» di ROTTURE_CARTEGGIO_PORTE.
RIFERIMENTO_CARTEGGIO = RADICE / 'tests' / 'pagina-ciclo-carteggio-porte.html'

# Export del motore che la pagina non chiama, e non e' un difetto. Ogni riga ha
# il motivo e, dove serve, la condizione alla quale sparisce.


# ── Che cosa la pagina consuma dal motore ─────────────────────────────────────
#
# Il gemello del controllo sugli orfani, dall'altro lato. Quello prende una
# funzione esportata che nessuno chiama; questo prende una funzione **che la
# pagina chiamava e non chiama piu'**.
#
# Esiste per un caso vero: nella merge della nuova Rotta — 468 righe in
# `app.html` — `E.peggiori()` e' uscita dal prodotto senza che nessuno lo
# decidesse, e l'ha trovata il controllo sugli orfani **dopo** la fusione.
# Questo la prenderebbe prima, e nominandola.
#
# Togliere una chiamata e' legittimo: si toglie anche di qui, e il commit dice
# perche'. Quello che non e' legittimo e' che sparisca in silenzio.
#
# ── Le eccezioni dichiarate stanno FUORI da qui ───────────────────────────────
#
# I controlli sono in questo file, che e' territorio `motore`; le eccezioni
# stanno in `docs/eccezioni-interfaccia.md`, che e' neutro. Non e' pignoleria:
# a togliere un'eccezione e' chi corregge il difetto, e chi corregge
# l'interfaccia lavora su `ui/*`, dove `tests/` gli e' precluso. Tenendole qui,
# una correzione lascerebbe la suite rossa e nessuno potrebbe chiuderla.
FONT_MINIMO = 11
ALT_GENERICI = {'figura', 'immagine', 'image', 'foto', 'grafico', 'icona', 'logo'}
ECCEZIONI = RADICE / 'docs' / 'eccezioni-interfaccia.md'


def tabella(titolo, colonne):
    """Le righe di una tabella markdown sotto un titolo, come tuple."""
    if not ECCEZIONI.exists():
        return None
    testo = ECCEZIONI.read_text(encoding='utf-8')
    m = re.search(r'^##\s+' + re.escape(titolo) + r'\s*$(.*?)(?=^## |\Z)',
                  testo, re.M | re.S)
    if not m:
        return None
    out = []
    # Le prime due righe di una tabella markdown sono intestazione e separatore:
    # si saltano per posizione, non per contenuto. Riconoscerle dal nome della
    # prima colonna vuol dire che una tabella nuova, con un'intestazione diversa,
    # si porta dentro la propria intestazione come se fosse un dato.
    for n, r in enumerate(re.findall(r'^\|(.+)\|\s*$', m.group(1), re.M)):
        if n < 2:
            continue
        celle = [c.strip().strip('`') for c in r.split('|')]
        if len(celle) != colonne:
            continue
        out.append(tuple(celle))
    return out


# --- 1. il censimento e' completo -----------------------------------------------

# P-94: il contratto viene da qui, mai dalla pagina sotto misura.
# P-97 (volto, giro A, decisioni 1–8 del §12 di docs/volto-progetto.md): la
# scala della Regata. Corpi 12, 14, 16, 20, 24, 32, e 44 e 56 solo per ruolo —
# 56 nel titolo della Home al computer, 44 in «Come funziona» al computer e nei
# numeri dell'esame (un blocco di sole cifre) sopra i 900 px; spazi con 64; pesi
# con 800 solo per i titoli da 24 px in su e per i numeri; interlinea 1,05 per
# i titoli da 44 e 56; i colori della Regata, e i ruoli «segno» (l'arancio delle
# boe e l'arancio scuro della rotta) e «terra». Fino a P-97 la scala era quella
# del giro 2: 12, 14, 16, 19, 24, 30 e 40 per l'h1 della Home sopra 900 px.
SOGLIA_VOLTO = {'larghezza': 1200, 'altezza': 680}
SCALA_CSS = {
    'corpi': [12, 14, 16, 20, 24, 32],
    'ruoli': [
        {'corpo': 56, 'selettore': '#v-home h1', 'larghezza': 1200, 'altezza': 680, 'perche': 'il titolo della Home al computer'},
        {'corpo': 44, 'selettore': '#v-home h2', 'testo': 'Come funziona', 'larghezza': 1200, 'altezza': 680, 'perche': '«Come funziona» al computer'},
        {'corpo': 44, 'cifre': True, 'larghezza': 901, 'altezza': 0, 'perche': 'i numeri dell\'esame, un blocco di sole cifre'},
    ],
    'spazi': [4, 8, 12, 16, 24, 32, 48, 64], 'pesi': [400, 600, 700, 800], 'pesoForte': 800, 'forteDa': 24,
    'testo': 1.45, 'titoli': 1.2, 'titoliGrandi': 1.05, 'grandiDa': 44, 'larghezza': 480,
    'colori': {'--acc': '#0a4f6e', '--ko': '#b3261e', '--warn': '#765000', '--ok': '#12663a',
               '--boa': '#ff6a1a', '--rotta': '#b23f00', '--terra': '#f2e6cf'},
    'soglia': SOGLIA_VOLTO,
}
CORPI_RUOLO = sorted({r['corpo'] for r in SCALA_CSS['ruoli']})
NOMI_SCALA = {
    'corpi': 'i corpi scritti negli stili appartengono alla scala',
    'spazi': 'gli spazi scritti negli stili appartengono alla scala',
    'pesi': 'i pesi scritti negli stili appartengono alla scala',
    'token': 'in :root i token dichiarano il contratto della scala e dei colori',
}


def stili_scala(testo, script=True):
    """CSS dei fogli, attributi HTML e letterali JS, anche template multilinea.
    Non esegue JavaScript. I valori costruiti concatenando variabili vengono
    misurati da T-13; le assegnazioni letterali .style e setProperty sono qui.
    """
    from html.parser import HTMLParser

    class Stili(HTMLParser):
        def __init__(self):
            super().__init__(convert_charrefs=True)
            self.dentro = None
            self.css, self.js = [], []

        def handle_starttag(self, tag, attrs):
            self.dentro = tag if tag in ('style', 'script') else self.dentro
            for k, v in attrs:
                if k == 'style':
                    self.css.append(('style=', v or ''))

        def handle_endtag(self, tag):
            if tag == self.dentro:
                self.dentro = None

        def handle_data(self, data):
            if self.dentro == 'style':
                self.css.append(('<style>', data))
            elif self.dentro == 'script':
                self.js.append(data)

    p = Stili()
    p.feed(testo)
    if script:
        for js in p.js:
            # I letterali contengono anche HTML con style= e CSS in cssText.
            for m in re.finditer(r"(['\"`])((?:\\.|(?!\1)[\s\S])*?)\1", js):
                p.css.append(('script', html.unescape(m[2]).replace('\\"', '"').replace("\\'", "'")))
            prop = r'(fontSize|fontWeight|margin(?:[A-Z][a-z]*)*|padding(?:[A-Z][a-z]*)*|gap|rowGap|columnGap)'
            for m in re.finditer(r'\.style\.' + prop + r'\s*=\s*([\'"`])([^\'"`]+)\2', js):
                nome = re.sub(r'[A-Z]', lambda x: '-' + x[0].lower(), m[1])
                p.css.append(('script', nome + ':' + m[3] + ';'))
            for m in re.finditer(r'\.style\[\s*[\'"]([\w-]+)[\'"]\s*\]\s*=\s*[\'"`]([^\'"`]+)[\'"`]', js):
                nome = re.sub(r'[A-Z]', lambda x: '-' + x[0].lower(), m[1])
                p.css.append(('script', nome + ':' + m[2] + ';'))
            for m in re.finditer(r'\.style\.setProperty\(\s*[\'"]([^\'"]+)[\'"]\s*,\s*[\'"`]([^\'"`]+)[\'"`]', js):
                p.css.append(('script', m[1] + ':' + m[2] + ';'))
    return p.css


def verifiche_scala_css(testo, eccezioni=(), script=True, token=True):
    errori = {k: [] for k in NOMI_SCALA}
    font = {'--t-' + str(x) for x in SCALA_CSS['corpi'] + CORPI_RUOLO}
    spazio = {'--s-' + str(x) for x in SCALA_CSS['spazi']}
    pesi = {'--w-' + str(x) for x in SCALA_CSS['pesi']}
    eccezioni = {(p, re.sub(r'\s+', '', v)) for p, v in eccezioni}
    dichiarazioni = r'(?<![\w-])(font-size|font-weight|margin(?:-[a-z-]+)?|padding(?:-[a-z-]+)?|(?:row-|column-)?gap)\s*:\s*([^;{}<>"\']+)'
    for origine, css in stili_scala(testo, script):
        css = re.sub(r'/\*[\s\S]*?\*/', '', css)
        css = re.sub(r'@font-face\s*\{[^}]*\}', '', css)  # descrittore del file, non peso del testo
        for m in re.finditer(dichiarazioni, css, re.I):
            prop, valore = m[1].lower(), re.sub(r'!important\s*$', '', m[2].strip(), flags=re.I).strip()
            parte = 'corpi' if prop == 'font-size' else 'pesi' if prop == 'font-weight' else 'spazi'
            if (prop, re.sub(r'\s+', '', valore)) in eccezioni:
                continue
            ammessi = font if parte == 'corpi' else pesi if parte == 'pesi' else spazio
            residuo = valore
            for v in re.findall(r'var\(\s*(--[\w-]+)\s*\)', valore):
                if v in ammessi:
                    residuo = re.sub(r'var\(\s*' + re.escape(v) + r'\s*\)', '0', residuo)
            # calc di soli token, zero e operatori: nessun numero letterale.
            if residuo.startswith('calc('):
                valido = bool(re.fullmatch(r'calc\([0\s()+*/.\-]+\)', residuo))
            else:
                validi = SCALA_CSS[parte] + (CORPI_RUOLO if parte == 'corpi' else [])
                valido = True
                for v in residuo.split():
                    if v in ('0', '0px', 'auto', 'inherit'):
                        continue
                    n = re.fullmatch(r'(\d+(?:\.\d+)?)(px)?', v)
                    if not n or float(n[1]) not in validi or (parte != 'pesi' and not n[2]):
                        valido = False
            if not valido:
                errori[parte].append('%s %s:%s' % (origine, prop, valore))
    if token:
        roots = re.findall(r':root\s*\{([^}]+)\}', '\n'.join(c for o, c in stili_scala(testo) if o == '<style>'))
        if len(roots) != 1:
            errori['token'].append('%d blocchi :root invece di uno' % len(roots))
        attesi = {**{'--t-' + str(x): str(x) + 'px' for x in SCALA_CSS['corpi'] + CORPI_RUOLO},
                  **{'--s-' + str(x): str(x) + 'px' for x in SCALA_CSS['spazi']},
                  **{'--w-' + str(x): str(x) for x in SCALA_CSS['pesi']},
                  '--lh-testo': '1.45', '--lh-titoli': '1.2', '--lh-titoli-grandi': '1.05',
                  '--testo-max': str(SCALA_CSS['larghezza']) + 'px', **SCALA_CSS['colori']}
        for k, v in attesi.items():
            valori = re.findall(re.escape(k) + r'\s*:\s*([^;}]+)', ';'.join(roots))
            letto = valori[0].strip().lower() if len(valori) == 1 else None
            # I colori possono mantenere gli alias gia' presenti, ma il valore
            # risolto deve essere quello del controllo, non scelto dalla pagina.
            for _ in range(8):
                alias = re.fullmatch(r'var\((--[\w-]+)\)', letto or '')
                if not alias:
                    break
                vs = re.findall(re.escape(alias[1]) + r'\s*:\s*([^;}]+)', ';'.join(roots))
                letto = vs[0].strip().lower() if len(vs) == 1 else None
            if len(valori) != 1 or letto != v:
                errori['token'].append('%s atteso %s, letto %s' % (k, v, valori))
    return [{'gruppo': 'scala-css', 'nome': NOMI_SCALA[k], 'ok': not xs, 'extra': '; '.join(xs[:24])} for k, xs in errori.items()]


def test_scala_css():
    """R-RIF-23/25/26: fogli, attributi e script; contratto indipendente."""
    righe = tabella('Valori fuori scala', 3) or []
    check('scala CSS: le eccezioni geometriche hanno un motivo', len(righe) >= 2 and all(m.strip() for _, _, m in righe))
    eccezioni = [(p.strip('` '), v.strip('` ')) for p, v, _ in righe]
    vs = verifiche_scala_css(pagina(), eccezioni)
    dichiarate = [(p, x) for p, x in difetti_dichiarati() if p == 'scala-css']
    for p, nome in dichiarate:
        check('scala CSS: la dichiarazione nomina una verifica eseguita', nome in NOMI_SCALA.values(), nome)
    for v in vs:
        dichiarata = ('scala-css', v['nome']) in dichiarate
        check('scala CSS: ' + v['nome'], not v['ok'] if dichiarata else v['ok'],
              'difetto chiuso: togli la dichiarazione' if dichiarata else v['extra'])
    rif = RIFERIMENTO_CLIENT.read_text(encoding='utf-8')
    for v in verifiche_scala_css(rif, eccezioni):
        check('scala CSS del riferimento: ' + v['nome'], v['ok'], v['extra'])
    for vecchio, nuovo in [('--t-16:16px', '--t-16:13px'), ('--s-8:8px', '--s-8:10px'), ('--acc:#0a4f6e', '--acc:#076f99'),
                           ('--t-20:20px', '--t-19:19px'), ('--boa:#ff6a1a', '--boa:#ff0000')]:
        check('il contratto non accetta la scala cambiata dalla pagina: ' + vecchio,
              not verifiche_scala_css(rif.replace(vecchio, nuovo))[3]['ok'])
    buoni = ['font-size:var(--t-16)', 'margin:0 auto 12px', 'padding:calc(var(--s-8) + var(--s-4))', 'font-weight:600',
             'font-size:var(--t-56)', 'margin:64px 0', 'font-weight:800', 'font-size:20px']
    # P-97: i corpi del giro 2 che la Regata non ha piu' sono rossi (volto §6.1).
    cattivi = [('font-size:13px', 'corpi'), ('margin:10px', 'spazi'), ('font-weight:650', 'pesi'),
               ('padding:calc(var(--s-8) + 10px)', 'spazi'), ('font-size:var(--s-16)', 'corpi'),
               ('font-size:19px', 'corpi'), ('font-size:var(--t-19)', 'corpi'), ('font-size:30px', 'corpi'),
               ('font-size:40px', 'corpi'), ('margin:106px', 'spazi'), ('font-weight:900', 'pesi')]
    for css in buoni:
        vs = verifiche_scala_css('<style>p{' + css + ';}</style>', token=False)
        check('scala CSS accetta ' + css, all(x['ok'] for x in vs), vs)
    for css, parte in cattivi:
        for frammento in ['<style>p{' + css + ';}</style>', '<p style="' + css + '">Testo</p>',
                          '<script>e.innerHTML = `<p style="' + css + '">Testo</p>`;</script>']:
            vs = verifiche_scala_css(frammento, token=False)
            check('scala CSS rifiuta ' + frammento, any(x['nome'] == NOMI_SCALA[parte] and not x['ok'] for x in vs), vs)
    for scrittura in ["e.style.marginTop='10px'", "e.style.setProperty('margin-top','10px')", "e.style.cssText='margin-top:10px'", "e.style.fontSize='13px'", "e.style['margin-top']='10px'", "e.style.marginInlineStart='10px'"]:
        f = '<script>' + scrittura + '</script>'
        check('scala CSS legge ' + scrittura, any(not x['ok'] for x in verifiche_scala_css(f, token=False)))
        check('difesa script tolta: la rottura passa verde', all(x['ok'] for x in verifiche_scala_css(f, script=False, token=False)))



def verifiche_viste(testo, r=None):
    """[(nome, ok, extra)]: il censimento delle cinque sezioni sul testo dato (R-NAV-06)."""
    attese = viste_attese()
    # `class` porta anche `on` e le classi dell'interfaccia nuova, quindi il
    # censimento non puo' pretendere la stringa esatta: cerca una sezione con
    # la classe `view` e un id `v-*`, comunque sia scritto l'attributo.
    trovate = set(re.findall(r'<section class="[^"]*\bview\b[^"]*" id="(v-[a-z]+)"', testo))
    return [('ogni vista del file e\' dichiarata qui', trovate <= set(attese),
             'non dichiarate: ' + ', '.join(sorted(trovate - set(attese)))
             + ' — le sezioni sono esattamente cinque, Progressi e\' Statistiche (R-NAV-06, porte-progetto §2.1)'),
            ('ogni vista dichiarata esiste nel file', set(attese) <= trovate,
             'dichiarate ma assenti: ' + ', '.join(sorted(set(attese) - trovate)))]


def verifiche_porte_viste(testo, r=None):
    """[(nome, ok, extra)]: ogni sezione ha una porta, ogni [data-v] porta da qualche
    parte, e nessuna vista di ieri resta nel file (R-NAV-01)."""
    out = []
    porte = set(re.findall(r'data-v="([a-z]+)"', testo))
    for vid, cosa in sorted(viste_attese().items()):
        ok = vid[2:] in porte or vid in PORTE_FUORI_DAL_DOM
        out.append(('si puo\' aprire: %s' % cosa, ok,
                    'la vista #%s esiste ma nessun elemento la apre. Se e\' voluto, '
                    'dichiaralo in PORTE_FUORI_DAL_DOM col perche\'.' % vid))
    # Le porte di ieri possono restare come alias del §2.3 del progetto delle
    # porte, verso le sezioni nuove; una porta verso una vista che non c'e' e'
    # una porta verso niente, e una vista di ieri rimasta nel file e' una vista
    # fittizia, #v-progressi compresa: Progressi e' Statistiche.
    estranee = sorted(porte - set(VISTE_PORTE) - set(ALIAS_PORTE))
    out.append(('ogni [data-v] e\' una sezione o un alias del §2.3', not estranee,
                'porte verso niente: ' + ', '.join(estranee)))
    di_ieri = ('oggi', 'quiz', 'cart', 'diag', 'tec', 'seg', 'info', 'progressi')
    vecchie = ['v-' + v for v in di_ieri if re.search(r'id="v-%s"' % v, testo)]
    out.append(('nessuna vista di prima resta nel file', not vecchie, ', '.join(vecchie)))
    return out


# Le rotture statiche delle sezioni, sulla pagina di riferimento del client
# (P-117): (che cosa, funzione, sostituzioni, parola che il rosso deve
# contenere). Le provano test_viste_dichiarate() e test_ogni_vista_ha_una_porta(),
# come test_voci_barra() prova le sue.
_SEZ_STATISTICHE = '<section class="view" id="v-statistiche"'
ROTTURE_VISTE_PORTE = [
    ('la sezione delle Statistiche si chiama ancora Progressi', 'viste',
     [(_SEZ_STATISTICHE, '<section class="view" id="v-progressi"')], 'v-progressi'),
    ('una sezione Carteggio in meno', 'viste', [('<section class="view" id="v-carteggio"', '<section class="riquadro" id="v-carteggio"')], 'v-carteggio'),
    ('la vista di Progressi lasciata accanto alle Statistiche', 'porte',
     [(_SEZ_STATISTICHE, '<section class="view" id="v-progressi"></section>\n' + _SEZ_STATISTICHE)], 'v-progressi'),
    ('una porta verso una vista che non c\'e\'', 'porte', [('data-v="statistiche"', 'data-v="sintesi"')], 'sintesi'),
]


def test_viste_dichiarate():
    """R-NAV-06: le cinque sezioni del §2.1 del progetto delle porte, esattamente
    quelle. Fino a P-118 valevano anche le quattro del ridisegno di ottobre."""
    check('il documento di studio e\' nel regime del menu nuovo (regime letto: %s)' % regime(), not canonico()['motivo'], canonico()['motivo'])
    for nome, ok, extra in verifiche_viste(pagina()):
        check(nome, ok, extra)
    registra_viste_al_contrario('viste', verifiche_viste)


def test_ogni_vista_ha_una_porta():
    """R-NAV-01: ogni sezione ha una porta, e ogni [data-v] e' una sezione o un
    alias del §2.3 del progetto delle porte."""
    for nome, ok, extra in verifiche_porte_viste(pagina()):
        check(nome, ok, extra)
    registra_viste_al_contrario('porte', verifiche_porte_viste)


def registra_viste_al_contrario(quale, fn):
    """La regola sulle due pagine di riferimento, che sono il contratto e la
    passano, e sulle sue rotture, rosse per il loro motivo."""
    for rif in (RIFERIMENTO_PORTE, RIFERIMENTO_CLIENT):
        rossi = [n + (' — ' + e if e else '') for n, ok, e in fn(rif.read_text(encoding='utf-8')) if not ok]
        check('%s: %s passa la regola' % (quale, rif.name), not rossi, '; '.join(rossi[:3]))
    rif = RIFERIMENTO_CLIENT.read_text(encoding='utf-8')
    for cosa, chi, sostituzioni, atteso in ROTTURE_VISTE_PORTE:
        if chi != quale:
            continue
        rotta = rif
        for vecchio, nuovo in sostituzioni:
            check('rottura «porte» «%s»: si applica alla pagina di riferimento' % cosa, vecchio in rotta,
                  'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
            rotta = rotta.replace(vecchio, nuovo, 1)
        rossi = [n + ' — ' + e for n, ok, e in fn(rotta) if not ok]
        check('rottura «porte» «%s»: la regola diventa rossa' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura «porte» «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi), 'rossi: ' + '; '.join(rossi[:3]))


# --- 3. la barra si legge, e non porta altrove (R-NAV-03) -------------------------

# Le voci della barra sono link con l'indirizzo canonico della sezione
# (porte-progetto §2.1, e prima ridisegno-progetto §3.1 e §3.3): un href reale,
# perche' una scheda nuova e i modificatori restino una visita nuova. Le sezioni
# sono query su `/`, e `/allenati` una ricarica la paga con un 404. Fino a P-118
# accanto c'erano i quattro indirizzi del ridisegno, con /?sezione=progressi.
INDIRIZZI_PORTE = {'home': '/', 'esame': '/?sezione=esame', 'allenati': '/?sezione=allenati',
                   'carteggio': '/?sezione=carteggio', 'statistiche': '/?sezione=statistiche'}


def voci_della_barra(nav):
    """Le voci con `data-v` della barra, link o pulsanti: [(tag, dest, href o None, dentro)].

    Il censimento prende tutte e due le forme: un censimento che ne vedesse una
    sola darebbe «voci:» vuoto alla barra giusta e il verde a quella sbagliata (P-85).
    """
    voci = []
    for tag, attr, dentro in re.findall(r'<(a|button)\b([^>]*)>(.*?)</\1>', nav, flags=re.S):
        d = re.search(r'\bdata-v="([a-z]+)"', attr)
        if not d:
            continue
        h = re.search(r'\bhref="([^"]*)"', attr)
        voci.append((tag, d.group(1), html.unescape(h.group(1)) if h else None, dentro))
    return voci


def difetto_indirizzo(dest, href):
    """None se `href` e' l'indirizzo canonico della sezione, altrimenti il motivo."""
    canon = INDIRIZZI_PORTE.get(dest)
    if href is None:
        return 'link senza href: non si apre in una scheda nuova e non dice dove porta (§3.3)'
    if href == canon:
        return None
    u = urlsplit(href)
    if u.path.endswith('.html'):
        return 'href %s con l\'estensione: gli indirizzi interni sono quelli puliti (R-ARCH-05)' % href
    if u.scheme or u.netloc:
        return 'href %s fuori dal sito, o non relativo: il canonico e\' %s' % (href, canon)
    if u.path != '/':
        return 'href %s: una rotta che il server non serve, che una ricarica paga con un 404 — le sezioni sono query su / (§3.1)' % href
    return 'href %s diverso dal canonico %s' % (href, canon)


def verifiche_barra(testo):
    """Le verifiche della barra sul testo dato: [(nome, ok, extra)].

    Cinque voci, Home · Esame · Allenati · Carteggio · Statistiche, link con gli
    indirizzi del §2.1, e nessun segmento (§2.2). Fino a P-89 c'era anche la barra
    di prima, i pulsanti di app.html verso le sette viste; fino a P-118 quella del
    ridisegno, quattro link e i tre segmenti di Allenati."""
    out = []
    m = re.search(r'<nav[^>]*>(.*?)</nav>', testo, flags=re.S)
    out.append(('la pagina ha una barra di navigazione', m is not None, ''))
    if not m:
        return out
    voci = voci_della_barra(m.group(1))
    out.append(('la barra ha almeno una voce', len(voci) > 0, ''))
    for tag, dest, href, dentro in voci:
        out.append(('la voce «%s» porta a una vista dichiarata' % dest, 'v-' + dest in VISTE_CENSITE,
                    'porta a #v-%s, che non e\' nel censimento' % dest))
        # Un'icona sola non e' un'etichetta: la parola fa tutto il lavoro, e a
        # 375 px la parola c'e' sempre stata. Se sparisse, sparirebbe in
        # silenzio.
        etichetta = re.sub(r'<[^>]+>', '', dentro).strip()
        out.append(('la voce «%s» ha un\'etichetta di testo' % dest, len(etichetta) > 0,
                    'solo icona: a chi non riconosce il simbolo la voce non dice niente'))
        out.append(('la voce «%s» e\' un link, non un pulsante' % dest, tag == 'a',
                    'un pulsante al posto di un link: il §3.3 vuole un href reale, che si apre in una scheda nuova'))
        if tag == 'a':
            motivo = difetto_indirizzo(dest, href)
            out.append(('la voce «%s» porta all\'indirizzo canonico %s' % (dest, INDIRIZZI_PORTE.get(dest)),
                        motivo is None, motivo or ''))
    segmenti = re.findall(r'data-segmento="([a-z]+)"', testo)
    # Cinque parole intere, nell'ordine del §2.1, e nessun segmento (§2.2).
    out.append(('la barra ha le cinque voci, in ordine: Home · Esame · Allenati · Carteggio · Statistiche',
                [v[1] for v in voci] == VISTE_PORTE, 'voci: ' + ', '.join(v[1] for v in voci)))
    out.append(('nessun segmento: le sezioni del menu nuovo non ne hanno', not segmenti,
                'segmenti: ' + ', '.join(sorted(set(segmenti)))))
    return out


# Le rotture della barra, sulla pagina di riferimento del banco della
# navigazione: (che cosa, sostituzioni, parola che il rosso deve contenere). Le
# prova test_voci_barra() con la regola in Python, e il banco sotto Node con la
# sua statica: sono in ROTTURE_PORTE anche loro, e una barra deve essere rossa
# per tutte e due. Fino a P-118 stavano sulla pagina di riferimento del
# ridisegno, con la sua barra a quattro voci: sono le stesse otto, riscritte
# sulla barra a cinque.
_ESAME_BARRA = '<a href="/?sezione=esame" data-v="esame"><span>Esame</span></a>'
_BARRA_RIF = ('<a href="/" data-v="home"><span>Home</span></a>' + _ESAME_BARRA
              + '<a href="/?sezione=allenati" data-v="allenati"><span>Allenati</span></a>'
              '<a href="/?sezione=carteggio" data-v="carteggio"><span>Carteggio</span></a>'
              '<a href="/?sezione=statistiche" data-v="statistiche"><span>Statistiche</span></a>')
ROTTURE_BARRA = [
    ('la barra perde Esame', [(_ESAME_BARRA, '')], 'cinque voci'),
    ('una voce della barra con la sola icona', [(_ESAME_BARRA, '<a href="/?sezione=esame" data-v="esame"><svg></svg></a>')], 'solo icona'),
    ('un pulsante al posto di un link', [(_ESAME_BARRA, '<button data-v="esame">Esame</button>')], 'un pulsante al posto di un link'),
    ('una barra di pulsanti, come quella di prima', [(_BARRA_RIF, '<button data-v="home">Home</button><button data-v="esame">Esame</button><button data-v="allenati">Allenati</button>'
                                                     '<button data-v="carteggio">Carteggio</button><button data-v="statistiche">Statistiche</button>')], 'un pulsante al posto di un link'),
    ('un href diverso dal canonico', [(_ESAME_BARRA, '<a href="/?sezione=statistiche" data-v="esame"><span>Esame</span></a>')], 'diverso dal canonico'),
    ('un href con l\'estensione', [('<a href="/?sezione=allenati" data-v="allenati"><span>Allenati</span></a>', '<a href="/index.html?sezione=allenati" data-v="allenati"><span>Allenati</span></a>')], 'con l\'estensione'),
    ('un href verso /allenati, che il server non serve', [('<a href="/?sezione=allenati" data-v="allenati"><span>Allenati</span></a>', '<a href="/allenati" data-v="allenati"><span>Allenati</span></a>')], '404'),
    ('un link senza href', [(_ESAME_BARRA, '<a data-v="esame"><span>Esame</span></a>')], 'senza href'),
]


# Le rotture della barra sulla pagina di riferimento del client (P-117): la
# regola di test_voci_barra() deve essere rossa anche li'.
_BARRA_PORTE = ('<a class="da-solo" href="/?sezione=carteggio" data-v="carteggio">Carteggio</a>'
                '<a class="da-solo" href="/?sezione=statistiche" data-v="statistiche">Statistiche</a>')
ROTTURE_BARRA_PORTE = [
    ('la barra a quattro voci, senza Carteggio', [(_BARRA_PORTE, '<a class="da-solo" href="/?sezione=statistiche" data-v="statistiche">Statistiche</a>')], 'cinque voci'),
    ('Statistiche verso l\'indirizzo di Progressi', [(_BARRA_PORTE, _BARRA_PORTE.replace('href="/?sezione=statistiche"', 'href="/?sezione=progressi"'))], 'diverso dal canonico /?sezione=statistiche'),
    ('un segmento rimasto in Allenati', [('<section class="view" id="v-carteggio"', '<button data-segmento="quiz">Quiz</button>\n<section class="view" id="v-carteggio"')], 'nessun segmento'),
    ('la voce Progressi al posto di Statistiche', [(_BARRA_PORTE, _BARRA_PORTE.replace('data-v="statistiche">Statistiche', 'data-v="progressi">Progressi'))], 'vista dichiarata'),
]


def test_voci_barra():
    """R-NAV-03: la barra a cinque link — Home · Esame · Allenati · Carteggio ·
    Statistiche —, con le parole e gli indirizzi canonici, e nessun segmento."""
    for nome, ok, extra in verifiche_barra(pagina()):
        check(nome, ok, extra)
    for rif in (RIFERIMENTO_PORTE, RIFERIMENTO_CLIENT):
        testo = rif.read_text(encoding='utf-8')
        rossi = [n + (' — ' + e if e else '') for n, ok, e in verifiche_barra(testo) if not ok]
        check('la barra di %s passa la regola' % rif.name, regime_della_pagina(testo)[0] == 'porte' and not rossi, '; '.join(rossi[:3]))
    for nome_rif, rif, rotture in (('del client', RIFERIMENTO_CLIENT, ROTTURE_BARRA_PORTE), ('', RIFERIMENTO_PORTE, ROTTURE_BARRA)):
        testo = rif.read_text(encoding='utf-8')
        etichetta = 'rottura della barra %s' % nome_rif if nome_rif else 'rottura della barra'
        for cosa, sostituzioni, atteso in rotture:
            rotta = testo
            for vecchio, nuovo in sostituzioni:
                check('%s «%s»: si applica alla pagina di riferimento' % (etichetta, cosa), vecchio in rotta,
                      'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
                rotta = rotta.replace(vecchio, nuovo, 1)
            rossi = [n + (' — ' + e if e else '') for n, ok, e in verifiche_barra(rotta) if not ok]
            check('%s «%s»: la regola diventa rossa' % (etichetta, cosa), bool(rossi), 'e\' passata verde')
            check('%s «%s»: e il rosso nomina il difetto' % (etichetta, cosa), any(atteso in r for r in rossi), 'rossi: ' + '; '.join(rossi[:3]))


# --- 5-bis. i quiz sulle due porte (P-114, B-4b; porte-progetto §4 e §7.2) -------
#
# Nel regime «porte» Allenati ha due porte, l'Allenamento consigliato e Scegli
# tu, ognuna con i suoi raccordi del §7.2: tests/quiz_porte.mjs li estrae e li
# esegue contro il motore vero con una spia sulle chiamate, con le porte lette dai
# raccordi e mai dal nome di un pulsante (P-51). Misura anche i due conti del
# §7.2: «mai», «rifare» e «confermare» di Scegli tu contro contaStati() su ogni
# tema e ogni voce, e Scegli tu da «Rifai» contro `rifai` di quadro(), riga per
# riga. Gira sulla sua pagina di riferimento, sulla pagina di riferimento del
# client «porte» e, quando e' nel regime «porte», sulla pagina vera: una pagina
# «porte» senza i raccordi e' rossa con il motivo. Fra B-5a e B-5b la pagina vera
# non li aveva, ed era dichiarato («Lo chiude B-5b»); dal B-5b (P-119) li ha, e
# tests/quiz_intenzioni.mjs, il banco delle cinque intenzioni, e' uscito con MODI.
BANCO_QUIZ_PORTE = RADICE / 'tests' / 'quiz_porte.mjs'
RIFERIMENTO_QUIZ_PORTE = RADICE / 'tests' / 'pagina-quiz-porte.html'
GRUPPI_QUIZ_PORTE = ['porte', 'allenati', 'scelta', 'filtri', 'conti', 'raccordo']


def banco_quiz_porte(testo):
    """Le verifiche delle due porte, eseguite sotto Node sulla pagina data."""
    try:
        p = subprocess.run(['node', str(BANCO_QUIZ_PORTE)], input=json.dumps({'pagina': testo}),
                           capture_output=True, text=True, timeout=180)
        out = json.loads(p.stdout) if p.returncode == 0 else None
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        return [{'gruppo': 'porte', 'nome': 'il banco dei quiz sulle due porte parte', 'ok': False, 'extra': str(e)}]
    if out is None:
        return [{'gruppo': 'porte', 'nome': 'il banco dei quiz sulle due porte parte', 'ok': False,
                 'extra': (p.stderr or '').strip()[-400:]}]
    return out


_QUIZ_PORTE = {}


def quiz_porte(chi):
    """Le verifiche delle due porte su 'riferimento', 'client' (la pagina «porte» del client) o 'app'."""
    if chi not in _QUIZ_PORTE:
        testo = {'riferimento': lambda: RIFERIMENTO_QUIZ_PORTE.read_text(encoding='utf-8'),
                 'client': lambda: RIFERIMENTO_CLIENT_PORTE.read_text(encoding='utf-8'),
                 'app': pagina}[chi]()
        _QUIZ_PORTE[chi] = banco_quiz_porte(testo)
    return _QUIZ_PORTE[chi]


def registra_quiz_porte(gruppi, etichetta):
    """I gruppi sulla pagina di riferimento e su quella del client «porte», e il conto; sulla pagina vera solo nel regime «porte»."""
    rif = quiz_porte('riferimento')
    chi = [('riferimento', 'pagina di riferimento'), ('client', 'pagina «porte» del client')]
    if regime() == 'porte':
        chi.append(('app', 'pagina vera'))
    for k, dove in chi:
        v = quiz_porte(k)
        for g in gruppi:
            n = sum(x['gruppo'] == g for x in v)
            attese = sum(x['gruppo'] == g for x in rif)
            vs = [x for x in v if x['gruppo'] == g] + [
                {'nome': 'il gruppo «%s» ha fatto tutte le verifiche' % g, 'ok': attese > 0 and n >= attese,
                 'extra': 'troppo poche verifiche (%d su %d): il banco non ha eseguito i raccordi della pagina' % (n, attese)}]
            # Sulla pagina vera, nel regime «porte», le verifiche si dichiarano (P-117):
            # fra B-5a e B-5b la pagina non ha ancora i raccordi delle due porte.
            esiti = (esame_dichiarati('quiz-porte:' + g, vs) if k == 'app'
                     else [(x['nome'], x['ok'], x.get('extra', '')) for x in vs])
            for nome, ok, extra in esiti:
                check('%s, %s: %s' % (etichetta, dove, nome), ok, extra)


def test_porte_quiz():
    """R-NAV-04 nel regime «porte»: in Allenati due porte, PORTE e COSE dichiarate,
    i quattro raccordi del §7.2, e E.allenati() chiesto solo dentro di loro."""
    registra_quiz_porte(['porte', 'raccordo'], 'quiz, due porte')


def test_porte_allenamento():
    """R-PORTE-01: l'Allenamento consigliato da una sola E.allenati(), con la
    lista, i perche', la fase e «mancano» da li'; la lettura incompleta che blocca
    senza chiamare il motore; Inizia che rilegge, con il mode 'allenati'."""
    registra_quiz_porte(['allenati'], 'quiz, Allenamento consigliato')


def test_porte_scelta():
    """R-PORTE-02: Scegli tu, una selezione per «Che cosa», i cinque numeri senza
    tetto, «Segnate» per banca, Inizia con il mode 'scegli', l'origine che sparisce;
    e i due conti del §7.2, misurati su ogni tema, ogni voce e ogni riga di quadro()."""
    registra_quiz_porte(['scelta', 'conti'], 'quiz, Scegli tu')


def test_porte_filtri():
    """R-NAV-05 nel regime «porte»: «Che cosa» e «Solo con figura» arrivano solo a Scegli tu."""
    registra_quiz_porte(['filtri'], 'quiz, filtri delle porte')


ROTTURE_QUIZ_PORTE = [
    # (che cosa si rompe, testo da sostituire, sostituzione, frammento atteso fra i rossi)
    ('un conteggio con il tetto', "stati: ['nuovo'], n: 0 })", "stati: ['nuovo'], n: 20 })", 'senza tetto'),
    ('«Da rifare» apre soloSbagliate', 'soloDaRifare: true, n: 0 })', 'soloSbagliate: true, n: 0 })', 'soloDaRifare'),
    ('«Segnate» filtrato per tema in pagina',
     "segnate: () => E.codaSegnalibri(items, fonte.righe, { kind: conf.kind }),",
     "segnate: () => { const r = E.codaSegnalibri(items, fonte.righe, { kind: conf.kind }); "
     "return { ...r, lista: r.lista.filter((x) => !(conf.temi || []).length || conf.temi.includes(x.t)) }; },",
     'senza filtrarla in pagina per tema'),
    ('«Da confermare» dai chiusi invece che dagli incerti', "statiQuesito: ['incerto'], n: 0 })", "stati: ['chiuso'], includiChiusi: true, n: 0 })",
     'una selezione per ogni «Che cosa»'),
    ('l\'Allenamento consigliato riceve «Solo con figura»', '{ n: conf.n, kind: conf.kind, seme: conf.seme }',
     '{ n: conf.n, kind: conf.kind, seme: conf.seme, soloFigura: conf.soloFigura }', 'non arrivano all\'Allenamento consigliato'),
    ('l\'Allenamento consigliato con un seme suo', '{ n: conf.n, kind: conf.kind, seme: conf.seme }',
     '{ n: conf.n, kind: conf.kind, seme: 1 }', 'seme della configurazione'),
    ('la lettura incompleta diventa uno storico vuoto', "  if (fonte.lettura === 'incompleta') return 'lettura incompleta';\n", '',
     'senza chiamare il motore'),
    ('Inizia non rilegge l\'Allenamento consigliato',
     "  const ora = preparaAllenati(preparazione.conf, fonte);\n  const stessa = ora.stato === 'pronta'",
     "  const ora = preparazione;\n  const stessa = ora.stato === 'pronta'", 'cambiata'),
    ('Scegli tu scrive le righe con un altro mode', "avvia(preparazione.lista, 'scegli',", "avvia(preparazione.lista, 'argomento',",
     'mode «scegli»'),
    ('Scegli tu non taglia a «Quante»', 'const lista = conf.n > 0 ? intera.slice(0, conf.n) : intera;\n  return { conf, stato',
     'const lista = intera;\n  return { conf, stato', 'tagliata a'),
    ('la vela riceve gli argomenti come temi', "conf.kind === 'vela' ? { voci: conf.voci || [] }", "conf.kind === 'vela' ? { temi: conf.voci || [] }",
     'solo le voci'),
    ('l\'origine resta anche con un altro filtro', "if (!o || !o.filtro) return o || null;", 'return o || null;', 'perde appena'),
    ('E.allenati chiesto fuori dai raccordi', '/** Inizia: la stessa E.allenati()',
     "function proposta(f) { return E.allenati(f.items, f.prog, f.oggi, { n: 25 }); }\n\n/** Inizia: la stessa E.allenati()",
     'solo dentro i raccordi'),
    ('una terza porta', "const PORTE = ['allenati', 'scegli'];", "const PORTE = ['allenati', 'scegli', 'screening'];", 'PORTE'),
    ('Scegli tu senza ingresso', '<button data-porta="scegli">Scegli tu</button>', '', 'ingresso'),
    ('una pagina «porte» senza i raccordi di Scegli tu', 'function preparaScelta(conf, fonte) {', 'function preparaSceltaAltrove(conf, fonte) {',
     'dichiara preparaScelta'),
]


def test_porte_quiz_provato_al_contrario():
    """R-NAV-07 nel regime «porte»: la pagina di riferimento passa il banco delle due
    porte, e ciascuna rottura si applica e lo fa diventare rosso per il suo motivo."""
    rif = RIFERIMENTO_QUIZ_PORTE.read_text(encoding='utf-8')
    v = quiz_porte('riferimento')
    rossi = [x['gruppo'] + ' ' + x['nome'] + ' — ' + x.get('extra', '') for x in v if not x['ok']]
    check('quiz, due porte: la pagina di riferimento passa il banco', not rossi, '; '.join(rossi[:3]))
    check('quiz, due porte: il banco ha eseguito i raccordi, non solo letto i nomi', len(v) >= 200, 'solo %d verifiche' % len(v))
    for g in GRUPPI_QUIZ_PORTE:
        check('quiz, due porte: il banco ha verifiche del gruppo «%s»' % g, any(x['gruppo'] == g for x in v))
    for cosa, vecchio, nuovo, atteso in ROTTURE_QUIZ_PORTE:
        check('rottura delle due porte «%s»: si applica alla pagina di riferimento' % cosa, vecchio in rif,
              'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
        if vecchio not in rif:
            continue
        vr = banco_quiz_porte(rif.replace(vecchio, nuovo, 1))
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura delle due porte «%s»: il banco diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura delle due porte «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(rossi[:3]))


# --- 5b. il ciclo dei quiz: riepilogo, revisione, riprova (R-FLU-01, R-FLU-10) --

def banco_ciclo(testo):
    """Le verifiche del ciclo progettato, eseguite sotto Node sulla pagina data.

    Il banco estrae le tre funzioni di raccordo e fa il giro riepilogo →
    anteprima → avvio contro il motore e la banca veri: vedi
    tests/ciclo_quiz.mjs. Se il banco stesso non parte, e' un rosso.
    """
    try:
        p = subprocess.run(['node', str(BANCO_CICLO)], input=json.dumps({'pagina': testo}),
                           capture_output=True, text=True, timeout=120)
        out = json.loads(p.stdout) if p.returncode == 0 else None
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        return [{'gruppo': 'raccordo', 'nome': 'il banco del ciclo parte', 'ok': False, 'extra': str(e)}]
    if out is None:
        return [{'gruppo': 'raccordo', 'nome': 'il banco del ciclo parte', 'ok': False,
                 'extra': (p.stderr or '').strip()[-400:]}]
    return out


def verifiche_ciclo(testo):
    """Le verifiche del ciclo dei quiz sulla pagina data: la lista di esiti {gruppo, nome, ok, extra}.

    Gruppi: «riepilogo» e' di R-FLU-01; «giro» e «raccordo» di R-FLU-10. Il banco
    gira sempre, su qualunque pagina: su una senza il raccordo dice quale delle
    tre funzioni manca, e non ha un giro da eseguire — per questo le verifiche si
    contano anche (`conteggio_ciclo`).
    """
    return banco_ciclo(testo)


_CICLO_APP = None


def ciclo_app():
    global _CICLO_APP
    if _CICLO_APP is None:
        _CICLO_APP = verifiche_ciclo(pagina())
    return _CICLO_APP


_CICLO_RIF = None


def ciclo_riferimento():
    global _CICLO_RIF
    if _CICLO_RIF is None:
        _CICLO_RIF = verifiche_ciclo(RIFERIMENTO_CICLO.read_text(encoding='utf-8'))
    return _CICLO_RIF


def registra_ciclo(verifiche, gruppi):
    for x in verifiche:
        if x['gruppo'] in gruppi:
            check('ciclo quiz: %s' % x['nome'], x['ok'], x.get('extra', ''))


def conteggio_ciclo(gruppi):
    """La pagina vera fa almeno le verifiche che fa la pagina di riferimento, gruppo per gruppo.

    E' il conteggio di P-40, P-47 e P-12: un giro che si ferma a meta' ha meno
    verifiche, e quelle fatte possono essere tutte verdi. La pagina di prima di
    P-19, senza il raccordo, passava con una verifica per gruppo e nessun rosso.
    """
    app, rif = ciclo_app(), ciclo_riferimento()
    for g in gruppi:
        n, attese = sum(x['gruppo'] == g for x in app), sum(x['gruppo'] == g for x in rif)
        check('ciclo quiz: il gruppo «%s» ha fatto tutte le verifiche' % g, attese > 0 and n >= attese,
              'troppo poche verifiche (%d su %d): il banco non ha eseguito il giro della pagina' % (n, attese))


def test_ciclo_riepilogo():
    registra_ciclo(ciclo_app(), ('riepilogo',))
    conteggio_ciclo(('riepilogo',))


def test_ciclo_riprova():
    registra_ciclo(ciclo_app(), ('giro', 'raccordo'))
    conteggio_ciclo(('giro', 'raccordo'))


# Il banco del ciclo gira anche su una pagina di riferimento, che deve passare,
# e su ciascuna delle sue rotture, che devono fallire nominando il difetto. Le
# rotture restano su di lei e non sulla pagina vera, per la ragione di P-40:
# sostituzioni di testo in un file dell'interfaccia da 200 KB si spezzerebbero a
# ogni suo ritocco, e una rottura che non si applica piu' e' un controllo spento.
# Ogni rottura e' una lista di sostituzioni, applicate in ordine.
ROTTURE_CICLO = [
    ('il raccordo perde il riepilogo',
     [('function riepilogoQuiz(contesto, fonte) {', 'function riepilogoAttivita(contesto, fonte) {')],
     'dichiara riepilogoQuiz'),
    ('tutte e tre le funzioni spariscono, e resta la chiamata al motore',
     [('function riepilogoQuiz(', 'function riepilogoAttivita('),
      ('function anteprimaRiprova(', 'function anteprimaAttivita('),
      ('function avviaRiprova(', 'function avviaAttivita(')],
     'dichiara riepilogoQuiz'),
    ('la riprova e\' il ripasso di tutto lo storico',
     [('const r = E.erroriSessione(righe, banca, contesto.id);',
       "const l = E.coda(banca, {}, '2026-09-26', { soloSbagliate: true, n: 0 }); "
       "const r = { lista: l, quanti: l.length, fonte: 'sim_uid', trovata: true, ambigua: false, motivi: [], mancanti: [] };")],
     'nessuna selezione oltre'),
    ('le sessioni con il confine per pausa',
     [("E.sessioni(righe, { confine: 'attivita' })", 'E.sessioni(righe)')],
     'tre risposte, non la meta\''),
    # E' la ricostruzione per orario della 0.8.0, spostata nella pagina: con
    # un'altra scheda intrecciata nello stesso intervallo, conta le sue risposte.
    ('le risposte contate per orario invece che dall\'attivita\'',
     [('const proprie = s ? s.righe : [];',
       "const proprie = s ? righe.filter((r) => r._t === 'q' && r.ts >= s.inizio && r.ts <= s.fine) : [];")],
     'tre risposte, non la meta\''),
    ('l\'ultima sessione invece di quella per id',
     [('.find((x) => String(x.id) === String(contesto.id));', '[0];')],
     'solo le risposte di questa fase'),
    ('le errate contate da quello che si riapre',
     [('errate: e.errori,', 'errate: r.quanti,')],
     'le errate sono due'),
    ('i quesiti mancanti ignorati',
     [("  if (r.mancanti.length) return 'mancanti';\n", '')],
     'nomina il mancante'),
    ('l\'ambiguita\' non vista',
     [("  if (r.ambigua) return 'ambigua';\n", '')],
     'bloccata come ambigua'),
    ('il conteggio incoerente non visto',
     [("  if (r.quanti !== r.lista.length) return 'incoerente';\n", '')],
     'bloccata come incoerente'),
    ('il confine ricostruito taciuto',
     [('mancanti: r.mancanti, motivi: r.motivi, confine: r.fonte };',
       "mancanti: r.mancanti, motivi: r.motivi, confine: 'sim_uid' };")],
     'si dichiara, nel riepilogo e nella riprova'),
    ('superata anche con domande senza risposta',
     [('e.superata && nonAffrontate === 0', 'e.superata')],
     'non superata'),
    ('la prova consegnata vuota presa per sparita',
     [('if (!s && !contesto.corrente) {', 'if (!s) {')],
     'venti domande senza risposta'),
    ('la lettura fallita presa per un archivio senza quell\'attivita\'',
     [("const stato = fonte.letturaFallita ? 'illeggibile' : 'indisponibile';", "const stato = 'indisponibile';")],
     'non un riepilogo a zero'),
    ('l\'anteprima non verifica i dati',
     [("  if (!uguali) return { stato: 'cambiate', quanti: null, lista: [] };\n", '')],
     'l\'anteprima dice «cambiate»'),
    ('l\'anteprima mostra la lista ricalcolata',
     [('return { stato: \'pronta\', quanti: riprova.quanti, lista: riprova.lista, confine: riprova.confine };',
       'return { stato: \'pronta\', quanti: ora.quanti, lista: ora.lista, confine: ora.fonte };')],
     'l\'anteprima mostra la lista ricalcolata'),
    ('un tag invalida la selezione',
     [('riprova: istantanea(contesto.id, r),', 'riprova: { ...istantanea(contesto.id, r), righe: righe.length },'),
      ('const uguali = !ora.ambigua', 'const uguali = riprova.righe === fonte.righe.length && !ora.ambigua')],
     'non invalidano la selezione'),
    ('Inizia senza verificare',
     [('  const a = anteprimaRiprova(riprova, fonte);\n', '  const a = { stato: riprova.stato };\n')],
     'Inizia non avvia niente'),
    ('Inizia apre la lista ricalcolata',
     [("avvia(riprova.lista, 'sbagliate'", "avvia(E.erroriSessione(fonte.righe, fonte.banca, riprova.id).lista, 'sbagliate'")],
     'non una rifatta'),
    ('Inizia rimescola',
     [("avvia(riprova.lista, 'sbagliate'", "avvia([...riprova.lista].reverse(), 'sbagliate'")],
     'nello stesso ordine'),
    ('Inizia riusa l\'identita\' dell\'attivita\'',
     [('const simUid = uid();', 'const simUid = riprova.id;')],
     'un\'identita\' nuova'),
    ('Inizia lascia l\'avanzamento automatico',
     [('riprovaDi: riprova.id, auto: false', 'riprovaDi: riprova.id, auto: true')],
     'avanzamento automatico spento'),
    ('il raccordo scrive nella fonte',
     [('const { righe, banca } = fonte;',
       'const { righe, banca } = fonte; righe.sort((a, b) => String(a.ts).localeCompare(String(b.ts)));')],
     'scrivere nella fonte'),
    ('il raccordo legge uno stato globale',
     [('const { righe, banca } = fonte;', 'const { banca } = fonte; const righe = S.archivio;')],
     'lancia'),
    ('la pagina chiede gli errori anche fuori dal raccordo',
     [('function fonteCiclo() {',
       'function contaErrori(id) { return E.erroriSessione(S.archivio, S.banca, id).quanti; }\n\nfunction fonteCiclo() {')],
     'solo dentro il raccordo'),
    ('Inizia apre il runner senza il raccordo',
     [("avviaRiprova(S.riprova, fonteCiclo(), (lista, modo, o) => apri(lista, modo, { ...o, quiz: true }));",
       "apri(S.riprova.lista, 'sbagliate', { quiz: true });")],
     'le passa apri'),
    ('apri ignora l\'identita\' del raccordo',
     [('simUid: opt.simUid || uid()', 'simUid: uid()')],
     'usa l\'identita\''),
]


def test_ciclo_provato_al_contrario():
    rif = RIFERIMENTO_CICLO.read_text(encoding='utf-8')
    v = ciclo_riferimento()
    rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in v if not x['ok']]
    check('la pagina di riferimento del ciclo passa il controllo', not rossi, '; '.join(rossi[:3]))
    # Un banco che non esegue niente passerebbe tutto: si pretende che abbia
    # fatto il giro intero, dal riepilogo all'avvio.
    check('il banco del ciclo ha eseguito il giro, non solo letto i nomi', len(v) >= 70,
          'solo %d verifiche' % len(v))
    for g in ('riepilogo', 'giro', 'raccordo'):
        check('il banco del ciclo ha verifiche del gruppo «%s»' % g, any(x['gruppo'] == g for x in v))
    for cosa, sostituzioni, atteso in ROTTURE_CICLO:
        rotta = rif
        for vecchio, nuovo in sostituzioni:
            check('rottura del ciclo «%s»: si applica alla pagina di riferimento' % cosa, vecchio in rotta,
                  'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
            rotta = rotta.replace(vecchio, nuovo, 1)
        if rotta == rif:
            continue
        vr = verifiche_ciclo(rotta)
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura del ciclo «%s»: il controllo diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura del ciclo «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(rossi[:3]))


# --- 5b'. la mappa di Progressi (R-MAPPA-14…16) ---------------------------------

def banco_mappa(testo):
    """Le verifiche della mappa, eseguite sotto Node sulla pagina data.

    Il banco estrae le tre funzioni di raccordo e le esegue contro il motore e
    la banca veri: vedi tests/mappa_progressi.mjs. Se il banco stesso non
    parte, e' un rosso. Pretende anche i cinque stati per aggregato e i due
    raccordi di «Allena» (P-80); fino a P-89 solo nel ridisegno.
    """
    try:
        p = subprocess.run(['node', str(BANCO_MAPPA)], input=json.dumps({'pagina': testo, 'regime': regime_della_pagina(testo)[0]}),
                           capture_output=True, text=True, timeout=120)
        out = json.loads(p.stdout) if p.returncode == 0 else None
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        return [{'gruppo': 'raccordo', 'nome': 'il banco della mappa parte', 'ok': False, 'extra': str(e)}]
    if out is None:
        return [{'gruppo': 'raccordo', 'nome': 'il banco della mappa parte', 'ok': False,
                 'extra': (p.stderr or '').strip()[-400:]}]
    return out


# Le tabelle e la chiamata della diagnosi di prima di P-23. Accanto alla mappa
# sarebbero la seconda classifica che Q-DUE ha tolto: l'ordine per «Punti
# persi» e' un'altra risposta a «dove lavoro adesso».
DIAGNOSI_DI_PRIMA = ['id="d-temi"', 'id="d-voci"']


def verifiche_mappa(testo):
    """Le verifiche di Progressi sulla pagina data: il banco, e la diagnosi di prima che non c'e' piu'.

    Gruppi: «righe» e «frase» sono di R-MAPPA-14; «azioni» e «raccordo» di
    R-MAPPA-15; «stati» e «allena» di R-MAPPA-18. Il banco
    gira sempre: su una pagina senza il raccordo dice quale delle tre funzioni
    manca, e non ha righe da confrontare.
    """
    js = senza_commenti(testo)
    v = banco_mappa(testo)
    rimasti = [x for x in DIAGNOSI_DI_PRIMA if x in testo] + (['E.diagnosi('] if 'E.diagnosi(' in js else [])
    v.append({'gruppo': 'righe', 'nome': 'la diagnosi a due tabelle non c\'e\' piu\'', 'ok': not rimasti,
              'extra': 'la pagina ha ancora ' + ', '.join(rimasti) + ': le tabelle ordinate per punti persi sono '
                       'la seconda classifica che Q-DUE ha tolto, e con la mappa sono uscite (P-23)'})
    return v


_MAPPA_APP = None


def mappa_app():
    global _MAPPA_APP
    if _MAPPA_APP is None:
        _MAPPA_APP = verifiche_mappa(pagina())
    return _MAPPA_APP


_MAPPA_RIF = None


def mappa_riferimento():
    global _MAPPA_RIF
    if _MAPPA_RIF is None:
        # La pagina di riferimento realizza anche stati e Allena.
        _MAPPA_RIF = verifiche_mappa(RIFERIMENTO_MAPPA.read_text(encoding='utf-8'))
    return _MAPPA_RIF


def registra_mappa(verifiche, gruppi):
    for x in verifiche:
        if x['gruppo'] in gruppi:
            check('mappa di Progressi: %s' % x['nome'], x['ok'], x.get('extra', ''))


def conteggio_mappa(gruppi):
    """La pagina vera fa almeno le verifiche che fa la pagina di riferimento, gruppo per gruppo.

    Un giro che si ferma a meta' per una strada che il banco non ha previsto
    avrebbe meno verifiche, e quelle fatte potrebbero essere tutte verdi: e' il
    verde falso che P-40 ha chiuso per il client con `VERIFICHE_CLIENT`. Il
    conteggio lo dice anche quando nessuna verifica e' rossa.
    """
    app, rif = mappa_app(), mappa_riferimento()
    for g in gruppi:
        n, attese = sum(x['gruppo'] == g for x in app), sum(x['gruppo'] == g for x in rif)
        check('mappa di Progressi: il gruppo «%s» ha fatto tutte le verifiche' % g, attese > 0 and n >= attese,
              'troppo poche verifiche (%d su %d): il banco si e\' fermato prima del giro' % (n, attese))


def test_mappa_righe():
    v = mappa_app()
    registra_mappa(v, ('righe', 'frase'))
    conteggio_mappa(('righe', 'frase'))


def test_mappa_azioni():
    v = mappa_app()
    registra_mappa(v, ('azioni', 'raccordo'))
    conteggio_mappa(('azioni', 'raccordo'))


def test_mappa_stati():
    """R-MAPPA-18: nel ridisegno la mappa porta i cinque stati per aggregato, da
    una `contaStati()` con il filtro della riga, e «Allena» passa da due
    raccordi che rileggono la lista prima di avviare. Fino a P-89 sulla pagina
    di prima del ridisegno il controllo diceva che non si applicava."""
    v = mappa_app()
    registra_mappa(v, ('stati', 'allena'))
    conteggio_mappa(('stati', 'allena'))


# Il banco della mappa si prova contro se' stesso a ogni esecuzione, sulla
# pagina di riferimento: lei deve passare, e ciascuna delle sue rotture deve
# fallire nominando il difetto. Le rotture restano su di lei e non sulla pagina
# vera, per la ragione di P-40: sostituzioni di testo in un file
# dell'interfaccia da 200 KB si spezzerebbero a ogni suo ritocco, e una rottura
# che non si applica piu' e' un controllo spento. Le prime dieci sono le otto
# che il §10.1 del progetto elenca — il tetto di 20 e l'ordine in due punti
# ciascuno —; le altre sono nate provando il banco contro se' stesso.
ROTTURE_MAPPA = [
    ('il numero del pulsante non e\' la lista',
     [('quanti: r.daRifare, selezione: r.rifai', 'quanti: r.visti, selezione: r.rifai')],
     'porta N = daRifare'),
    ('«Rifai N errori» con il tetto di 20',
     [('quanti: r.daRifare, selezione: r.rifai', 'quanti: r.daRifare, selezione: { ...r.rifai, n: 20 }')],
     'tutti e soli'),
    ('l\'anteprima apre con il tetto predefinito di coda()',
     [('const lista = E.coda(banca, progress, oggi, azione.selezione);',
       'const lista = E.coda(banca, progress, oggi, { ...azione.selezione, n: undefined });')],
     'con la selezione del pulsante'),
    ('soloSbagliate al posto di soloDaRifare',
     [('quanti: r.daRifare, selezione: r.rifai',
       'quanti: r.daRifare, selezione: { ...r.filtro, soloSbagliate: true, n: 0 }')],
     'soloDaRifare'),
    ('i temi riordinati per errori',
     [('const righe = q.righe.map(rigaProgressi).map(conStati);',
       'const righe = [...q.righe].sort((a, b) => b.daRifare - a.daRifare).map(rigaProgressi).map(conStati);')],
     'nell\'ordine di quadro()'),
    ('le voci riordinate per errori',
     [('if (r.voci) out.voci = r.voci.map(rigaProgressi);',
       'if (r.voci) out.voci = [...r.voci].sort((a, b) => b.daRifare - a.daRifare).map(rigaProgressi);')],
     'nell\'ordine'),
    ('«X su Y» anche sotto la soglia',
     [('const out = { ...r, azione:', 'const out = { ...r, primo: r.primo || { esatte: r.giusti, su: r.visti }, azione:')],
     'sotto soglia non c\'e\''),
    ('una frase inventata quando il motore non ne da\'',
     [('indicazione: d.indicazione,',
       'indicazione: d.indicazione || (q.righe.find((x) => x.maiVisti > 0) || {}).nome || null,')],
     'la pagina non mette niente al suo posto'),
    ('un peso inventato per la vela',
     [('const out = { ...r, azione:', 'const out = { ...r, peso: r.peso ?? (r.tema ? null : 5), azione:')],
     'nessun peso dove quadro()'),
    ('consigli() ancora chiamata',
     [('/* ---- il collegamento con la pagina',
       'function cosaStudiare(d) { return E.consigli(d, { quante: 6 }); }\n\n/* ---- il collegamento con la pagina')],
     'E.consigli non si chiama'),
    ('il raccordo perde l\'anteprima',
     [('function anteprimaProgressi(azione, richiesta) {', 'function anteprimaMappa(azione, richiesta) {'),
      ('const a = anteprimaProgressi(azione, richiesta);', 'const a = anteprimaMappa(azione, richiesta);')],
     'dichiara anteprimaProgressi'),
    ('le tre funzioni spariscono, e resta la chiamata al motore',
     [('function mappaProgressi(', 'function mappaAttivita('),
      ('function anteprimaProgressi(', 'function anteprimaAttivita('),
      ('function avviaProgressi(', 'function avviaAttivita(')],
     'dichiara mappaProgressi'),
    ('un pulsante da zero',
     [('azione: r.daRifare > 0 ? { azione: \'rifai\', quanti: r.daRifare, selezione: r.rifai } : null',
       'azione: { azione: \'rifai\', quanti: r.daRifare, selezione: r.rifai }')],
     'nessun pulsante da zero'),
    ('l\'ordine chiesto alla diagnosi',
     [('const q = E.quadro(banca, progress, oggi, kind, pesi);',
       'const q = E.quadro(banca, progress, oggi, kind, pesi); E.diagnosi(banca, progress, oggi, kind, pesi);')],
     'nessun\'altra funzione'),
    ('la frase su un quadro rifatto',
     [('E.dovePesa(q)', 'E.dovePesa(E.quadro(banca, progress, oggi, kind, pesi))')],
     'una sola chiamata a E.quadro()'),
    ('i pesi scritti in pagina',
     [('const q = E.quadro(banca, progress, oggi, kind, pesi);',
       "const q = E.quadro(banca, progress, oggi, kind, pesi && { 'NAVIGAZIONE CARTOGRAFICA ED ELETTRONICA': 4, "
       "'MANOVRA E CONDOTTA': 4, 'SICUREZZA DELLA NAVIGAZIONE': 3, 'NORMATIVA DIPORTISTICA E AMBIENTALE': 3, "
       "'COLREG E SEGNALAMENTO MARITTIMO': 2, METEOROLOGIA: 2, 'TEORIA DELLO SCAFO': 1, MOTORI: 1 });")],
     'i pesi sono quelli della richiesta'),
    ('l\'anteprima non verifica',
     [("if (!azione.quanti || lista.length !== azione.quanti) return { stato: 'cambiata', quanti: null, lista: [] };\n", '')],
     'dice «cambiata»'),
    ('Inizia senza verificare',
     [("  if (a.stato !== 'pronta') return { avviata: false, stato: a.stato };\n  avvia(a.lista,",
       "  avvia(E.coda(richiesta.banca, richiesta.progress, richiesta.oggi, azione.selezione),")],
     'Inizia non avvia niente'),
    ('il raccordo legge uno stato globale',
     [('const { banca, progress, oggi, kind, pesi } = richiesta;',
       'const { banca, oggi, kind, pesi } = richiesta; const progress = S.prog;')],
     'lancia'),
    ('il raccordo scrive nella richiesta',
     [('const q = E.quadro(banca, progress, oggi, kind, pesi);',
       'richiesta.disegnata = true; const q = E.quadro(banca, progress, oggi, kind, pesi);')],
     'scrivere nella richiesta'),
    ('la pagina chiede la mappa anche fuori dal raccordo',
     [('/* ---- il collegamento con la pagina',
       'function contaErrori() { return E.quadro(S.banca, S.prog, S.oggi, \'base\', null).totale.daRifare; }\n\n'
       '/* ---- il collegamento con la pagina')],
     'solo dentro il raccordo'),
    ('Inizia apre il runner senza il raccordo',
     [('avviaProgressi(azione, S.mappa.richiesta, (lista, modo, o) => apri(lista, modo, o));',
       'apri(E.coda(S.banca, S.prog, S.oggi, azione.selezione), \'sbagliate\');')],
     'le passa apri'),
    ('il raccordo dichiarato e mai chiamato',
     [('S.mappa.vista = mappaProgressi(S.mappa.richiesta);', 'S.mappa.vista = null;')],
     'disegna la mappa da mappaProgressi'),
    # Dal regime solo (P-47): la mappa c'e', e accanto restano le tabelle di
    # prima. Il raccordo passa tutto, e la seconda classifica si vedrebbe solo
    # guardando la schermata.
    ('la diagnosi di prima accanto alla mappa',
     [('<div id="d-mappa"></div>', '<div id="d-mappa"></div>\n<table id="d-temi"></table>\n<table id="d-voci"></table>')],
     'la diagnosi a due tabelle non c\'e\' piu\''),
    # Il ridisegno (P-80, docs/ridisegno-progetto.md §10.1): i cinque stati e «Allena».
    ('gli stati di una riga con un filtro che non e\' il suo',
     [("stati: E.contaStati(banca, progress, r.filtro)", "stati: E.contaStati(banca, progress, { kind })")],
     'filtro della riga'),
    # P-122: il difetto delle Statistiche visto dalla pagina. La chiamata porta
    # il filtro della riga — il banco lo legge com'e', con JSON —, e il conto
    # lo ignora: e' quello che faceva contaStati() fino al 13 dicembre 2026,
    # che leggeva solo `temi` e `voci` e contava tutta la banca. Il rosso che
    # conta e' quello della somma: i cinque non fanno `n` della riga.
    ('gli stati di ogni riga con il filtro ignorato',
     [("stati: E.contaStati(banca, progress, r.filtro)",
       "stati: E.contaStati(banca, progress, { kind: r.filtro.kind, toJSON: () => r.filtro })")],
     'sommano ai quesiti della riga'),
    ('i cinque stati ricontati in pagina con statoQuesito()',
     [("stati: E.contaStati(banca, progress, r.filtro)",
       "stati: (() => { const o = { mai_visto: 0, debole: 0, incerto: 0, sistemato: 0, ok: 0, totale: 0 }; "
       "for (const it of banca) if ((!r.filtro.kind || it.k === r.filtro.kind) && (!r.filtro.tema || it.t === r.filtro.tema) && (!r.filtro.voce || it.v === r.filtro.voce)) { o[E.statoQuesito(progress[it.id])]++; o.totale++; } return o; })()")],
     'non si ricontano in pagina'),
    ('il totale senza i cinque stati',
     [("totale: { ...q.totale, stati: E.contaStati(banca, progress, { kind }) },", "totale: q.totale,")],
     'portano i cinque stati'),
    ('«Allena» mascherato da «Rifai»',
     [("const lista = E.coda(banca, progress, oggi, { ...riga.filtro, n: 20 });", "const lista = E.coda(banca, progress, oggi, { ...riga.filtro, soloDaRifare: true, n: 20 });")],
     'Allena non e\' Rifai'),
    ('«Allena» senza il tetto di venti',
     [("const lista = E.coda(banca, progress, oggi, { ...riga.filtro, n: 20 });", "const lista = E.coda(banca, progress, oggi, { ...riga.filtro, n: 0 });")],
     'n = 20'),
    ('Inizia su «Allena» confronta la sola lunghezza',
     [("const stessa = adesso.length === preparazione.lista.length && adesso.every((x, i) => x.id === preparazione.lista[i].id);\n  if (!stessa) return { avviata: false, stato: 'cambiata' };\n  avvia(preparazione.lista, 'argomento'",
       "const stessa = adesso.length === preparazione.lista.length;\n  if (!stessa) return { avviata: false, stato: 'cambiata' };\n  avvia(preparazione.lista, 'argomento'")],
     'id e ordine'),
    ('Inizia su «Allena» non rilegge la lista',
     [("const adesso = anteprimaAllenaProgressi(preparazione.riga, richiesta).lista;", "const adesso = preparazione.lista;")],
     'rilegge'),
    ('«Allena» apre il runner senza passare dal raccordo',
     [("    avviaAllenaProgressi(S.allena, S.mappa.richiesta, (lista, modo, o) => apri(lista, modo, o));", "    apri(S.allena.lista, 'argomento', { origine: 'progressi' });")],
     'dal suo raccordo'),
    ('i cinque stati contati anche fuori dal raccordo',
     [("  if (ev.target.closest('[data-avvia-allena]')) {", "  E.contaStati(S.banca, S.prog, { kind: 'base' });\n  if (ev.target.closest('[data-avvia-allena]')) {")],
     'solo dentro il raccordo'),
]


def test_mappa_provata_al_contrario():
    rif = RIFERIMENTO_MAPPA.read_text(encoding='utf-8')
    v = mappa_riferimento()
    rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in v if not x['ok']]
    check('la pagina di riferimento della mappa passa il controllo', not rossi, '; '.join(rossi[:3]))
    # Un banco che non esegue niente passerebbe tutto: si pretende che abbia
    # confrontato le righe e fatto il giro delle azioni.
    check('il banco della mappa ha eseguito il giro, non solo letto i nomi', len(v) >= 150,
          'solo %d verifiche' % len(v))
    for g in ('righe', 'frase', 'azioni', 'raccordo', 'stati', 'allena'):
        check('il banco della mappa ha verifiche del gruppo «%s»' % g, any(x['gruppo'] == g for x in v))
    for cosa, sostituzioni, atteso in ROTTURE_MAPPA:
        rotta = rif
        for vecchio, nuovo in sostituzioni:
            check('rottura della mappa «%s»: si applica alla pagina di riferimento' % cosa, vecchio in rotta,
                  'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
            rotta = rotta.replace(vecchio, nuovo, 1)
        if rotta == rif:
            continue
        vr = verifiche_mappa(rotta)
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura della mappa «%s»: il controllo diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura della mappa «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(rossi[:3]))


# --- 5b-bis. le Statistiche aprono Scegli tu gia' compilato (P-114, R-PORTE-03) --
#
# porte-progetto §4.4 e §6.2: nel regime «porte» «Rifai» e «Allena» aprono
# Scegli tu gia' compilato, con il numero e la lista di oggi (R-MAPPA-15,
# R-MAPPA-18). Il banco della mappa, nel regime «porte», pretende preparaScelta()
# e sceltaDaRiga(riga, azione), e li confronta riga per riga con le anteprime
# di oggi; e il titolo dell'origine sparisce appena il filtro cambia.
RIFERIMENTO_MAPPA_PORTE = RADICE / 'tests' / 'pagina-mappa-progressi-porte.html'
_MAPPA_PORTE = None


def mappa_porte():
    global _MAPPA_PORTE
    if _MAPPA_PORTE is None:
        _MAPPA_PORTE = verifiche_mappa(RIFERIMENTO_MAPPA_PORTE.read_text(encoding='utf-8'))
    return _MAPPA_PORTE


def test_porte_statistiche():
    """R-PORTE-03: «Rifai» e «Allena» aprono Scegli tu gia' compilato, con la
    lista e il numero di oggi su ogni riga della mappa, base e vela, e l'origine
    «da Statistiche» che sparisce quando il filtro cambia."""
    v = mappa_porte()
    rossi = [x['gruppo'] + ' ' + x['nome'] + ' — ' + x.get('extra', '') for x in v if not x['ok']]
    check('Statistiche, porte: la pagina di riferimento passa il banco della mappa nel regime «porte»', not rossi, '; '.join(rossi[:3]))
    vp = [x for x in v if x['gruppo'] == 'porte']
    check('Statistiche, porte: il banco ha provato Scegli tu gia\' compilato riga per riga', len(vp) >= 150, '%d verifiche' % len(vp))
    for x in vp:
        if not x['ok']:
            check('Statistiche, porte: %s' % x['nome'], False, x.get('extra', ''))
    if regime() == 'porte':
        n = sum(x['gruppo'] == 'porte' for x in mappa_app())
        vs = [x for x in mappa_app() if x['gruppo'] == 'porte'] + [
            {'nome': 'il gruppo ha fatto tutte le verifiche', 'ok': n >= len(vp), 'extra': '%d su %d' % (n, len(vp))}]
        for nome, ok, extra in esame_dichiarati('statistiche-porte', vs):
            check('Statistiche, porte, pagina vera: %s' % nome, ok, extra)


ROTTURE_MAPPA_PORTE = [
    ('«Allena» compila «Tutte · 20»', "  const cosa = azione === 'rifai' ? 'rifare' : 'mai';", "  const cosa = azione === 'rifai' ? 'rifare' : 'tutte';",
     'lista e il numero di oggi'),
    ('«Rifai» con il tetto di venti', "n: azione === 'rifai' ? 0 : 20,", 'n: 20,', 'R-MAPPA-15'),
    ('«Rifai» compila «Tutte»', "  const cosa = azione === 'rifai' ? 'rifare' : 'mai';", "  const cosa = azione === 'rifai' ? 'tutte' : 'mai';",
     'R-MAPPA-15'),
    ('Dove non e\' la riga', "  const temi = f.kind === 'base' && f.tema ? [f.tema] : [];", '  const temi = [];', 'lista e il numero di oggi'),
    ('l\'origine senza il filtro della riga', "origine: { da: 'statistiche', filtro: { kind: f.kind, temi, voci, cosa } } };",
     "origine: { da: 'statistiche' } };", 'sparisce'),
    ('senza sceltaDaRiga', 'function sceltaDaRiga(riga, azione) {', 'function sceltaDallaRiga(riga, azione) {', 'dichiara sceltaDaRiga'),
]


def test_porte_statistiche_provato_al_contrario():
    """R-PORTE-03 contro se' stesso: ogni rottura della pagina di riferimento si
    applica ed e' rossa per il suo motivo."""
    rif = RIFERIMENTO_MAPPA_PORTE.read_text(encoding='utf-8')
    for cosa, vecchio, nuovo, atteso in ROTTURE_MAPPA_PORTE:
        check('rottura delle Statistiche «porte» «%s»: si applica alla pagina di riferimento' % cosa, vecchio in rif,
              'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
        if vecchio not in rif:
            continue
        vr = verifiche_mappa(rif.replace(vecchio, nuovo, 1))
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura delle Statistiche «porte» «%s»: il controllo diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura delle Statistiche «porte» «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(rossi[:3]))


# --- 5b''. il Carteggio: preparazione, righe, riepilogo (area 4, D-04) ------------

def banco_carteggio(testo):
    """Le verifiche del Carteggio progettato, eseguite sotto Node sulla pagina data.

    Il banco estrae le cinque funzioni di raccordo e le esegue contro il motore
    e le banche vere: vedi tests/ciclo_carteggio.mjs. Se il banco stesso non
    parte, e' un rosso.
    """
    try:
        # Il regime della pagina, con la regola di tests/regime_pagina.py: nel regime
        # «porte» le attivita' della carta sono le due porte (P-114).
        p = subprocess.run(['node', str(BANCO_CARTEGGIO)], input=json.dumps({'pagina': testo, 'regime': regime_della_pagina(testo)[0]}),
                           capture_output=True, text=True, timeout=120)
        out = json.loads(p.stdout) if p.returncode == 0 else None
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        return [{'gruppo': 'raccordo', 'nome': 'il banco del Carteggio parte', 'ok': False, 'extra': str(e)}]
    if out is None:
        return [{'gruppo': 'raccordo', 'nome': 'il banco del Carteggio parte', 'ok': False,
                 'extra': (p.stderr or '').strip()[-400:]}]
    return out


def verifiche_carteggio(testo):
    """Le verifiche del Carteggio sulla pagina data: la lista di esiti {gruppo, nome, ok, extra}.

    Gruppi: «preparazione», «avvio» e «raccordo» sono di R-SEL-17; «righe» di
    R-FLU-23; «riepilogo» di R-FLU-24; «riprova» di R-FLU-25; «ambito» di
    R-UX-07. Il banco gira sempre, su qualunque pagina: su una senza il
    raccordo dice quale delle cinque funzioni manca, e non ha un giro da
    eseguire — per questo le verifiche si contano anche (`registra_carteggio`).
    """
    js = senza_commenti(testo)
    ambito = [{'gruppo': 'ambito', 'nome': 'la pagina non carica carteggio_e12.json, finche\' Q-AMBITO e\' aperta',
               'ok': 'carteggio_e12' not in js,
               'extra': 'i 50 esercizi entro 12 miglia sono nel cassetto: tirarli fuori e\' una decisione dell\'autore '
                        '(specifica §10, Q-AMBITO), e cambia il pubblico piu\' di ogni scelta di navigazione'}]
    return banco_carteggio(testo) + ambito


_CARTEGGIO_APP = None
_CARTEGGIO_RIF = None


def carteggio_app():
    global _CARTEGGIO_APP
    if _CARTEGGIO_APP is None:
        _CARTEGGIO_APP = verifiche_carteggio(pagina())
    return _CARTEGGIO_APP


def carteggio_riferimento():
    global _CARTEGGIO_RIF
    if _CARTEGGIO_RIF is None:
        _CARTEGGIO_RIF = verifiche_carteggio(RIFERIMENTO_CARTEGGIO.read_text(encoding='utf-8'))
    return _CARTEGGIO_RIF


def registra_carteggio(gruppi):
    """Le verifiche della pagina vera, e il conto contro la pagina di riferimento, gruppo per gruppo.

    E' il conteggio di P-40, P-47, P-12 e P-37: un giro che si ferma a meta' ha
    meno verifiche, e quelle fatte possono essere tutte verdi. La pagina di prima
    di P-21, senza il raccordo, passava con una o due verifiche per gruppo e
    nessun rosso.
    """
    # Nel regime «porte» il conto si fa contro la pagina di riferimento «porte», e le
    # verifiche si dichiarano per gruppo («carteggio-porte:<gruppo>», P-117): fra B-5a e
    # B-5b la pagina vera ha ancora le porte della carta di ieri.
    P = regime() == 'porte'
    v, rif = carteggio_app(), (carteggio_porte() if P else carteggio_riferimento())
    for g in gruppi:
        n, attese = sum(x['gruppo'] == g for x in v), sum(x['gruppo'] == g for x in rif)
        vs = [x for x in v if x['gruppo'] == g] + [
            {'nome': 'il gruppo «%s» ha fatto tutte le verifiche' % g, 'ok': attese > 0 and n >= attese,
             'extra': 'troppo poche verifiche (%d su %d): il banco non ha eseguito il giro della pagina' % (n, attese)}]
        esiti = (esame_dichiarati('carteggio-porte:' + g, vs) if P and g in GRUPPI_CARTEGGIO_PORTE
                 else [(x['nome'], x['ok'], x.get('extra', '')) for x in vs])
        for nome, ok, extra in esiti:
            check('Carteggio: %s' % nome, ok, extra)


def test_carteggio_preparazione():
    """R-SEL-17: la lista annunciata, e quella che Inizia apre, dal motore."""
    registra_carteggio(('preparazione', 'avvio', 'raccordo'))


def test_carteggio_righe():
    """R-FLU-23: le righe di carta e tecniche con lo schema di P-33."""
    registra_carteggio(('righe',))


def test_carteggio_riepilogo():
    """R-FLU-24: riepilogo e revisione di carta e tecniche da dettaglioCarteggio()."""
    registra_carteggio(('riepilogo',))


def test_carteggio_senza_riprova():
    """R-FLU-25: la riprova esatta resta dei quiz. Un gruppo suo, per tenerla
    distinta dal riepilogo: i controlli del riepilogo del Carteggio non sono
    quelli della riprova (R-FLU-10), e non ne prendono il posto."""
    registra_carteggio(('riprova',))


def test_carteggio_ambito():
    """R-UX-07: finche' Q-AMBITO e' aperta, il carteggio entro 12 miglia resta nel cassetto.

    Provato al contrario: una copia della pagina vera, e una della pagina di
    riferimento, che caricano il file sono rosse. Fino a P-50 la prova passava
    anche per il riconoscimento del regime della pagina vera (P-51): con un
    regime solo non c'e' piu' niente da riconoscere.
    """
    registra_carteggio(('ambito',))
    for nome, testo in (('vera', pagina()),
                        ('di riferimento', RIFERIMENTO_CARTEGGIO.read_text(encoding='utf-8'))):
        rotta = testo.replace('</script>', "fetch('/dati/carteggio_e12.json');\n</script>", 1)
        v = verifiche_carteggio(rotta)
        check('Carteggio provato al contrario (pagina %s): una pagina che carica carteggio_e12.json e\' rossa' % nome,
              any(x['gruppo'] == 'ambito' and not x['ok'] for x in v), '')


# Il banco del Carteggio gira anche su una pagina di riferimento, che deve
# passare, e su ciascuna delle sue rotture, che devono fallire nominando il
# difetto. Le rotture restano su di lei e non sulla pagina vera, per la ragione
# di P-40: sostituzioni di testo in un file dell'interfaccia da 200 KB si
# spezzerebbero a ogni suo ritocco, e una rottura che non si applica piu' e' un
# controllo spento. Ogni rottura e' una lista di sostituzioni, applicate in ordine.
_PREP_PROVA = ("const r = E.provaCarteggio(banca, fonte.specchio, fonte.oggi, "
               "{ seme: scelta.seme, nuoviPrima: !!scelta.nuoviPrima });")
ROTTURE_CARTEGGIO = [
    # Il raccordo
    ('il raccordo perde la preparazione',
     [('function preparaCarteggio(scelta, fonte) {', 'function preparaAttivita(scelta, fonte) {')],
     'dichiara preparaCarteggio'),
    ('il raccordo legge S invece della fonte',
     [('const banca = tec ? fonte.tecniche : fonte.banca;', 'const banca = tec ? S.tec : S.cart;')],
     'dipendere solo dai suoi argomenti'),
    ('il raccordo scrive nella fonte',
     [('const tec = attivita === \'tecniche\';', 'const tec = attivita === \'tecniche\';\n  fonte.ultima = attivita;')],
     'scrivere nella fonte'),
    # La preparazione
    ('la prova ricomposta con estrai()',
     [(_PREP_PROVA, _PREP_PROVA + '\n    r.lista = E.estrai(banca, fonte.specchio, fonte.oggi, 4, scelta.seme);')],
     'una sola selezione, E.provaCarteggio()'),
    ('la variante che non arriva al motore',
     [('nuoviPrima: !!scelta.nuoviPrima });', 'nuoviPrima: false });')],
     'una sola selezione, E.provaCarteggio()'),
    # Copiata parola per parola dal motore: con il testo vero passerebbe, ed e'
    # il banco a restituirne un altro (tests/ciclo_carteggio.mjs, in testa).
    ('l\'assunzione di Q-CART4 copiata in pagina',
     [('assunzione: r.assunzione,', 'assunzione: "Un esercizio per argomento è una scelta del sito: il decreto dice soltanto '
       '«quattro quesiti indipendenti». Chiedi alla tua scuola come è composta la prova. '
       'La carta 42/D non ha esercizi di carburante, quindi la prova può chiedere più carte.",')],
     'assunzione'),
    ('le condizioni della prova scritte a mano',
     [('condizioni: r.condizioni,', 'condizioni: { esercizi: 4, minuti: 60, soglia: 3, erroriMax: 1 },')],
     'condizioni'),
    ('le costanti della prova tenute in pagina',
     [('function carteDi(lista)', 'const PROVA_MIN = 60;\n\nfunction carteDi(lista)')],
     'seconda composizione della prova'),
    ('una prova corta chiamata pronta',
     [("stato: r.pronta ? 'pronta' : 'corta',", "stato: 'pronta',")],
     'stato «corta»'),
    # Nata provando il banco contro se' stesso: senza la banca senza carburante
    # nessuna rottura aveva bisogno di quel caso, come la scheda intrecciata di
    # P-31. Il ripiego dichiarato e' una prova pronta (D-01), non una corta.
    ('la prova completata dal resto bloccata come corta',
     [("stato: r.pronta ? 'pronta' : 'corta',", "stato: r.pronta && !r.mancanti.length ? 'pronta' : 'corta',")],
     'banca senza carburante: stato «pronta»'),
    ('i mancanti taciuti su una banca incompleta',
     [('mancanti: r.mancanti, completamento: r.completamento,', 'mancanti: [], completamento: [],')],
     'mancanti'),
    ('le riprese della prova cieca dette zero',
     [('riprese: r.riprese };', 'riprese: r.riprese || [] };')],
     'null, non zero'),
    ('il giro riordinato in pagina',
     [('const lista = g.map((x) => x.e);', 'const lista = g.map((x) => x.e).sort((a, b) => a.id.localeCompare(b.id));')],
     'la lista e\' quella del motore'),
    ('il riconoscimento senza il tetto di 15',
     [('{ n: 15 }', '{ n: 20 }')],
     'fino a 15 testi'),
    ('la lettura fallita presa per uno storico vuoto',
     [("if ((attivita !== 'prova' || scelta.nuoviPrima) && fonte.letturaFallita)", 'if (false && fonte.letturaFallita)')],
     'storico vuoto'),
    # L'avvio
    ('Inizia senza rifare la preparazione',
     [('const ora = preparaCarteggio(preparazione.scelta, fonte);', 'const ora = preparazione;')],
     'dice «cambiata»'),
    ('Inizia apre la pescata di adesso',
     [("  if (ora.lista.length !== ids.length || ora.lista.some((e, i) => e.id !== ids[i])) return { avviata: false, stato: 'cambiata' };\n", ''),
      ('avvia(preparazione.lista, modo, opt);', 'avvia(ora.lista, modo, opt);')],
     'dice «cambiata»'),
    ('un\'identita\' riusata a ogni avvio',
     [('const simUid = uid();', "const simUid = 'carteggio-' + preparazione.attivita;")],
     'due identita'),
    ('il lavoro con l\'orologio della pagina',
     [('inizio: fonte.adesso,', 'inizio: Date.now(),')],
     'l\'orologio della fonte'),
    ('il giro senza le tecniche che porta',
     [('  if (preparazione.motivi) opt.motivi = preparazione.motivi;\n', '')],
     'le tecniche di ogni esercizio'),
    # Le righe
    ('la conclusione con uid nuovi a ogni ritento',
     [('  return { righe, motivo };', '  return { righe: righe.map((r) => ({ ...r, uid: uid() })), motivo };')],
     'riusa gli stessi uid'),
    ('il giudizio rinviato scritto come «da rivedere»',
     [('E.concludiBozza(lavoro, { ts: fonte.ts, quesiti });',
       'E.concludiBozza({ ...lavoro, giudizi: lavoro.giudizi.map((g) => g ?? 0) }, { ts: fonte.ts, quesiti });')],
     'giudizio rinviato'),
    ('la conclusione senza gli esercizi della banca',
     [('E.concludiBozza(lavoro, { ts: fonte.ts, quesiti });', 'E.concludiBozza(lavoro, { ts: fonte.ts });')],
     'gli id della banca'),
    ('la risposta del riconoscimento senza legame',
     [('sim_uid: corsa.simUid,', 'sim_uid: null,')],
     'un sim_uid nuovo'),
    ('la risposta del riconoscimento senza posizione',
     [('sim_uid: corsa.simUid, proposti: corsa.proposti, pos };', 'sim_uid: corsa.simUid };')],
     'proposti e pos'),
    ('le scelte giudicate per inclusione',
     [('mie.size === attese.size && ', '')],
     'esattamente le tecniche'),
    # Il riepilogo
    ('il riepilogo che riconta da se\'',
     [('const quanti = d.conteggi ? d.conteggi[campo] : 0;',
       'const quanti = d.conteggi ? E.attivitaCarteggio(fonte.righe, { tipo }).find((a) => a.id === d.id).righe.filter((r) => r.verdict === 0).length : 0;')],
     'per ricontare'),
    ('l\'esito dato a un allenamento',
     [('esito: d.esito,', 'esito: d.esito || (d.conteggi && d.conteggi.coincidenti != null ? { coincidenti: d.conteggi.coincidenti, '
       'su: d.conteggi.esercizi, soglia: 3, raggiunta: d.conteggi.coincidenti >= 3 } : null),')],
     'un allenamento non ha soglia'),
    ('«Rivedi» con il conto di tutte le schede',
     [('rivedi: quanti ? { filtro, quanti } : null', 'rivedi: quanti ? { filtro, quanti: d.schede.length } : null')],
     '«Rivedi» porta'),
    ('la riprova anche nel Carteggio',
     [('return { stato, tipo, id: d.id,', 'return { riprova: E.erroriSessione(fonte.righe, banca, id), stato, tipo, id: d.id,')],
     'nessuna riprova'),
    ('un legame ambiguo preso per pronto',
     [(": d.ambigua ? 'ambigua' : 'pronto';", ": 'pronto';")],
     'stato «ambigua»'),
    ('la lettura fallita presa per un\'attivita\' sparita',
     [("(fonte.letturaFallita ? 'illeggibile' : 'indisponibile')", "'indisponibile'")],
     'una lettura fallita'),
    ('i mancanti detti «nessuno» senza la banca',
     [('mancanti: d.mancanti, rivedi:', 'mancanti: d.mancanti || [], rivedi:')],
     'null, non «nessuno»'),
    # Il collegamento
    ('una selezione del Carteggio fuori dal raccordo',
     [('function archivia(r) { S.archivio.push(r); }',
       'function archivia(r) { S.archivio.push(r); }\n\nfunction giroDiOggi() { return E.giroTecniche(S.cart, S.cprog); }')],
     'fuori dal raccordo: E.giroTecniche'),
    ('una riga di prova scritta fuori dal raccordo',
     [('    righe.forEach(archivia);',
       "    righe.forEach(archivia);\n    archivia({ _t: 's', uid: S.lavoro.id, kind: 'carteggio', ts: E.isoLocale() });")],
     'righe scritte fuori dal raccordo'),
    ('la revisione filtrata in pagina',
     [('function archivia(r) { S.archivio.push(r); }',
       "function archivia(r) { S.archivio.push(r); }\n\nfunction righeDi(id) { return S.archivio.filter((r) => r._t === 'c' && r.sim_uid === id); }")],
     'non filtra le righe per tipo'),
    ('il riepilogo dichiarato e mai chiamato',
     [("    if (righe.length) S.fine = riepilogoCarteggio({ id: S.lavoro.id, tipo: 'c' }, fonteCarteggio());\n", '')],
     'dichiarate e mai chiamate: riepilogoCarteggio'),
    ('il carteggio entro 12 miglia caricato',
     [('function archivia(r) { S.archivio.push(r); }',
       "function archivia(r) { S.archivio.push(r); }\nfetch('/dati/carteggio_e12.json');")],
     'carteggio_e12'),
]


def test_carteggio_provato_al_contrario():
    """R-FLU-26: il banco del Carteggio contro se' stesso, a ogni esecuzione."""
    rif = RIFERIMENTO_CARTEGGIO.read_text(encoding='utf-8')
    v = carteggio_riferimento()
    rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in v if not x['ok']]
    check('la pagina di riferimento del Carteggio passa il controllo', not rossi, '; '.join(rossi[:3]))
    # Un banco che non esegue niente passerebbe tutto: si pretende che abbia
    # preparato, avviato, concluso e riletto.
    check('il banco del Carteggio ha eseguito il giro, non solo letto i nomi', len(v) >= 230,
          'solo %d verifiche' % len(v))
    for g in ('preparazione', 'avvio', 'righe', 'riepilogo', 'riprova', 'raccordo', 'ambito'):
        check('il banco del Carteggio ha verifiche del gruppo «%s»' % g, any(x['gruppo'] == g for x in v))
    for cosa, sostituzioni, atteso in ROTTURE_CARTEGGIO:
        rotta = rif
        for vecchio, nuovo in sostituzioni:
            check('rottura del Carteggio «%s»: si applica alla pagina di riferimento' % cosa, vecchio in rotta,
                  'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
            rotta = rotta.replace(vecchio, nuovo, 1)
        if rotta == rif:
            continue
        vr = verifiche_carteggio(rotta)
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura del Carteggio «%s»: il controllo diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura del Carteggio «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(rossi[:3]))


# --- 5b-ter. il Carteggio sulle due porte (P-114, B-4b; porte-progetto §5 e §7.2) ---
#
# Nel regime «porte» le attivita' della carta sono 'allenati' — Esercizi
# consigliati, da giroTecnicheDaRivedere() — e 'scegli' — Scegli tu sulla carta,
# da sceltaCarteggio(), il tappeto con «Mai fatti» e «Tutto il foglio» —, accanto
# alla prova e a «Che tecnica serve?». Il banco del Carteggio lo sa dal regime
# letto dalla pagina, e la pagina di riferimento «porte» passa le stesse verifiche
# di preparazione, avvio, righe e riepilogo. Gira sulla pagina vera quando e' nel
# regime «porte».
RIFERIMENTO_CARTEGGIO_PORTE = RADICE / 'tests' / 'pagina-ciclo-carteggio-porte.html'
_CARTEGGIO_PORTE = None


def carteggio_porte():
    global _CARTEGGIO_PORTE
    if _CARTEGGIO_PORTE is None:
        _CARTEGGIO_PORTE = verifiche_carteggio(RIFERIMENTO_CARTEGGIO_PORTE.read_text(encoding='utf-8'))
    return _CARTEGGIO_PORTE


def test_porte_carteggio():
    """R-PORTE-04 e R-SEL-17 nel regime «porte»: Esercizi consigliati e'
    giroTecnicheDaRivedere(); Scegli tu sulla carta e' sceltaCarteggio(), e con
    «Mai fatti» e «Tutto il foglio» il tappeto nell'ordine del foglio; i tre numeri
    dalla stessa chiamata; il foglio finito detto; i mode di oggi."""
    v = carteggio_porte()
    rossi = [x['gruppo'] + ' ' + x['nome'] + ' — ' + x.get('extra', '') for x in v if not x['ok']]
    check('Carteggio, due porte: la pagina di riferimento passa il banco del Carteggio nel regime «porte»', not rossi, '; '.join(rossi[:3]))
    for g in ('preparazione', 'avvio', 'righe', 'riepilogo', 'riprova', 'raccordo'):
        check('Carteggio, due porte: il banco ha verifiche del gruppo «%s»' % g, any(x['gruppo'] == g for x in v))
    check('Carteggio, due porte: il banco ha preparato Esercizi consigliati e Scegli tu sulla carta',
          any('Esercizi consigliati' in x['nome'] for x in v) and any('Scegli tu sulla carta' in x['nome'] for x in v))
    check('Carteggio, due porte: il banco ha eseguito il giro, non solo letto i nomi', len(v) >= 260, 'solo %d verifiche' % len(v))
    if regime() == 'porte':
        registra_carteggio(('preparazione', 'avvio', 'raccordo', 'righe', 'riepilogo'))


_SCEGLI_CARTA = ("    const r = E.sceltaCarteggio(banca, fonte.specchio, { ...dove, cosa: scelta.cosa, n: scelta.n });")
ROTTURE_CARTEGGIO_PORTE = [
    ('Esercizi consigliati chiama giroTecniche', [('const g = E.giroTecnicheDaRivedere(banca, fonte.specchio);',
                                                  'const g = E.giroTecniche(banca, fonte.specchio);')], 'giroTecnicheDaRivedere'),
    ('il tappeto fuori dall\'ordine del foglio', [(_SCEGLI_CARTA, _SCEGLI_CARTA + "\n    if (r.modo === 'tappeto') r.lista = [...r.lista].reverse();")],
     'nel suo ordine'),
    ('i tre numeri di Scegli tu rifatti in pagina', [('      conteggi: r.conteggi, modo: r.modo };',
                                                     '      conteggi: { tutti: banca.length, mai: r.lista.length, rivedere: 0 }, modo: r.modo };')], 'stessa sceltaCarteggio'),
    ('il foglio finito spegne il pulsante in silenzio', [("stato: r.lista.length ? 'pronta' : r.motivo,", "stato: r.lista.length ? 'pronta' : 'vuota',")],
     'foglio finito'),
    ('Scegli tu ignora il filtro', [('{ ...dove, cosa: scelta.cosa, n: scelta.n }', '{ cosa: scelta.cosa, n: scelta.n }')], 'con la scelta com'),
    ('Scegli tu apre sempre quattro esercizi', [('{ ...dove, cosa: scelta.cosa, n: scelta.n }', '{ ...dove, cosa: scelta.cosa, n: 4 }')], 'con la scelta com'),
    ('Scegli tu scrive sempre «tappeto»', [("  const modo = preparazione.attivita === 'scegli' ? preparazione.modo",
                                            "  const modo = preparazione.attivita === 'scegli' ? 'tappeto'")], 'modalita\''),
    ('Esercizi consigliati senza le tecniche da rivedere', [('      motivi: g.map((x) => x.tecniche), daRivedere: g.map((x) => x.daRivedere) };',
                                                           '      motivi: g.map((x) => x.tecniche) };')], 'giroTecnicheDaRivedere()'),
    ('Scegli tu sulla carta con un\'attivita\' di ieri', [("  if (attivita === 'scegli') {", "  if (attivita === 'tappeto') {")], 'si esegue'),
]


def test_porte_carteggio_provato_al_contrario():
    """R-FLU-26 nel regime «porte»: ogni rottura della pagina di riferimento del
    Carteggio «porte» si applica ed e' rossa per il suo motivo."""
    rif = RIFERIMENTO_CARTEGGIO_PORTE.read_text(encoding='utf-8')
    for cosa, sostituzioni, atteso in ROTTURE_CARTEGGIO_PORTE:
        rotta = rif
        for vecchio, nuovo in sostituzioni:
            check('rottura del Carteggio «porte» «%s»: si applica alla pagina di riferimento' % cosa, vecchio in rotta,
                  'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
            rotta = rotta.replace(vecchio, nuovo, 1)
        if rotta == rif:
            continue
        vr = verifiche_carteggio(rotta)
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura del Carteggio «porte» «%s»: il controllo diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura del Carteggio «porte» «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(rossi[:3]))


# --- 5c. il client degli account, in un browser vero (§12 del progetto del client) --
#
# docs/account-client-progetto.md §12 chiede controlli che guardano la pagina
# viva — storage, rete, cookie, offline — e che una lettura del sorgente non
# puo' fare. Il banco (tests/client_account.mjs) guida Chrome headless con il
# suo protocollo, serve il sito come l'host e avvia accanto il server degli
# account vero. La misura che ha scelto questa strada, il suo costo e che cosa
# non copre sono nel §12, «Il banco».
#
# Un regime solo, dal 30 settembre 2026 (P-40). Fino a P-18 i regimi erano
# due, con il meccanismo dei quiz e del ciclo: la pagina senza account doveva
# mantenere la promessa di allora, quella con indirizzoApi() (account-progetto
# §7.4) il contratto del progetto del client. P-18 ha portato il client nella
# pagina vera, e da qui una pagina che non dichiara indirizzoApi() e' rossa:
# nel controllo statico qui sotto, e in ogni gruppo del banco, che la guida come
# una pagina con il client.
#
# La pagina di riferimento resta, e non per nostalgia: e' lei che porta le
# rotture e le varianti, cioe' il banco provato contro i propri verdi e rossi
# falsi. Le rotture sono sostituzioni di testo in una pagina piccola e scritta
# per il banco; sulla pagina vera, da 200 KB e dell'interfaccia, si
# spezzerebbero a ogni ritocco di ui/*, e un controllo che si spegne da solo
# quando cambia la pagina e' il verde a copertura zero.
BANCO_CLIENT = RADICE / 'tests' / 'client_account.mjs'
# Dal 12 dicembre 2026 (P-118) la pagina di riferimento del client e' quella del
# menu nuovo, tests/pagina-client-porte.html, con la sua porta. Fino ad allora
# erano due: quella del ridisegno, tests/pagina-client-ridisegno.html, che
# portava le rotture del client dal 20 ottobre (P-89, quando a sua volta aveva
# preso quelle di tests/pagina-client-account.html), e questa, che dal 7
# dicembre (P-113) portava i controlli del menu nuovo. Le rotture e le varianti
# del ridisegno sono passate qui una per una (CHANGELOG, P-118).
RIFERIMENTO_CLIENT = RADICE / 'tests' / 'pagina-client-porte.html'
PORTA_RIFERIMENTO = RADICE / 'tests' / 'pagina-porta-app-porte.html'
# I controlli del menu nuovo che non stanno in un altro elenco (P-113, B-4a): il
# modulo unico (C-24, R-ACC-87 e 88) e il selettore di Esame (N-01:esame,
# R-ESAME-01). Fino a P-118 giravano solo sulla pagina di riferimento del menu
# nuovo; ora anche sulla pagina vera (porte-progetto §7.12, nota per la regia).
GRUPPI_DEL_MENU = ['C-24', 'N-01:esame']
GRUPPI_CLIENT = ['C-01', 'C-02', 'C-03', 'C-04', 'C-05', 'C-06', 'C-07', 'C-08', 'C-21', 'C-10', 'C-11', 'C-12',
                 'C-13', 'C-14', 'C-15', 'C-16', 'C-17', 'F-01', 'C-20', 'C-22']
# Quante verifiche fa ogni gruppo quando arriva in fondo, sulla pagina di
# riferimento: meno vuol dire che il giro si e' fermato prima e che una parte
# dei controlli non e' stata eseguita, cioe' un verde a copertura parziale.
VERIFICHE_CLIENT = {'C-01': 28, 'C-02': 16, 'C-03': 11, 'C-04': 20, 'C-05': 13, 'C-06': 15, 'C-07': 17, 'C-08': 18,
                    'C-21': 17, 'C-10': 10, 'C-11': 8, 'C-12': 9, 'C-13': 8, 'C-14': 3, 'C-15': 12, 'C-16': 23, 'C-17': 10,
                    'C-13:scarica': 7, 'C-08:cancella': 8, 'C-15:segnali': 7,
                    'C-19:senza': 4, 'C-19:ricarica': 4, 'C-19:scadenza': 4, 'C-19:guasto': 3, 'C-19:giudizio': 5,
                    'C-19:uscita': 4, 'C-19:schede': 4, 'F-01': 21, 'C-20': 5, 'C-22': 8, 'C-10:avvio': 6,
                    'C-23:specchio': 5, 'C-23:coda': 5,
                    'C-25:ritorno': 5, 'C-25:home': 5, 'C-25:fuoco': 3, 'C-25:testi': 3, 'C-25:esito': 5,
                    'C-26:esame': 6, 'C-26:conto': 4, 'C-26:largo': 3, 'C-26:riepilogo': 5, 'C-26:simulazione': 5, 'C-26:uscite': 5, 'C-26:etichette': 3,
                    'C-27:barra': 4, 'C-27:fuoco': 2, 'C-27:ombre': 3, 'C-27:segni': 2, 'C-27:avatar': 3, 'C-27:colonna': 2,
                    'C-28:scelte': 1, 'C-28:uscite': 2, 'C-28:termina': 1, 'C-28:titolo': 5, 'C-28:statistiche': 3, 'C-28:porte': 2,
                    'C-28:nome': 2, 'C-28:pillole': 2, 'C-28:temi': 1, 'C-28:segnali': 1, 'C-28:carta': 1, 'C-28:ricerca': 1,
                    'C-29:esame': 4, 'C-29:piena': 4, 'C-29:data': 7, 'C-29:ultime': 5, 'C-29:sessioni': 3, 'C-29:mappa': 4, 'C-29:nomi': 5,
                    'C-30:modulo': 6, 'C-30:sbagliato': 5, 'C-30:striscia': 5, 'C-30:profilo': 5, 'C-30:porte': 5, 'C-30:info': 3,
                    'C-30:legali': 6, 'C-30:uscita': 2}
# Le tre scelte che fino a P-46 nessun gruppo premeva (R-ACC-63): sono parti dei
# loro gruppi, e girano con loro, ma le verifiche portano il nome della parte e
# hanno un controllo ciascuna, cosi' la specifica le nomina una per una.
SCELTE_CLIENT = ['C-13:scarica', 'C-08:cancella', 'C-15:segnali']
# Le raccolte nuove spente sul server (P-86, account-progetto §2.7-bis): una
# parte di C-10, che importa un file con una riga d'avvio. Dal P-88 la prova
# nei due versi su ogni pagina: a raccolta spenta la riga e' scartata con il
# suo motivo, a raccolta accesa arriva. Fino a P-88 il verso lo decideva la
# pagina: spenta per quella vera, accesa per quelle di riferimento.
PARTI_RACCOLTE = ['C-10:avvio']
# C-19, la bozza del carteggio (P-34, §9.4 del progetto del client): le verifiche
# portano il nome della parte, e ognuna ha il suo conto. Sulla pagina vera la
# bozza non c'e' ancora: finche' il difetto e' dichiarato in
# docs/eccezioni-interfaccia.md («Difetti aperti dichiarati») il banco esegue
# `senza`, che deve essere verde, e la parte che dimostra il difetto; tolta la
# dichiarazione, tutto il gruppo, verde.
PARTI_BOZZA = ['C-19:senza', 'C-19:ricarica', 'C-19:scadenza', 'C-19:guasto', 'C-19:giudizio', 'C-19:uscita', 'C-19:schede']
# I due conti che P-81 ha trovato e corretto nella sua copia (ridisegno-progetto
# §10.1, «Riparato nella copia»), fissati da P-89 sulla pagina vera: una risposta
# senza account che entra una volta sola nello specchio (R-ARCH-20), e una coda
# con una risposta e un segnalibro detta «1 risposta da inviare» (R-SEGNO-04).
PARTI_CONTI = ['C-23:specchio', 'C-23:coda']
# Le loro rotture, sulla pagina di riferimento del client: (che cosa, parti,
# sostituzioni, parola che il rosso deve contenere). Ognuna e' il difetto che
# P-81 ha trovato, rifatto: la risposta applicata due volte, e la coda contata
# riga per riga invece che risposta per risposta.
ROTTURE_CONTI = [
    ('una risposta applicata due volte allo specchio', ['C-23:specchio'],
     [('  E.applica(S.prog, it.id, giusta, riga.ms, riga.ts.slice(0, 10), riga.ts);\n',
       '  E.applica(S.prog, it.id, giusta, riga.ms, riga.ts.slice(0, 10), riga.ts);\n  E.applica(S.prog, it.id, giusta, riga.ms, riga.ts.slice(0, 10), riga.ts);\n')],
     'ripiega'),
    ('il segnalibro contato fra le risposte da inviare', ['C-23:coda'],
     [('    const d = daInviare(righe, coda);\n    const avvio', '    const d = { ...daInviare(righe, coda), risposte: coda.daInviare.length };\n    const avvio')],
     '1 risposta da inviare'),
]

# La prova di carteggio interrotta, il ritorno e la fine (P-123, C-1 della riga 54): il
# vicolo cieco della prova lasciata a meta' (P-121 n. 1), `/` che saltava al Carteggio con
# una bozza aperta (n. 2), il fuoco sul campo (P-120 n. 6), l'esito della prova e i plurali
# (n. 7), i testi del Carteggio (n. 16 e la nota della decisione 6). Le parti girano sulla
# pagina vera e su quella di riferimento; ognuna ha la sua rottura, rossa per il suo motivo.
PARTI_PROVA = ['C-25:ritorno', 'C-25:home', 'C-25:fuoco', 'C-25:testi', 'C-25:esito']
ROTTURE_PROVA = [
    ('«Torna al Carteggio» che riapre la preparazione', ['C-25:ritorno'],
     [("  vai('/?sezione=carteggio');\n  const b = document.querySelector('#c-ripresa [data-ripresa]');",
       "  apriPrepCarta('prova');\n  const b = document.querySelector('#c-ripresa [data-ripresa]');")],
     'non alla preparazione'),
    ('la preparazione che offre ancora «Inizia la prova» con una prova in corso', ['C-25:ritorno'],
     [("  if (inPrep) { $('c-start').hidden = true; $('c-esercizi').hidden = true; }\n", '')],
     'vicolo cieco'),
    ('con una bozza `/` che salta al Carteggio', ['C-25:home'],
     [("  catch { S.bozze = null; S.erroreBozze = true; }\n  dipingiRipresa();\n",
       "  catch { S.bozze = null; S.erroreBozze = true; }\n  dipingiRipresa();\n  if (S.bozze && S.bozze.length) vai('/?sezione=carteggio');\n")],
     'indirizzo /?sezione=carteggio'),
    ('con una bozza la prova che si riapre da sola', ['C-25:home'],
     [("  catch { S.bozze = null; S.erroreBozze = true; }\n  dipingiRipresa();\n",
       "  catch { S.bozze = null; S.erroreBozze = true; }\n  dipingiRipresa();\n  if (S.bozze && S.bozze.length) riapriBozza();\n")],
     'riaperto da solo'),
    ('il fuoco sul campo all\'apertura di un esercizio', ['C-25:fuoco'],
     [("  $('c-pos').focus({ preventScroll: true });\n}", "  $('c-input').focus();\n}")],
     'TEXTAREA#c-input'),
    ('«Q-CART4» nella preparazione della simulazione', ['C-25:testi'],
     [('giusti. ${E.PROVA_CARTEGGIO.assunzione}`', 'giusti. Q-CART4: ${E.PROVA_CARTEGGIO.assunzione}`')],
     'Q-CART4'),
    ('il carteggio detto «la prima prova» nel Carteggio', ['C-25:testi'],
     [("textContent = `Quattro esercizi sulla carta, a tempo, come all'esame.`;",
       "textContent = `Quattro esercizi sulla carta, a tempo, come all'esame. È la prima prova dell'esame, e va superata per andare avanti.`;")],
     'prima prova'),
    ('l\'esito piu\' piccolo del titolo', ['C-25:esito'],
     [('<h1 tabindex="-1">${titolo}</h1><p>', '<h1 tabindex="-1">Prova consegnata</h1><p>${titolo} · ')],
     'scritta piu'),
    ('«1 risultati scritti»', ['C-25:esito'],
     [("${pl(scritti, 'risultato scritto', 'risultati scritti')}", '${scritti} risultati scritti')],
     '1 risultati'),
    ('la data della prova scritta come la scrive la macchina', ['C-25:esito'],
     [('${quandoCarta(x.fine)} · ${pl(x.n', '${new Date(x.fine).toISOString().slice(0, 16)} · ${pl(x.n')],
     'data che si legge'),
]

# Il runner dei quiz, il riepilogo ed Esame (P-124, C-2 della riga 54): la riga del carteggio
# sotto «Inizia la prova» e «la prima prova» in Esame (P-121 n. 5, nota della decisione 6 di
# P-120), il selettore che si leggeva dal solo colore e l'avviso che con l'account spariva
# (P-120 n. 28), il runner stirato al computer (n. 25), il titolo e le uscite del riepilogo
# (n. 26), il tempo e la consegna della simulazione (n. 27), il seguito del risultato (P-121
# n. 19), le etichette rimaste (P-120 n. 34). Dopo un errore al telefono e' di T-10, Esame con
# la vela accesa di T-12. Ogni parte ha la sua rottura, rossa per il suo motivo.
PARTI_C26 = ['C-26:esame', 'C-26:conto', 'C-26:largo', 'C-26:riepilogo', 'C-26:simulazione', 'C-26:uscite', 'C-26:etichette']
_ESAME_RIGA = ('  <p><a class="da-solo" href="/?sezione=carteggio" data-v="carteggio" data-esame-carteggio>Il carteggio ha la sua Simulazione d\'esame nel Carteggio →</a></p>\n'
               '  <p id="esame-accesso" data-ruolo="avviso"></p>\n'
               '  <button id="esame-start" data-ruolo="principale" disabled>Inizia la prova</button>')
ROTTURE_C26 = [
    ('in Esame la riga del carteggio sotto «Inizia la prova»', ['C-26:esame'],
     [(_ESAME_RIGA, '\n'.join(_ESAME_RIGA.split('\n')[1:] + _ESAME_RIGA.split('\n')[:1]))],
     'dopo «Inizia la prova»'),
    ('il selettore della vela che dice lo stato con il solo colore', ['C-26:esame'],
     [("  $('esame-vela').insertAdjacentHTML('beforeend', ` <span aria-hidden=\"true\">${vela ? 'Acceso' : 'Spento'}</span>`);\n", '')],
     'in parole'),
    ('in Esame il carteggio detto «la prima prova»', ['C-26:esame'],
     [('data-esame-carteggio>Il carteggio ha la sua', 'data-esame-carteggio>Il carteggio, la prima prova dell\'esame, ha la sua')],
     'prima prova'),
    ('«Com\'e\' fatto l\'esame» che comincia dal carteggio', ['C-26:esame'],
     [("textContent = p ? `Il quiz base ha ${p.base.n}", "textContent = p ? `La prova di carteggio viene prima. Il quiz base ha ${p.base.n}")],
     'ordine quiz base'),
    ('con l\'account l\'avviso di Esame che sparisce', ['C-26:conto'],
     [("  $('esame-accesso').textContent = ACCESSO();", "  $('esame-accesso').textContent = ACCESSO(); $('esame-accesso').hidden = !!S.conto;")],
     'parla dell\'account'),
    ('con l\'account Esame che parla delle simulazioni «in questa pagina»', ['C-26:conto'],
     [("  $('esame-accesso').textContent = ACCESSO();", "  $('esame-accesso').textContent = ACCESSO() + (S.conto ? ' Non hai concluso simulazioni dei quiz in questa pagina.' : '');")],
     'in questa pagina'),
    ('al computer le risposte su tre colonne', ['C-26:largo'],
     [('#r-ans .ans{display:block;width:100%}#r-ans{max-width:var(--testo-max)}', '#r-ans .ans{display:inline-block;width:32%}#r-ans{max-width:1200px}')],
     'in una colonna'),
    ('al computer «Avanti» largo tutta la riga', ['C-26:largo'],
     [('#r-ans .ans{display:block;width:100%}', '#r-next{width:1200px}#r-ans .ans{display:block;width:100%}')],
     '«Avanti»'),
    ('«Attivita\' interrotta» anche a chi ha finito', ['C-26:riepilogo'],
     [("<h1 tabindex=\"-1\">${M ? 'Attività interrotta' : 'Attività conclusa'}</h1>", "<h1 tabindex=\"-1\">${'Attività interrotta'}</h1>")],
     'conclusa'),
    ('una quarta uscita nel riepilogo: «Scegli un\'altra attivita\'»', ['C-26:riepilogo'],
     [("  const uscite = `${principale}${rivedere}", "  const uscite = `${principale}${rivedere}<button data-ciclo=\"altra\">Scegli un'altra attività</button>")],
     'al piu\' tre uscite'),
    ('il tempo della simulazione nel colore d\'avviso da subito', ['C-26:simulazione'],
     [('#r-tag button{margin:var(--s-4)}', '#r-tag button{margin:var(--s-4)}#r-time{color:#b3261e}')],
     'colore d\'avviso'),
    ('la conferma della consegna che non dice il prezzo', ['C-26:simulazione'],
     [(" + (mancano ? ` ${mancano} ${mancano === 1 ? 'domanda è' : 'domande sono'} senza risposta: con domande senza risposta la prova non è superata.` : '');", ";")],
     'senza risposta'),
    ('il risultato della simulazione senza «Rifai la simulazione»', ['C-26:simulazione'],
     [("    ${u.sim && !fase ? '<p><button data-ciclo=\"rifai\">Rifai la simulazione</button></p>' : ''}", '')],
     'Rifai la simulazione'),
    # P-129 (R-UX-11): il risultato di una simulazione al telefono, con le uscite nel primo
    # schermo sopra la barra delle sezioni. La prima rottura e' il difetto della
    # pagina vera — la barra sopra le uscite perche' qualcosa le spinge giu': qui l'invito a
    # conservare la prova messo prima di loro —, la seconda e' quella di prima della pagina
    # di riferimento: il risultato in fondo al runner, sotto la domanda; la terza rimette la
    # barra delle sezioni sul risultato al telefono.
    ('il risultato della simulazione con l\'invito a conservare la prova prima delle uscite', ['C-26:uscite'],
     [("      ${uscite}\n      ${M ? '<p>Le domande senza risposta", "      ${invito}${uscite}\n      ${M ? '<p>Le domande senza risposta"),
      ("      ${conservazione}${invito}<p>Puoi concludere qui.</p>`;\n  } else {\n    delete", "      ${conservazione}<p>Puoi concludere qui.</p>`;\n  } else {\n    delete")],
     'a 375×812'),
    ('il risultato della simulazione in fondo al runner, sotto la domanda', ['C-26:uscite'],
     [('#quizrun:has(> #r-fine.on[data-sim]) > :not(#r-fine){display:none}', '')],
     'a 375×812'),
    ('la barra delle sezioni sul risultato della simulazione, al telefono', ['C-26:uscite'],
     [('#quizrun:has(> #r-fine.on[data-sim]) > :not(#r-fine){display:none}',
       '#quizrun:has(> #r-fine.on[data-sim]) > :not(#r-fine){display:none}\n@media (max-width: 899px){body.in-attivita:has(#r-fine.on[data-sim]) #barra{display:grid}}')],
     'la barra delle sezioni non c\'e\''),
    ('dalle tecniche il ritorno «Torna ad Allenati · Carteggio»', ['C-26:etichette'],
     [("  $('prep-carta-chiudi').setAttribute('aria-label', ritornoDi(origine));", "  $('prep-carta-chiudi').setAttribute('aria-label', che === 'tecniche' ? 'Torna ad Allenati · Carteggio' : ritornoDi(origine));")],
     'Torna al Carteggio'),
]


# Il sistema visivo (P-125, C-3 della riga 54): la voce attiva della barra (P-121 n. 11,
# decisione 9), il contorno sui titoli che prendono il fuoco da script (P-120 n. 11), le
# ombre e le sfocature (n. 39, decisione 8), l'icona di «Accedi» (P-121 n. 17), le emoji
# (P-120 n. 35), e al computer il pulsante pieno largo tutta la colonna e il titolo del
# runner fuori dalla colonna (docs/collaudo-c2). I 768 px sono di T-07. Ogni parte ha la
# sua rottura, rossa per il suo motivo.
PARTI_C27 = ['C-27:barra', 'C-27:fuoco', 'C-27:ombre', 'C-27:segni', 'C-27:avatar', 'C-27:colonna']
_BARRA_ATTIVA = '#barra a[aria-current="page"]{color:var(--acc);font-weight:var(--w-700);border-bottom-color:var(--acc)}'
ROTTURE_C27 = [
    ('la voce attiva della barra con lo stesso peso delle altre', ['C-27:barra'],
     [('#barra a{color:var(--ink-3);font-weight:var(--w-600);', '#barra a{color:var(--ink-3);font-weight:var(--w-700);'),
      ('@media (max-width: 899px){#barra a{font-weight:var(--w-600);', '@media (max-width: 899px){#barra a{font-weight:var(--w-700);')],
     'pesa'),
    ('la voce attiva distinta dalla sola barretta, come prima', ['C-27:barra'],
     [('#barra a{color:var(--ink-3);', '#barra a{color:#0b4f6c;')],
     'dall\'attiva'),
    ('le voci non attive troppo chiare sul fondo', ['C-27:barra'],
     [('#barra a{color:var(--ink-3);', '#barra a{color:#9aa9b0;')],
     'sul fondo'),
    ('il contorno del browser sui titoli che prendono il fuoco', ['C-27:fuoco'],
     [(':is(h1,h2,h3)[tabindex="-1"]:focus{outline:none}', '')],
     'contorno'),
    ('un\'ombra a riposo sull\'azione principale', ['C-27:ombre'],
     [(':is(h1,h2,h3)[tabindex="-1"]:focus{outline:none}', ':is(h1,h2,h3)[tabindex="-1"]:focus{outline:none}button[data-ruolo="principale"]{box-shadow:0 10px 22px -12px #0a4f6e80}')],
     'fuori da una finestra'),
    ('una sfocatura sotto la barra', ['C-27:ombre'],
     [(':is(h1,h2,h3)[tabindex="-1"]:focus{outline:none}', ':is(h1,h2,h3)[tabindex="-1"]:focus{outline:none}#barra{backdrop-filter:blur(12px)}')],
     'blur'),
    ('un pulsante che si solleva al passaggio', ['C-27:ombre'],
     [(':is(h1,h2,h3)[tabindex="-1"]:focus{outline:none}', ':is(h1,h2,h3)[tabindex="-1"]:focus{outline:none}button:hover{transform:translateY(-2px)}')],
     'transform'),
    ('l\'emoji ⚠ nella nota prima della risposta', ['C-27:segni'],
     [("  $('r-nbp').textContent = it.nbp || '';", "  $('r-nbp').textContent = it.nbp ? '⚠ ' + it.nbp : '';")],
     '⚠'),
    ('«Accedi» con l\'icona di Info', ['C-27:avatar'],
     [('<use href="#i-persona"/></svg><span id="conto-etichetta">', '<use href="#i-info"/></svg><span id="conto-etichetta">')],
     'i-info'),
    ('con l\'account l\'icona dell\'avatar che sparisce', ['C-27:avatar'],
     [("  $('conto-etichetta').textContent = 'Account';", "  $('conto-porta').textContent = 'Account';")],
     'stessa icona'),
    ('al computer l\'azione principale larga tutta la colonna', ['C-27:colonna'],
     [(':is(h1,h2,h3)[tabindex="-1"]:focus{outline:none}', ':is(h1,h2,h3)[tabindex="-1"]:focus{outline:none}@media (min-width:900px){button[data-ruolo="principale"]{display:block;width:100%}}')],
     'al piu\' 400 px'),
    ('al computer il titolo del runner fuori dalla colonna della domanda', ['C-27:colonna'],
     [(':is(h1,h2,h3)[tabindex="-1"]:focus{outline:none}', ':is(h1,h2,h3)[tabindex="-1"]:focus{outline:none}@media (min-width:900px){#r-text{margin-left:360px}}')],
     'bordo sinistro'),
]

# P-126 (C-4): Allenati e le preparazioni, in Chrome (gruppo C-28 del banco del client;
# docs/collaudo-p120 n. 5, 13, 14, 17, 18, 19 e note 1, 2, 5; collaudo-p121 n. 3, 6, 7, 13, 14,
# decisioni 4, 5, 7, 8). Sulla pagina di `main` ogni parte era rossa al primo passo: le scelte
# a 912–961 px su 812, i ritorni «Torna ad Allenati» in fondo, «×» nei runner della carta e
# dei Segnali, il titolo «Scegli tu» al posto del tema, «Prova 155 mai visti», i pulsanti delle
# porte che ripetono il titolo, «Allenati con 10 domande», le pillole larghe 173/162 px e gli
# zeri selezionabili, i temi su due colonne, «Gioca ai Segnali» su tre righe, la carta
# allineata a sinistra, e «Numeri che lo completano» sopra una lista vuota. C-28:statistiche
# vuole la mappa delle Statistiche, che la pagina di riferimento del client non ha: gira sulla
# pagina vera, e la sua rottura si applica a una copia della pagina vera (ROTTURE_C28_APP).
PARTI_C28 = ['C-28:scelte', 'C-28:uscite', 'C-28:termina', 'C-28:titolo', 'C-28:statistiche', 'C-28:porte',
             'C-28:nome', 'C-28:pillole', 'C-28:temi', 'C-28:segnali', 'C-28:carta', 'C-28:ricerca']
PARTI_C28_RIF = [x for x in PARTI_C28 if x != 'C-28:statistiche']

ROTTURE_C28 = [
    ('la testa della preparazione alta uno schermo, come prima', ['C-28:scelte'],
     [('[data-preparazione]{max-width:860px;', '#prep-testa,#prep-carta-testa{min-height:calc(100svh - 72px)}\n[data-preparazione]{max-width:860px;')],
     'su 812'),
    ('il ritorno con il nome di prima, «Torna ad Allenati»', ['C-28:uscite'],
     [("  $('prep-chiudi').textContent = frecciaDi(P.origine);", "  $('prep-chiudi').textContent = ritornoDi(P.origine);")],
     'il ritorno dice'),
    ('il ritorno in fondo, dopo «Inizia»', ['C-28:uscite'],
     [('  <button data-prep="chiudi" id="prep-chiudi" class="prep-ritorno"></button>\n', ''),
      ('  <button id="start" data-ruolo="principale">Inizia</button>', '  <button id="start" data-ruolo="principale">Inizia</button>\n  <button data-prep="chiudi" id="prep-chiudi" class="prep-ritorno"></button>')],
     'il primo controllo'),
    ('Esc che non chiude la preparazione', ['C-28:uscite'],
     [("  if (!$('prep').hidden || !$('prep-carta').hidden) return indietro();\n", '')],
     'Esc non chiude'),
    ('«×» nel runner della carta', ['C-28:termina'],
     [('<button id="c-close" aria-label="Termina e torna al Carteggio">Termina</button>', '<button id="c-close" aria-label="Termina e torna al Carteggio">×</button>')],
     'carta: «×»'),
    ('il titolo della preparazione «Scegli tu», non la selezione', ['C-28:titolo'],
     [("    $('prep-titolo').textContent = P.modo === 'scegli' ? titoloScelta(P) : TITOLI_MODO[P.modo];", "    $('prep-titolo').textContent = TITOLI_MODO[P.modo];")],
     'titolo «Scegli tu»'),
    ('nel runner il titolo di prima, «Scegli tu · Quiz base»', ['C-28:titolo'],
     [(" : fase.titolo || `${TITOLI_MODO[mode] || 'Quiz'} · Quiz ${kind}`;", " : `${TITOLI_MODO[mode] || 'Quiz'} · Quiz ${kind}`;")],
     '#r-title'),
    ('il pulsante della porta che ripete il titolo', ['C-28:porte'],
     [('<button data-porta="allenati" data-ruolo="principale">Prepara l’allenamento</button>', '<button data-porta="allenati" data-ruolo="principale">Allenamento consigliato</button>')],
     'ripete il titolo'),
    ('nella Home «Allenati con 10 domande»', ['C-28:nome'],
     [('<button data-breve data-rotta-start disabled class="solo-telefono">Allenamento consigliato</button>', '<button data-breve data-rotta-start disabled class="solo-telefono">Allenati con 10 domande</button>')],
     'Allenati con 10 domande'),
    ('le scelte larghe quanto la parola', ['C-28:pillole'],
     [('#prep-controlli fieldset,#c-scelta fieldset{display:grid;', '#prep-controlli fieldset,#c-scelta fieldset{display:block;')],
     'larghezze'),
    ('le scelte a zero che si scelgono', ['C-28:pillole'],
     [("(P.cosa || 'tutte') === k, !!pr.conteggi && !c[k])).join('');", "(P.cosa || 'tutte') === k)).join('');")],
     'si sceglie'),
    ('i temi su una colonna al computer', ['C-28:temi'],
     [('@media(min-width:1000px){#temi{display:grid;', '@media(min-width:9999px){#temi{display:grid;')],
     'sulla prima riga'),
    ('il pulsante dei Segnali che va a capo', ['C-28:segnali'],
     [('[data-preparazione]{max-width:860px;', '#segnali-riquadro button{width:72px}\n[data-preparazione]{max-width:860px;')],
     'righe'),
    ('le preparazioni della carta allineate a sinistra', ['C-28:carta'],
     [('[data-preparazione]{max-width:860px;', '#prep-carta{margin-left:0!important}\n[data-preparazione]{max-width:860px;')],
     'dal centro'),
    ('«Numeri che lo completano» sopra una lista vuota', ['C-28:ricerca'],
     [("+ (r.parziali.length ? `<h3>Numeri che lo completano</h3>", "+ (true ? `<h3>Numeri che lo completano</h3>")],
     'Numeri che lo completano'),
]

# Sulla pagina vera, perche' la pagina di riferimento non ha la mappa delle Statistiche.
ROTTURE_C28_APP = [
    ('«Prova N mai visti» al posto di «Allena i N mai visti»', ['C-28:statistiche'],
     [("`Allena i ${n} mai visti`", "`Prova ${n} mai visti`")],
     'Prova'),
]

# P-127 (C-5): la Home e le Statistiche, in Chrome (gruppo C-29 del banco del client;
# docs/collaudo-p120 n. 20, 21, 22, 23, 24 e decisioni 6 e 9 con la nota della 6;
# collaudo-p121 n. 4, 9, 10, 18 e decisioni 2 e 6). C-29:esame e C-29:piena girano anche sulla
# pagina di riferimento del client; le altre parti vogliono le Statistiche con la mappa e un
# account, che la pagina di riferimento non ha: girano sulla pagina vera, e le loro rotture si
# applicano a una copia della pagina vera (ROTTURE_C29_APP), come C-28:statistiche.
PARTI_C29 = ['C-29:esame', 'C-29:piena', 'C-29:data', 'C-29:ultime', 'C-29:sessioni', 'C-29:mappa', 'C-29:nomi']
PARTI_C29_RIF = ['C-29:esame', 'C-29:piena']

ROTTURE_C29 = [
    ('al computer il carteggio davanti alle altre parti, come prima', ['C-29:esame'],
     [("le prove sono tre: il quiz base, il quiz vela se prendi anche la vela, e il carteggio.", "le prove sono tre: il carteggio, il quiz base e, se prendi anche la vela, il quiz vela.")],
     'il carteggio davanti'),
    ('il pannello del carteggio che dice «si comincia da qui»', ['C-29:esame'],
     [("`La prova di carteggio: ${P.esercizi}", "`All'esame si comincia da qui, e va superato per andare avanti: ${P.esercizi}")],
     'si comincia da qui'),
    ('al telefono nessuna riga con le parti dell\'esame', ['C-29:esame'],
     [("<p class=\"solo-telefono\" data-parti-esame>All'esame le parti sono tre: il quiz base, il quiz vela se prendi la vela, e il carteggio. Qui le prepari tutte.</p>", '')],
     'nessuna frase nomina'),
    ('H1 al computer con «Conserva le risposte» pieno sul mare, in cima', ['C-29:piena'],
     [('    <section id="invito-home" hidden>\n', '    <section id="invito-home-spostato" hidden>\n'),
      ('    <div id="home-anonima">\n', '    <section id="invito-home" hidden><p id="invito-home-n"></p><button data-account="registra">Conserva le risposte</button></section>\n    <div id="home-anonima">\n')],
     '(H1)'),
    ('HA al computer con due pulsanti pieni', ['C-29:piena'],
     [('html[data-volto="carta"] #home-conto button:not([data-sim-home]){background:transparent;border:1px solid rgba(255,255,255,.6);color:#fff}', '')],
     '(HA)'),
]

# Sulla pagina vera, perche' la pagina di riferimento non ha le Statistiche con la mappa e l'account.
ROTTURE_C29_APP = [
    ('la riga della data senza i numeri di traccia()', ['C-29:data'],
     [("  if (!S.conto || !S.banca.length) return testa;", "  return testa;")],
     'mancano:'),
    ('senza data la riga inventa un numero', ['C-29:data'],
     [("Quando sai la data dell’esame, scrivila in Esame: qui vedrai quanto manca.", "Mancano 30 giorni: quando sai la data dell’esame, scrivila in Esame.")],
     'senza numeri'),
    ('«Riprova gli errori» anche dove non ce ne sono', ['C-29:ultime'],
     [("const azione = p.stato === 'pronta' ? `<button", "const azione = true ? `<button")],
     'solo dove ce ne sono'),
    ('«Riprova gli errori» che apre la revisione invece dell\'anteprima', ['C-29:ultime'],
     [("return RV.riprova && RV.riprova.stato === 'pronta' ? anteprimaStorica() : undefined; }", "return; }")],
     'nessuna anteprima'),
    ('le righe delle sessioni colorate come un voto', ['C-29:sessioni'],
     [('<div class="n n-fatto">', '<div class="n" style="color:var(--ko)">')],
     'colore d\'esito'),
    ('le righe delle sessioni con il gergo «confine ricostruito»', ['C-29:sessioni'],
     [("' · gruppo ricostruito dalle risposte'", "' · <i>confine ricostruito</i>'")],
     'gergo'),
    ('le righe delle sessioni che non dicono che cosa hanno toccato', ['C-29:sessioni'],
     [("${tocca ? ` · ${esc(tocca)}` : ''}</b>", "</b>")],
     'non dice'),
    ('la barra dei cinque stati solo dentro il tema aperto', ['C-29:mappa'],
     [("${barraStati(r.stati)}</summary>", "</summary>"), ("corpoRigaProgressi(r, false, true)", "corpoRigaProgressi(r)")],
     'nessuna barra visibile'),
    ('la nota del primo tentativo su ogni riga', ['C-29:mappa'],
     [("${totale ? '<p class=\"note\">Conta soltanto la prima risposta", "${true ? '<p class=\"note\">Conta soltanto la prima risposta")],
     'volte'),
    ('i temi in maiuscolo nelle Statistiche', ['C-29:nomi'],
     [("<summary><span>${esc(nomeLeggibile(r.nome))}</span>", "<summary><span>${esc(r.nome)}</span>")],
     'Statistiche «'),
    ('«1 domande nella prova»', ['C-29:nomi'],
     [("${plurale(r.peso, 'domanda', 'domande')} nella prova", "${r.peso} domande nella prova")],
     '1 domande'),
    ('i pulsanti degli errori senza l\'ambito', ['C-29:nomi'],
     [("${riga ? ` di ${nomeRiga(riga)}` : ''}`", "`")],
     'ambito'),
]

# P-128 (C-6): l'account, il Profilo e le pagine legali, in Chrome (gruppo C-30 del banco del
# client; docs/collaudo-p120 n. 9, 10, 12, 15, 29, 30, 31, 32 e collaudo-p121 n. 3, 12, 16).
# C-30:modulo, sbagliato, legali e uscita girano anche sulla pagina di riferimento del client;
# la striscia della conferma, il Profilo a gruppi, le sue porte e le parole di Info vogliono
# il Profilo e Info della pagina vera, che la pagina di riferimento non ha: girano sulla pagina
# vera, e le loro rotture si applicano a una copia della pagina vera (ROTTURE_C30_APP).
PARTI_C30 = ['C-30:modulo', 'C-30:sbagliato', 'C-30:striscia', 'C-30:profilo', 'C-30:porte', 'C-30:info', 'C-30:legali', 'C-30:uscita']
PARTI_C30_RIF = ['C-30:modulo', 'C-30:sbagliato', 'C-30:legali', 'C-30:uscita']

ROTTURE_C30 = [
    ('il ritorno del modulo sotto la password dimenticata e l\'informativa, come prima', ['C-30:modulo'],
     [("    <button data-account=\"torna\">${ritornoModulo()}</button>\n    ${CODA_MODULO(email, voci)}`);",
       "    ${CODA_MODULO(email, voci)}\n    <p>Usiamo l'email per l'accesso e per gli avvisi sull'account, e per nient'altro: niente newsletter.</p>\n    <button data-account=\"torna\">${ritornoModulo()}</button>`);")],
     'ritorno:'),
    ('l\'informativa prima di «Continua», aperta', ['C-30:modulo'],
     [("    <p>Se non hai ancora un account, lo crei con questa email e questa password. Almeno 15 caratteri.</p>\n",
       "    <p>Se non hai ancora un account, lo crei con questa email e questa password. Almeno 15 caratteri.</p>\n    <p>Usiamo l'email per l'accesso. <a href=\"/privacy\">Come trattiamo i dati</a></p>\n")],
     'si legge prima di Continua'),
    ('il modulo con le porte del Profilo da anonimi', ['C-30:modulo'],
     [("    ${CODA_MODULO(email, voci)}`);", "    ${CODA_MODULO(email, voci)}${voci ? VOCI_PROFILO : ''}`);")],
     'Data d'),
    ('dopo il 401 i campi spariscono', ['C-30:sbagliato'],
     [("    <label>Email <input type=\"email\" name=\"email\" autocomplete=\"username\" value=\"${esc(email)}\"></label>\n    <label>Password <input type=\"password\" name=\"password\" autocomplete=\"current-password\" value=\"${esc(password || '')}\"></label>\n",
       "    <p>Email: ${esc(email)}</p>\n")],
     '"email":null'),
    ('il 401 detto come un avviso rosso', ['C-30:sbagliato'],
     [('<p id="account-esito" role="status">Non troviamo un account', '<p id="account-esito" role="alert">Non troviamo un account')],
     'Non troviamo'),
    ('dopo il 401 «Crea l\'account con questi dati» pieno', ['C-30:sbagliato'],
     [('    <button data-account="crea-dati">Crea l\'account con questi dati</button>',
       '    <button data-account="crea-dati" style="background:#0a4f6e;color:#fff">Crea l\'account con questi dati</button>')],
     'pieno'),
    ('il testo legale aperto sul titolo, con «Chiudi» scorso via', ['C-30:legali'],
     [('#legale [data-legale=chiudi] {position:sticky; top:0}', '#legale [data-legale=chiudi] {}'),
      ('    box.scrollTop = 0;\n', "    box.scrollTop = 0; box.insertAdjacentHTML('afterbegin', '<div style=\"height:900px\"></div>');\n"),
      ('    else if (h) h.focus({ preventScroll: true });', '    else if (h) { h.scrollIntoView(); h.focus({ preventScroll: true }); }')],
     'Chiudi'),
    ('gli h2 del testo legale sopra il lavoro in maiuscolo a 13 px', ['C-30:legali'],
     [('#legale-testo h2 {font-size:20px; text-transform:none}', '#legale-testo h2 {font-size:13px; text-transform:uppercase}')],
     '13px'),
    ('l\'uscita con una prova in corso con le parole di prima', ['C-30:uscita'],
     [("<b>Prova di carteggio in corso</b>. Sta solo in questo dispositivo: uscendo dall'account la perdi.", "Su questo dispositivo c'è del lavoro di carteggio non concluso: uscendo dall'account la perdi."),
      ('<button data-conto="scarta-esci">Scarta la prova ed esci</button>', '<button data-conto="scarta-esci">Scarta il lavoro ed esci</button>')],
     'Scarta il lavoro'),
    ('lo scarto della prova pieno, all\'uscita', ['C-30:uscita'],
     [('<button data-conto="scarta-esci">Scarta la prova ed esci</button>', '<button data-conto="scarta-esci" style="background:#0a4f6e;color:#fff">Scarta la prova ed esci</button>')],
     'lo scarto e\' pieno'),
]

# Sulla pagina vera, perche' la pagina di riferimento non ha il Profilo a gruppi, Info e la striscia.
ROTTURE_C30_APP = [
    ('la striscia della conferma anche nella revisione', ['C-30:striscia'],
     [("metti(`<div class=\"ciclo\">${avvisiCiclo()}${testa}${filtri}", "metti(`<div class=\"ciclo\">${avvisiCiclo(true)}${testa}${filtri}")],
     'nella revisione'),
    ('«Riprova l\'invio» nel Profilo anche con niente da inviare', ['C-30:profilo'],
     [("data-profilo-riprova ${S.daInviare || S.guastoInvio ? '' : 'hidden'}>", 'data-riprova-sempre>')],
     'non c\'e\''),
    ('«Azzera i progressi» come un pulsante qualunque', ['C-30:profilo'],
     [('<button class="btn pericolo" data-pericolo data-account="azzera-account">', '<button class="btn" data-account="azzera-account">')],
     '--ko'),
    ('«Dati» nel Profilo che apre Info', ['C-30:porte'],
     [('data-profilo-info="dati">Dati', 'data-profilo-info="info">Dati')],
     'apre'),
    ('chiuso Info aperto dal Profilo, il fuoco cade sul body', ['C-30:porte'],
     [("  if(da&&S.conto){pannelloConto();el('account').querySelector(`[data-profilo-info=\"${da}\"]`)?.focus();return;}", "  if(da&&S.conto){return;}")],
     'fuoco'),
    ('Info con il gergo in vista', ['C-30:info'],
     [('`<details class="info-tecnico"><summary>Dettagli tecnici</summary><span id="i-tecnico">archivio in ${dove}</span></details>`',
       '`<span id="i-tecnico">archivio in ${dove}</span>`')],
     'IndexedDB'),
]

def difetti_dichiarati():
    """[(parte, verifica)] dei difetti aperti dichiarati, o None se la tabella manca."""
    righe = tabella('Difetti aperti dichiarati', 3)
    return None if righe is None else [(p, v) for p, v, _ in righe]


# ── Le porte di B-5b, dichiarabili una verifica alla volta (P-117) ──
#
# Fra B-5a e B-5b la pagina vera e' nel regime «porte» con le porte di ieri, e i
# controlli delle due porte sono rossi: «dichiarati in docs/eccezioni-interfaccia.md,
# Lo chiude B-5b» (porte-progetto §7.8). Fino a P-117 la tabella «Difetti aperti
# dichiarati» si leggeva solo per scala-css, C-19…C-22 e T-*, e P-116 si e' fermato
# con 204 rossi attesi e non dichiarabili (§7.11). Ora si legge anche per le parti
# qui sotto, con la regola di sempre: la verifica dichiarata gira sulla pagina vera ed
# e' rossa; quando diventa verde la riga mente, e la suite lo dice.
#
# Il **taglio** dice chi chiude il difetto di una verifica: 'B-5b' le due porte,
# 'B-5a' il menu, Esame e l'account. Lo scrive il banco che produce la verifica
# (client_account.mjs: i tragitti, M-01, T-12 e T-13 per superficie), o lo deduce
# taglio_di() per le parti dove la verifica intera e' di un lato. Una riga che
# dichiara una verifica di B-5a non spegne niente: la verifica resta controllata, e
# la riga e' rossa. Una riga «Lo chiude B-5b» su una verifica che non e' di B-5b,
# pure. Le parti nuove si dichiarano solo con «Lo chiude B-5b».
CHIUDE_B5B = 'B-5b'
GRUPPI_CARTEGGIO_PORTE = ['preparazione', 'avvio', 'raccordo', 'righe', 'riepilogo', 'riprova']
# Le parti della pagina vera che la tabella sa leggere per le porte di B-5b: il banco
# delle due porte e quello della carta per gruppo, le Statistiche «porte», M-01, i
# tragitti di N-01 per stato e C-01. T-12:superfici e T-13:superfici sono T-*, e la
# loro dichiarazione passa dal taglio scritto dal banco.
PARTI_B5B = ({'quiz-porte:' + g for g in ['porte', 'allenati', 'scelta', 'filtri', 'conti', 'raccordo']}
             | {'carteggio-porte:' + g for g in GRUPPI_CARTEGGIO_PORTE}
             | {'statistiche-porte', 'M-01', 'N-01:tragitti-H0', 'N-01:tragitti-H1', 'N-01:tragitti-HA', 'C-01'})
# Le parti di sempre, con la regola di prima (P-34, P-45, P-57, P-60, P-94).
PARTI_DICHIARABILI_DI_PRIMA = ('scala-css', 'C-20', 'C-21', 'C-22')
# Le parti del menu, di Esame e dell'account: di B-5a, mai dichiarabili fra B-5a e B-5b.
PARTI_B5A = ('T-12:esame', 'N-01:esame', 'N-01:scelte', 'C-24')
# In C-01 la sola attivita' delle porte (porte-progetto §4.3): l'argomento da Scegli tu.
PREFISSO_B5B_C01 = 'Quiz per argomento: '


def righe_dichiarate(righe=None):
    """[(parte, verifica, perche)] della tabella, o quelle date (per provarla al contrario)."""
    if righe is not None:
        return righe
    return tabella('Difetti aperti dichiarati', 3) or []


def taglio_di(parte, x):
    """Chi chiude un difetto della verifica `x` della parte: 'B-5b', 'B-5a' o None."""
    if parte.startswith(PARTI_B5A):
        return 'B-5a'
    if x.get('taglio'):
        return x['taglio']
    if parte.startswith(('quiz-porte:', 'carteggio-porte:')) or parte == 'statistiche-porte':
        return CHIUDE_B5B
    if parte == 'C-01' and x['nome'].startswith(PREFISSO_B5B_C01):
        return CHIUDE_B5B
    return None


def parte_dichiarabile(parte):
    return (parte in PARTI_B5B or parte in PARTI_DICHIARABILI_DI_PRIMA or parte.startswith(('T-', 'C-19:')))


def esame_dichiarati(parte, verifiche, righe=None):
    """[(nome, ok, extra)] delle verifiche di una parte sulla pagina vera, con le
    dichiarazioni applicate. `verifiche` sono dict {nome, ok, extra, taglio?}.

    Una verifica dichiarata — e dichiarabile — esce dal conto ordinario, e al suo
    posto si pretende che sia rossa: il difetto ancora vero, misurato per il suo
    motivo. Una riga su una verifica che non c'e', su una di B-5a, o «Lo chiude
    B-5b» su una che non e' di B-5b, e' rossa, e non spegne niente."""
    nomi = [x['nome'] for x in verifiche]
    spente, out = set(), []
    for p, d, perche in righe_dichiarate(righe):
        if p != parte:
            continue
        if d not in nomi:
            out.append(('la verifica dichiarata «%s» e\' una verifica del banco' % d, False,
                        'il banco non l\'ha eseguita, o la dichiarazione nomina una verifica che non esiste. Eseguite: '
                        + ('; '.join(nomi[:4]) or 'nessuna')))
            continue
        x = verifiche[nomi.index(d)]
        t = taglio_di(parte, x)
        if t == 'B-5a':
            out.append(('la verifica dichiarata «%s» si puo\' dichiarare' % d, False,
                        'e\' del menu, di Esame o dell\'account: la chiude B-5a, e non si dichiara (porte-progetto §7.8). '
                        'Togli la riga: la verifica resta controllata'))
            continue
        if CHIUDE_B5B in perche and t != CHIUDE_B5B:
            out.append(('la verifica dichiarata «%s» e\' una porta di B-5b' % d, False,
                        '«Lo chiude B-5b» su una verifica che B-5b non tocca: resta controllata'))
            continue
        if parte in PARTI_B5B and CHIUDE_B5B not in perche:
            out.append(('la verifica dichiarata «%s» dice chi la chiude' % d, False,
                        'questa parte si dichiara solo con «Lo chiude B-5b»'))
            continue
        spente.add(d)
        out.append(('il difetto dichiarato e\' ancora vero sulla pagina («%s»)' % d, not x['ok'],
                    'la verifica e\' verde: il difetto e\' chiuso. Togli la riga da «Difetti aperti dichiarati» in '
                    'docs/eccezioni-interfaccia.md nello stesso commit'))
    for x in verifiche:
        if x['nome'] not in spente:
            out.append((x['nome'], x['ok'], x.get('extra', '')))
    return out


def spente_di(parte, verifiche, righe=None):
    """I nomi delle verifiche che le righe dichiarano davvero — dichiarabili e
    trovate — e che quindi escono dal conto ordinario e dai conteggi."""
    nomi = {x['nome']: x for x in verifiche}
    out = set()
    for p, d, perche in righe_dichiarate(righe):
        if p != parte or d not in nomi:
            continue
        t = taglio_di(parte, nomi[d])
        if t == 'B-5a' or (CHIUDE_B5B in perche and t != CHIUDE_B5B) or (parte in PARTI_B5B and CHIUDE_B5B not in perche):
            continue
        out.add(d)
    return out


def gruppi_bozza_app():
    """Le parti di C-19 da eseguire sulla pagina vera: con un difetto dichiarato,
    `senza` e le parti che lo dimostrano; senza, il gruppo intero."""
    dichiarati = [p for p, _ in (difetti_dichiarati() or []) if p.startswith('C-19:')]
    return ['C-19:senza'] + sorted(set(dichiarati) - {'C-19:senza'}) if dichiarati else ['C-19']


# Le verifiche delle attivita' oltre il Percorso, in C-01: R-ACC-04 le chiede tutte.
ATTIVITA_CLIENT = ['Quiz per argomento: ', 'Simulazione: ', 'Che tecnica serve?: ', 'Carteggio: ', 'Segnali: ']


def ha_il_client(testo):
    """La pagina dichiara indirizzoApi() fuori dai commenti: e' il segno del client."""
    return bool(re.search(r'^function indirizzoApi\(', senza_commenti(testo), re.M))


# La frase di P-56 nel modulo della pagina di riferimento, il suo link e il
# pulsante: le rotture di C-20 le tolgono, le nascondono e le spostano. Dal
# menu nuovo il modulo e' quello unico, «Continua», e la frase e' una costante
# dello script, FRASE_CONDIZIONI, scritta nel modulo e nell'offerta dopo il 401:
# _FRASE_CONDIZIONI e' quella costante, _FRASE_NEL_MODULO il punto del modulo
# unico in cui la si scrive (P-118; fino a qui erano il modulo «Crea un account»
# del ridisegno, «Crea l'account e salva»).
_FRASE_CONDIZIONI = ("const FRASE_CONDIZIONI = '<p>Creando l\\'account accetti le <a href=\"/avvertenza#condizioni\">condizioni per l\\'account</a>; "
                     "l\\'account è per chi ha compiuto 18 anni.</p>';")
_LINK_CONDIZIONI = '<a href="/avvertenza#condizioni">condizioni per l\\\'account</a>'
_CREA = '    <button data-account="avanti">Continua</button>\n'
_FRASE_NEL_MODULO = '    ${FRASE_CONDIZIONI}\n    <p id="account-esito" role="status"></p>\n' + _CREA
# La verifica di R-ACC-76, con il nome che ha nel banco (MODULO_VISTO).
MODULO_VISTO = 'e la finestra si vede davvero: niente copre il titolo, la frase e il pulsante'

# Rotture della pagina di riferimento: (che cosa, gruppi da eseguire,
# sostituzioni, parola che il rosso deve contenere).
ROTTURE_CLIENT = [
    # C-01
    ('un modulo d\'account prima del primo quesito', ['C-01'],
     [("if (t.matches('[data-rotta-start]')) return avvia();",
       "if (t.matches('[data-rotta-start]')) { moduloUnico('invito'); return avvia(); }")],
     'un campo password'),
    ('il riepilogo senza la revisione', ['C-01'],
     [("const rivedere = r.errate ? '<button data-ciclo=\"errori\">Rivedi gli errori</button>' : r.risposte ? '<button data-ciclo=\"risposte\">Rivedi le risposte</button>' : '';", "const rivedere = '';")],
     'la revisione mostra il quesito risposto'),
    # Fino al 3 ottobre 2026 qui c'erano «la banca chiesta fuori dal guscio» e
    # «il service worker mai registrato»: tenevano l'offline di C-01, che
    # l'ADR-005 ha tolto. Il contrario — la pagina che registra un service
    # worker — e' una rottura di C-22.
    # C-02
    ('le risposte in localStorage', ['C-02'],
     [('sim_uid: R.id, correct: giusta ? 1 : 0 };', "sim_uid: R.id, correct: giusta ? 1 : 0 }; localStorage.setItem('pn.archivio', JSON.stringify(S.righe.concat(riga)));")],
     'localStorage: pn.archivio'),
    ('l\'archivio di prima riaperto in IndexedDB', ['C-02'],
     [("function avvia() {", "function avvia() { indexedDB.open('open-patente-nautica');")],
     'IndexedDB: open-patente-nautica'),
    ('la data d\'esame in localStorage', ['C-02'],
     [("S.esame = e.target.value; sommarioEsame(); });", "S.esame = e.target.value; sommarioEsame(); localStorage.setItem('pn.esame', S.esame); });")],
     'localStorage: pn.esame'),
    ('una preferenza in sessionStorage', ['C-02'],
     [("function avvia() {", "function avvia() { sessionStorage.setItem('pn.auto', '0');")],
     'sessionStorage: pn.auto'),
    ('un cookie della pagina', ['C-02'],
     [("function avvia() {", "function avvia() { document.cookie = 'rg-prova=1; path=/';")],
     'cookie: rg-prova'),
    ('le risposte in Cache Storage', ['C-02'],
     [('function termina(tempo = false) {', "function termina(tempo = false) { caches.open('rg-risposte').then((c) => c.put('/risposte.json', new Response(JSON.stringify(S.righe))));")],
     'Cache Storage «rg-risposte»'),
    # Una scrittura che arriva tardi: con la pausa di 500 ms del banco di prima
    # passava verde sempre, non a volte (P-38, §12 del progetto del client).
    ('le risposte in Cache Storage, un secondo dopo il riepilogo', ['C-02'],
     [('function termina(tempo = false) {', "function termina(tempo = false) { setTimeout(() => caches.open('rg-tardi').then((c) => c.put('/risposte.json', new Response(JSON.stringify(S.righe)))), 1000);")],
     'Cache Storage «rg-tardi»'),
    ('le righe inviate senza account', ['C-02'],
     [('function termina(tempo = false) {', "function termina(tempo = false) { fetch(indirizzoApi(location) + '/v1/righe', { method: 'POST', credentials: 'include', body: JSON.stringify({ righe: S.righe }) }).catch(() => {});")],
     'nessuna richiesta all\'API'),
    ('la data d\'esame riletta dopo la ricarica', ['C-02'],
     [("S.esame = e.target.value; sommarioEsame(); });",
       "S.esame = e.target.value; sommarioEsame(); sessionStorage.setItem('pn.esame', S.esame); });\n$('esame-data').value = sessionStorage.getItem('pn.esame') || '';")],
     'dopo la ricarica non restano'),
    ('nessun avviso prima di cominciare', ['C-02'],
     [('<p id="esame-accesso" data-ruolo="avviso">', '<p id="esame-accesso" data-ruolo="avviso" hidden>')],
     'prima di cominciare'),
    ('il riepilogo che non dice che cosa si perde', ['C-02'],
     [('<p>Senza account, chiudendo o ricaricando la pagina perdi le risposte e le preferenze. ', '<p>')],
     'che cosa si perde'),
    # C-05
    ('il 409 riconosciuto dal solo codice', ['C-05'],
     [("if (r.status === 409 && corpo && corpo.errore === 'email_registrata') {", 'if (r.status === 409) {')],
     'non e\' email_registrata non parla di email'),
    ('il 409 riconosciuto dal testo del server', ['C-05'],
     [("if (r.status === 409 && corpo && corpo.errore === 'email_registrata') {",
       "if (corpo && /gi[aà] registrata/.test(corpo.messaggio || '')) {")],
     'la frase e\' della pagina'),
    ('al 409 la pagina chiede da sola il link per la password', ['C-05'],
     [("if (r.status === 409 && corpo && corpo.errore === 'email_registrata') {",
       "if (r.status === 409 && corpo && corpo.errore === 'email_registrata') { fetch(`${api}/v1/password/dimenticata`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ email }) });")],
     'nessuna mail nuova'),
    ('al 409 la pagina segna l\'email in un cookie', ['C-05'],
     [("if (r.status === 409 && corpo && corpo.errore === 'email_registrata') {",
       "if (r.status === 409 && corpo && corpo.errore === 'email_registrata') { document.cookie = 'rg-email=' + encodeURIComponent(email) + '; path=/';")],
     'zero cookie'),
    ('la frase detta senza chiedere al server', ['C-05'],
     [("  bottone.disabled = true;\n  esito.textContent = 'Creazione dell\\'account in corso…';",
       "  if (email) return pannello(`<p role=\"alert\"><strong>Questa email è già registrata.</strong></p>"
       "<button data-account=\"accedi\" data-email=\"${esc(email)}\">Accedi</button>"
       "<button data-account=\"reimposta\">Reimposta la password</button><button data-account=\"torna\">Torna al riepilogo</button>`);\n"
       "  bottone.disabled = true;\n  esito.textContent = 'Creazione dell\\'account in corso…';")],
     'nessuna POST a /v1/registrazione'),
    ('il messaggio con una porta sola', ['C-05'],
     [('<button data-account="reimposta" data-email="${esc(email)}">Reimposta la password</button>', '')],
     'Reimposta la password'),
    # Due rotture di C-05 sono uscite con il modulo del ridisegno (P-118): «Accedi
    # senza l'email» e «la password passa al modulo di accesso» rompevano un modulo
    # d'accesso da riempire di nuovo, e nel modulo unico «Accedi con questa
    # password» riusa apposta email e password scritte (porte-progetto §3.2,
    # R-ACC-41). Il loro contrario, il modulo riaperto vuoto, e' la rottura «dal
    # 409 di un invito "Accedi con questa password" riapre il modulo vuoto».
    ('dopo il 409 le risposte della pagina si perdono', ['C-05'],
     [("    return pannello(S.modulo.origine === 'invito' ? `<h2>Conserva le risposte</h2>",
       "    S.ultima = null; $('r-fine').classList.remove('on');\n    return pannello(S.modulo.origine === 'invito' ? `<h2>Conserva le risposte</h2>")],
     'le risposte della pagina sono intatte'),
    # C-01, le altre attivita' (P-39)
    ('la simulazione consegna senza conferma', ['C-01:attivita'],
     [("if (t.id === 'r-close') return S.run && S.run.sim ? apriConsegna() : termina();",
       "if (t.id === 'r-close') return termina();")],
     'chiede conferma in pagina'),
    ('la simulazione corregge durante la prova', ['C-01:attivita'],
     [('  if (R.sim) {', '  if (R.sim && false) {')],
     'nessuna correzione durante la prova'),
    ('il carteggio senza la risposta ministeriale', ['C-01:attivita'],
     [('<p>Risposta ministeriale: ${esc(e.risposta_ufficiale)}</p>', '<p>Risposta ministeriale: vedi il decreto</p>')],
     'accanto a quella ministeriale'),
    ('il giudizio di chi studia detto solo dopo l\'avvio', ['C-01:attivita'],
     [('<p id="c-giudizio">', '<p id="c-giudizio" hidden>'), ('  <p>Sei tu a giudicare: il sito non corregge il carteggio.</p>', '  <p hidden>Sei tu a giudicare: il sito non corregge il carteggio.</p>')],
     'il giudizio e\' di chi studia'),
    ('il carteggio chiede un account prima della prova', ['C-01:attivita'],
     [("if (t.id === 'c-start') return avviaCart();", "if (t.id === 'c-start') { moduloRegistrazione(); return avviaCart(); }")],
     'Carteggio: si apre un esercizio della banca, senza account'),
    ('le tecniche corrette senza dire quali servono', ['C-01:attivita'],
     [("$('r-verdict').textContent = 'Servono: ' + it.tecniche.join(' + ');", "$('r-verdict').textContent = 'Corretto.';")],
     'le tecniche che l\'esercizio chiede'),
    ('la partita dei Segnali che non finisce', ['C-01:attivita'],
     [("if (t.id === 'sr-next') { if (S.seg.i + 1 >= S.seg.dom.length) return risultatoSeg();", "if (t.id === 'sr-next') { if (S.seg.i + 1 >= S.seg.dom.length) return;")],
     'la partita arriva in fondo'),
    # C-02, i Segnali (P-39)
    ('i punteggi dei Segnali in localStorage', ['C-02'],
     [("  $('sr-fine').classList.add('on');",
       "  $('sr-fine').classList.add('on'); localStorage.setItem('pn.segPunti', JSON.stringify({ notturni: { migliore: G.esatte, giocate: 1 } }));")],
     'localStorage: pn.segPunti'),
    ('i Segnali senza l\'avviso', ['C-02'],
     [('<p id="seg-avviso" data-ruolo="avviso">', '<p id="seg-avviso" data-ruolo="avviso" hidden>'), ("<p>Senza account anche i punteggi dei Segnali valgono solo per questa pagina.</p>';", "';")],
     'i punteggi valgono per questa pagina'),
    # C-03 (P-39)
    ('una finestra d\'account all\'apertura', ['C-03'],
     [("fetch('/dati/carteggio.json').then((r) => r.json()).then((c) => { S.cart = c; }).catch(() => {});",
       "fetch('/dati/carteggio.json').then((r) => r.json()).then((c) => { S.cart = c; }).catch(() => {});\nsetTimeout(() => moduloUnico('invito'));")],
     'in nessuna vista'),
    ('l\'invito in una vista, fuori dal riepilogo', ['C-03'],
     [('  <h1>Allenati</h1>\n', '  <h1>Allenati</h1>\n  <button data-account="registra">Crea un account e salva</button>\n')],
     'in nessuna vista'),
    ('Progressi con il cruscotto senza account', ['C-03'],
     [('<div id="progressi-anonimi">', '<div id="progressi-anonimi"><div id="d-temi"><h2>Per tema</h2></div>')],
     'senza un cruscotto'),
    ('«Continua senza account» apre il modulo di accesso', ['C-03'],
     [("if (a === 'continua') { if (S.ultima) S.ultima.rinuncia = true; if (S.cartUltima) S.cartUltima.rinuncia = true; return riepilogo(); }", "if (a === 'continua') { if (S.ultima) S.ultima.rinuncia = true; if (S.cartUltima) S.cartUltima.rinuncia = true; return moduloAccesso(''); }")],
     'lo chiude senza chiedere altro'),
    ('l\'invito durante l\'attivita\' dopo', ['C-03'],
     [('function mostra() {', "function mostra() {\n  if (!S.conto && S.ultima) $('conto-stato').textContent = 'Vuoi conservare le attività di questa pagina?';")],
     'durante l\'attivita\' dopo'),
    # C-04 (P-39)
    ('«salvate» con l\'invio ancora in volo', ['C-04:registrazione'],
     [('  if (r.completo) {', "  if (r.completo || r.stato === 'in corso') {")],
     'niente «salvate» e niente data'),
    ('la data d\'esame prima del trasferimento', ['C-04:registrazione'],
     [('  S.onboarding = true;\n  await trasferisci(', '  onboarding();\n  await trasferisci(')],
     'niente «salvate» e niente data'),
    ('solo l\'ultima attivita\' nel trasferimento', ['C-04:registrazione'],
     [('  await trasferisci(S.righe.splice(0));', '  await trasferisci(S.righe.splice(0).filter((r) => r.sim_uid === S.ultima.id));')],
     'di tutte e due le attivita\''),
    ('doppio clic, due registrazioni', ['C-04:registrazione'],
     [("  bottone.disabled = true;\n  esito.textContent = 'Creazione dell\\'account in corso…';",
       "  esito.textContent = 'Creazione dell\\'account in corso…';")],
     'doppio clic'),
    ('risposta persa: la registrazione si ripete', ['C-04:persa'],
     [('    return dopoRispostaPersa();', '    return registra();')],
     'e non ripete'),
    ('risposta persa: niente domanda al server', ['C-04:persa'],
     [('    return dopoRispostaPersa();', "    { esito.textContent = 'Il server non ha risposto. Riprova.'; bottone.disabled = false; return; }")],
     'chiede al server'),
    # C-06 (P-39)
    ('le risposte di prova portate senza chiedere', ['C-06:scelta'],
     [('  if (!S.righe.length) { chiudiPannello(); return catena(); }',
       '  if (S.righe.length) { chiudiPannello(); return trasferisci(S.righe.splice(0)); }')],
     'chiede se portarle'),
    ('la scelta proposta parte da sola', ['C-06:scelta'],
     [('    <button data-conto="scelta">Conferma la scelta</button>`);',
       '    <button data-conto="scelta">Conferma la scelta</button>`);\n  trasferisci(S.righe.slice());')],
     'non fa partire niente da sola'),
    ('il no porta comunque le righe', ['C-06:scelta'],
     [('  else { S.prova = S.righe; S.righe = []; await catena(); }', '  else { await trasferisci(S.righe.splice(0)); }')],
     'con il no'),
    ('l\'uscita non annulla l\'invio in volo delle altre schede', ['C-06:corsa'],
     [('  if (S.ac) S.ac.abort();\n', '')],
     'non arriva nell\'account di B'),
    # Nella pagina di riferimento l'uscita aspetta il lucchetto delle altre
    # schede: senza l'avviso non si compie, e B non entra. Una pagina senza il
    # lucchetto la compirebbe, e la rottura sarebbe rossa sulla riga di A in B.
    ('l\'uscita non avvisa le altre schede', ['C-06:corsa'],
     [("  canale.postMessage({ tipo: 'uscita', chiave });\n", '')],
     'dall\'altra scheda A esce'),
    ('la coda di A importata in B', ['C-06:congelata'],
     [('  S.db = await apriDb(S.conto.chiave);',
       "  S.db = await apriDb(S.conto.chiave);\n"
       "  for (const d of await indexedDB.databases()) if (d.name.startsWith('rg-account-') && d.name !== nomeDb(S.conto.chiave)) {\n"
       "    const vecchio = await new Promise((ok) => { const q = indexedDB.open(d.name); q.onsuccess = () => ok(q.result); });\n"
       "    const righe = await new Promise((ok) => { const q = vecchio.transaction('righe').objectStore('righe').getAll(); q.onsuccess = () => ok(q.result); });\n"
       "    vecchio.close();\n"
       "    await tx((s) => ({ nuove: righe, coda: righe.reduce((c, r) => E.accoda(c, r.uid), s.coda) }));\n"
       "  }")],
     'non entra in B'),
    # C-11 (P-39)
    ('la coda di inizio invio salvata alla conferma', ['C-11:volo'],
     [('      esito = E.dopoInvio(s.coda, lotto, risposta, s.righe);', '      esito = E.dopoInvio(coda, lotto, risposta, s.righe);')],
     'la risposta data durante l\'invio'),
    # La coda che ogni scheda tiene in memoria e scrive intera: due schede si
    # sovrascrivono (§9.1). Una prima versione scriveva in due transazioni con
    # un secondo in mezzo, e passava verde: il timer della scheda in secondo
    # piano scattava dopo 1,76 s, quando l'altra aveva gia' inviato (misurato).
    ('la coda tenuta in memoria da ogni scheda e scritta intera', ['C-11:volo'],
     [('  try { await tx((s) => ({ nuove: [riga], coda: E.accoda(s.coda, riga.uid) })); }',
       '  S.codaMia = E.accoda(S.codaMia || E.nuovaCoda({ generazione: S.conto.generazione, epocaDb: S.conto.epoca }), riga.uid);\n'
       '  try { await tx(() => ({ nuove: [riga], coda: S.codaMia })); }')],
     'due schede che rispondono insieme'),
    ('dopo la ricarica l\'invio non riprende', ['C-11:ricarica'],
     [('  await entra(io.corpo);\n  await dipingiStato();\n  await catena();', '  await entra(io.corpo);\n  await dipingiStato();')],
     'ricarica: la pagina riprende'),
    # C-15 (P-39)
    ('si esce con risposte non inviate', ['C-15:uscite'],
     [('  if (pendenti || segnali) {', '  if (segnali) {')],
     'con risposte non inviate'),
    ('offline l\'uscita si dichiara fatta', ['C-15:uscite'],
     [('      if (r.codice !== 204 && r.codice !== 401) {', '      if (false) {')],
     'offline, «Esci»'),
    ('la cancellazione bloccata presa per riuscita', ['C-15:uscite'],
     [('        q.onblocked = () => ok(false);', '        q.onblocked = () => ok(true);')],
     'una copia che non si cancella'),
    ('l\'uscita lascia la copia dell\'account', ['C-15:corsa'],
     [('        const q = indexedDB.deleteDatabase(nomeDb(chiave));', '        const q = {}; setTimeout(() => q.onsuccess(), 0);')],
     'dopo l\'uscita niente dell\'account resta'),
    ('la risposta tardiva scritta dopo l\'uscita', ['C-15:corsa'],
     [('async function invia(mio) {\n  for (;;) {', 'async function invia(mio) {\n  const conto = S.conto;\n  for (;;) {'),
      ('    if (mio !== S.ciclo || risposta.annullata) return false;\n    if (risposta.codice === 401) { scaduto(); return false; }\n    // La coda si rilegge',
       '    if (risposta.codice === 401) { scaduto(); return false; }\n    // La coda si rilegge'),
      ('  if (S.ac) S.ac.abort();\n', ''),
      ('    let esito;\n    await tx((s) => {\n      esito = E.dopoInvio(',
       '    let esito;\n    if (!S.db) { S.conto = conto; S.db = await apriDb(conto.chiave); }\n    await tx((s) => {\n      esito = E.dopoInvio(')],
     'dopo l\'uscita niente dell\'account resta'),
    # --- P-43 ---------------------------------------------------------------
    # C-07, la verifica dell'email
    ('il 503 di posta preso per un errore', ['C-07:posta'],
     [('if (r.status === 201 || (r.status === 503 && corpo && corpo.chiave_locale)) return registrato(corpo);',
       'if (r.status === 201) return registrato(corpo);')],
     'con la mail rifiutata dal fornitore'),
    ('la scadenza calcolata con l\'orologio del browser', ['C-07:posta'],
     [('  el.innerHTML = (S.conto.scade\n', '  el.innerHTML = ((S.conto.scade = new Date(Date.now() + 7 * 86400000).toISOString())\n')],
     'la scadenza della conferma si vede dal primo momento'),
    ('un rinvio rifiutato detto spedito', ['C-07:posta'],
     [('  if (r.codice === 202) {\n    S.postaFallita = false;', '  if (r.codice === 202 || r.codice === 503) {\n    S.postaFallita = false;')],
     'nessuna frase di successo'),
    ('il gettone lasciato nell\'indirizzo', ['C-07:link'],
     [("history.replaceState({ nav: id }, '', d.effetto === 'indisponibile' && d.motivo !== 'attivita non disponibile' ? '/' : d.url);", "history.replaceState({ nav: id }, '', (d.effetto === 'indisponibile' && d.motivo !== 'attivita non disponibile' ? '/' : d.url) + location.hash);")],
     'il gettone esce dall\'indirizzo'),
    ('il gettone salvato in sessionStorage', ['C-07:link'],
     [('  if (g) LINK = { scopo: g.tipo, gettone: g.valore };', "  if (g) sessionStorage.setItem('rg-link', g.valore);\n  if (g) LINK = { scopo: g.tipo, gettone: g.valore };")],
     'il gettone non resta'),
    ('un link gia\' usato preso per buono', ['C-07:link'],
     [('  if (r.codice === 200) {\n    // Un link di verifica', '  if (r.codice === 200 || r.codice === 410) {\n    // Un link di verifica')],
     'gia\' usato, lo dice'),
    # C-08, la password
    ('il motivo della password sostituito da una frase generica', ['C-08:password'],
     [("  esito.textContent = (corpo && corpo.messaggio) || 'La registrazione non è riuscita. Le risposte sono ancora qui: riprova.';",
       "  esito.textContent = 'La registrazione non è riuscita. Le risposte sono ancora qui: riprova.';")],
     'il motivo del server accanto al campo'),
    ('dopo un rifiuto il modulo si svuota', ['C-08:password'],
     [("  esito.textContent = (corpo && corpo.messaggio) || 'La registrazione non è riuscita. Le risposte sono ancora qui: riprova.';",
       "  moduloUnico(S.modulo.origine); $('account-esito').textContent = (corpo && corpo.messaggio) || '';")],
     'svuotato'),
    ('l\'email sconosciuta distinta dalla password sbagliata', ['C-08:accesso'],
     # Dall'intestazione un 401 porta all'offerta del modulo unico (P-118): la rottura
     # sta li', e non piu' nella frase di erroreAccesso() del modulo d'accesso di ieri.
     # Da P-128 la frase sta in #account-esito, e il modulo resta compilato.
     [('    <p id="account-esito" role="status">Non troviamo un account con questa email e questa password.</p>',
       "    <p id=\"account-esito\" role=\"status\">${/nessuno-/.test(email) ? 'Nessun account con questa email.' : 'Non troviamo un account con questa email e questa password.'}</p>")],
     'la stessa frase'),
    ('il 429 senza l\'attesa', ['C-08:accesso'],
     [('  else if (r.codice === 429) e.textContent = `Troppi tentativi. Puoi riprovare fra ${secondi(r.attesa)}.`;',
       '  else if (r.codice === 429) e.textContent = \'Troppi tentativi. Puoi riprovare fra poco.\';')],
     'dal Retry-After'),
    ('il recupero che promette la mail', ['C-08:recupero'],
     [("    ? 'Se questo indirizzo è iscritto, riceverai una mail da Rotta Giusta.", "    ? 'Ti abbiamo mandato una mail da Rotta Giusta.")],
     'la stessa frase condizionale'),
    ('il gettone della password perso dopo un 422', ['C-08:recupero'],
     [('  // Un 422 tiene il gettone in memoria: si corregge la password e si riprova.\n',
       "  if (r.codice === 422) LINK.gettone = 'perso';\n")],
     'lo stesso gettone, dopo il rifiuto'),
    ('le risposte di un account appena confermato tenute senza chiedere', ['C-08:recupero'],
     [('  if (r.corpo.confermato_ora && r.corpo.righe > 0) {', '  if (false) {')],
     'la pagina chiede se tenerle'),
    ('le risposte di un account appena confermato cancellate senza chiedere', ['C-08:recupero'],
     [('    S.pwNuova = pw;\n    return pannello(`<h2>Account confermato</h2>',
       "    S.pwNuova = pw;\n    api('POST', '/v1/azzera', { password: pw });\n    return pannello(`<h2>Account confermato</h2>")],
     'nessuna risposta si cancella da sola'),
    # C-21, l'archivio di prima resta dov'e' (ADR-005). Le prime tre le vede lo
    # strumento nella scheda; le altre tre passano accanto a lui — una
    # cancellazione per proprieta', un avviso da indexedDB.databases(), una
    # lettura per enumerazione — e le prendono l'archivio riletto, il testo
    # visibile e il database del server.
    ('l\'archivio di prima letto all\'avvio', ['C-21:senza'],
     [("(async () => {\n  // Su un'origine senza API nessun modulo destinato a fallire",
       "(async () => {\n  try { localStorage.getItem('pn.archivio'); } catch {}\n  // Su un'origine senza API nessun modulo destinato a fallire")],
     'localStorage.getItem pn.archivio'),
    ('il database di prima aperto all\'accesso', ['C-21:conto'],
     [("async function dopoIngresso(io) {\n",
       "async function dopoIngresso(io) {\n  indexedDB.open('open-patente-nautica').onsuccess = (e) => e.target.result.close();\n")],
     'IndexedDB.open open-patente-nautica'),
    ('l\'archivio di prima cancellato all\'uscita', ['C-21:conto'],
     [("      // Uscita completa: si torna al Percorso, in prova vuota (§10).\n",
       "      indexedDB.deleteDatabase('open-patente-nautica'); localStorage.removeItem('pn.archivio');\n"
       "      // Uscita completa: si torna al Percorso, in prova vuota (§10).\n")],
     'IndexedDB.deleteDatabase open-patente-nautica'),
    ('l\'archivio di prima cancellato senza passare dai metodi', ['C-21:senza'],
     [("(async () => {\n  // Su un'origine senza API nessun modulo destinato a fallire",
       "(async () => {\n  delete localStorage['pn.archivio'];\n  // Su un'origine senza API nessun modulo destinato a fallire")],
     'byte per byte'),
    ('un avviso sulle risposte di prima, senza leggerle', ['C-21:senza'],
     [("(async () => {\n  // Su un'origine senza API nessun modulo destinato a fallire", "(async () => {\n  indexedDB.databases().then((d) => { if (d.some((x) => x.name === 'open-patente-nautica')) { const p = document.createElement('p'); p.textContent = 'In questo browser ci sono risposte salvate prima degli account.'; $('v-home').prepend(p); } });\n  // Su un'origine senza API nessun modulo destinato a fallire")],
     'non dice niente delle risposte di prima'),
    ('le risposte di prima portate nell\'account all\'accesso', ['C-21:conto'],
     [("async function dopoIngresso(io) {\n",
       "async function dopoIngresso(io) {\n  const prima = JSON.parse({ ...localStorage }['pn.archivio'] || '[]');\n"
       "  if (prima.length) { chiudiPannello(); return trasferisci(prima); }\n")],
     'niente dell\'archivio di prima arriva nell\'account'),
    # C-22, l'offline se ne va (ADR-005): la pagina che torna a registrare un
    # service worker, o ad aprire una cache.
    ('la pagina registra un service worker', ['C-22:pagina'],
     [("const oggi = () => E.isoLocale().slice(0, 10);\n",
       "const oggi = () => E.isoLocale().slice(0, 10);\nnavigator.serviceWorker.register('/sw.js').catch(() => {});\n")],
     'la pagina non registra un service worker'),
    ('la pagina apre una cache', ['C-22:pagina'],
     [("const oggi = () => E.isoLocale().slice(0, 10);\n",
       "const oggi = () => E.isoLocale().slice(0, 10);\ncaches.open('rg-0.30.0');\n")],
     'la pagina non registra un service worker'),
    # C-10, un file
    ('il file filtrato sul nome dell\'app', ['C-10:file'],
     [("if (!dati || !Array.isArray(dati.righe)) throw new Error('formato');",
       "if (!dati || !Array.isArray(dati.righe) || dati.app !== 'rotta-giusta') throw new Error('formato');")],
     'l\'anteprima dice i conteggi'),
    ('i tag senza data scartati dalla pagina', ['C-10:file'],
     [('  S.file = { nome: f.name, righe: dati.righe,', '  S.file = { nome: f.name, righe: dati.righe.filter((r) => r.ts),')],
     'l\'anteprima dice i conteggi'),
    ('i Segnali del file sommati in pagina', ['C-10:file'],
     [("    const r = await api('PUT', '/v1/profilo', { segnali: F.segPunti });",
       "    const r = await api('PUT', '/v1/profilo', { segnali: Object.fromEntries(Object.entries(F.segPunti).map(([m, p]) => [m, { migliore: p.migliore, giocate: p.giocate + (((S.conto.segnali || {})[m] || {}).giocate || 0) }])) });")],
     'si fondono con il massimo'),
    ('le righe non importate non si scaricano', ['C-10:file'],
     [("      + (scarti ? ' <button data-importa=\"scarti\">Scarica le righe non importate</button>' : '');", "      + '';")],
     'gli scarti da scaricare'),
    ('l\'anteprima che non guarda le righe gia\' presenti', ['C-10:file'],
     [('  const f = E.fondiArchivio(righe, F.righe, { quesiti: quesiti() });', '  const f = E.fondiArchivio([], F.righe, { quesiti: quesiti() });')],
     'reimportato'),
    ('senza account il file conservato nel browser', ['C-10:senza'],
     [('  if (!S.conto) {\n    return pannello(`<h2>Importa un file dei progressi</h2>',
       "  if (!S.conto) {\n    localStorage.setItem('pn.file', JSON.stringify(S.file));\n    return pannello(`<h2>Importa un file dei progressi</h2>")],
     'non parte e non si conserva'),
    ('un file illeggibile preso per vuoto', ['C-10:senza'],
     [("  catch { $('importa-esito').textContent = 'Non riusciamo a leggere questo file di progressi. Scegli un file esportato da Rotta Giusta'; return; }",
       '  catch { dati = { righe: [] }; }')],
     'un file illeggibile lo dice'),
    ('i punteggi da inviare tenuti solo in memoria', ['C-10:segnali'],
     [('    return { seg };\n  });\n  await punteggiInSospeso();',
       "    return {};\n  });\n  $('seg-stato').textContent = 'Punteggi da inviare';\n  api('PUT', '/v1/profilo', { segnali: seg.punti });")],
     'dopo una ricarica con la rete'),
    # C-12, i limiti
    ('lotti a fette di 2.000 righe, senza guardare i byte', ['C-12:lotti'],
     [('    const lotto = E.lottoDaInviare(righe, coda);',
       '    const inCoda = new Set(coda.daInviare), fetta = righe.filter((r) => inCoda.has(String(r.uid))).slice(0, 2000);\n'
       '    const lotto = fetta.length ? { generazione: coda.generazione, righe: fetta } : null;')],
     'arrivano tutte'),
    ('la ricezione ferma alla prima pagina', ['C-12:ricezione'],
     [('    if (!esito.continua) return risposta.codice === 200;', '    return risposta.codice === 200;')],
     'si ricevono tutte'),
    ('il cursore spostato dalla conferma di un invio', ['C-12:ricezione'],
     [('      esito = E.dopoInvio(s.coda, lotto, risposta, s.righe);\n      return { coda: esito.coda,',
       '      esito = E.dopoInvio(s.coda, lotto, risposta, s.righe);\n      return { coda: { ...esito.coda, cursore: Math.max(esito.coda.cursore, (risposta.corpo && risposta.corpo.ultima_seq) || 0) },')],
     'l\'invio non sposta il cursore'),
    ('un 413 senza il messaggio del server', ['C-12:413'],
     [('    S.erroreInvio = risposta.codice === 200 ? null : (risposta.corpo && risposta.corpo.messaggio) || null;', '    S.erroreInvio = null;')],
     'un 413 si legge'),
    # C-13, l'azzeramento
    ('l\'azzeramento risolto senza chiedere', ['C-13:invio'],
     [('function mostraConflitto(c) {\n  S.sospeso = c;', 'function mostraConflitto(c) {\n  S.sospeso = c; return risolvi();')],
     'scoperto inviando'),
    ('le risposte di prima rimandate con la generazione nuova', ['C-13:invio'],
     [('  await tx((s) => ({ svuota: true, coda: E.risolviConflitto(s.coda, c), trasf: null }));',
       '  await tx((s) => ({ coda: { ...E.risolviConflitto(s.coda, c), daInviare: s.coda.daInviare }, trasf: null }));')],
     'la copia si svuota'),
    ('scartare senza confermare la perdita', ['C-13:invio'],
     [("  if (k === 'scarta') return pannello(", "  if (k === 'scarta') return risolvi(); if (false) pannello(")],
     'scartare chiede di confermare'),
    ('la scelta rimandata senza una strada per tornarci', ['C-13:ricezione'],
     [("    $('conto-stato').innerHTML = 'I progressi sono stati azzerati da un altro dispositivo: scegli che cosa fare delle risposte di qui. <button data-conflitto=\"riapri\">Scegli adesso</button>';\n", '')],
     'resta raggiungibile'),
    ('la risposta data dopo «Decidi più tardi» non contata', ['C-13:ricezione'],
     [('  S.sospeso = { ...S.sospeso, nonSalvate: righe.filter((r) => inCoda.has(String(r.uid))).length, nonSalvateRisposte: daInviare(righe, coda).risposte };', '  S.sospeso = { ...S.sospeso };')],
     'conta la risposta data intanto'),
    # C-14, il ripristino
    ('l\'epoca nuova vista, e le righe perse non rimesse in coda', ['C-14'],
     [('      esito = E.dopoRicezione(s.coda, risposta, s.righe);\n      return { nuove: esito.righe, coda: esito.coda,',
       '      esito = E.dopoRicezione(s.coda, risposta, s.righe);\n      return { nuove: esito.righe, coda: esito.epocaCambiata ? { ...esito.coda, daInviare: s.coda.daInviare } : esito.coda,')],
     'rimanda la risposta persa'),
    # C-15, il resto
    ('un 401 all\'uscita preso per la rete che manca', ['C-15:scaduta'],
     [('      if (r.codice !== 204 && r.codice !== 401) {', '      if (r.codice !== 204) {')],
     'un 401 all\'uscita'),
    ('con la sessione revocata le risposte buttate senza scaricarle', ['C-15:scaduta'],
     [("  if (c === 'scarica-pendenti') return scaricaPendenti();", "  if (c === 'scarica-pendenti') return chiudiAccesso(S.conto.chiave, S.uscitaTutti);")],
     'la risposta non inviata si scarica'),
    ('«Esci da tutti i dispositivi» che chiude solo qui', ['C-15:ovunque'],
     [("      const r = await api('POST', tutti ? '/v1/uscita/ovunque' : '/v1/uscita');", "      const r = await api('POST', '/v1/uscita');")],
     'chiude ogni sessione'),
    ('un 401 all\'apertura che cancella la copia', ['C-15:ovunque'],
     [("    $('conto-stato').textContent = 'L\\'accesso non è più valido. Entra di nuovo per inviare le risposte rimaste in questo dispositivo.';",
       "    $('conto-stato').textContent = 'L\\'accesso non è più valido. Entra di nuovo per inviare le risposte rimaste in questo dispositivo.';\n    for (const n of nomi) indexedDB.deleteDatabase(n);")],
     'la sua copia resta'),
    # C-16, la data
    ('la data proposta con oggi', ['C-16:salto'],
     [('value="${esc(onboarding ? S.esame : (S.conto && S.conto.data) || S.esame)}"', 'value="${esc((onboarding ? S.esame : (S.conto && S.conto.data) || S.esame) || oggi())}"')],
     'nessuna data inventata'),
    ('la data salvata prima del clic', ['C-16:proposta'],
     [('function onboarding() {\n', "function onboarding() {\n  if (S.esame) api('PUT', '/v1/profilo', { data_esame: S.esame });\n")],
     'non si salva prima del clic'),
    ('una data passata sostituita con oggi', ['C-16:proposta'],
     [('  const corpo = { data_esame: data || null };', '  const corpo = { data_esame: data && data < oggi() ? oggi() : data || null };')],
     'anche passata'),
    ('un salvataggio fallito detto riuscito', ['C-16:fallito'],
     [("  if (r.codice !== 200 || !r.corpo) { esito.textContent = 'Le scelte non sono state salvate. Riprova oppure continua senza cambiarle.'; return; }", "  if (r.codice !== 200 || !r.corpo) { chiudiPannello(); $('data-esito').textContent = 'Scelte salvate'; return; }")],
     'un salvataggio della data fallito'),
    ('l\'accesso ripete il passo della data', ['C-16:accesso'],
     [('  if (!S.righe.length) { chiudiPannello(); return catena(); }', '  if (!S.righe.length) { onboarding(); return catena(); }')],
     'il passo non si ripete'),
    ('l\'accesso toglie la data del server', ['C-16:accesso'],
     [("  if (io.data_esame !== undefined) $('esame-data').value = io.data_esame || '';", "  api('PUT', '/v1/profilo', { data_esame: S.esame || null });")],
     'la data resta'),
    # C-17, l'export e le origini senza API
    ('l\'export fatto dalla copia locale', ['C-17:export'],
     [("  const r = await api('GET', '/v1/esporta');", "  const r = { codice: 200, corpo: { app: 'rotta-giusta', righe: (await tx(() => null)).righe } };")],
     'l\'export del server'),
    ('le risposte da inviare taciute', ['C-17:export'],
     [('  const n = coda.daInviare.length;\n  e.innerHTML = n ?', '  const n = 0;\n  e.innerHTML = n ?')],
     'quante risposte da inviare'),
    ('un\'API anche fuori dagli indirizzi previsti', ['C-17:origine'],
     [('  return null;\n}\nconst API = indirizzoApi(location);', "  return 'http://localhost:8620';\n}\nconst API = indirizzoApi(location);")],
     'non offre «Accedi»'),
    ('l\'invito a un account che su quell\'origine non puo\' esistere', ['C-17:origine'],
     [("const invito = !invitoDovuto ? '' : !API ?", "const invito = !invitoDovuto ? '' : false ?")],
     'nel riepilogo nessun modulo'),
    # Le tre scelte che nessun gruppo premeva (P-46, R-ACC-63)
    ('il file del conflitto senza le risposte non salvate', ['C-13:scarica'],
     [("{ app: 'rotta-giusta', recupero: true, righe: await pendenti() });\n  // Avviare il download non prova",
       "{ app: 'rotta-giusta', recupero: true, righe: [] });\n  // Avviare il download non prova")],
     'il file porta le risposte non salvate'),
    ('si passa al nuovo archivio appena avviato il download', ['C-13:scarica'],
     [('  // Avviare il download non prova che il file sia al sicuro: si chiede (§10).\n  pannello(`<h2>Progressi azzerati</h2><p>Il file con le',
       '  return risolvi();\n  pannello(`<h2>Progressi azzerati</h2><p>Il file con le')],
     'dopo il download si chiede di confermare'),
    ('«Carica il nuovo archivio» che non guarda la casella', ['C-13:scarica'],
     [("    if ($('account').querySelector('[name=conservato]').checked) return risolvi();", '    return risolvi();')],
     'senza la conferma «Carica il nuovo archivio»'),
    ('le risposte del file rimandate dopo la conferma', ['C-13:scarica'],
     [('  await tx((s) => ({ svuota: true, coda: E.risolviConflitto(s.coda, c), trasf: null }));',
       '  await tx((s) => ({ coda: { ...E.risolviConflitto(s.coda, c), daInviare: s.coda.daInviare }, trasf: null }));')],
     'le risposte del file non rientrano'),
    ('le risposte cancellate al primo clic, senza conferma', ['C-08:cancella'],
     [("  if (a === 'cancella-righe') {\n", "  if (a === 'cancella-righe') {\n    return cancellaRighe();\n")],
     'chiede una conferma esplicita'),
    ('la conferma della cancellazione che non guarda la casella', ['C-08:cancella'],
     [("    if ($('account').querySelector('[name=conferma]').checked) return cancellaRighe();", '    return cancellaRighe();')],
     'senza la spunta la cancellazione non parte'),
    ('la cancellazione senza la password appena scelta', ['C-08:cancella'],
     [("  const r = await api('POST', '/v1/azzera', { password: S.pwNuova });", "  const r = await api('POST', '/v1/azzera', { password: '' });")],
     'le risposte spariscono dal server'),
    ('la copia che non segue la cancellazione', ['C-08:cancella'],
     [('  await tx(() => ({ svuota: true, coda: E.nuovaCoda({ generazione: io.corpo.generazione,',
       '  await tx(() => ({ coda: E.nuovaCoda({ generazione: io.corpo.generazione,')],
     'la copia di questo dispositivo le segue'),
    ('la coda con la generazione di prima della cancellazione', ['C-08:cancella'],
     [('coda: E.nuovaCoda({ generazione: io.corpo.generazione, epocaDb: io.corpo.epoca }), trasf: null }));',
       'coda: E.nuovaCoda({ generazione: io.corpo.generazione - 1, epocaDb: io.corpo.epoca }), trasf: null }));')],
     'una risposta nuova entra'),
    # R-ACC-66 (P-49): i due pulsanti di conferma premuti senza la casella. Le
    # rotture che non guardano la casella stanno qui sopra (P-46); queste
    # tengono ferma la parola: il silenzio di prima di P-48, il messaggio in un
    # elemento che non c'e' o nascosto, una frase che non dice che cosa manca, e
    # l'azione fatta lo stesso, con il messaggio giusto accanto.
    ('«Carica il nuovo archivio» senza la spunta, in silenzio', ['C-13:scarica'],
     [("    $('account-esito').textContent = 'Spunta «Ho conservato il file» prima di caricare il nuovo archivio.';\n    return;",
       '    return;')],
     'dice che manca «Ho conservato il file»'),
    ('il messaggio di «Carica il nuovo archivio» in un elemento che non c\'e\'', ['C-13:scarica'],
     [("    $('account-esito').textContent = 'Spunta «Ho conservato il file»",
       "    ($('account-esito-assente') || {}).textContent = 'Spunta «Ho conservato il file»")],
     'dice che manca «Ho conservato il file»'),
    ('il messaggio di «Carica il nuovo archivio» nascosto', ['C-13:scarica'],
     [('Ho conservato il file</label><p id="account-esito" role="status"></p>',
       'Ho conservato il file</label><p id="account-esito" role="status" hidden></p>')],
     'dice che manca «Ho conservato il file»'),
    ('il messaggio di «Carica il nuovo archivio» fuori dalla finestra', ['C-13:scarica'],
     [("    $('account-esito').textContent = 'Spunta «Ho conservato il file» prima di caricare il nuovo archivio.';",
       "    document.body.insertAdjacentHTML('beforeend', '<p>Spunta «Ho conservato il file» prima di caricare il nuovo archivio.</p>');")],
     'dice che manca «Ho conservato il file»'),
    ('il messaggio di «Carica il nuovo archivio» che non dice che cosa manca', ['C-13:scarica'],
     [("'Spunta «Ho conservato il file» prima di caricare il nuovo archivio.'", "'Conferma la scelta prima di continuare.'")],
     'dice che manca «Ho conservato il file»'),
    ('«Carica il nuovo archivio» senza la spunta lo dice, e carica lo stesso', ['C-13:scarica'],
     [("prima di caricare il nuovo archivio.';\n    return;", "prima di caricare il nuovo archivio.';\n    return risolvi();")],
     'non sostituisce la copia'),
    ('«Cancella queste risposte» senza la spunta, in silenzio', ['C-08:cancella'],
     [("    $('account-esito').textContent = 'Spunta «Confermo la cancellazione» prima di cancellare.';\n    return;",
       '    return;')],
     'dice che manca «Confermo la cancellazione»'),
    ('il messaggio di «Cancella queste risposte» in un elemento che non c\'e\'', ['C-08:cancella'],
     [("    $('account-esito').textContent = 'Spunta «Confermo la cancellazione»",
       "    ($('account-esito-assente') || {}).textContent = 'Spunta «Confermo la cancellazione»")],
     'dice che manca «Confermo la cancellazione»'),
    ('il messaggio di «Cancella queste risposte» invisibile', ['C-08:cancella'],
     [('Confermo la cancellazione</label><p id="account-esito" role="status"></p>',
       'Confermo la cancellazione</label><p id="account-esito" role="status" style="visibility:hidden"></p>')],
     'dice che manca «Confermo la cancellazione»'),
    ('il messaggio di «Cancella queste risposte» che non dice che cosa manca', ['C-08:cancella'],
     [("'Spunta «Confermo la cancellazione» prima di cancellare.'", "'Conferma la scelta prima di continuare.'")],
     'dice che manca «Confermo la cancellazione»'),
    ('«Cancella queste risposte» senza la spunta lo dice, e cancella lo stesso', ['C-08:cancella'],
     [("prima di cancellare.';\n    return;", "prima di cancellare.';\n    return cancellaRighe();")],
     'la cancellazione non parte'),
    ('l\'uscita che non guarda i punteggi dei Segnali', ['C-15:segnali'],
     [('  const segnali = !!(seg && seg.daInviare);', '  const segnali = false;')],
     'non si esce, e lo si dice'),
    ('il file di recupero senza i punteggi dei Segnali', ['C-15:segnali'],
     [('segPunti: seg && seg.daInviare ? seg.punti : {} });', 'segPunti: {} });')],
     'porta anche i punteggi'),
    ('«Riprova l\'invio» che esce senza mandare i punteggi', ['C-15:segnali-rete'],
     [("  if (c === 'riprova-uscita') return esci(S.uscitaTutti);", "  if (c === 'riprova-uscita') return chiudiAccesso(S.conto.chiave, S.uscitaTutti);")],
     'manda i punteggi, poi esce'),
    ('«Riprova l\'invio» che non riprova i punteggi', ['C-15:segnali-rete'],
     [('  // Anche i punteggi dei Segnali: uscire con punteggi che il server non ha li perderebbe (§8, P-46).\n  await punteggiInSospeso();\n',
       '  // Anche i punteggi dei Segnali: uscire con punteggi che il server non ha li perderebbe (§8, P-46).\n')],
     'manda i punteggi, poi esce'),
    # C-19: la bozza del carteggio (P-34, §9.4 del progetto del client)
    ('la bozza scritta anche senza account', ['C-19:senza'],
     [("  if (!P || !P.b) { dipingiBozza(); return; }",
       "  if (!P || !P.b) { dipingiBozza(); if (P) localStorage.setItem('rg-bozza', JSON.stringify(P.risp)); return; }")],
     'localStorage: rg-bozza'),
    ('senza account l\'avviso di P-36 non si vede', ['C-19:senza'],
     [("$('c-memoria').hidden = !(P && !P.b && conTesto);", "$('c-memoria').hidden = true;")],
     'non si vede con il testo scritto'),
    ('nessun lavoro offerto dopo la ricarica', ['C-19:ricarica'],
     [("  await offriBozze();\n  dipingiEsito();\n}", "  dipingiEsito();\n}")],
     'il testo scritto e\' perso'),
    ('la ripresa da\' sessanta minuti nuovi', ['C-19:ricarica'],
     [("inizio: x.inizio, scadenza: x.scadenza,", "inizio: x.inizio, scadenza: Date.now() + 3600000,")],
     'mai 60 minuti nuovi'),
    ('la bozza scritta fra le righe', ['C-19:ricarica'],
     [("try { t = S.db.transaction('meta', 'readwrite'); } catch (e) { return ko(e); }\n    const meta",
       "try { t = S.db.transaction(['meta', 'righe'], 'readwrite'); } catch (e) { return ko(e); }\n    const meta"),
      ("      meta.put(scritta, k);", "      meta.put(scritta, k); t.objectStore('righe').put({ ...scritta, uid: scritta.id });")],
     'righe nella copia'),
    ('«salvato» prima della conferma', ['C-19:guasto'],
     [("      meta.put(scritta, k);", "      meta.put(scritta, k); ok(scritta);")],
     'si vede ancora'),
    ('la scadenza ignorata alla ripresa', ['C-19:scadenza'],
     [("  const r = E.riprendiBozza(b, Date.now());", "  const r = { bozza: b, scaduta: false };")],
     'riaperta non mostra'),
    ('il giudizio rinviato scritto come riga', ['C-19:giudizio'],
     [("  correzioneCart(P.scaduta);\n  scriviBozza();",
       "  correzioneCart(P.scaduta);\n  scriviBozza();\n  tx(() => ({ nuove: [{ _t: 'c', uid: P.id + ':' + k, item_id: P.lista[k].id, ts: E.isoLocale(), verdict: P.esiti[k], delta: null, mode: 'simulazione', sim_uid: P.id }] }));")],
     'il giudizio rinviato e\' diventato una riga'),
    ('la conclusione non toglie la bozza', ['C-19:giudizio'],
     [("      meta.delete(chiaveBozza(id));\n", "")],
     'compare ancora'),
    ('«Esci» cancella il lavoro senza chiedere', ['C-19:uscita'],
     [("  if (!S.scartaBozze) {\n    let bozze = null;", "  if (false) {\n    let bozze = null;"),
      ("      if (!scarta) {\n        const n", "      if (false) {\n        const n")],
     'non compare'),
    ('lo scarto senza conferma', ['C-19:uscita'],
     [("if (bz === 'scarta') { $('bozza-conferma').hidden = false; return; }", "if (bz === 'scarta') return scartaBozza();")],
     'non chiede'),
    ('il runner dell\'altra scheda non si ferma', ['C-19:schede'],
     [("  if (S.cprova && S.cprova.b) chiudiCart();\n", "")],
     'ancora aperto'),
    ('la scheda ferma ricrea la copia', ['C-19:schede'],
     [("  if (S.cprova && S.cprova.b) chiudiCart();\n", ""),
      ("return ko(new Error('accesso cambiato'));\n    let t;",
       "return (() => { const q = indexedDB.open(nomeDb(B.chiave), 1); q.onupgradeneeded = () => { q.result.createObjectStore('righe', { keyPath: 'uid' }); q.result.createObjectStore('meta'); }; q.onsuccess = () => { const t = q.result.transaction('meta', 'readwrite'); t.objectStore('meta').put(proposta, chiaveBozza(proposta.id)); t.oncomplete = () => ok(proposta); }; })();\n    let t;")],
     'ricreato una copia'),
    ('l\'uscita conta solo il lavoro di questa scheda', ['C-19:schede'],
     [("    try { bozze = await bozzeNellaCopia(S.db); } catch {}\n    const quiInAttesa", "    bozze = [];\n    const quiInAttesa"),
      ("        const n = await contaBozzeChiuse(chiave);", "        const n = 0;")],
     'non compare nella scheda che esce'),
    # F-01: le frasi del riepilogo dei quiz (R-UX-06, P-53). Tre affermazioni —
    # che cosa e' successo, quali rivedere, che cosa non hai toccato — e nessuna
    # quarta, nessun voto; i numeri dal raccordo, cioe' dalle righe
    # dell'attivita', e ogni frase in quello che si vede.
    ('una quarta affermazione nel riepilogo', ['F-01'],
     [("<p>Le domande non affrontate non sono conteggiate come errori.</p>' : ''}\n      ${uscite}${conservazione}${invito}<p>Puoi concludere qui.</p>`;", "<p>Le domande non affrontate non sono conteggiate come errori.</p>' : ''}\n      ${uscite}${conservazione}${invito}<p>Hai lavorato soprattutto sulla Navigazione.</p><p>Puoi concludere qui.</p>`;")],
     'nessuna quarta affermazione'),
    ('un voto sulla preparazione nel riepilogo', ['F-01'],
     [("<p>Le domande non affrontate non sono conteggiate come errori.</p>' : ''}\n      ${uscite}${conservazione}${invito}<p>Puoi concludere qui.</p>`;", "<p>Le domande non affrontate non sono conteggiate come errori.</p>' : ''}\n      ${uscite}${conservazione}${invito}<p>Sei pronto per l'esame.</p><p>Puoi concludere qui.</p>`;")],
     'nessun voto sulla preparazione'),
    ('una percentuale di esatte come voto', ['F-01'],
     [("<p>Le domande non affrontate non sono conteggiate come errori.</p>' : ''}\n      ${uscite}${conservazione}${invito}<p>Puoi concludere qui.</p>`;", "<p>Le domande non affrontate non sono conteggiate come errori.</p>' : ''}\n      ${uscite}${conservazione}${invito}<p>${Math.round(100 * r.corrette / r.risposte)} % di risposte esatte.</p><p>Puoi concludere qui.</p>`;")],
     'nessun voto sulla preparazione'),
    ('i numeri dalle righe di tutta la pagina, non dell\'attivita\'', ['F-01'],
     [("S.fatte.filter((r) => r._t === 'q' && r.sim_uid === id)", "S.fatte.filter((r) => r._t === 'q')")],
     'seconda attivita\': il riepilogo dice che cosa e\' successo'),
    ('le errate contate dagli errori di tutta la pagina', ['F-01'],
     [('errate: proprie.length - corrette,', "errate: S.fatte.filter((r) => r._t === 'q' && !r.correct).length,")],
     'seconda attivita\': il riepilogo dice che cosa e\' successo'),
    ('i numeri del riepilogo nascosti', ['F-01'],
     [('<ul><li>Risposte corrette: ${r.corrette}</li><li>Risposte errate: ${r.errate}</li></ul>', '<ul hidden><li>Risposte corrette: ${r.corrette}</li><li>Risposte errate: ${r.errate}</li></ul>')],
     'il riepilogo dice che cosa e\' successo'),
    ('la frase su quali rivedere invisibile', ['F-01'],
     [("'<p>Puoi rivedere le risposte o riprovare gli errori di questa attività.</p>'", '\'<p style="visibility:hidden">Puoi rivedere le risposte o riprovare gli errori di questa attività.</p>\'')],
     'il riepilogo dice quali rivedere'),
    ('un\'uscita in piu\' nel riepilogo', ['F-01'],
     [("""    <button data-ciclo="ritorno"${principale ? '' : ' data-ruolo="principale"'}>${esc(ritorno)}</button>""", """    <button data-ciclo="ritorno"${principale ? '' : ' data-ruolo="principale"'}>${esc(ritorno)}</button><button data-v="quiz">Allenati sulla Navigazione</button>""")],
     'nessuna quarta affermazione'),
    ('la frase su che cosa non hai toccato nascosta', ['F-01'],
     [("'<p>Le domande non affrontate non sono conteggiate come errori.</p>'", "'<p hidden>Le domande non affrontate non sono conteggiate come errori.</p>'")],
     'il riepilogo dice che cosa non hai toccato'),
    # C-20: le condizioni per l'account e i 18 anni nel modulo di registrazione
    # (R-ACC-75, P-57). La frase di P-56 sta nella finestra, in quello che si
    # vede, prima del pulsante, e il link porta a /avvertenza#condizioni, dove
    # l'ancora c'e'. Ogni rottura e' rossa per il suo motivo, che il rosso dice.
    # Nel ridisegno il piè di pagina porta lo stesso link, sotto la finestra: tolta
    # la frase, il rosso dice che il link e' fuori dal modulo (P-89).
    ('la frase sulle condizioni tolta dal modulo', ['C-20'],
     [(_FRASE_NEL_MODULO, _FRASE_NEL_MODULO.replace('    ${FRASE_CONDIZIONI}\n', ''))],
     'fuori dal modulo, nella pagina sotto la finestra'),
    ('la frase sulle condizioni nascosta', ['C-20'],
     [(_FRASE_CONDIZIONI, _FRASE_CONDIZIONI.replace('<p>', '<p hidden>'))],
     'c\'e\' ma non si vede'),
    ('la frase sulle condizioni invisibile', ['C-20'],
     [(_FRASE_CONDIZIONI, _FRASE_CONDIZIONI.replace('<p>', '<p style="visibility:hidden">'))],
     'c\'e\' ma non si vede'),
    ('il link alle condizioni senza testo', ['C-20'],
     [(_LINK_CONDIZIONI, 'condizioni per l\\\'account<a href="/avvertenza#condizioni"></a>')],
     'c\'e\' ma non si vede'),
    ('il link alle condizioni con l\'estensione', ['C-20'],
     [('accetti le <a href="/avvertenza#condizioni">', 'accetti le <a href="/avvertenza.html#condizioni">')],
     'porta a /avvertenza.html#condizioni'),
    ('il link alle condizioni verso un\'altra pagina', ['C-20'],
     [('accetti le <a href="/avvertenza#condizioni">', 'accetti le <a href="/privacy#condizioni">')],
     'porta a /privacy#condizioni'),
    ('il link alle condizioni senza l\'ancora', ['C-20'],
     [('accetti le <a href="/avvertenza#condizioni">', 'accetti le <a href="/avvertenza">')],
     'il link non ha un\'ancora'),
    ('il link a un\'ancora che non c\'e\'', ['C-20'],
     [('accetti le <a href="/avvertenza#condizioni">', 'accetti le <a href="/avvertenza#condizioni-account">')],
     'l\'ancora «condizioni-account» non c\'e\' in /avvertenza'),
    ('il link alle condizioni che esce dal sito', ['C-20'],
     [('accetti le <a href="/avvertenza#condizioni">', 'accetti le <a href="https://rottagiusta.it/avvertenza#condizioni">')],
     'porta fuori dal sito'),
    ('la frase sulle condizioni senza i 18 anni', ['C-20'],
     [('</a>; l\\\'account è per chi ha compiuto 18 anni.</p>', '</a>.</p>')],
     'per chi ha compiuto 18 anni'),
    ('i 18 anni scritti e nascosti', ['C-20'],
     [('</a>; l\\\'account è per chi ha compiuto 18 anni.</p>', '</a><span hidden>; l\\\'account è per chi ha compiuto 18 anni.</span></p>')],
     'per chi ha compiuto 18 anni'),
    ('la frase sulle condizioni dopo il pulsante', ['C-20'],
     [(_FRASE_NEL_MODULO, '    <p id="account-esito" role="status"></p>\n' + _CREA + '    ${FRASE_CONDIZIONI}\n')],
     'dopo il pulsante'),
    ('la frase sulle condizioni dopo il pulsante nel documento, e sopra sullo schermo', ['C-20'],
     [(_FRASE_NEL_MODULO, '    <p id="account-esito" role="status"></p>\n' + _CREA
       + '    ${FRASE_CONDIZIONI.replace(\'<p>\', \'<p style="position:relative;top:-120px">\')}\n')],
     'dopo il pulsante'),
    ('la frase sulle condizioni spostata sotto il pulsante dal CSS', ['C-20'],
     [(_FRASE_CONDIZIONI, _FRASE_CONDIZIONI.replace('<p>', '<p style="position:relative;top:400px">'))],
     'dopo il pulsante'),
    ('la frase sulle condizioni nel riepilogo, fuori dalla finestra', ['C-20'],
     [(_FRASE_NEL_MODULO, _FRASE_NEL_MODULO.replace('    ${FRASE_CONDIZIONI}\n', '')),
      ("Il titolare può leggerle per supporto e statistiche.</p>';",
       "Il titolare può leggerle per supporto e statistiche.</p>' + FRASE_CONDIZIONI;")],
     'fuori dal modulo'),
    # R-ACC-76: la finestra si vede davvero. La prima e' il difetto della pagina
    # vera, rifatto qui: il modulo aperto sotto il riepilogo.
    ('il modulo aperto sotto il riepilogo', ['C-20'],
     # Da P-128 la pagina di riferimento ha il modulo come finestra fissa: la rottura la
     # rimette sotto il riepilogo dopo quella regola.
     [('#legale-testo [id] {scroll-margin-top:56px}',
       '#legale-testo [id] {scroll-margin-top:56px}\n#quizrun.on{position:fixed;inset:0;z-index:80;background:#fff;overflow:auto} '
       '#account{position:fixed;inset:0;z-index:30;background:#fff;overflow:auto}')],
     'ha sopra'),
    ('la frase sulle condizioni trasparente', ['C-20'],
     [(_FRASE_CONDIZIONI, _FRASE_CONDIZIONI.replace('<p>', '<p style="opacity:0">'))],
     'trasparente'),
    ('la frase sulle condizioni del colore del fondo', ['C-20'],
     [(_FRASE_CONDIZIONI, _FRASE_CONDIZIONI.replace('<p>', '<p style="color:#fff">').replace('<a href', '<a style="color:#fff" href'))],
     'ha un contrasto di'),
]

# Rotture del **sito**, non della pagina: (che cosa, gruppi, percorso servito,
# file di site/, sostituzioni, parola che il rosso deve contenere). La pagina e'
# quella di riferimento, intatta; il banco serve al posto del file di site/ la
# sua copia rotta (P-57). E' cosi' che si prova che C-20 segue il link fino
# all'ancora: con il link giusto e l'ancora tolta, il rosso viene solo da li'.
ROTTURE_SITO_CLIENT = [
    ('l\'ancora delle condizioni tolta dall\'avvertenza', ['C-20'], '/avvertenza', 'avvertenza.html',
     [('<h2 id="condizioni">', '<h2>')],
     'l\'ancora «condizioni» non c\'e\' in /avvertenza'),
    ('l\'ancora delle condizioni su un\'altra sezione', ['C-20'], '/avvertenza', 'avvertenza.html',
     [('<h2 id="condizioni">', '<h2>'), ('<h2 id="segnalare-un-errore">Segnalare un errore</h2>', '<h2 id="condizioni">Segnalare un errore</h2>')],
     'non e\' la sezione delle condizioni'),
    ('la sezione delle condizioni nascosta', ['C-20'], '/avvertenza', 'avvertenza.html',
     [('<h2 id="condizioni">', '<h2 id="condizioni" hidden>')],
     'ma non si vede'),
    # P-128 (C-6): le pagine legali da sole hanno l'aspetto del sito.
    ('la privacy con gli h2 di prima, in maiuscolo a 13 px', ['C-30:legali'], '/privacy', 'privacy.html',
     [('h2{font-size:20px;', 'h2{font-size:13px;text-transform:uppercase;')],
     '13px uppercase'),
    ('la privacy senza l\'indice', ['C-30:legali'], '/privacy', 'privacy.html',
     [('<nav class="indice" aria-label="In questa pagina">', '<div class="indice">'), ('</ul></nav>', '</ul></div>')],
     'nessun indice'),
    ('l\'avvertenza con le righe lunghe di prima', ['C-30:legali'], '/avvertenza', 'avvertenza.html',
     [('main{max-width:calc(var(--testo-max) + 32px)', 'main{max-width:720px')],
     'caratteri'),
]

# Rotture del sw.js (C-22, P-60): la pagina di riferimento intatta, e al
# posto di site/sw.js una sua copia rotta, servita dal banco solo nella parte
# del passaggio dalla 0.29.0. (che cosa, sostituzioni sul sw.js vero — o None
# per il sw.js della 0.29.0, preso dal tag —, parola che il rosso deve contenere).
ROTTURE_SW_CLIENT = [
    ('il sw.js che ricarica le pagine aperte',
     [("      await self.registration.unregister();\n",
       "      await self.clients.claim().catch(() => {});\n"
       "      const aperte = await self.clients.matchAll({ type: 'window' });\n"
       "      await self.registration.unregister();\n"
       "      for (const c of aperte) c.navigate(c.url).catch(() => {});\n")],
     'non ricarica le pagine aperte'),
    ('il sw.js che non si disinstalla',
     [("      await self.registration.unregister();\n", "")],
     'si disinstalla'),
    ('il sw.js che lascia le cache',
     [("      for (const nome of await caches.keys()) await caches.delete(nome);\n", "")],
     'cancella le cache'),
    ('il sw.js della 0.29.0 rimasto pubblicato', None, 'cancella le cache'),
]


def sw_rotto(sostituzioni):
    """Il sw.js di una rottura, o None se non si applica."""
    if sostituzioni is None:
        try:
            return subprocess.run(['git', '-C', str(RADICE), 'show', 'v0.29.0:site/sw.js'],
                                  capture_output=True, text=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError):
            return None
    vero = (SITE / 'sw.js').read_text(encoding='utf-8')
    rotto = vero
    for vecchio, nuovo in sostituzioni:
        if vecchio not in rotto:
            return None
        rotto = rotto.replace(vecchio, nuovo, 1)
    return rotto if rotto != vero else None


# Varianti della pagina di riferimento che devono restare **verdi**: il banco
# contro i propri rossi falsi, come le rotture lo provano contro i verdi falsi.
# (che cosa, gruppi, sostituzioni). La pagina di riferimento pesca a caso, e
# fino al 29 settembre 2026 un quesito dal testo corto dava un rosso che non
# c'era nello 0,5 % degli avvii (P-38, §12 del progetto del client): qui la
# pesca comincia sempre dal testo piu' corto della banca, «I flaps:».
# P-95: la pagina di riferimento non ha superfici sovrapposte. Queste due le
# danno: la barra fissa in alto, sopra il marchio e l'avatar che scorrono, e il
# dialogo «Accedi» steso sopra la pagina, nello stesso strato (absolute).
_BARRA_FISSA = '#barra{position:fixed;top:0;left:0;right:0;z-index:5;background:#fff}'
_DIALOGO_SOPRA = '#account:not([hidden]){position:absolute;top:0;left:0;right:0;min-height:100vh;z-index:6;background:#fff}'

VARIANTI_CLIENT = [
    ('il primo quesito e\' il piu\' corto della banca', ['C-01'],
     [('  const lista = E.estraiNuoviPrima(pool, prog, oggi, 10, conf.seme);', '  const lista = pool.slice().sort((a, b) => a.d.trim().length - b.d.trim().length).slice(0, 10);')]),
    # F-01 (P-53): otto coppie di quesiti base hanno testo e risposte identici e
    # l'esatta diversa — cambia solo la figura —, e dalla banca il banco non sa
    # quale sia giusta. Qui la pesca comincia da due gemelli di ogni coppia, e il
    # banco deve leggere l'esito dal riscontro invece di dare un rosso falso.
    ('i primi quesiti hanno un gemello con l\'esatta diversa', ['F-01'],
     [('  const lista = E.estraiNuoviPrima(pool, prog, oggi, 10, conf.seme);', "  const lista = pool.filter((q) => ['base-181', 'base-182', 'base-564', 'base-565'].includes(q.id)).concat(pool.slice(0, 6));")]),
    # P-01:visto (P-87): il banco toglie dal testo del runner la domanda e le
    # risposte, e confronta la simulazione con e senza riga d'avvio. In base-993
    # «in basso.» sta dentro «in alto e in basso.», e toglierla per prima lasciava
    # «in alto e»: un rosso che non diceva niente della pagina. Nella banca le
    # risposte contenute in un'altra dello stesso quesito sono 20 quesiti, 9 con
    # la corta prima della lunga. Il confronto e' fra due simulazioni, quindi
    # base-993 apre solo quella con il server che dichiara la riga d'avvio, come
    # quando esce per caso in una delle due.
    ('la simulazione con la riga d\'avvio si apre con base-993', ['P-01:visto'],
     [("const lista = E.estrai(kind === 'vela' ? S.vela : S.banca, {}, oggi(), kind === 'vela' ? 5 : 20, Date.now() % 991);",
       "const lista = kind === 'base' && S.io && Array.isArray(S.io.tipi_riga) && S.io.tipi_riga.includes('a')\n"
       "    ? S.banca.filter((q) => q.id === 'base-993').concat(E.estrai(S.banca.filter((q) => q.id !== 'base-993'), {}, oggi(), 19, Date.now() % 991))\n"
       "    : E.estrai(kind === 'vela' ? S.vela : S.banca, {}, oggi(), kind === 'vela' ? 5 : 20, Date.now() % 991);")]),
    # P-01:visto (trovato da P-115 l'8 dicembre 2026): la stessa
    # sostituzione toglieva le risposte da tutto il testo del runner, quindi anche
    # dal numero del quesito. base-290 ha la risposta «3», e «N. 1.3.3-18»
    # diventava «N. 1..-18» in una sola delle due simulazioni: un rosso che non
    # diceva niente della pagina, un giro su due per P-115. Nella banca base i
    # quesiti non oscurati con una risposta contenuta nel proprio progressivo sono
    # quattro: base-279, 290, 628 e 1456. Come per base-993, base-290 apre la sola
    # simulazione con il server che dichiara la riga d'avvio.
    ('la simulazione con la riga d\'avvio si apre con base-290', ['P-01:visto'],
     [("const lista = E.estrai(kind === 'vela' ? S.vela : S.banca, {}, oggi(), kind === 'vela' ? 5 : 20, Date.now() % 991);",
       "const lista = kind === 'base' && S.io && Array.isArray(S.io.tipi_riga) && S.io.tipi_riga.includes('a')\n"
       "    ? S.banca.filter((q) => q.id === 'base-290').concat(E.estrai(S.banca.filter((q) => q.id !== 'base-290'), {}, oggi(), 19, Date.now() % 991))\n"
       "    : E.estrai(kind === 'vela' ? S.vela : S.banca, {}, oggi(), kind === 'vela' ? 5 : 20, Date.now() % 991);")]),
    # T-13:distanze (fermo di P-95, 24 ottobre 2026): a 375×812 la porta
    # «Allenati» della Home passa sotto «Home» della barra fissa, e il banco
    # confrontava i due rettangoli interi: 0 px, mentre in quel punto si tocca
    # solo la barra. Due superfici sovrapposte, e il banco deve restare verde:
    # una barra fissa sopra il contenuto che scorre, e un dialogo modale steso
    # sopra la pagina nello stesso strato. Le coppie vere dentro la barra e
    # dentro il dialogo le tengono rosse due rotture di ROTTURE_RIFINITURA.
    ('una barra fissa sopra il contenuto che scorre', ['T-13:distanze'],
     [('/* P-94: punto delle rotture */', _BARRA_FISSA + '\n/* P-94: punto delle rotture */')]),
    ('il dialogo «Accedi» steso sopra la pagina', ['T-13:distanze'],
     [('/* P-94: punto delle rotture */', _DIALOGO_SOPRA + '\n/* P-94: punto delle rotture */')]),
]

# Le varianti della pagina di riferimento del ridisegno: come quelle del
# client, devono restare verdi. P-01:visto (fermo di P-81, 20 ottobre 2026): il
# runner del ridisegno scrive prima di rispondere la nota di un quesito
# oscurato (#r-nbp), e il banco la lasciava nel testo che confronta fra le due
# simulazioni. Con 37 oscurati su 1.472 quesiti base usciva una volta su
# cinque circa: 19 verdi e 5 rossi su 24 giri. Qui base-593, oscurato, apre la
# sola simulazione con il server che dichiara la riga d'avvio, come quando
# esce per caso in una delle due.
VARIANTI_TRAGITTI = [
    # N-01:cronologia (fermo di P-81, 20 ottobre 2026): Indietro durante
    # un'attivita' torna per un istante alla tappa di prima e rimbalza sul
    # runner, e il gestore di popstate scriveva sulla tappa il fuoco del
    # runner. Con il fuoco su «Accedi» il ritorno lo restituiva li', non alla
    # porta: 1 giro su 24, sempre. Qui il runner si apre con il fuoco su
    # «Accedi», come quando capita.
    ('il runner si apre con il fuoco su «Accedi»', ['N-01:cronologia'],
     [("  if (sim) { cronoRun(); rTick = setInterval(cronoRun, 1000); }\n  mostra();\n}",
       "  if (sim) { cronoRun(); rTick = setInterval(cronoRun, 1000); }\n  mostra();\n  $('conto-porta').focus();\n}")]),
    ('la simulazione con la riga d\'avvio si apre con un quesito oscurato', ['P-01:visto'],
     [("const lista = E.estrai(kind === 'vela' ? S.vela : S.banca, {}, oggi(), kind === 'vela' ? 5 : 20, Date.now() % 991);",
       "const lista = kind === 'base' && S.io && Array.isArray(S.io.tipi_riga) && S.io.tipi_riga.includes('a')\n"
       "    ? S.banca.filter((q) => q.id === 'base-593').concat(E.estrai(S.banca.filter((q) => q.id !== 'base-593'), {}, oggi(), 19, Date.now() % 991))\n"
       "    : E.estrai(kind === 'vela' ? S.vela : S.banca, {}, oggi(), kind === 'vela' ? 5 : 20, Date.now() % 991);")]),
]

_BANCO_CLIENT = None


def banco_client():
    """Una sola esecuzione del banco per tutta la suite: la pagina vera, la
    pagina di riferimento e le sue rotture, un Chrome e un server solo."""
    global _BANCO_CLIENT
    if _BANCO_CLIENT is not None:
        return _BANCO_CLIENT
    app = pagina()
    rif = RIFERIMENTO_CLIENT.read_text(encoding='utf-8')
    porta = PORTA_RIFERIMENTO.read_text(encoding='utf-8')
    # Il canonico si serve su `/`, con site/app.html servito com'e' come porta
    # (P-80). La pagina di riferimento e' quella del menu nuovo, con la sua porta
    # su `/app`. Fino a P-118 erano due: quella del ridisegno, che portava le
    # rotture del client, e quella del menu nuovo, che portava i controlli di
    # B-4a e B-4b in una prova sua, «porte»; ora le porta tutte questa, e i
    # controlli del menu nuovo — C-24, N-01:esame — girano anche sulla pagina vera.
    base = {'ingresso': '/', 'regime': 'porte', 'sito': {'/app': porta}, 'scala': SCALA_CSS, 'eccezioniScala': ECCEZIONI_SCALA}
    prove = [{'nome': 'app', 'pagina': app, 'ingresso': '/', 'scala': SCALA_CSS, 'eccezioniScala': ECCEZIONI_SCALA,
              'gruppi': GRUPPI_CLIENT + gruppi_bozza_app() + GRUPPI_RIFINITURA + gruppi_raccordo(app) + PARTI_NAV + PARTI_CONTI
              + PARTI_PROVA + PARTI_C26 + PARTI_C27 + PARTI_C28 + PARTI_C29 + PARTI_C30 + ['M-01'] + GRUPPI_DEL_MENU},
             {**base, 'nome': 'riferimento', 'pagina': rif,
              'gruppi': GRUPPI_CLIENT + ['C-19'] + GRUPPI_RIFINITURA + gruppi_raccordo(rif) + PARTI_NAV + PARTI_CONTI
              + PARTI_PROVA + PARTI_C26 + PARTI_C27 + PARTI_C28_RIF + PARTI_C29_RIF + PARTI_C30_RIF + ['M-01'] + GRUPPI_DEL_MENU}]
    applicate = {}
    for cosa, gruppi, sostituzioni in VARIANTI_CLIENT:
        variante, ok = rif, True
        for vecchio, nuovo in sostituzioni:
            ok = ok and vecchio in variante
            variante = variante.replace(vecchio, nuovo, 1)
        applicate['variante: ' + cosa] = ok
        if ok:
            prove.append({**base, 'nome': 'variante: ' + cosa, 'pagina': variante, 'gruppi': gruppi})
    for cosa, gruppi, sostituzioni, _ in ROTTURE_CLIENT + ROTTURE_RIFINITURA + ROTTURE_RACCORDO + ROTTURE_CONTI + ROTTURE_PROVA + ROTTURE_C26 + ROTTURE_C27 + ROTTURE_C28 + ROTTURE_C29 + ROTTURE_C30:
        rotta, ok = rif, True
        for vecchio, nuovo in sostituzioni:
            ok = ok and vecchio in rotta
            rotta = rotta.replace(vecchio, nuovo, 1)
        applicate[cosa] = ok
        if ok and rotta != rif:
            prove.append({**base, 'nome': 'rottura: ' + cosa, 'pagina': rotta, 'gruppi': gruppi})
    # P-126: le rotture che vogliono la mappa delle Statistiche, su una copia della pagina vera.
    for cosa, gruppi, sostituzioni, _ in ROTTURE_C28_APP + ROTTURE_C29_APP + ROTTURE_C30_APP:
        rotta, ok = app, True
        for vecchio, nuovo in sostituzioni:
            ok = ok and vecchio in rotta
            rotta = rotta.replace(vecchio, nuovo, 1)
        applicate[cosa] = ok
        if ok and rotta != app:
            prove.append({'nome': 'rottura: ' + cosa, 'pagina': rotta, 'ingresso': '/', 'scala': SCALA_CSS, 'eccezioniScala': ECCEZIONI_SCALA, 'gruppi': gruppi})
    for cosa, gruppi, percorso, file, sostituzioni, _ in ROTTURE_SITO_CLIENT:
        vero = (SITE / file).read_text(encoding='utf-8')
        rotto, ok = vero, True
        for vecchio, nuovo in sostituzioni:
            ok = ok and vecchio in rotto
            rotto = rotto.replace(vecchio, nuovo, 1)
        applicate[cosa] = ok
        if ok and rotto != vero:
            prove.append({**base, 'nome': 'rottura: ' + cosa, 'pagina': rif, 'gruppi': gruppi, 'sito': {**base['sito'], percorso: rotto}})
    for cosa, sostituzioni, _ in ROTTURE_SW_CLIENT:
        rotto = sw_rotto(sostituzioni)
        applicate[cosa] = rotto is not None
        if rotto is not None:
            prove.append({**base, 'nome': 'rottura: ' + cosa, 'pagina': rif, 'gruppi': ['C-22:passaggio'], 'sito': {**base['sito'], '/sw.js': rotto}})
    # I tragitti (P-82): le rotture, le loro varianti, e la pagina con le due
    # dichiarazioni e senza il grafo.
    prove += prove_tragitti(applicate)
    # Il menu nuovo (P-113, B-4a; P-114, B-4b): le rotture dei suoi controlli.
    prove += prove_porte(applicate)
    # Il regime di ogni pagina, letto dal suo testo (P-74): il banco guida E-01 e
    # P-01 con il raccordo o senza. E da P-82 quello della navigazione, con la
    # regola di tests/regime_pagina.py: il banco lo riceve, non lo indovina.
    for x in prove:
        x['regimi'] = regimi_di(x['pagina'])
        x.setdefault('regime', regime_della_pagina(x['pagina'])[0])
    try:
        # Il tetto era 600 s. Con la pagina di riferimento del ridisegno, i suoi
        # gruppi e le sue rotture (P-82) il banco fa circa un quarto di lavoro in
        # piu', che a macchina scarica sta nelle corsie: la suite intera in 4 min
        # 07 s, misurato il 16 ottobre 2026. Con la macchina occupata da un
        # programma al 270 % di CPU lo stesso banco ha impiegato 1.119 s, e
        # 600 s lo troncavano con un rosso per tutto: il tetto serve a non
        # appendersi, non a misurare.
        p = subprocess.run(['node', str(BANCO_CLIENT)], input=json.dumps({'prove': prove}),
                           capture_output=True, text=True, timeout=1800)
        out = json.loads(p.stdout) if p.returncode == 0 else None
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        out, errore = None, str(e)
    else:
        # Un banco caduto deve dire perche': l'avviso sperimentale di node:sqlite
        # riempiva da solo le ultime righe, e il rosso non diceva niente (P-43).
        righe = [r for r in (p.stderr or '').splitlines() if 'ExperimentalWarning' not in r and '--trace-warnings' not in r]
        if os.environ.get('RG_TEMPI'):
            print('\n'.join(righe), file=sys.stderr)
        errore = 'uscito con %s: %s' % (p.returncode, '\n'.join(righe)[-1200:] or 'nessun messaggio')
    if out is None:
        out = {x['nome']: [{'gruppo': 'banco', 'nome': 'il banco del browser parte', 'ok': False, 'extra': errore}]
               for x in prove}
    _BANCO_CLIENT = (prove, out, applicate)
    return _BANCO_CLIENT


def registra_client(gruppo):
    _, out, _ = banco_client()
    v = out.get('app', [])
    for x in v:
        if x['gruppo'] == 'banco':
            check('client banco: %s' % x['nome'], x['ok'], x.get('extra', ''))
    vs = [x for x in v if x['gruppo'] == gruppo]
    for nome, ok, extra in esame_dichiarati(gruppo, vs):
        check('client %s: %s' % (gruppo, nome), ok, extra)
    # Fino a P-40 bastava una verifica: nel regime senza client i gruppi ne
    # facevano una sola. Ora la pagina vera fa il giro intero, e un giro fermato
    # a meta' e' un verde a copertura parziale, come sulla pagina di riferimento.
    # Da P-117 il conto toglie le verifiche che un'attivita' dichiarata non fa: la
    # sua porta non si apre, e il giro di quell'attivita' si ferma li'.
    n = sum(1 for x in v if x['gruppo'] == gruppo)
    atteso = VERIFICHE_CLIENT[gruppo] - mancate_dichiarate(gruppo, vs)
    check('client %s: il giro sulla pagina vera e\' arrivato in fondo' % gruppo, n >= atteso,
          'troppo poche verifiche (%d su %d): il banco non l\'ha eseguito per intero' % (n, atteso))


def mancate_dichiarate(gruppo, vs):
    """Quante verifiche in meno fa la pagina vera per le attivita' dichiarate di un
    gruppo: per ogni prefisso «Attivita': » di una verifica dichiarata, quante ne fa
    la pagina di riferimento del suo regime meno quante ne fa la pagina vera."""
    spente = spente_di(gruppo, vs)
    if not spente:
        return 0
    _, out, _ = banco_client()
    rif = out.get('riferimento', [])
    mancate = 0
    for pre in {n.split(': ', 1)[0] + ': ' for n in spente if ': ' in n}:
        conta = lambda xs: sum(1 for x in xs if x['gruppo'] == gruppo and x['nome'].startswith(pre))
        mancate += max(0, conta(rif) - conta(vs))
    return mancate


def test_client_nella_pagina():
    """R-ACC-42: la pagina vera ha il client. Senza indirizzoApi() e' la pagina
    di prima di P-18, e da P-40 e' rossa: qui, con il nome del difetto, e in
    ogni gruppo del banco, che la guida come una pagina con il client."""
    check('client: la pagina dichiara indirizzoApi(), cioe\' ha il client degli account', ha_il_client(pagina()),
          'site/%s non dichiara function indirizzoApi(: e\' la pagina senza account, che dal 30 settembre 2026 '
          'non passa (account-client-progetto §12, P-40)' % nome_canonico())
    # Provato al contrario sulla pagina di riferimento, senza browser: tolta la
    # dichiarazione, o lasciata solo in un commento, il segno non c'e'.
    rif = RIFERIMENTO_CLIENT.read_text(encoding='utf-8')
    check('client: la pagina di riferimento dichiara indirizzoApi()', ha_il_client(rif))
    senza = rif.replace('function indirizzoApi(', 'function indirizzoDellApi(', 1)
    check('client provato al contrario: senza indirizzoApi() la pagina non ha il client', not ha_il_client(senza))
    commentata = rif.replace('function indirizzoApi(', '// function indirizzoApi(', 1)
    check('client provato al contrario: indirizzoApi() in un commento non basta', not ha_il_client(commentata))


def test_client_primo_ingresso():
    registra_client('C-01')


def test_client_senza_account():
    registra_client('C-02')


def test_client_email_registrata():
    registra_client('C-05')


def test_client_invito_e_viste():
    registra_client('C-03')
    # Nel ridisegno i tre posti dell'invito, e nessun quarto (P-82, N-01:invito):
    # sulla pagina di riferimento sempre, sulla pagina vera quando e' nel ridisegno.
    registra_nav('riferimento', [PARTE_INVITO], 'invito, riferimento')
    nav_sulla_pagina([PARTE_INVITO], 'i tre posti dell\'invito')


def test_client_tutte_le_attivita():
    """R-ACC-04: senza account ogni attivita' arriva al suo punto d'arrivo (C-01,
    registrato da test_client_primo_ingresso), e Progressi non costruisce un
    cruscotto dallo storico temporaneo (C-03). Qui si pretende che le une e
    l'altro ci siano, non si contano due volte."""
    prove, out, _ = banco_client()
    v = out.get('app', [])
    # Un'attivita' dichiarata (P-117: «Quiz per argomento», che fra B-5a e B-5b passa
    # da Scegli tu, «Lo chiude B-5b») la controlla registra_client() con la sua riga;
    # qui conta il resto, e un'attivita' che non ha piu' niente di non dichiarato non
    # si guarda due volte.
    spente = spente_di('C-01', [x for x in v if x['gruppo'] == 'C-01'])
    for a in ATTIVITA_CLIENT:
        fatte = [x for x in v if x['gruppo'] == 'C-01' and x['nome'].startswith(a)]
        resto = [x for x in fatte if x['nome'] not in spente]
        if fatte and not resto:
            continue
        check('client: l\'attivita\' «%s» guidata senza account' % a.rstrip(': '), bool(resto) and all(x['ok'] for x in resto),
              'nessuna verifica' if not resto else '; '.join(x['nome'] for x in resto if not x['ok']))
    # Il banco scrive due nomi, uno per regime (client_account.mjs, C-03): «dice
    # perche' non c'e'» nella pagina di oggi, «dice che non ci sono risposte in
    # questa pagina» nel ridisegno. Fino a P-81 il filtro cercava solo il primo,
    # e la pagina giusta del ridisegno era rossa qui per un nome, non per lei.
    porta = [x for x in v if x['gruppo'] == 'C-03' and x['nome'].startswith('senza account Progressi dice ')]
    check('client: senza account Progressi non e\' un cruscotto', bool(porta) and all(x['ok'] for x in porta),
          'la verifica di C-03 su Progressi manca o e\' rossa')


def test_client_registrazione():
    registra_client('C-04')


def test_riepilogo_frasi():
    """R-UX-06 (P-53): il riepilogo di una breve attivita' dei quiz dice, in
    quello che si vede, che cosa e' successo, quali risposte rivedere e che cosa
    non hai toccato — con i numeri di quello che il banco ha fatto, in due
    attivita' della stessa pagina —, nessuna quarta affermazione fuori
    dall'elenco chiuso del §4.2 di docs/area-3-progetto.md, e nessun voto sulla
    preparazione (F-01 in tests/client_account.mjs)."""
    registra_client('F-01')


def test_client_dispositivo_condiviso():
    registra_client('C-06')


def test_client_coda():
    registra_client('C-11')


def test_client_uscita():
    registra_client('C-15')


def test_client_verifica():
    registra_client('C-07')


def test_client_password():
    registra_client('C-08')


# C-21 (P-60): l'archivio di prima degli account resta nel browser, e la pagina
# non lo legge e non lo cancella (ADR-005). La sua prima verifica e' lo
# strumento nella scheda; sulla pagina vera di oggi e' rossa — il passaggio
# legge l'archivio all'avvio e all'accesso — ed e' dichiarata fra i difetti
# aperti finche' P-61 non toglie il codice e la riga nello stesso commit.
LETTO_DI_PRIMA = ('la pagina non apre, non legge e non cancella l\'archivio di prima: '
                  'IndexedDB «open-patente-nautica» e le chiavi «pn.»')


def dichiarati_archivio_di_prima():
    """Le verifiche di C-21 dichiarate fra i difetti aperti."""
    return [x for p, x in (difetti_dichiarati() or []) if p == 'C-21']


def test_client_archivio_di_prima():
    """R-ACC-05 (ADR-005, P-60): con un archivio di prima nel browser — IndexedDB
    `open-patente-nautica` e le chiavi `pn.` — la pagina non lo apre, non lo
    legge e non lo cancella, non ne dice niente, non lo porta nell'account, e
    alla fine lo lascia com'era, byte per byte: senza account e con, fino
    all'uscita (C-21 in tests/client_account.mjs).

    Sulla pagina vera, finche' il passaggio c'e', e' un **difetto aperto
    dichiarato** (docs/eccezioni-interfaccia.md): ogni parte deve arrivare alla
    verifica dello strumento con i passi prima verdi, e li' essere rossa per
    quello che la pagina ha aperto o letto. Tolta la riga, il gruppo gira intero
    e verde, con il suo conto."""
    _, out, _ = banco_client()
    v = out.get('app', [])
    dichiarati = difetti_dichiarati()
    check('client C-21: la tabella dei difetti aperti si legge', dichiarati is not None,
          'manca «Difetti aperti dichiarati» in docs/eccezioni-interfaccia.md')
    dichiarate = dichiarati_archivio_di_prima()
    for d in dichiarate:
        check('client C-21: la dichiarazione «%s» nomina la verifica che si puo\' dichiarare' % d, d == LETTO_DI_PRIMA,
              'di C-21 si dichiara solo «%s»: le altre verifiche devono essere verdi' % LETTO_DI_PRIMA)
    if LETTO_DI_PRIMA not in dichiarate:
        registra_client('C-21')
        return
    for x in v:
        if x['gruppo'] == 'banco':
            check('client banco: %s' % x['nome'], x['ok'], x.get('extra', ''))
    vg = [x for x in v if x['gruppo'] == 'C-21']
    altri = [x for x in vg if not x['ok'] and x['nome'] != LETTO_DI_PRIMA]
    check('client C-21: prima del difetto dichiarato i passi sono verdi', not altri,
          'rosso per un altro motivo: ' + '; '.join('%s — %s' % (x['nome'], x.get('extra', '')) for x in altri[:2]))
    letti = [x for x in vg if x['nome'] == LETTO_DI_PRIMA]
    # Le due parti, senza account e con, si fermano ciascuna al primo rosso: tutte
    # e due devono arrivarci, cosi' il giorno che una pagina legge solo all'accesso
    # il difetto resta misurato anche li'.
    check('client C-21: tutte e due le parti arrivano alla verifica dichiarata', len(letti) == 2,
          'eseguita %d volte su 2: il giro si e\' fermato prima. Eseguite: %s'
          % (len(letti), '; '.join(x['nome'] for x in vg[:4]) or 'nessuna'))
    check('client C-21: il difetto dichiarato e\' ancora vero sulla pagina («%s»)' % LETTO_DI_PRIMA,
          bool(letti) and all(not x['ok'] for x in letti),
          'la verifica e\' verde: il passaggio non legge piu\' l\'archivio di prima. Togli la riga da «Difetti aperti '
          'dichiarati» in docs/eccezioni-interfaccia.md nello stesso commit')
    check('client C-21: e il rosso dice che cosa la pagina ha aperto o letto',
          bool(letti) and all('open-patente-nautica' in x.get('extra', '') or 'pn.' in x.get('extra', '') for x in letti),
          'rosso per un altro motivo: ' + '; '.join(x.get('extra', '') for x in letti))


# C-22 (P-60): l'offline se ne va. La verifica che la pagina vera di oggi non
# passa — registra il service worker a ogni avvio — si dichiara fra i difetti
# aperti finche' P-61 non toglie la registrazione e la riga nello stesso commit.
NESSUN_SW = 'la pagina non registra un service worker e non apre una cache'


def test_client_offline():
    """R-ARCH-15 e R-ARCH-16 (ADR-005, P-60): la pagina non registra un service
    worker e non apre una cache (C-22:pagina); un browser con la 0.29.0
    installata, servita in locale dal tag, prende la versione nuova, il sw.js
    nuovo cancella le cache e si disinstalla senza ricaricare le pagine aperte, e
    alla visita dopo non c'e' nessun service worker e nessuna cache
    (C-22:passaggio). Sulla pagina vera, finche' la registrazione c'e', la
    verifica NESSUN_SW e' un difetto aperto dichiarato: deve essere rossa almeno
    nella prima parte, per quello che il browser ha, con i passi prima verdi.
    Le rotture del sw.js girano con la pagina di riferimento intatta."""
    _, out, applicate = banco_client()
    v = out.get('app', [])
    dichiarate = [x for p, x in (difetti_dichiarati() or []) if p == 'C-22']
    for d in dichiarate:
        check('client C-22: la dichiarazione «%s» nomina la verifica che si puo\' dichiarare' % d, d == NESSUN_SW,
              'di C-22 si dichiara solo «%s»: le altre verifiche devono essere verdi' % NESSUN_SW)
    if NESSUN_SW not in dichiarate:
        registra_client('C-22')
    else:
        for x in v:
            if x['gruppo'] == 'banco':
                check('client banco: %s' % x['nome'], x['ok'], x.get('extra', ''))
        vg = [x for x in v if x['gruppo'] == 'C-22']
        altri = [x for x in vg if not x['ok'] and x['nome'] != NESSUN_SW]
        check('client C-22: prima del difetto dichiarato i passi sono verdi', not altri,
              'rosso per un altro motivo: ' + '; '.join('%s — %s' % (x['nome'], x.get('extra', '')) for x in altri[:2]))
        sw = [x for x in vg if x['nome'] == NESSUN_SW]
        check('client C-22: il difetto dichiarato e\' ancora vero sulla pagina («%s»)' % NESSUN_SW,
              bool(sw) and not sw[0]['ok'],
              'la verifica e\' verde, o non e\' stata eseguita: la pagina non registra piu\' un service worker. '
              'Togli la riga da «Difetti aperti dichiarati» in docs/eccezioni-interfaccia.md nello stesso commit')
        check('client C-22: e il rosso dice che cosa la pagina ha chiamato',
              bool(sw) and all('"chiamate":["' in x.get('extra', '') for x in sw if not x['ok']),
              'rosso per un altro motivo: ' + '; '.join(x.get('extra', '') for x in sw))
        # Il passaggio dalla 0.29.0 e' del sw.js, non della pagina: i suoi passi
        # devono arrivare in fondo anche qui, prima della verifica dichiarata.
        n = sum(1 for x in vg if x['nome'].startswith(('la 0.29.0', 'e la ricarica', 'il sw.js nuovo', 'e non ricarica', 'la visita dopo')))
        check('client C-22: il passaggio dalla 0.29.0 arriva in fondo sulla pagina vera', n == 5,
              'eseguiti %d passi su 5: %s' % (n, '; '.join(x['nome'] for x in vg)))
    for cosa, _, atteso in ROTTURE_SW_CLIENT:
        check('rottura del sw.js «%s»: si applica' % cosa, applicate.get(cosa),
              'il testo da sostituire non c\'e\' piu\', o il tag v0.29.0 non si legge: la rottura non romperebbe niente')
        vr = out.get('rottura: ' + cosa)
        if vr is None:
            continue
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura del sw.js «%s»: il banco diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura del sw.js «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(rossi[:3]))


def test_client_file():
    registra_client('C-10')


def test_client_import_avvio():
    """R-ACC-86 (P-86, P-88): un file con una riga d'avvio importato dalla
    pagina vera, nei due versi del server. A raccolta spenta — oggi quella del
    codice del tag — la riga e' scartata con il suo motivo, le risposte
    arrivano, il server non la ha, e sta fra le righe non importate da
    scaricare; a raccolta accesa la stessa riga arriva com'era (C-10:avvio).
    Il verso lo accende la parte sul server della sua corsia, non la pagina."""
    registra_client('C-10:avvio')


def test_client_limiti():
    registra_client('C-12')


def test_client_azzeramento():
    registra_client('C-13')


def test_client_scarica_dopo_azzeramento():
    """R-ACC-63: «Scarica e passa al nuovo archivio» (C-13:scarica, P-46)."""
    registra_client('C-13:scarica')


def test_client_specchio():
    """R-ARCH-20 (C-23:specchio, P-89): senza account una risposta entra una
    volta sola nello specchio della pagina — dopo una risposta, lo specchio che
    la pagina passa alle selezioni e' quello di E.ripiega() sulle righe che
    passa a riepilogoPagina(). P-81 l'ha trovato applicato due volte, `n: 2`."""
    registra_client('C-23:specchio')


def test_carteggio_ripresa():
    """R-BOZZA-08 (C-25:ritorno, P-123): dal runner con del testo «Torna al Carteggio»
    torna al Carteggio, non alla preparazione; li' e nella preparazione della
    simulazione «Riprendi la prova» e' nel primo schermo, al posto di «Inizia la
    prova», e riapre il runner con il testo scritto (P-121 n. 1, il vicolo cieco)."""
    registra_client('C-25:ritorno')


def test_carteggio_home_ripresa():
    """R-BOZZA-09 (C-25:home, P-123): con una prova in corso nella copia
    dell'account, `/` resta `/` e mostra la Home con «Riprendi la prova» in testa,
    nel primo schermo; il lavoro si propone e non si riapre da solo (P-121 n. 2,
    decisione 1)."""
    registra_client('C-25:home')


def test_carteggio_fuoco():
    """R-BOZZA-10 (C-25:fuoco, P-123): all'apertura di un esercizio il fuoco va al
    suo titolo, non al campo, e al telefono la tastiera non si apre da sola (P-120 n. 6)."""
    registra_client('C-25:fuoco')


def test_carteggio_testi():
    """R-UX-08 (C-25:testi, P-123): nel Carteggio nessun codice interno e nessuna
    «prima prova» (la nota della decisione 6 di P-120); nella preparazione della
    simulazione le condizioni una volta; «Che tecnica serve?» spiegata una volta e
    senza parole spezzate a meta' (P-120 n. 16, 33)."""
    registra_client('C-25:testi')


def test_carteggio_esito():
    """R-FLU-27 (C-25:esito, P-123): alla fine della prova l'esito «Superata · 3 su 4»
    e' la scritta piu' grande, i plurali sono giusti, e nel Carteggio la data si
    legge (P-120 n. 7, P-121 n. 8)."""
    registra_client('C-25:esito')


def test_barra_voce_attiva():
    """R-NAV-15 (C-27:barra, P-125): la voce attiva della barra, a 375, 768 e 1280 px e per
    ognuna delle cinque sezioni, si distingue per colore pieno — piu' contrasto col fondo e
    almeno 1,3:1 dalle altre —, peso e barretta, e le altre restano almeno a 4,5:1 sul fondo;
    a 768 px le cinque voci stanno a 8 px l'una dall'altra (P-121 n. 11, decisione 9)."""
    registra_client('C-27:barra')


def test_fuoco_sui_titoli():
    """R-RIF-36 (C-27:fuoco, P-125): aperta da tastiera una preparazione — Allenati e
    Carteggio, a 375 e 1280 px — il fuoco sta sul suo titolo, con tabindex="-1", e il titolo
    non ha il contorno del browser (P-120 n. 11). Il fuoco dei controlli e' di R-RIF-06 e
    R-RIF-07."""
    registra_client('C-27:fuoco')


def test_ombre_e_sfocature():
    """R-RIF-37 (C-27:ombre, P-125): nelle cinque sezioni e nella finestra «Accedi», a 375 e
    1280 px, nessuna sfocatura o filtro, le ombre solo sulle finestre sopra la pagina e
    un'ombra sola, e nessuna regola :hover o :active con transform, filter o box-shadow
    (P-120 n. 39, decisione 8)."""
    registra_client('C-27:ombre')


def test_niente_emoji():
    """R-RIF-38 (C-27:segni, P-125): nessuna emoji nel testo che si vede della Home, a 375 e
    1280 px, e di un quesito con la nota prima della risposta (P-120 n. 35)."""
    registra_client('C-27:segni')


def test_avatar_icona():
    """R-ACC-89 (C-27:avatar, P-125): «Accedi» non porta l'icona di Info, e con e senza
    account il pulsante dell'avatar porta la stessa icona, con il pallino dei guasti
    accanto (P-121 n. 17, R-STA-05)."""
    registra_client('C-27:avatar')


def test_colonna_al_computer():
    """R-RIF-39 (C-27:colonna, P-125): a 1280×800 ogni azione principale delle cinque sezioni
    e' larga quanto la parola, al piu' 400 px, e il titolo del runner sta nella colonna
    della domanda (docs/collaudo-c2, «Che cosa resta a te»)."""
    registra_client('C-27:colonna')


def test_preparazioni_scelte():
    """R-RIF-40 (C-28:scelte, P-126): a 375×812 la prima scelta di ogni preparazione sta
    nel primo schermo, subito sotto l'avvio, con al piu' 48 px vuoti sopra (P-120 n. 5)."""
    registra_client('C-28:scelte')


def test_preparazioni_uscite():
    """R-NAV-16 (C-28:uscite, P-126): in ogni preparazione il ritorno dice «← sezione»,
    sta in cima e sopra il titolo, ed Esc chiude e riporta alla sezione (P-121 n. 6, 7)."""
    registra_client('C-28:uscite')


def test_runner_termina():
    """R-NAV-17 (C-28:termina, P-126): nei runner dei quiz, della carta e dei Segnali
    l'uscita dice «Termina» (P-121 n. 7)."""
    registra_client('C-28:termina')


def test_titolo_selezione():
    """R-PORTE-06 (C-28:titolo, P-126): toccato un tema, il titolo della preparazione, del
    runner, del riepilogo e della revisione e' la selezione, con «Scegli tu» piccolo sopra;
    da «Da rifare» il titolo dice «Da rifare» (decisione 4 di P-121)."""
    registra_client('C-28:titolo')


def test_statistiche_allena():
    """R-PORTE-07 (C-28:statistiche, P-126): nella frase delle Statistiche il pulsante dice
    «Allena i N mai visti», e apre Scegli tu con «da Statistiche» sopra e la selezione nel
    titolo (P-120 n. 18)."""
    registra_client('C-28:statistiche')


def test_home_parti_esame():
    """R-HOME-01 (C-29:esame, P-127): la Home al telefono e al computer nomina le parti
    dell'esame nell'ordine quiz base, vela, carteggio, e nel testo che si vede non presenta il
    carteggio come la prova che viene prima (P-120 n. 21, decisione 6 e la sua nota)."""
    registra_client('C-29:esame')


def test_home_una_piena():
    """R-RIF-45 (C-29:piena, P-127): la Home al computer, a 1280×800, con risposte senza
    account (H1) e con l'account (HA), ha un solo fondo pieno fra le cose che si toccano, ed e'
    «Simula il quiz base» (P-120 n. 20)."""
    registra_client('C-29:piena')


def test_statistiche_mancano():
    """R-STAT-01 (C-29:data, P-127): in testa alle Statistiche una riga dice la data
    dell'esame, i giorni che mancano e i numeri di traccia(); senza data dice dove metterla e
    non ha numeri (P-121 n. 4, decisione 2; R-STA-01)."""
    registra_client('C-29:data')


def test_statistiche_ultime():
    """R-STAT-02 (C-29:ultime, P-127): «Le ultime attività» in testa alle Statistiche, tre
    righe, con «Riprova gli errori» solo dove ce ne sono, che apre l'anteprima della riprova e
    poi la stessa lista del riepilogo (P-121 n. 9, decisione 6; R-FLU-10)."""
    registra_client('C-29:ultime')


def test_statistiche_sessioni():
    """R-STAT-03 (C-29:sessioni, P-127): le righe delle sessioni dicono i numeri senza
    colori d'esito, che cosa hanno toccato, e il gruppo ricostruito in parole (P-121 n. 10,
    P-120 n. 23 e decisione 9; R-FLU-04)."""
    registra_client('C-29:sessioni')


def test_statistiche_temi_chiusi():
    """R-MAPPA-19 (C-29:mappa, P-127): a temi chiusi ogni tema mostra la barra dei cinque
    stati con i numeri di contaStati() della sua riga, e la nota «Conta soltanto la prima
    risposta» compare una volta (P-120 n. 22)."""
    registra_client('C-29:mappa')


def test_statistiche_nomi():
    """R-STAT-04 (C-29:nomi, P-127): i temi nella stessa forma nelle Statistiche e in
    Allenati, i plurali giusti, e sulla mappa i pulsanti degli errori con il loro ambito (P-120
    n. 24, P-121 n. 18)."""
    registra_client('C-29:nomi')


def test_modulo_primo_schermo():
    """R-ACC-90 (C-30:modulo, P-128): il modulo unico ha «Continua» e il ritorno nel primo
    schermo, dall'avatar a 375×667 e dal riepilogo a 375×667 e 1280×800; la frase delle
    condizioni e dei 18 anni prima di «Continua»; l'informativa dopo, in un <details> chiuso;
    e da anonimi niente porte del Profilo (P-120 n. 29, P-121 n. 3)."""
    registra_client('C-30:modulo')


def test_accesso_sbagliato():
    """R-ACC-91 (C-30:sbagliato, P-128): dopo un accesso che non trova l'account il modulo
    resta compilato e l'email si corregge; nessun role="alert"; «Riprova» e «Crea l'account
    con questi dati» con lo stesso peso, nessuno pieno; corretta l'email, «Riprova» entra e
    nessun account nasce con l'email sbagliata (P-120 n. 30). R-ACC-87 resta."""
    registra_client('C-30:sbagliato')


def test_striscia_conferma():
    """R-ACC-92 (C-30:striscia, P-128): la scadenza della conferma si dice nella Home e nel
    Profilo dal primo momento (R-ACC-47), e la striscia non sta sopra il runner né sopra la
    revisione (P-120 n. 9)."""
    registra_client('C-30:striscia')


def test_profilo_gruppi():
    """R-ACC-93 (C-30:profilo, P-128): il Profilo a gruppi, l'account in testa, le voci, l'accesso,
    e in fondo le due azioni distruttive con il testo e il bordo del pericolo; «Riprova l'invio»
    solo quando c'e' qualcosa da inviare (P-120 n. 10, 32)."""
    registra_client('C-30:profilo')


def test_profilo_porte():
    """R-ACC-94 (C-30:porte, P-128): ogni porta del Profilo apre il suo pannello (Dati non e' Info),
    Info non offre «Accedi» a chi e' dentro, il Profilo dalla Home dice «Torna alla Home», e
    chiudendo Info, Dati o un legale aperti dal Profilo si torna al Profilo con il fuoco sulla
    porta (P-120 n. 12, 15; P-121 n. 12, 16). Allarga R-RIF-06."""
    registra_client('C-30:porte')


def test_info_parole():
    """R-ACC-95 (C-30:info, P-128): Info parla a chi studia, senza IndexedDB, MB o chiavi in vista
    (il dettaglio in un <details>), e i suoi titoli hanno il loro stacco (P-120 n. 15)."""
    registra_client('C-30:info')


def test_legali_aspetto():
    """R-ARCH-22 (C-30:legali, P-128): /privacy e /avvertenza, da sole a 375×812 e 1280×800, con i
    colori e il carattere del sito, gli h2 a 20 px, un indice in testa e righe sotto i 75
    caratteri; aperte sopra il lavoro dall'inizio (o all'ancora), con «Chiudi» in vista
    (P-120 n. 31). Il testo non cambia."""
    registra_client('C-30:legali')


def test_uscita_carteggio():
    """R-BOZZA-11 (C-30:uscita, P-128): uscendo dall'account con una prova di carteggio in corso
    la finestra dice «Prova di carteggio in corso» con le parole di C-1, offre «Resta qui» e
    «Scarta la prova ed esci», che non e' pieno, e non esce da sola (R-BOZZA-06)."""
    registra_client('C-30:uscita')


def test_porte_pulsanti():
    """R-PORTE-08 (C-28:porte, P-126): le porte di Allenati e del Carteggio sono schede con
    un titolo e un pulsante che dice l'azione, non il titolo (P-120 n. 13, decisione 5)."""
    registra_client('C-28:porte')


def test_nome_consigliato():
    """R-PORTE-09 (C-28:nome, P-126): nella Home la porta si chiama «Allenamento
    consigliato», con «10 domande» accanto (P-120 n. 14, decisione 1)."""
    registra_client('C-28:nome')


def test_scelte_pillole():
    """R-RIF-41 (C-28:pillole, P-126): in Scegli tu e in Scegli tu sulla carta le scelte di un
    gruppo sono larghe uguali, almeno 44×44 px, e un'opzione a zero non si sceglie e lo dice
    (P-120 n. 17, nota 2)."""
    registra_client('C-28:pillole')


def test_allenati_temi():
    """R-RIF-42 (C-28:temi, P-126): a 1280×800 i temi di Allenati stanno su quattro colonne
    (P-121 n. 13, decisione 7)."""
    registra_client('C-28:temi')


def test_segnali_riquadro():
    """R-RIF-43 (C-28:segnali, P-126): a 375×812 il pulsante del riquadro dei Segnali sta su
    una riga (P-120 n. 19)."""
    registra_client('C-28:segnali')


def test_carta_in_colonna():
    """R-RIF-44 (C-28:carta, P-126): a 1280×800 le preparazioni della carta stanno in una
    colonna centrata, larga quanto quella dei quiz (P-121 n. 14)."""
    registra_client('C-28:carta')


def test_ricerca_titoli():
    """R-NUM-03 (C-28:ricerca, P-126): nella ricerca per numero un titolo compare solo sopra
    una lista non vuota (P-120 n. 18)."""
    registra_client('C-28:ricerca')


def test_esame_testi():
    """R-ESAME-02 (C-26:esame, P-124): in Esame la riga del carteggio sta sopra «Inizia la
    prova», nel primo schermo a 375×667 con la vela spenta e accesa, e porta al Carteggio;
    il testo che si vede dice le parti nell'ordine quiz base, vela, carteggio, senza «prima
    prova», «eliminatoria», «propedeutico»; il selettore dice in parole se e' acceso (P-121
    n. 5 e decisione 3, P-120 n. 28 e la nota della decisione 6)."""
    registra_client('C-26:esame')


def test_esame_con_account():
    """R-ESAME-03 (C-26:conto, P-124): con l'account l'avviso accanto a «Inizia la prova»
    resta e parla dell'account, e Esame non dice «in questa pagina» delle simulazioni
    (P-120 n. 28, riprodotto: l'avviso spariva con il suo contenitore; n. 34)."""
    registra_client('C-26:conto')


def test_runner_al_computer():
    """R-RIF-35 (C-26:largo, P-124): a 1280×800 il runner dei quiz non e' un modulo
    stirato: le risposte in una colonna, domanda e risposte larghe al piu' 760 px, «Avanti»
    al piu' 400 (P-120 n. 25, D-19)."""
    registra_client('C-26:largo')


def test_riepilogo_titolo_uscite():
    """R-UX-09 (C-26:riepilogo, P-124): il riepilogo dei quiz dice «Attivita' conclusa» a chi
    ha risposto a tutte, anche con «Termina», e «Attivita' interrotta» solo a chi si e'
    fermato prima; al piu' tre uscite, una sola principale (P-120 n. 26)."""
    registra_client('C-26:riepilogo')


def test_simulazione_tempo_consegna():
    """R-FLU-28 (C-26:simulazione, P-124): il tempo della simulazione non e' nel colore
    d'avviso sopra i cinque minuti; la conferma della consegna dice quante domande sono
    senza risposta e che cosi' la prova non e' superata; il risultato offre «Rifai la
    simulazione», che riapre Esame (P-120 n. 27, P-121 n. 19)."""
    registra_client('C-26:simulazione')


def test_risultato_simulazione_uscite():
    """R-UX-11 (C-26:uscite, P-129): consegnata una simulazione base con una risposta
    sbagliata, senza account, a 375×812 ogni uscita del risultato — la piena, le altre due e
    «Rifai la simulazione» — sta nel primo schermo con il centro sotto il dito; a 375×667
    almeno la piena e il ritorno all'origine; e al telefono la barra delle sezioni non c'e' sul
    risultato, come nel runner. Sulla pagina di `main` era rosso: la piena a 747–797 px sotto
    la barra (742–812), le altre a 809–981 su 812."""
    registra_client('C-26:uscite')


def test_ritorno_tecniche():
    """R-UX-10 (C-26:etichette, P-124): dalla preparazione di «Che tecnica serve?» il
    ritorno dice «Torna al Carteggio», dove la preparazione sta, e ci torna (P-120 n. 34)."""
    registra_client('C-26:etichette')


def test_client_coda_segnalibro():
    """R-SEGNO-04 (C-23:coda, P-89): con l'account una coda con una risposta e
    un segnalibro si dice «1 risposta da inviare», non due: il segnalibro non e'
    una risposta. P-81 l'ha trovata contata riga per riga."""
    registra_client('C-23:coda')


def test_client_cancella_dopo_recupero():
    """R-ACC-63: «Cancella queste risposte» dopo il recupero (C-08:cancella, P-46)."""
    registra_client('C-08:cancella')


def test_client_conferma_mancante():
    """R-ACC-66 (P-49): i due pulsanti di conferma premuti senza la loro casella
    dicono che cosa manca, nella finestra e in quello che si vede, e non
    cambiano ne' la copia ne' il server. Le verifiche stanno in C-13:scarica e
    in C-08:cancella, che le registrano con il resto; qui si pretende che sulla
    pagina vera ci siano e siano verdi, perche' un giro fermato prima le
    salterebbe. Che cosa il banco non vede: §12 del progetto del client, «Le
    tre scelte»."""
    _, out, _ = banco_client()
    v = out.get('app', [])
    for parte, pulsante, casella in (('C-13:scarica', 'Carica il nuovo archivio', 'Ho conservato il file'),
                                     ('C-08:cancella', 'Cancella queste risposte', 'Confermo la cancellazione')):
        xs = [x for x in v if x['gruppo'] == parte and ('dice che manca «%s»' % casella) in x['nome']]
        check('client R-ACC-66: «%s» senza la spunta dice che manca «%s»' % (pulsante, casella),
              bool(xs) and all(x['ok'] for x in xs),
              xs[0].get('extra', '') if xs else 'la verifica non e\' stata eseguita: il giro di %s si e\' fermato prima' % parte)


def test_client_uscita_segnali():
    """R-ACC-63: l'uscita con punteggi dei Segnali non accolti (C-15:segnali, P-46)."""
    registra_client('C-15:segnali')


def difetti_ancora(avvertenza):
    """Che cosa manca in avvertenza.html perche' il link del modulo di
    registrazione arrivi alle condizioni per l'account: [che cosa]."""
    testo = re.sub(r'<!--.*?-->', '', avvertenza, flags=re.S)
    ancore = re.findall(r'<(\w+)\b[^>]*\bid="condizioni"[^>]*>(.*?)</\1>', testo, re.S)
    quante = len(re.findall(r'\bid="condizioni"', testo))
    if quante != 1:
        return ['l\'ancora id="condizioni" c\'e\' %d volte, non una' % quante]
    difetti = []
    if not ancore or not re.fullmatch(r'h[1-6]', ancore[0][0]) or 'condizioni' not in ancore[0][1].lower():
        difetti.append('l\'ancora «condizioni» non sta sul titolo della sezione delle condizioni')
    sezione = re.split(r'<h2\b', testo.split('id="condizioni"', 1)[1], 1)[0]
    if not re.search(r'\b18\s+anni\b', sezione):
        difetti.append('la sezione delle condizioni non dice «18 anni», che il modulo di registrazione dice')
    return difetti


def dichiarati_condizioni():
    """Le verifiche di C-20 dichiarate fra i difetti aperti."""
    return [x for p, x in (difetti_dichiarati() or []) if p == 'C-20']


def test_client_condizioni():
    """R-ACC-75 (P-57): nel modulo «Crea un account», aperto dal riepilogo di
    un'attivita', la frase di P-56 sta nella finestra e in quello che si vede,
    prima del pulsante che crea l'account — il link a /avvertenza#condizioni e i
    18 anni —, e seguito il link l'ancora c'e'. Sulla pagina vera, C-20; e
    l'ancora anche in site/avvertenza.html, letta. La verifica «si vede
    davvero» e' di R-ACC-76, e la registra test_client_modulo_visto. Che cosa
    il banco non vede: §12 del progetto del client, «Le condizioni nel modulo»."""
    _, out, applicate = banco_client()
    v = out.get('app', [])
    for x in v:
        if x['gruppo'] == 'banco' or (x['gruppo'] == 'C-20' and x['nome'] != MODULO_VISTO):
            check('client %s: %s' % (x['gruppo'], x['nome']), x['ok'], x.get('extra', ''))
    n = sum(1 for x in v if x['gruppo'] == 'C-20')
    check('client C-20: il giro sulla pagina vera e\' arrivato in fondo', n >= VERIFICHE_CLIENT['C-20'],
          'troppo poche verifiche (%d su %d): il banco non l\'ha eseguito per intero' % (n, VERIFICHE_CLIENT['C-20']))
    # L'ancora, nel file: il banco la trova seguendo il link, ma un giro fermato
    # prima non ci arriva. E le condizioni dicono la stessa eta' del modulo.
    avvertenza = leggi('avvertenza.html')
    difetti = difetti_ancora(avvertenza)
    check('client C-20: site/avvertenza.html ha l\'ancora «condizioni», sul titolo delle condizioni per l\'account',
          not difetti, '; '.join(difetti))
    # Provato al contrario, sul file vero.
    for cosa, vecchio, nuovo in (
            ('l\'ancora tolta', '<h2 id="condizioni">', '<h2>'),
            ('l\'ancora ripetuta', '<h2 id="segnalare-un-errore">Segnalare un errore</h2>', '<h2 id="condizioni">Segnalare un errore</h2>'),
            ('l\'ancora in un commento', '<h2 id="condizioni">', '<!-- <h2 id="condizioni"> --><h2>'),
            ('l\'ancora su un paragrafo', '<h2 id="condizioni">Le condizioni per l\'account</h2>',
             '<h2>Le condizioni per l\'account</h2><p id="condizioni">Senza account.</p>'),
            ('un\'altra eta\' nelle condizioni', 'Dai 18 anni.</b> L\'account è per chi ha compiuto 18 anni', 'Dai 16 anni.</b> L\'account è per chi ha compiuto 16 anni')):
        check('C-20 provato al contrario: %s in avvertenza.html si puo\' provare' % cosa, vecchio in avvertenza,
              'il testo da sostituire non c\'e\' piu\': la prova non proverebbe niente')
        check('C-20 provato al contrario: %s in avvertenza.html si vede' % cosa,
              bool(difetti_ancora(avvertenza.replace(vecchio, nuovo, 1))), 'passata verde')
    # Le rotture del sito: la pagina di riferimento intatta, l'avvertenza rotta.
    for cosa, gruppi, _, _, _, atteso in ROTTURE_SITO_CLIENT:
        check('rottura del sito «%s»: si applica a site/' % cosa, applicate.get(cosa),
              'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
        vr = out.get('rottura: ' + cosa)
        if vr is None:
            continue
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura del sito «%s»: il banco diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura del sito «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(rossi[:3]))
        # Il link e' giusto: il rosso viene solo dall'ancora seguita. Le rotture di C-30
        # (P-128) guardano l'aspetto delle pagine legali da sole, non il link.
        if 'C-30:legali' in gruppi:
            continue
        check('rottura del sito «%s»: rossa solo dove il link viene seguito' % cosa,
              all('seguito il link' in r for r in rossi), 'rossi: ' + '; '.join(rossi[:3]))


def test_client_modulo_visto():
    """R-ACC-76 (P-57): il modulo «Crea un account» aperto dal riepilogo si vede
    davvero — titolo, frase e pulsante nello schermo, opachi, con niente sopra e
    con il contrasto minimo. E' l'ultima verifica di C-20.

    Sulla pagina vera e' un **difetto aperto dichiarato** (docs/eccezioni-
    interfaccia.md): la finestra si apre sotto il riepilogo. Finche' la riga
    c'e', si pretende che la verifica giri, con le altre di C-20 verdi, e sia
    rossa; tolta la riga, che sia verde."""
    _, out, _ = banco_client()
    v = out.get('app', [])
    check('client C-20: la tabella dei difetti aperti si legge', difetti_dichiarati() is not None,
          'manca «Difetti aperti dichiarati» in docs/eccezioni-interfaccia.md')
    dichiarate = dichiarati_condizioni()
    for d in dichiarate:
        check('client C-20: la dichiarazione «%s» nomina la verifica che si puo\' dichiarare' % d, d == MODULO_VISTO,
              'di C-20 si dichiara solo «%s»: le altre verifiche devono essere verdi' % MODULO_VISTO)
    vg = [x for x in v if x['gruppo'] == 'C-20']
    xs = [x for x in vg if x['nome'] == MODULO_VISTO]
    if not xs:
        check('client C-20: %s' % MODULO_VISTO, False,
              'la verifica non e\' stata eseguita: il giro di C-20 si e\' fermato prima. Eseguite: '
              + ('; '.join(x['nome'] for x in vg[:4]) or 'nessuna'))
    elif MODULO_VISTO in dichiarate:
        prima = [x for x in vg if x['nome'] != MODULO_VISTO and not x['ok']]
        check('client C-20: prima del difetto dichiarato i passi sono verdi', not prima,
              'rosso per un altro motivo: ' + '; '.join('%s — %s' % (x['nome'], x.get('extra', '')) for x in prima[:2]))
        check('client C-20: il difetto dichiarato e\' ancora vero sulla pagina («%s»)' % MODULO_VISTO, not xs[0]['ok'],
              'la verifica e\' verde: il difetto e\' chiuso. Togli la riga da «Difetti aperti dichiarati» in '
              'docs/eccezioni-interfaccia.md nello stesso commit')
        check('client C-20: e il rosso dice che cosa copre la finestra', 'ha sopra' in xs[0].get('extra', ''),
              'rosso per un altro motivo: ' + xs[0].get('extra', ''))
    else:
        check('client C-20: %s' % MODULO_VISTO, xs[0]['ok'], xs[0].get('extra', ''))
    # Provato al contrario, sui risultati che il banco ha gia': la pagina di
    # riferimento la passa, e la rottura che rifa' il difetto della pagina vera
    # la fa diventare rossa, lei sola.
    rif = [x for x in out.get('riferimento', []) if x['gruppo'] == 'C-20' and x['nome'] == MODULO_VISTO]
    check('C-20 provato al contrario: sulla pagina di riferimento la finestra si vede', bool(rif) and rif[0]['ok'],
          rif[0].get('extra', '') if rif else 'la verifica non e\' stata eseguita')
    sotto = [x for x in out.get('rottura: il modulo aperto sotto il riepilogo', []) if x['gruppo'] == 'C-20']
    check('C-20 provato al contrario: con il modulo sotto il riepilogo la finestra non si vede, e il resto e\' verde',
          bool(sotto) and [x['nome'] for x in sotto if not x['ok']] == [MODULO_VISTO],
          'rossi: ' + ('; '.join(x['nome'] for x in sotto if not x['ok']) or 'nessuno'))


def test_client_bozza_senza_account():
    """R-BOZZA-05: senza account il testo del carteggio non si scrive da nessuna
    parte, la pagina dice che resta solo finche' e' aperta, e dopo una ricarica
    non c'e' niente da riprendere (C-19:senza). Vero sulla pagina di oggi."""
    registra_client('C-19:senza')


def test_client_bozza():
    """R-BOZZA-06: con l'account il testo del carteggio e' una bozza che regge
    ricarica, scadenza, guasto, giudizio rinviato, uscita e cambio d'account fra
    schede (C-19). La pagina vera ha la bozza da P-21, e senza dichiarazioni il
    gruppo gira intero. Fino ad allora era un difetto aperto, dichiarato in
    docs/eccezioni-interfaccia.md: il ramo sotto resta per una dichiarazione
    futura, e pretende che la verifica che lo dimostra giri, con i passi prima
    verdi, e sia rossa — e che diventi rossa la dichiarazione il giorno che non
    serve piu'."""
    dichiarati = difetti_dichiarati()
    check('client C-19: la tabella dei difetti aperti si legge', dichiarati is not None,
          'manca «Difetti aperti dichiarati» in docs/eccezioni-interfaccia.md')
    dichiarati = [(p, x) for p, x in (dichiarati or []) if p.startswith('C-19:')]
    if not dichiarati:
        for parte in PARTI_BOZZA[1:]:
            registra_client(parte)
        return
    _, out, _ = banco_client()
    v = out.get('app', [])
    for x in v:
        if x['gruppo'] == 'banco':
            check('client banco: %s' % x['nome'], x['ok'], x.get('extra', ''))
    for parte, verifica in dichiarati:
        for nome, ok, extra in esame_difetto(v, parte, verifica):
            check('client %s: %s' % (parte, nome), ok, extra)
    # Provato al contrario, sui risultati che il banco ha gia': sulla pagina di
    # riferimento, che ha la bozza, la dichiarazione mente e deve essere rossa;
    # sulla rottura che toglie l'offerta dopo la ricarica deve reggere.
    rif = out.get('riferimento', [])
    senza_offerta = out.get('rottura: nessun lavoro offerto dopo la ricarica', [])
    for parte, verifica in dichiarati:
        e = esame_difetto(rif, parte, verifica)
        check('C-19 provato al contrario: sulla pagina di riferimento la dichiarazione «%s» non regge' % verifica,
              bool(e) and not all(ok for _, ok, _ in e), 'passata verde: la dichiarazione non si accorgerebbe di un difetto chiuso')
        e = esame_difetto(senza_offerta, parte, verifica)
        check('C-19 provato al contrario: con l\'offerta tolta la dichiarazione «%s» regge' % verifica,
              bool(e) and all(ok for _, ok, _ in e), '; '.join(x for _, ok, x in e if not ok) or 'nessuna verifica')


def esame_difetto(v, parte, verifica):
    """Che cosa pretende un difetto dichiarato dai risultati di una pagina:
    [(nome, ok, extra)]. La verifica c'e', i passi prima sono verdi, e lei e'
    rossa: il difetto e' ancora vero, e misurato per il motivo giusto."""
    vp = [x for x in v if x['gruppo'] == parte]
    nomi = [x['nome'] for x in vp]
    if verifica not in nomi:
        return [('la verifica dichiarata «%s» e\' una verifica del banco' % verifica, False,
                 'il banco non l\'ha eseguita: o si e\' fermato prima, o la dichiarazione nomina una verifica che non esiste. '
                 'Eseguite: ' + ('; '.join(nomi[:4]) or 'nessuna'))]
    i = nomi.index(verifica)
    prima = [x for x in vp[:i] if not x['ok']]
    return [('prima del difetto dichiarato i passi sono verdi', not prima,
             'rosso per un altro motivo: ' + '; '.join('%s — %s' % (x['nome'], x.get('extra', '')) for x in prima[:2])),
            ('il difetto dichiarato e\' ancora vero sulla pagina («%s»)' % verifica, not vp[i]['ok'],
             'la verifica e\' verde: il difetto e\' chiuso. Togli la riga da «Difetti aperti dichiarati» in '
             'docs/eccezioni-interfaccia.md nello stesso commit, e il banco esegue C-19 per intero sulla pagina vera')]


def test_client_ripristino():
    registra_client('C-14')


def test_client_data():
    registra_client('C-16')
    # Nel ridisegno «che cosa stai preparando?» (P-83, P-82: N-01:scelte e l'onboarding di N-01:registrazione).
    registra_nav('riferimento', PARTI_SCELTE, 'scelte, riferimento')
    nav_sulla_pagina(PARTI_SCELTE, 'le scelte di preparazione')


def test_client_export():
    registra_client('C-17')


# --- C-18: i testi della versione con gli account (§11.2 del progetto del client) --
#
# Non serve un browser: sono frasi nei file di site/. Le false vengono dal §1 di
# docs/prossime-sessioni.md, cercate con grep il 25 settembre 2026 e ricontate
# il 29 da P-43; le nuove dal §11.2 del progetto del client. Vere senza account,
# false con il client: si cambiano **nella stessa versione** (specifica §2). Fino
# a P-18 i regimi erano due, come per C-01…C-17; da P-40 la pagina ha il client,
# e i testi sono quelli suoi: nessuna delle frasi vecchie, commenti compresi, e
# tutte le nuove.
#
# Non vede: se l'informativa e' giusta. Il suo gate e' dell'autore (§4 della
# coda); qui si pretende solo che non dica piu' quello che e' diventato falso e
# che nomini il contatto del titolare.
FRASI_FALSE = [
    ('index.html', 'tutto nel tuo browser'),
    ('index.html', 'Le risposte restano nel tuo browser'),
    ('index.html', 'Nessun account, nessun cookie'),
    ('app.html', 'Tutto nel tuo browser, nessun account'),
    ('app.html', 'I progressi restano in questo browser'),
    ('app.html', 'non esiste un account'),
    ('app.html', 'Le risposte restano in questo browser'),
    ('app.html', "Non c'e' un server"),
    ('privacy.html', 'restano nel tuo browser'),
    ('privacy.html', 'non esiste un server che li riceva'),
    ('privacy.html', 'Nessun dato personale viene trattato'),
]
# (file, frase, quante volte almeno): «Come funziona» ha due copie (§11.2).
# «Tutte le attività sono disponibili. Senza account non conserviamo risposte o
# preferenze.» non si pretende piu' dal 24 ottobre 2026: tolto l'avviso dalla Home,
# la Home direbbe due volte che senza account non resta niente (D-08), e la frase
# esce con il giro 1 delle regole di disegno (decisione F del §11 di
# docs/regole-disegno-progetto.md).
FRASI_NUOVE = [
    ('index.html', 'Prova quiz e carteggio senza account; crea un account per salvare i progressi.', 1),
    ('app.html', 'Prova quiz e carteggio senza account; crea un account per salvare i progressi.', 1),
    ('index.html', 'Prova senza account', 1),
    ('index.html', 'Nessuna newsletter e nessun cookie di tracciamento.', 1),
    ('app.html', 'Non serve un account per provare.', 2),
    ('privacy.html', 'privacy@rottagiusta.it', 1),
]


def difetti_dei_testi(testi):
    """I difetti dei testi di site/ nella versione con gli account: [(file, che cosa)]."""
    difetti = []
    for f, frase in FRASI_FALSE:
        if frase in testi[f]:
            difetti.append((f, 'dice ancora «%s»' % frase))
    for f, frase, n in FRASI_NUOVE:
        if testi[f].count(frase) < n:
            difetti.append((f, 'non dice «%s»%s' % (frase, ' in %d copie' % n if n > 1 else '')))
    return difetti


def test_client_testi():
    """R-ACC-57 (C-18): i testi pubblici sono quelli della versione con gli account.

    La Home e l'app sono un documento solo: le frasi chieste alle due pagine di
    prima del ridisegno si cercano tutte nel canonico, e la porta `app.html` non
    deve dire niente che gli account rendono falso. Fino a P-89 c'era anche la
    pagina di prima, con le frasi cercate in index.html e app.html."""
    testi = {'index.html': pagina(), 'app.html': pagina(), 'privacy.html': leggi('privacy.html')}
    porta = leggi('app.html')
    false_nella_porta = [frase for f, frase in FRASI_FALSE if f == 'app.html' and frase in porta]
    check('client C-18: la porta app.html non dice niente che gli account rendono falso', not false_nella_porta, '; '.join(false_nella_porta))
    difetti = difetti_dei_testi(testi)
    check('client C-18: i testi di site/ sono quelli della versione con gli account', not difetti,
          '; '.join('%s %s' % d for d in difetti[:4]))
    # Provato al contrario, sui testi veri: ogni frase falsa rimessa in una
    # pagina si vede, e ogni frase nuova tolta anche. Cosi' il verde non e' a
    # copertura zero.
    for f, frase in FRASI_FALSE:
        d = difetti_dei_testi({**testi, f: testi[f] + '\n' + frase})
        check('C-18 provato al contrario: «%s» rimessa in %s si vede' % (frase, f), any(frase in x[1] for x in d), 'passata verde')
    for f, frase, _ in FRASI_NUOVE:
        d = difetti_dei_testi({**testi, f: testi[f].replace(frase, '')})
        check('C-18 provato al contrario: «%s» tolta da %s si vede' % (frase[:40], f), any(frase in x[1] for x in d), 'passata verde')


def test_client_provato_al_contrario():
    _, out, applicate = banco_client()
    v = out.get('riferimento', [])
    rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in v if not x['ok']]
    check('la pagina di riferimento del client passa il banco del browser', not rossi, '; '.join(rossi[:3]))
    for g in GRUPPI_CLIENT + SCELTE_CLIENT + PARTI_RACCOLTE + PARTI_BOZZA + PARTI_CONTI + PARTI_PROVA + PARTI_C26 + PARTI_C27 + PARTI_C28_RIF + PARTI_C29_RIF + PARTI_C30_RIF:
        n = sum(1 for x in v if x['gruppo'] == g)
        check('il banco del browser ha eseguito %s sulla pagina di riferimento' % g,
              n >= VERIFICHE_CLIENT[g], 'troppo poche verifiche: il giro non e\' arrivato in fondo (%d su %d)' % (n, VERIFICHE_CLIENT[g]))
    for cosa, gruppi, _ in VARIANTI_CLIENT:
        check('variante del client «%s»: si applica alla pagina di riferimento' % cosa, applicate.get('variante: ' + cosa),
              'il testo da sostituire non c\'e\' piu\': la variante non proverebbe niente')
        vv = out.get('variante: ' + cosa, [])
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vv if not x['ok']]
        check('variante del client «%s»: il banco resta verde' % cosa, bool(vv) and not rossi,
              '; '.join(rossi[:3]) or 'nessuna verifica eseguita')
    for cosa, gruppi, _ in VARIANTI_TRAGITTI:
        check('variante dei tragitti «%s»: si applica alla pagina di riferimento' % cosa,
              applicate.get('variante dei tragitti: ' + cosa),
              'il testo da sostituire non c\'e\' piu\': la variante non proverebbe niente')
        vv = out.get('variante dei tragitti: ' + cosa, [])
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vv if not x['ok']]
        check('variante dei tragitti «%s»: il banco resta verde' % cosa, bool(vv) and not rossi,
              '; '.join(rossi[:3]) or 'nessuna verifica eseguita')
    for cosa, gruppi, _, atteso in ROTTURE_CLIENT + ROTTURE_CONTI + ROTTURE_PROVA + ROTTURE_C26 + ROTTURE_C27 + ROTTURE_C28 + ROTTURE_C28_APP + ROTTURE_C29 + ROTTURE_C29_APP + ROTTURE_C30 + ROTTURE_C30_APP:
        check('rottura del client «%s»: si applica alla pagina di riferimento' % cosa if (cosa, gruppi, _, atteso) not in ROTTURE_C28_APP + ROTTURE_C29_APP + ROTTURE_C30_APP
              else 'rottura del client «%s»: si applica alla pagina vera' % cosa, applicate.get(cosa),
              'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
        vr = out.get('rottura: ' + cosa)
        if vr is None:
            continue
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura del client «%s»: il banco diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura del client «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(rossi[:3]))


# --- 5-quater. I tragitti del ridisegno, in Chrome (P-82) -------------------------------
#
# Il punto E del §10.1 di docs/ridisegno-progetto.md: il gruppo N-01 del banco
# del client guida in Chrome la pagina nel regime del ridisegno e guarda quello
# che il banco sotto Node non vede — il documento che resta lo stesso, la
# cronologia, gli indirizzi, lo storage, i tre posti dell'invito, la
# registrazione, i cinque stati in schermata, i gesti, la ricerca, le scelte —,
# e i 108 tragitti del §9, uno per stato e compito. La pagina di riferimento
# del client, tests/pagina-client-porte.html (fino a P-118
# tests/pagina-client-ridisegno.html), passa tutti i gruppi del client e il
# gruppo dei tragitti, e ciascuna delle sue rotture fa fallire la parte che la
# riguarda nominando il difetto. Il gruppo gira anche sulla pagina vera; su una
# pagina che non e' nel menu nuovo e' rosso, con il regime letto.
# La pagina di riferimento del client e la sua porta (P-118): una sola, quella
# del menu nuovo. I nomi di prima restano per i controlli che li leggono.
RIFERIMENTO_CLIENT_PORTE = RIFERIMENTO_CLIENT
PORTA_PORTE = PORTA_RIFERIMENTO
# La pagina di riferimento del banco della navigazione (P-80, P-113): le due
# dichiarazioni e i raccordi, senza grafo, senza sezioni vere. Il regime letto e'
# quello del menu nuovo, e il gruppo deve essere rosso dal primo passo. Fino a
# P-118 era tests/pagina-ridisegno.html, nel regime del ridisegno.
SENZA_GRAFO = RADICE / 'tests' / 'pagina-porte.html'
PARTI_NAV = ['N-01:documento', 'N-01:cronologia', 'N-01:indirizzi', 'N-01:storage', 'N-01:invito', 'N-01:registrazione',
             'N-01:stati', 'N-01:gesti', 'N-01:ricerca', 'N-01:scelte', 'N-01:tragitti-H0', 'N-01:tragitti-H1', 'N-01:tragitti-HA']
VERIFICHE_NAV = {'N-01:documento': 16, 'N-01:cronologia': 12, 'N-01:indirizzi': 24, 'N-01:storage': 7, 'N-01:invito': 11,
                 'N-01:registrazione': 9, 'N-01:stati': 8, 'N-01:gesti': 15, 'N-01:ricerca': 11, 'N-01:scelte': 11,
                 'N-01:tragitti-H0': 24, 'N-01:tragitti-H1': 24, 'N-01:tragitti-HA': 24}
# Le parti del tragitto che i controlli dei requisiti nominano uno per uno.
PARTE_STATI = 'N-01:stati'
PARTE_INVITO = 'N-01:invito'
PARTI_SCELTE = ['N-01:scelte', 'N-01:registrazione']

# Rotture dei tragitti sulla pagina di riferimento del client: (che cosa, parti
# da eseguire, sostituzioni, parola che il rosso deve contenere). Ognuna e' un
# modo in cui la navigazione puo' sembrare a posto e non esserlo: il punto E del
# §10.1 del progetto del ridisegno e «Che cosa resta a P-82» del §6.2 della
# specifica. Fino a P-118 stavano sulla pagina di riferimento del ridisegno: ora
# sulla pagina «porte», 25 com'erano, due riscritte («l'alias «cart» porta ad
# Allenati», «un quarto posto dell'invito») e una tolta, «Simula il quiz base»
# che porta a Esame, che nel menu nuovo e' il contratto.
_ALTRO_TEMA = "apriPreparazione({ modo: 'argomento', temi: ['METEOROLOGIA'] }); iniziaPreparazione(); return; } if (false) {"
ROTTURE_NAV = [
    ('i link interni ricaricano il documento', ['N-01:documento'],
     [("if (!a || e.defaultPrevented || e.button !== 0", "if (!a || true || e.button !== 0")],
     'documento'),
    ('i testi legali si aprono fuori dal documento', ['N-01:documento'],
     [("if (LEGALI[u.pathname]) { e.preventDefault(); return apriLegale(u.pathname + u.hash, a); }", 'if (LEGALI[u.pathname]) return;')],
     'privacy'),
    ('il timer della prova riparte sopra un testo legale', ['N-01:documento'],
     [('function apriLegale(href, da) {', 'function apriLegale(href, da) {\n  if (S.run && S.run.scadenza) S.run.scadenza = Date.now() + 30 * 60000;')],
     'timer'),
    ('Chiudi non rende il fuoco alla porta', ['N-01:cronologia'],
     [('    if (v.fuoco && v.fuoco.isConnected) v.fuoco.focus({ preventScroll: true });\n', '')],
     'fuoco'),
    ('Avanti su un tentativo concluso apre una prova nuova', ['N-01:cronologia'],
     [("if (S.ultima && S.ultima.id === v.attivita && $('r-fine').innerHTML) {",
       "if (S.ultima && S.ultima.id === v.attivita && $('r-fine').innerHTML) { " + _ALTRO_TEMA)],
     'Avanti'),
    ('un indirizzo di sezione che il server non serve', ['N-01:storage'],
     [("const canon = sezione === 'home' && pezzi.length === 1 ? '/' : '/?' + pezzi.map(([k, v]) => k + '=' + encodeURIComponent(v)).join('&');",
       "const canon = sezione === 'home' && pezzi.length === 1 ? '/' : sezione === 'allenati' && evento !== 'carica' ? '/allenati' : '/?' + pezzi.map(([k, v]) => k + '=' + encodeURIComponent(v)).join('&');")],
     'indirizzo'),
    ('l\'alias «cart» porta ad Allenati', ['N-01:indirizzi'],
     [("  cart: { sezione: 'carteggio' },", "  cart: { sezione: 'allenati' },")],
     'cart'),
    ('il gettone di un link resta nell\'indirizzo', ['N-01:indirizzi'],
     [("history.replaceState({ nav: id }, '', d.effetto === 'indisponibile' && d.motivo !== 'attivita non disponibile' ? '/' : d.url);",
       "history.replaceState({ nav: id }, '', (d.effetto === 'indisponibile' && d.motivo !== 'attivita non disponibile' ? '/' : d.url) + location.hash);")],
     'gettone'),
    ('la voce della cronologia porta i dati della tappa', ['N-01:storage'],
     [("history.pushState({ nav: id }, '', url);", "history.pushState({ nav: id, voce: { ...voce, fuoco: null } }, '', url);")],
     'history.state'),
    ('la data d\'esame finisce in sessionStorage', ['N-01:storage'],
     # Da P-128 le scelte senza account si salvano da Esame (salvaScelteEsame()).
     [("$('esame-scelte-esito').textContent = 'Scelte applicate a questa pagina';", "$('esame-scelte-esito').textContent = 'Scelte applicate a questa pagina'; sessionStorage.setItem('rg.esame', $('esame-data').value);")],
     'storage'),
    ('senza account «Scelte salvate»', ['N-01:storage'],
     [("$('esame-scelte-esito').textContent = 'Scelte applicate a questa pagina';", "$('esame-scelte-esito').textContent = 'Scelte salvate';")],
     'applicate'),
    ('un quarto posto dell\'invito: le Statistiche senza account', ['N-01:invito'],
     [('<button data-v="allenati">Vai ad Allenati</button>', '<p>Conserva le risposte.</p><button data-v="allenati">Vai ad Allenati</button>')],
     'quarto'),
    ('l\'invito nella revisione', ['N-01:invito'],
     [("$('rv-body').innerHTML = `<h1>Rivedi le risposte</h1>` + (u.titolo", "$('rv-body').innerHTML = `<h1>Rivedi le risposte</h1><p>Vuoi conservare le attività di questa pagina?</p>` + (u.titolo")],
     'revisione'),
    ('la rinuncia nella Home non tiene la memoria', ['N-01:invito'],
     [("if (t.dataset.invito === 'rinuncia') { S.rinunciaHome = S.righe.length; dipingiHome(); return true; }",
       "if (t.dataset.invito === 'rinuncia') { $('invito-home').hidden = true; return true; }")],
     'rinuncia'),
    ('il risultato di una simulazione promette quello che e\' di P-76', ['N-01:invito'],
     [('<p>Conserva questa prova e ritrovala quando torni.</p>', '<p>Conserva questa prova e ritrovala quando torni. Da queste risposte possiamo proporti da dove iniziare.</p>')],
     'P-76'),
    ('la registrazione porta nell\'account solo l\'ultima riga', ['N-01:registrazione'],
     [("  S.onboarding = true;\n  await trasferisci(S.righe.splice(0));", "  S.onboarding = true;\n  await trasferisci(S.righe.splice(0).slice(-1));")],
     'uid'),
    ('«da confermare» e «recuperati» scambiati', ['N-01:stati'],
     [("['incerto', 'da confermare'], ['sistemato', 'recuperati']", "['incerto', 'recuperati'], ['sistemato', 'da confermare']")],
     'Q-STATI'),
    ('applica() senza l\'istante della riga', ['N-01:stati'],
     [('E.applica(S.prog, it.id, giusta, riga.ms, riga.ts.slice(0, 10), riga.ts);', 'E.applica(S.prog, it.id, giusta, riga.ms, riga.ts.slice(0, 10));')],
     '12 ore'),
    ('«Svista» scritto come «Non lo sapevo»', ['N-01:gesti'],
     [("const riga = { _t: 'g', uid: uid(), attempt_uid: auid, tag, ts: E.isoLocale() };",
       "const riga = { _t: 'g', uid: uid(), attempt_uid: auid, tag: 'N', ts: E.isoLocale() };")],
     'Svista'),
    ('un tag di prima riconvertito', ['N-01:gesti'],
     [("L: 'Classificazione precedente: Letto male'", "L: 'Svista'")],
     'precedente'),
    ('il permesso del gesto ignora il server', ['N-01:gesti'],
     [("const fonteGesto = () => (S.conto ? { accesso: 'account', io: S.io } : { accesso: 'anonimo', tipiRiga: E.TIPI_RIGA });",
       "const fonteGesto = () => ({ accesso: 'anonimo', tipiRiga: E.TIPI_RIGA });")],
     'server'),
    ('la ricerca perde un numero ripetuto', ['N-01:ricerca'],
     [('${r.esatti.map(riga).join(\'\')}', '${r.esatti.slice(0, 1).map(riga).join(\'\')}')],
     'ripetuto'),
    ('un oscurato trovato senza l\'avviso', ['N-01:ricerca'],
     [("${osc.has(it.id) ? ' <span>Oscurato: all\\'esame non esce. Puoi esercitarlo qui</span>' : ''}", '')],
     'oscurato'),
    ('«Scelte salvate» senza rileggere i valori', ['N-01:scelte'],
     [('const riletti = campiProfilo() && r.corpo.abilitazione === scelte.abilitazione && r.corpo.conseguimento === scelte.conseguimento;',
       'const riletti = campiProfilo();')],
     'rilegge'),
    ('il modulo promette la conservazione senza campi_profilo', ['N-01:scelte'],
     [("${conto ? (campiProfilo() ? 'Le scelte vengono conservate", "${conto ? (true ? 'Le scelte vengono conservate")],
     'campi_profilo'),
    # Le scelte mandate lo stesso a un server che le ha spente (P-88), con il testo
    # giusto: il server risponde 422 e il database resta vuoto, quindi la prende
    # solo la richiesta guardata. Con il server di prima imitato togliendo
    # campi_profilo, e le scelte accese dietro, il database l'avrebbe detto.
    ('le scelte mandate a un server che non le raccoglie', ['N-01:scelte'],
     [('  if (campiProfilo()) Object.assign(corpo, scelte);',
       "  if (campiProfilo()) Object.assign(corpo, scelte); else api('PUT', '/v1/profilo', scelte).catch(() => {});")],
     'non le raccoglie'),
    # «Simula il quiz base» porta a Esame invece della preparazione: e' uscita con
    # il ridisegno (P-118). Nel menu nuovo Esame E' la preparazione (porte-progetto
    # §6.1, R-ESAME-01), e la rottura diventerebbe il contratto.
    ('il ritorno della carta porta alla Home', ['N-01:tragitti-H0'],
     [("if (t.dataset.cfine === 'ritorno') { const o = S.cartUltima && S.cartUltima.P.origineNav; chiudiCart(); if (!tornaA(o)) vai('/'); return true; }",
       "if (t.dataset.cfine === 'ritorno') { chiudiCart(); vai('/'); return true; }")],
     'ritorno riporta'),
]


def prove_tragitti(applicate):
    """Le prove del gruppo dei tragitti per il banco del client: le rotture della
    pagina di riferimento, le sue varianti che devono restare verdi, e la pagina
    con le due dichiarazioni e senza il grafo. Tutte servite su `/`, con la porta
    di riferimento su `/app`. La pagina di riferimento stessa, con tutti i gruppi
    del client e i tragitti, la mette banco_client(). Fino a P-118 si chiamava
    prove_ridisegno(), e le rotture stavano sulla pagina di riferimento del
    ridisegno."""
    rif = RIFERIMENTO_CLIENT.read_text(encoding='utf-8')
    porta = PORTA_RIFERIMENTO.read_text(encoding='utf-8')
    base = {'ingresso': '/', 'regime': 'porte', 'sito': {'/app': porta}, 'scala': SCALA_CSS, 'eccezioniScala': ECCEZIONI_SCALA}
    out = []
    for cosa, parti, sostituzioni, _ in ROTTURE_NAV:
        rotta, ok = rif, True
        for vecchio, nuovo in sostituzioni:
            ok = ok and vecchio in rotta
            rotta = rotta.replace(vecchio, nuovo, 1)
        applicate['tragitti: ' + cosa] = ok
        if ok and rotta != rif:
            out.append({**base, 'nome': 'rottura dei tragitti: ' + cosa, 'pagina': rotta, 'gruppi': parti})
    for cosa, parti, sostituzioni in VARIANTI_TRAGITTI:
        variante, ok = rif, True
        for vecchio, nuovo in sostituzioni:
            ok = ok and vecchio in variante
            variante = variante.replace(vecchio, nuovo, 1)
        applicate['variante dei tragitti: ' + cosa] = ok
        if ok:
            out.append({**base, 'nome': 'variante dei tragitti: ' + cosa, 'pagina': variante, 'gruppi': parti})
    out.append({**base, 'nome': 'senza grafo', 'pagina': SENZA_GRAFO.read_text(encoding='utf-8'), 'gruppi': ['N-01:documento']})
    return out


def registra_nav(nome_prova, parti, etichetta):
    """Le verifiche di alcune parti di N-01 su una prova, una per una, e il conto."""
    _, out, _ = banco_client()
    v = out.get(nome_prova, [])
    for x in v:
        if x['gruppo'] == 'banco':
            check('%s banco: %s' % (etichetta, x['nome']), x['ok'], x.get('extra', ''))
    for g in parti:
        vs = [x for x in v if x['gruppo'] == g]
        # Sulla pagina vera i compiti delle due porte si dichiarano (P-117, «N-01:tragitti-*»).
        esiti = (esame_dichiarati(g, vs) if nome_prova == 'app'
                 else [(x['nome'], x['ok'], x.get('extra', '')) for x in vs])
        for nome, ok, extra in esiti:
            check('%s %s: %s' % (etichetta, g, nome), ok, extra)
    for g in parti:
        n = sum(1 for x in v if x['gruppo'] == g)
        check('%s %s: il giro e\' arrivato in fondo' % (etichetta, g), n >= VERIFICHE_NAV[g],
              'troppo poche verifiche (%d su %d): il banco non l\'ha eseguito per intero' % (n, VERIFICHE_NAV[g]))


def nav_sulla_pagina(parti, cosa):
    """Le parti sulla pagina vera, con il conto. Fino a P-89, sulla pagina di
    prima del ridisegno si diceva che non si applicavano; da qui una pagina
    che non e' nel ridisegno le ha rosse, con il regime letto (client_account.mjs, N-01)."""
    registra_nav('app', parti, 'tragitti, pagina vera')


def test_ridisegno_tragitti():
    """R-NAV-08: i tragitti in un browser vero, con le misure del punto E del
    §10.1 del ridisegno e del §7.6 del progetto delle porte, sulla pagina di
    riferimento — con tutti i gruppi del client, C-19 e le attivita' di C-01
    comprese — e sulla pagina vera."""
    _, out, _ = banco_client()
    v = out.get('riferimento', [])
    vecchi = [x for x in v if not x['gruppo'].startswith('N-01')]
    rossi = [x['gruppo'] + ' ' + x['nome'] + ' — ' + x.get('extra', '') for x in vecchi if not x['ok']]
    check('tragitti: la pagina di riferimento passa tutti i gruppi del client', bool(vecchi) and not rossi, '; '.join(rossi[:3]))
    for g in GRUPPI_CLIENT + SCELTE_CLIENT + PARTI_RACCOLTE + PARTI_BOZZA + PARTI_CONTI + PARTI_PROVA + PARTI_C26 + list(VERIFICHE_RIFINITURA):
        n = sum(1 for x in v if x['gruppo'] == g)
        check('tragitti: il banco del client ha eseguito %s per intero' % g,
              n >= {**VERIFICHE_CLIENT, **VERIFICHE_RIFINITURA}[g],
              'troppo poche verifiche (%d)' % n)
    for a in ATTIVITA_CLIENT:
        fatte = [x for x in v if x['gruppo'] == 'C-01' and x['nome'].startswith(a)]
        check('tragitti: l\'attivita\' «%s» arriva al suo punto d\'arrivo' % a.rstrip(': '), bool(fatte) and all(x['ok'] for x in fatte),
              'nessuna verifica' if not fatte else '; '.join(x['nome'] for x in fatte if not x['ok']))
    # Gli stati, l'invito e le scelte li registrano i controlli dei loro requisiti.
    parti = [p for p in PARTI_NAV if p not in [PARTE_STATI, PARTE_INVITO] + PARTI_SCELTE]
    registra_nav('riferimento', parti, 'tragitti, riferimento')
    nav_sulla_pagina(parti, 'tragitti')


def test_ridisegno_stati_in_schermata():
    """R-STATI-06: le parole di Q-STATI nell'ordine dei cinque stati del motore,
    i numeri di contaStati(), la somma, la legenda, e la seconda giusta a 12 ore
    che sposta il quesito senza ricarica (N-01:stati)."""
    registra_nav('riferimento', [PARTE_STATI], 'stati, riferimento')
    nav_sulla_pagina([PARTE_STATI], 'i cinque stati in schermata')


def test_ridisegno_tragitti_provati_al_contrario():
    """R-NAV-14: il gruppo dei tragitti si prova contro se' stesso. Ogni rottura
    della pagina di riferimento si applica, fa diventare rossa la parte che la
    riguarda e nomina il difetto; la pagina con le due dichiarazioni e senza il
    grafo e' rossa."""
    _, out, applicate = banco_client()
    for cosa, parti, _, atteso in ROTTURE_NAV:
        check('rottura dei tragitti «%s»: si applica alla pagina di riferimento' % cosa, applicate.get('tragitti: ' + cosa),
              'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
        vr = out.get('rottura dei tragitti: ' + cosa)
        if vr is None:
            continue
        rossi = [x['gruppo'] + ' ' + x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura dei tragitti «%s»: il banco diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura dei tragitti «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(r[:200] for r in rossi[:3]))
    sg = out.get('senza grafo', [])
    check('tragitti: la pagina con le due dichiarazioni e senza il grafo e\' nel regime del menu nuovo',
          regime_della_pagina(SENZA_GRAFO.read_text(encoding='utf-8'))[0] == 'porte')
    check('tragitti: e il gruppo dei tragitti e\' rosso dal primo passo', any(not x['ok'] and 'senza il grafo' in x.get('extra', '') for x in sg),
          '; '.join(x['nome'] for x in sg if not x['ok'])[:300] or 'nessun rosso')


# --- 5-ter. «com'è andata» e la riga d'avvio (P-74) --------------------------------------
#
# docs/esito-esame-progetto.md §10.1, A-3: i controlli della pagina per l'esito
# dell'esame (R-ESITO-02…04) e per la riga d'avvio delle simulazioni
# (R-PREV-05…07, 09, 10). Li esegue il banco del client, gruppi E-01 e P-01 in
# tests/client_account.mjs, con il server vero; il contratto — il raccordo, gli
# agganci, le parti — e' scritto in quel §10.1 prima del banco.
#
# **Due regimi, con il meccanismo delle aree 2–5 e la lezione di P-51.** Il
# regime della pagina vera **si legge** dal suo testo, non si fissa qui: il
# raccordo dell'esito sono `domandaEsito` e `salvaEsito`, quello dell'avvio
# `avvioProva` e `daInviare`, funzioni di primo livello. Con il raccordo il
# gruppo gira per intero; senza, gira la parte `spento`, che pretende che la
# pagina non chiami /v1/esito, non mostri il riquadro e non scriva righe
# `_t: 'a'`; con una coppia a meta' e' rosso. I due regimi sono indipendenti,
# perche' B-1 e B-2 possono arrivare in due merge. La pagina di riferimento ha
# il raccordo. **Il regime senza raccordo ha una scadenza: la merge di P-75**.
RACCORDI = {'esito': ['domandaEsito', 'salvaEsito'], 'avvio': ['avvioProva', 'daInviare']}
PARTI_ESITO = ['E-01:senza', 'E-01:quando', 'E-01:prima', 'E-01:salvato']
PARTI_AVVIO = ['P-01:avvio', 'P-01:senza', 'P-01:visto', 'P-01:conti', 'P-01:prima', 'P-01:errore']
# Quante verifiche fa ogni parte arrivando in fondo, sulla pagina di riferimento;
# le parti `spento` sulla pagina vera di oggi, che non ha il raccordo.
VERIFICHE_RACCORDO = {'E-01:senza': 5, 'E-01:quando': 12, 'E-01:prima': 4, 'E-01:salvato': 10, 'E-01:spento': 4,
                      'P-01:avvio': 12, 'P-01:senza': 5, 'P-01:visto': 6, 'P-01:conti': 9, 'P-01:prima': 5,
                      'P-01:errore': 3, 'P-01:spento': 4}


def regime_raccordo(testo, chi):
    """'raccordo', 'spento' o 'a metà': quante funzioni del raccordo `chi` la
    pagina dichiara al primo livello, fuori dai commenti."""
    t = senza_commenti(testo)
    dichiarate = [n for n in RACCORDI[chi] if re.search(r'^(?:async\s+)?function\s+%s\s*\(' % n, t, re.M)]
    return 'raccordo' if len(dichiarate) == len(RACCORDI[chi]) else 'spento' if not dichiarate else 'a metà'


def regimi_di(testo):
    return {chi: regime_raccordo(testo, chi) for chi in RACCORDI}


def gruppi_raccordo(testo):
    """Le parti di E-01 e P-01 da eseguire su una pagina: tutte con il raccordo,
    il gruppo intero — che allora gira la parte `spento` — senza, o a meta'."""
    r = regimi_di(testo)
    return ((PARTI_ESITO if r['esito'] == 'raccordo' else ['E-01'])
            + (PARTI_AVVIO if r['avvio'] == 'raccordo' else ['P-01']))


def registra_raccordo(chi, *parti):
    """Le verifiche di una o piu' parti sulla pagina vera, con il loro conto. Nel
    regime senza raccordo, al loro posto quelle di `spento`, che tengono lo
    stesso requisito con l'unica cosa che la pagina di oggi puo' dire: che non
    fa niente di tutto questo."""
    _, out, _ = banco_client()
    v = out.get('app', [])
    gruppo = 'E-01' if chi == 'esito' else 'P-01'
    r = regime_raccordo(pagina(), chi)
    check('%s: la pagina vera dichiara il raccordo %s per intero, o niente' % (gruppo, ' e '.join(RACCORDI[chi])), r != 'a metà',
          'site/%s ne dichiara una parte sola: le due funzioni vanno insieme (esito-esame-progetto §10.1)' % nome_canonico())
    if r == 'a metà':
        return
    for x in v:
        if x['gruppo'] == 'banco':
            check('client banco: %s' % x['nome'], x['ok'], x.get('extra', ''))
    for p in (parti if r == 'raccordo' else ['%s:spento' % gruppo]):
        vp = [x for x in v if x['gruppo'] == p]
        for x in vp:
            check('client %s: %s' % (p, x['nome']), x['ok'], x.get('extra', ''))
        check('client %s: il giro sulla pagina vera e\' arrivato in fondo' % p, len(vp) >= VERIFICHE_RACCORDO[p],
              'troppo poche verifiche (%d su %d): il banco non l\'ha eseguito per intero' % (len(vp), VERIFICHE_RACCORDO[p]))


def test_esito_senza_account():
    """R-ESITO-02: senza account non c'e' la domanda «com'e' andata», non c'e'
    «Il tuo esame», e nessuna richiesta va a /v1/esito (E-01:senza)."""
    registra_raccordo('esito', 'E-01:senza')


def test_esito_quando():
    """R-ESITO-03: il riquadro compare solo con la data d'esame passata da al
    piu' 90 giorni e senza esiti da trenta giorni prima in poi, nel Percorso e
    in nessun altro posto; e mai se GET /v1/io non porta `esiti`
    (E-01:quando, E-01:prima)."""
    registra_raccordo('esito', 'E-01:quando', 'E-01:prima')


def test_esito_salvato():
    """R-ESITO-04: «Salvato» solo dopo il 200, e l'elenco che la pagina mostra
    e' quello della risposta, non quello mandato (E-01:salvato)."""
    registra_raccordo('esito', 'E-01:salvato')


def test_avvio_registrato():
    """R-PREV-05: con l'account, a Inizia di ogni simulazione completa e di ogni
    fase di «Base e vela», una riga d'avvio prima della prima risposta, con un
    uid che una seconda scrittura non duplica; senza account nessuna, nemmeno
    portata nell'account alla registrazione (P-01:avvio, P-01:senza)."""
    registra_raccordo('avvio', 'P-01:avvio', 'P-01:senza')


def test_avvio_non_si_vede():
    """R-PREV-06: la previsione non si vede — preparazione, runner e riepilogo
    di una simulazione uguali con e senza riga d'avvio (P-01:visto)."""
    registra_raccordo('avvio', 'P-01:visto')


def test_avvio_non_e_una_risposta():
    """R-PREV-07: i conteggi che la pagina chiama «risposte» non contano le
    righe d'avvio, e l'uscita con un avvio in coda si blocca senza dire «N
    risposte» (P-01:conti)."""
    registra_raccordo('avvio', 'P-01:conti')


def test_avvio_server_di_prima():
    """R-PREV-09: con un server che non dichiara 'a' in `tipi_riga` la pagina
    non scrive righe d'avvio, e l'uscita non si blocca (P-01:prima)."""
    registra_raccordo('avvio', 'P-01:prima')


def test_avvio_con_un_errore():
    """R-PREV-10: un metodo che lancia non ferma la prova — la riga d'avvio c'e',
    con `errore` (P-01:errore)."""
    registra_raccordo('avvio', 'P-01:errore')


def test_raccordo_riconosciuto():
    """Il regime si legge dalla pagina, come vuole la lezione di P-51; provato
    al contrario senza browser sulla pagina di riferimento: con le due funzioni
    di una coppia e' il raccordo, con nessuna e' spento, con una sola e' a
    meta', e una funzione in un commento non conta."""
    rif = RIFERIMENTO_CLIENT.read_text(encoding='utf-8')
    for chi, (a, b) in RACCORDI.items():
        check('raccordo %s: la pagina di riferimento lo dichiara' % chi, regime_raccordo(rif, chi) == 'raccordo')
        senza = rif
        for n in (a, b):
            senza = re.sub(r'^(async\s+)?function %s\(' % n, r'\1function %sAltrove(' % n, senza, flags=re.M)
        check('raccordo %s provato al contrario: senza le due funzioni la pagina e\' spenta' % chi,
              regime_raccordo(senza, chi) == 'spento')
        meta = re.sub(r'^(async\s+)?function %s\(' % b, r'\1function %sAltrove(' % b, rif, flags=re.M)
        check('raccordo %s provato al contrario: con una sola delle due e\' a meta\'' % chi, regime_raccordo(meta, chi) == 'a metà')
        commento = re.sub(r'^((?:async\s+)?function (?:%s|%s)\()' % (a, b), r'// \1', rif, flags=re.M)
        check('raccordo %s provato al contrario: in un commento non conta' % chi, regime_raccordo(commento, chi) == 'spento')
    # La pagina vera: il regime che dice, scritto nel nome della verifica, cosi'
    # che il giorno della merge di P-75 il cambio si veda nell'uscita della suite.
    app = pagina()
    for chi in RACCORDI:
        r = regime_raccordo(app, chi)
        check('raccordo %s: la pagina vera e\' nel regime «%s»' % (chi, r), r in ('raccordo', 'spento'),
              'una coppia a meta\' (esito-esame-progetto §10.1)')


def test_raccordo_provato_al_contrario():
    """E-01 e P-01 contro se stessi: la pagina di riferimento li passa per
    intero, ogni rottura e' rossa per il suo motivo — anche quelle che tolgono
    il raccordo e lasciano la funzione, che il regime spento deve prendere."""
    _, out, applicate = banco_client()
    rif = out.get('riferimento', [])
    for p in PARTI_ESITO + PARTI_AVVIO:
        vp = [x for x in rif if x['gruppo'] == p]
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vp if not x['ok']]
        check('raccordo %s: la pagina di riferimento la passa' % p, not rossi, '; '.join(rossi[:3]))
        check('raccordo %s: il giro sulla pagina di riferimento e\' arrivato in fondo' % p, len(vp) >= VERIFICHE_RACCORDO[p],
              'troppo poche verifiche (%d su %d)' % (len(vp), VERIFICHE_RACCORDO[p]))
    for cosa, gruppi, _, atteso in ROTTURE_RACCORDO:
        check('rottura del raccordo «%s»: si applica alla pagina di riferimento' % cosa, applicate.get(cosa),
              'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
        vr = out.get('rottura: ' + cosa)
        if vr is None:
            continue
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura del raccordo «%s»: il banco diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura del raccordo «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(rossi[:3]))


# Le rotture della pagina di riferimento per E-01 e P-01: (che cosa, parti da
# eseguire, sostituzioni, parola che il rosso deve contenere). Le prime sono
# quelle che il §10.1 del progetto elenca; le ultime tolgono il raccordo e
# lasciano la funzione, o ne tolgono meta'.
_RIQUADRO_SI = "  if (!io || !Array.isArray(io.esiti) || !io.data_esame) return null;\n  const d = io.data_esame;"
_AVVIO_SI = "      if (riga) await archivia(riga);"
_SCRITTA = "  if (!io || !Array.isArray(io.tipi_riga) || !io.tipi_riga.includes('a')) return null;"
ROTTURE_RACCORDO = [
    # E-01, R-ESITO-02…04
    ('il riquadro senza data d\'esame', ['E-01:quando'],
     [(_RIQUADRO_SI, "  if (!io || !Array.isArray(io.esiti)) return null;\n  const d = io.data_esame || oggi;")],
     'senza data d\'esame'),
    ('il riquadro dopo 90 giorni', ['E-01:quando'],
     [('oggi > E.addGiorni(d, 90)', 'oggi > E.addGiorni(d, 365)')], '91 giorni'),
    ('il riquadro con un esito gia\' detto', ['E-01:quando'],
     [('  if (io.esiti.some((x) => x.giorno >= da)) return null;\n', '')], 'trenta giorni prima'),
    ('il riquadro in un riepilogo', ['E-01:quando'],
     [("${M ? '<p>Le domande non affrontate non sono conteggiate come errori.</p>' : ''}\n      ${uscite}${conservazione}${invito}<p>Puoi concludere qui.</p>`;", "${M ? '<p>Le domande non affrontate non sono conteggiate come errori.</p>' : ''}\n      ${uscite}${conservazione}${invito}${S.conto && domandaEsito(S.io, oggi()) ? `<h2>Com'è andato l'esame del ${giornoMese(domandaEsito(S.io, oggi()).giorno)}?</h2>` : ''}<p>Puoi concludere qui.</p>`;")], 'nel riepilogo'),
    ('il riquadro in una finestra modale', ['E-01:quando'],
     [('    <button data-esito="mai" data-giorno="${esc(q.giorno)}">Non chiedermelo più</button>`;\n  box.hidden = false;',
       '    <button data-esito="mai" data-giorno="${esc(q.giorno)}">Non chiedermelo più</button>`;\n  box.hidden = true; pannello(box.innerHTML);')],
     'una finestra modale'),
    ('«Salvato» prima del 200', ['E-01:salvato'],
     [("  out.textContent = 'Salvataggio in corso…';", "  out.textContent = 'Salvato.';")], 'niente «Salvato»'),
    ('l\'elenco di quello mandato, non della risposta', ['E-01:salvato'],
     [('righeEsito(r.esiti).map((x) => `<li>${esc(x)}</li>`)',
       'righeEsito(Object.entries(prove).map(([prova, p]) => ({ giorno, prova, esito: p.esito, errori: p.errori ?? null }))).map((x) => `<li>${esc(x)}</li>`)')],
     'quello della risposta del 200'),
    ('il riquadro con il server di prima', ['E-01:prima'],
     [(_RIQUADRO_SI, "  if (io && !Array.isArray(io.esiti)) io.esiti = [];\n" + _RIQUADRO_SI)], 'server di prima'),
    ('«Il tuo esame» senza account', ['E-01:senza'],
     [('<button data-account="dimenticata" data-email="${esc(email || \'\')}">Ho dimenticato la password</button>',
       '<button data-account="dimenticata" data-email="${esc(email || \'\')}">Ho dimenticato la password</button>\n    <button data-esito="profilo">Il tuo esame</button>')],
     '«Il tuo esame»'),
    ('una richiesta a /v1/esito senza account', ['E-01:senza'],
     [('  if (API) await avvioConto();', "  if (API) { fetch(API + '/v1/esito', { credentials: 'include' }).catch(() => {}); await avvioConto(); }")],
     'nessuna richiesta a /v1/esito'),
    # P-01, R-PREV-05…07, 09, 10
    ('la riga d\'avvio scritta alla consegna', ['P-01:avvio'],
     [(_AVVIO_SI, '      if (riga) S.avvioDopo = riga;'),
      ('    if (S.conto) archivia(prova); else S.righe.push(prova);',
       '    if (S.conto) { if (S.avvioDopo) archivia(S.avvioDopo); S.avvioDopo = null; archivia(prova); } else S.righe.push(prova);')],
     'prima della prima risposta'),
    ('la riga d\'avvio anche senza account', ['P-01:senza'],
     [('  if (S.conto && S.db) {\n    try {\n      const { righe } = await tx(() => null);',
       "  if (!S.conto) { const riga = avvioProva({ simUid, kind, prova, righe: S.righe, io: { tipi_riga: ['a'] } }); if (riga) S.righe.push(riga); }\n"
       '  if (S.conto && S.db) {\n    try {\n      const { righe } = await tx(() => null);')],
     'nessuna riga d\'avvio'),
    ('due righe d\'avvio con due uid', ['P-01:avvio'],
     [(_AVVIO_SI, "      if (riga) { await archivia(riga); await archivia(E.rigaAvvio({ simUid: uid(), kind, prova, ts: E.isoLocale(), motore: S.motore || '0', righe })); }")],
     'una riga d\'avvio nella copia'),
    ('la riga d\'avvio con un uid suo', ['P-01:avvio'],
     [(_AVVIO_SI, '      if (riga) await archivia({ ...riga, uid: uid() });')], '«:a»'),
    ('la riga d\'avvio con il server di prima', ['P-01:prima'],
     [(_SCRITTA, '  if (!io) return null;')], 'server di prima'),
    ('la vela senza la sua riga d\'avvio', ['P-01:avvio'],
     [('      const riga = avvioProva({ simUid, kind, prova, righe, io: S.io });',
       "      const riga = kind === 'vela' ? null : avvioProva({ simUid, kind, prova, righe, io: S.io });")], 'fase vela'),
    ('la previsione senza lo storico', ['P-01:avvio'],
     [('      const riga = avvioProva({ simUid, kind, prova, righe, io: S.io });',
       '      const riga = avvioProva({ simUid, kind, prova, righe: [], io: S.io });')], 'fra le prove'),
    ('una percentuale nel riepilogo', ['P-01:visto'],
     [('      if (riga) await archivia(riga);', "      if (riga) { await archivia(riga); S.previsto = E.PREVISIONI['regola-semplice-1'].probabilita(riga.stime['regola-semplice-1']); }"), ("${M ? '<p>Le domande senza risposta non entrano nella riprova degli errori. Puoi esercitarle scegliendo un argomento.</p>' : ''}\n      ${conservazione}${invito}<p>Puoi concludere qui.</p>`;", "${M ? '<p>Le domande senza risposta non entrano nella riprova degli errori. Puoi esercitarle scegliendo un argomento.</p>' : ''}\n      ${conservazione}${invito}${S.previsto != null ? `<p>Ti davamo il ${Math.round(S.previsto * 100)}% di superarla.</p>` : ''}<p>Puoi concludere qui.</p>`;")],
     'riepilogo di una simulazione'),
    # Una frase che cambia con la previsione, senza numeri ne' parole da previsione:
    # la prende solo il confronto con la stessa simulazione senza riga d'avvio.
    ('una frase che dipende dalla previsione nel riepilogo', ['P-01:visto'],
     [('      if (riga) await archivia(riga);', '      if (riga) { await archivia(riga); S.previsto = riga.stime; }'), ("${M ? '<p>Le domande senza risposta non entrano nella riprova degli errori. Puoi esercitarle scegliendo un argomento.</p>' : ''}\n      ${conservazione}${invito}<p>Puoi concludere qui.</p>`;", "${M ? '<p>Le domande senza risposta non entrano nella riprova degli errori. Puoi esercitarle scegliendo un argomento.</p>' : ''}\n      ${conservazione}${invito}${S.previsto ? '<p>Ci sei quasi.</p>' : ''}<p>Puoi concludere qui.</p>`;")],
     'lo stesso con e senza riga d\'avvio'),
    # E una che la prende solo la parola: la previsione detta anche senza riga
    # d'avvio, quindi uguale nei due casi, cifre a parte.
    ('la previsione detta anche senza riga d\'avvio', ['P-01:visto'],
     [("${M ? '<p>Le domande senza risposta non entrano nella riprova degli errori. Puoi esercitarle scegliendo un argomento.</p>' : ''}\n      ${conservazione}${invito}<p>Puoi concludere qui.</p>`;", "${M ? '<p>Le domande senza risposta non entrano nella riprova degli errori. Puoi esercitarle scegliendo un argomento.</p>' : ''}\n      ${conservazione}${invito}${u.sim ? `<p>Ti davamo il ${Math.round(E.PREVISIONI['regola-semplice-1'].probabilita({ superate: 0, n: 0 }) * 100)}% di superarla.</p>` : ''}<p>Puoi concludere qui.</p>`;")],
     'non dice una previsione'),
    ('«1 risposte da inviare» per una riga d\'avvio', ['P-01:conti'],
     [('    const d = daInviare(righe, coda);', '    const d = { ...daInviare(righe, coda), risposte: coda.daInviare.length };')],
     'niente «N risposte da inviare»'),
    ('Info conta la riga d\'avvio fra le risposte', ['P-01:conti'],
     [("righe.filter((r) => r._t === 'q').length} · prove avviate", "righe.filter((r) => r._t === 'q' || r._t === 'a').length} · prove avviate")],
     'prove avviate'),
    ('l\'uscita con il solo avvio in coda non si blocca', ['P-01:conti'],
     [('  const pendenti = coda.daInviare.length + Object.keys(coda.scartate).length;',
       '  const pendenti = daInviare(tutte, coda).risposte + Object.keys(coda.scartate).length;')], 'si blocca'),
    ('l\'uscita conta le righe e non le risposte', ['P-01:conti'],
     [("(d.risposte ? `${d.risposte} ${d.risposte === 1 ? 'risposta non è' : 'risposte non sono'} sul server. ` : '')",
       "(pendenti ? `${pendenti} ${pendenti === 1 ? 'risposta non è' : 'risposte non sono'} sul server. ` : '')")],
     'non dice «N risposte»'),
    ('un metodo che lancia e ferma la prova', ['P-01:errore'],
     [(_AVVIO_SI, '      if (riga && riga.errore) return guasto(new Error(riga.errore));\n' + _AVVIO_SI)], 'si apre lo stesso'),
    # Il raccordo tolto, con la funzione rimasta: il regime spento deve prenderla.
    ('il riquadro senza il raccordo', ['E-01'],
     [('function domandaEsito(io, oggi) {', 'const domandaEsito = (io, oggi) => chiediEsito(io, oggi);\nfunction chiediEsito(io, oggi) {'),
      ('async function salvaEsito(giorno, prove) {', 'const salvaEsito = (g, p) => scriviEsito(g, p);\nasync function scriviEsito(giorno, prove) {')],
     'senza il raccordo'),
    ('la riga d\'avvio senza il raccordo', ['P-01'],
     [('function avvioProva({ simUid, kind, prova, righe, io }) {', 'const avvioProva = (o) => preparaAvvio(o);\nfunction preparaAvvio({ simUid, kind, prova, righe, io }) {'),
      ('function daInviare(righe, coda) {', 'const daInviare = (r, c) => contaInCoda(r, c);\nfunction contaInCoda(righe, coda) {')],
     'senza il raccordo'),
    ('il raccordo dell\'esito a meta\'', ['E-01'],
     [('async function salvaEsito(giorno, prove) {', 'const salvaEsito = (g, p) => scriviEsito(g, p);\nasync function scriviEsito(giorno, prove) {')],
     'per intero'),
    ('il raccordo dell\'avvio a meta\'', ['P-01'],
     [('function daInviare(righe, coda) {', 'const daInviare = (r, c) => contaInCoda(r, c);\nfunction contaInCoda(righe, coda) {')],
     'per intero'),
]


# --- 5-bis. l'area 6: la rifinitura trasversale (P-45) ---------------------------------
#
# docs/area-6-progetto.md §10.1 chiede controlli nei due regimi d'accesso — la
# prova senza account e l'account — su quello che il sorgente non dice: che cosa
# la pagina dice di conservare, se un numero viene dalla sua fonte, se un guasto
# resta segnalato, dove sta il fuoco, se un avviso si vede davvero, se la pagina
# sborda, il contrasto e i bersagli. Li esegue il banco del client, nello stesso
# Chrome e con lo stesso server (gruppi T-01…T-09 in tests/client_account.mjs);
# il contratto e' nel §10.1 del progetto.
#
# **Il passaggio all'area 6** non ha un raccordo da riconoscere, come le aree
# 2–5: le garanzie valgono per la pagina di oggi come per quella di P-25.
# Quello che la pagina di oggi non rispetta ancora — misurato, e sono difetti
# veri — sta fra i «Difetti aperti dichiarati» di docs/eccezioni-interfaccia.md,
# con la parte e la verifica: la suite pretende che la verifica giri e sia
# rossa, e diventa rossa lei il giorno che il difetto e' chiuso e la riga no.
# Alla merge di P-25 la tabella non deve avere piu' righe `T-*`: e' li' che si
# esige il regime nuovo, senza un segno da cercare nella pagina.
# T-15 (il volto, giro A, P-97: docs/volto-progetto.md §6.4) gira per parte:
# T-15:stati entra in un account e parla con l'API, le altre no, e ogni rottura
# chiede la sola parte che rompe.
PARTI_T15 = ['T-15:' + p for p in ['soglia', 'costa', 'velo', 'percorso', 'fuoco', 'luci', 'movimento', 'numeri', 'stati', 'documento', 'scatti', 'carteggio', 'titoli']]
GRUPPI_RIFINITURA = ['T-01', 'T-02', 'T-03', 'T-04', 'T-05:finestra', 'T-05:arresti', 'T-06', 'T-07:prova', 'T-07:conto',
                     'T-08', 'T-09', 'T-10', 'T-11', 'T-12', 'T-13', 'T-16', 'T-17'] + PARTI_T15
# T-12 (il giro 1 delle regole di disegno) si esegue una volta, e le sue
# verifiche portano il nome della parte: e' per parte che si contano e si
# dichiarano (docs/regole-disegno-progetto.md §10.1).
PARTI_T12 = ['T-12:principale', 'T-12:primo-schermo', 'T-12:esame', 'T-12:avviso', 'T-12:scelte', 'T-12:aggancio', 'T-12:superfici']
PARTI_T13 = ['T-13:' + p for p in ['corpi','titoli','testo','spazi','pesi','distanze','righe','colori','home','superfici']]
ECCEZIONI_SCALA = [
    {'selettore':'#quizrun,#cartrun,#segrun,#rivedi', 'proprieta':'paddingTop', 'valore':x+12} for x in [70,88]
] + [{'selettore':'main', 'proprieta':'paddingBottom', 'valore':90}]
PARTI_RIFINITURA = [g for g in GRUPPI_RIFINITURA if g not in ('T-12','T-13')] + PARTI_T12 + PARTI_T13
VERIFICHE_RIFINITURA = {'T-01': 9, 'T-02': 9, 'T-03': 11, 'T-04': 6, 'T-05:finestra': 5, 'T-05:arresti': 2, 'T-06': 4,
                        'T-07:prova': 6, 'T-07:conto': 4, 'T-08': 2, 'T-09': 2, 'T-10': 6, 'T-11': 2, 'T-16': 4, 'T-17': 5,
                        'T-12:principale': 1, 'T-12:primo-schermo': 4, 'T-12:esame': 2, 'T-12:avviso': 4, 'T-12:scelte': 1,
                        'T-12:aggancio': 2, 'T-12:superfici': 16,
                        **{p: {'T-13:corpi': 2, 'T-13:spazi': 2, 'T-13:superfici': 19}.get(p, 1) for p in PARTI_T13},
                        **{p: {'T-15:movimento': 4, 'T-15:velo': 2, 'T-15:carteggio': 2}.get(p, 1) for p in PARTI_T15}}

# Rotture della pagina di riferimento per l'area 6: (che cosa, parti da
# eseguire, sostituzioni, parola che il rosso deve contenere). Ognuna e' un
# modo in cui una pagina puo' sembrare a posto e non esserlo.
_STILE = 'a.da-solo, label {display:inline-block}'
_TEC = '<section class="view" id="v-tec">\n  <h1>Che tecnica serve?</h1>'
_PRIMA = '<p id="prep-accesso" data-ruolo="avviso">'
_PRIMA_CON = lambda attr: _PRIMA[:-1] + ' ' + attr + '>'
_INFO = ("  const righe = S.conto && S.db ? (await tx(() => null)).righe : S.righe.concat(S.prova || []);\n"
         "  $('info-conta').textContent = `risposte ai quiz ${righe.filter((r) => r._t === 'q').length} · prove avviate ${righe.filter((r) => r._t === 'a').length}`;")
ROTTURE_RIFINITURA = [
    # T-10, la parte nuova di R-RIF-17 (P-124, decisione 3 di P-120): dopo un errore la
    # scelta e la corretta nel primo schermo, il verdetto sotto.
    ('dopo un errore il verdetto sopra le risposte', ['T-10'],
     [('  <div id="r-ans"></div>\n  <div id="r-verdict"></div>', '  <div id="r-verdict"></div>\n  <div id="r-ans"></div>')],
     'sta sopra le risposte'),
    ('dopo un errore le due risposte lasciate fuori dal primo schermo', ['T-10'],
     [('  if (alto < 0 || basso > innerHeight) scrollBy(0, Math.min(alto - 8, basso - innerHeight + 8));', '')],
     'su 812'),
    # T-12, R-RIF-20 con la vela accesa (P-124, P-120 n. 4).
    ('con la vela accesa una riga lunga che spinge «Inizia la prova» sotto il primo schermo', ['T-12:primo-schermo'],
     [('`Poi il quiz vela: ${p.vela.minuti} minuti, al più ${p.vela.errori_max} errore.`',
       '`Dopo il quiz base, il quiz vela: ${p.vela.n} domande · ${p.vela.minuti} minuti · al più ${p.vela.errori_max} errore. Due prove, con timer ed esito separati, una dopo l\'altra, ognuna con il suo riepilogo e la sua riprova degli errori.`')],
     'Esame con la vela accesa a 375×667'),
    # T-01: senza account nessuna frase dice che le risposte sono conservate
    ('senza account il riepilogo dice «Risposte salvate»', ['T-01'],
     [('      <p>Hai affrontato ${plurDomande(r.risposte)}', '      <p>Risposte salvate: ${r.risposte}.</p><p>Hai affrontato ${plurDomande(r.risposte)}')],
     'il riepilogo non dice'),
    ('senza account il Percorso dice che le risposte sono salvate su questo dispositivo', ['T-01'],
     [('<p>Quiz e carteggio per la patente senza limiti dalla costa, a motore e a vela.', '<p>Le tue risposte sono salvate su questo dispositivo. Quiz e carteggio per la patente senza limiti dalla costa, a motore e a vela.')],
     'il Percorso non dice'),
    # T-02: con l'account, da inviare e non sul server; i numeri dalla coda
    ('lo stato dell\'invio non si ridipinge quando una risposta entra in coda', ['T-02'],
     [("  catch (e) { guasto(e); return; }\n  // Lo stato si ridipinge adesso: la risposta e' in coda, e finche' il server\n"
       "  // non l'ha nominata la pagina non dice che e' sul server (R-RIF-02).\n  await dipingiStato();\n",
       "  catch (e) { guasto(e); return; }\n")],
     'non dice che sono sul server'),
    ('«confermate sul server» senza guardare la coda', ['T-02'],
     [("    $('conto-stato').textContent = d.risposte ? ", "    $('conto-stato').textContent = false ? "),
      ("      : coda.daInviare.length ? `Da inviare:", "      : false ? `Da inviare:")],
     'non dice che sono sul server'),
    ('il numero da inviare conta le righe della copia, non la coda', ['T-02'],
     [('    const d = daInviare(righe, coda);', '    const d = daInviare(righe, coda);\n    if (coda.daInviare.length) d.risposte = righe.length;')],
     'il numero da inviare'),
    # T-03: la scrittura fallita
    ('una scrittura riuscita spegne il segnale del guasto', ['T-03'],
     [("  catch (e) { guasto(e); return; }\n",
       "  catch (e) { guasto(e); return; }\n  S.guasto = null; $('info-segnale').hidden = true; $('guasto').hidden = true;\n")],
     'Info segnala ancora il guasto'),
    ('il guasto non arriva alla porta di Info', ['T-03'],
     [("  $('info-segnale').hidden = false;\n  $('guasto').hidden = false;\n}", "  $('guasto').hidden = false;\n}")],
     'la porta di Info segnala'),
    ('la scrittura fallita non si annuncia', ['T-03'],
     [('<p id="guasto" role="alert" hidden>', '<p id="guasto" hidden>'), ('<p data-save-warning role="alert" hidden>', '<p data-save-warning hidden>')],
     'si annuncia'),
    # T-04: dopo un 401, chi entra non vede le righe di prima
    ('dopo il 401 l\'accesso di B tiene la copia di A', ['T-04'],
     [('  if (S.conto) fermaQui();\n  await entra(r.corpo);', '  await entra(r.corpo);'),
      ('  S.db = await apriDb(S.conto.chiave);', '  S.db = S.db || await apriDb(S.conto.chiave);')],
     'nessuna di A'),
    ('Info conta da un contatore suo', ['T-04'],
     [(_INFO, "  $('info-conta').textContent = `risposte ai quiz ${S.date || 0}`;"),
      ('  const giusta = j === it.x;', '  const giusta = j === it.x;\n  S.date = (S.date || 0) + 1;')],
     'Info conta'),
    ('dopo il 401 la porta resta «Account»', ['T-04'],
     [("function scaduto() {\n  S.scaduto = true;\n  $('conto-etichetta').textContent = 'Accedi';", 'function scaduto() {\n  S.scaduto = true;')],
     'offre di nuovo «Accedi»'),
    # T-05: il fuoco
    ('la finestra non prende il fuoco', ['T-05:finestra'],
     [("h.tabIndex = -1; a.setAttribute('aria-labelledby', 'account-titolo'); h.focus(); }", "a.setAttribute('aria-labelledby', 'account-titolo'); }")],
     'prende il fuoco'),
    ('la finestra non ha un nome', ['T-05:finestra'],
     [("a.setAttribute('aria-labelledby', 'account-titolo'); h.focus();", 'h.focus();')],
     'con un nome'),
    ('Tab esce dalla finestra', ['T-05:finestra'],
     [("  if (e.key !== 'Tab') return;", '  return;')],
     'restano dentro'),
    ('chiusa la finestra, il fuoco non torna a chi l\'ha aperta', ['T-05:finestra'],
     [('  if (da && da.isConnected) da.focus();', '')],
     'torna ad «Accedi»'),
    ('un arresto di Tab senza indicatore', ['T-05:arresti'],
     [(_STILE, _STILE + '\nbutton:focus {outline:none}')],
     'indicatore'),
    ('un\'intestazione fissa copre il fuoco', ['T-05:arresti'],
     [('<body>\n<header>', '<body>\n<div style="position:fixed;top:0;left:0;right:0;height:150px;background:#fff"></div>\n<header>')],
     'coperto'),
    # T-06: un avviso nel DOM ma occultato
    ('l\'avviso e\' trasparente', ['T-06'], [(_PRIMA, _PRIMA_CON('style="opacity:0"'))], 'trasparente'),
    ('l\'avviso e\' nascosto ai lettori di schermo', ['T-06'], [(_PRIMA, _PRIMA_CON('aria-hidden="true"'))], 'ignora'),
    ('l\'avviso e\' fuori dallo schermo', ['T-06'], [(_PRIMA, _PRIMA_CON('style="position:absolute;left:-9999px"'))], 'fuori dallo schermo'),
    ('l\'avviso ha il colore del fondo', ['T-06'], [(_PRIMA, _PRIMA_CON('style="color:#fff"'))], 'contrasto'),
    ('l\'avviso e\' coperto', ['T-06'],
     [(_PRIMA, '<div style="position:absolute;top:0;left:0;right:0;height:900px;background:#fff"></div>' + _PRIMA)],
     'ha sopra'),
    # T-07: sbordi
    ('l\'intestazione sborda a 320 px', ['T-07:prova'], [('<header>', '<header style="min-width:340px">')], 'a 320 px'),
    # P-125 (P-120 n. 2): la larghezza da tablet, rossa solo li'.
    ('l\'intestazione sborda a 768 px', ['T-07:prova'],
     [(_STILE, _STILE + '\n@media (min-width:700px) and (max-width:800px){header{min-width:820px}}')], 'a 768 px'),
    ('una tabella sborda a 375 px', ['T-07:prova'],
     [('  <h1>Allenati</h1>\n', '  <h1>Allenati</h1>\n  <table style="width:420px"><tr><td>Tecnica</td><td>Fatti</td></tr></table>\n')],
     'a 375 px nessuna vista'),
    # Le due qui sotto stanno in un contenitore piu' stretto di 320 px: niente
    # esce dallo schermo, e le prende solo il loro controllo (provato togliendolo).
    ('una tabella che scorre dentro il suo contenitore', ['T-07:prova'],
     [('  <h1>Allenati</h1>\n', '  <h1>Allenati</h1>\n  <div style="overflow-x:auto;width:200px"><table style="width:300px"><tr><td>Tecnica</td><td>Fatti</td></tr></table></div>\n')],
     'scorre di lato al suo interno'),
    ('un testo tagliato da un contenitore', ['T-07:prova'],
     [('<h1>La patente nautica, un passo alla volta.</h1>', '<div style="overflow:hidden;width:120px"><span style="white-space:nowrap">Il tuo percorso di studio</span></div><h1>La patente nautica, un passo alla volta.</h1>')],
     'tagliato'),
    ('la pagina senza meta viewport', ['T-07:prova'],
     [('<meta name="viewport" content="width=device-width, initial-scale=1">', '')],
     'meta viewport'),
    ('con l\'account il pannello sborda', ['T-07:conto'],
     [('  pannello(`<h2>Il tuo account</h2><p>${esc(S.conto.email)}</p>${esame}',
       '  pannello(`<h2 style="white-space:nowrap">Il tuo account, con le sue risposte e i suoi punteggi</h2><p>${esc(S.conto.email)}</p>${esame}')],
     'il pannello dell\'account'),
    # T-08 e T-09
    ('un titolo grigio chiaro', ['T-08'], [(_STILE, _STILE + '\nh1 {color:#aaa}')], 'contrasto minimo'),
    ('un pulsante di 20 px', ['T-09'], [('a.da-solo, label {display:inline-block}', 'a.da-solo, label {display:inline-block}\n#v-home [data-sim-home] {min-height:0; height:20px}')], '24 × 24'),
    ('un pulsante di 36 px', ['T-09'], [('a.da-solo, label {display:inline-block}', 'a.da-solo, label {display:inline-block}\n#v-home [data-sim-home] {min-height:0; height:36px}')], '44 × 44'),    # T-10 (D-29, R-RIF-17): tre modi in cui il pulsante per proseguire diventa
    # irraggiungibile. Il primo e' il difetto della pagina vera, misurato il 21
    # ottobre 2026: un runner fisso che nessun gesto fa scorrere; con
    # overflow:hidden scrollIntoView lo scorre lo stesso, da programma, ed e'
    # per questo che la misura guarda che cosa si e' mosso. Sulla pagina di
    # riferimento, senza stili, il runner entra nello schermo: il margine sotto
    # la domanda fa la parte di una domanda lunghissima.
    ('il runner fisso che taglia', ['T-10'], [(_STILE, _STILE + '\n#quizrun.on {position:fixed; inset:0; overflow:hidden} #quizrun.on #r-text {padding-bottom:900px}')], 'da programma'),
    ('il runner fisso che sborda', ['T-10'], [(_STILE, _STILE + '\n#quizrun.on {position:fixed; inset:0; overflow:visible} #quizrun.on #r-text {padding-bottom:900px}')], 'niente lo porta in vista'),
    ('un velo fisso sopra il pulsante', ['T-10'], [(_STILE, _STILE + "\n#quizrun.on::after {content:''; position:fixed; inset:0; z-index:5}")], 'ha sopra'),
    # T-11 (D-01, D-02, D-14, R-RIF-18): quattro modi in cui la figura di un
    # quesito non si vede prima di rispondere. Il primo e' la forma del difetto
    # della pagina vera, misurato il 23 ottobre 2026: un'area che scorre e si
    # taglia prima della figura, e la figura resta sotto il taglio.
    ('un\'area che taglia la figura', ['T-11'], [(_STILE, _STILE + '\n#quizrun.on {height:220px; overflow:auto}')], 'tagliata da'),
    ('la figura sotto il bordo dello schermo', ['T-11'], [(_STILE, _STILE + '\n#quizrun.on #r-text {padding-bottom:900px}')], 'se ne vede 0 px'),
    ('un velo sopra la figura', ['T-11'], [(_STILE, _STILE + "\n#r-fig {position:relative} #r-fig::after {content:''; position:absolute; inset:0}")], 'la figura ha sopra'),
    ('la figura nascosta', ['T-11'], [(_STILE, _STILE + '\n#r-fig img {display:none}')], 'non si vede'),
    # T-12 (il giro 1 delle regole di disegno, R-RIF-19…22): l'azione principale,
    # l'avviso detto una volta accanto a «Inizia», Esame sulle prove. Il primo e'
    # la forma della pagina vera prima di P-93: l'avviso in testa alla Home.
    ('l\'avviso rimesso in testa alla Home', ['T-12:avviso'],
     [('<p>Quiz e carteggio per la patente senza limiti dalla costa, a motore e a vela.', '<p>Senza account le risposte valgono solo finché questa pagina resta aperta.</p><p>Quiz e carteggio per la patente senza limiti dalla costa, a motore e a vela.')],
     'c\'e\' l\'avviso'),
    ('l\'avviso in un riquadro bordato', ['T-12:avviso'], [(_PRIMA, _PRIMA_CON('style="border:2px solid #b45309; padding:12px"'))], 'bordo su 4 lati'),
    ('l\'avviso su un fondo colorato', ['T-12:avviso'], [(_PRIMA, _PRIMA_CON('style="background:#f5b942"'))], 'ha un fondo'),
    ('l\'avviso lontano da «Inizia»', ['T-12:avviso'], [(_PRIMA, _PRIMA_CON('style="margin-bottom:90px"'))], 'px dall\'azione principale'),
    ('«Cambia attività» fra l\'avviso e «Inizia»', ['T-12:avviso'],
     [('  <p id="prep-accesso" data-ruolo="avviso"></p>\n  <button id="start"',
       '  <p id="prep-accesso" data-ruolo="avviso" style="margin-bottom:4px"></p>\n  <button data-quiz-menu style="display:block; min-height:0; height:20px; margin:0">Cambia attività</button>\n  <button id="start"')],
     'fra l\'avviso e l\'azione principale'),
    ('l\'avviso tolto dalla preparazione della simulazione', ['T-12:avviso', 'C-02'],
     [("  $('esame-accesso').textContent = ACCESSO();", "  $('esame-accesso').textContent = '';")],
     'manca l\'avviso'),
    ('l\'avviso con visibility:hidden', ['T-12:avviso'], [(_PRIMA, _PRIMA_CON('style="visibility:hidden"'))], 'visibility:hidden'),
    ('l\'avviso grande come mezzo schermo', ['T-12:avviso'], [(_PRIMA, _PRIMA_CON('style="padding:0 0 300px"'))], '% del primo schermo'),
    ('la frase senza data-ruolo', ['T-12:aggancio'], [(_PRIMA, '<p id="prep-accesso">')], 'non sta in un data-ruolo'),
    ('data-ruolo="principale" sul pulsante sbagliato', ['T-12:aggancio'],
     [('  <button id="start" data-ruolo="principale">Inizia</button>', '  <button id="start">Inizia</button>'),
      ('<button data-prep="chiudi" id="prep-chiudi" class="prep-ritorno">', '<button data-prep="chiudi" id="prep-chiudi" class="prep-ritorno" data-ruolo="principale">')],
     'non su'),
    ('due pulsanti pieni nel riepilogo con un errore', ['T-12:principale'],
     [('<button data-ciclo="errori">Rivedi gli errori</button>', '<button data-ciclo="errori" style="background:#123e63; color:#fff">Rivedi gli errori</button>')],
     'fondo pieno fuori'),
    ('l\'azione principale senza fondo pieno', ['T-12:principale'],
     [('button[data-ruolo="principale"] {background:#123e63; color:#fff; border:1px solid #123e63}', '')],
     'non ha il fondo pieno'),
    # Esame e' la preparazione della simulazione (P-118): il campo prima di «Inizia la
    # prova», non piu' prima di «Le prove» del ridisegno. «Esame con il modulo
    # aperto» e' uscita: era la stessa sostituzione di «Esame si apre con il modulo
    # aperto», in ROTTURE_PORTE.
    ('Esame con il modulo prima di «Inizia la prova»', ['T-12:esame'],
     [('  <button id="esame-start" data-ruolo="principale" disabled>Inizia la prova</button>\n',
       '  <label>Data d\'esame (facoltativa) <input type="date" name="data-sopra"></label>\n'
       '  <button id="esame-start" data-ruolo="principale" disabled>Inizia la prova</button>\n')],
     'viene dopo il campo'),
    ('«Inizia» sotto la piega anche a 375×812', ['T-12:primo-schermo'],
     [('  <h1 id="prep-titolo" tabindex="-1"></h1>', '  <h1 id="prep-titolo" tabindex="-1" style="margin-bottom:900px"></h1>')],
     'su 812'),
    ('cinque bersagli nella preparazione', ['T-12:scelte'],
     [('  <button id="esame-start" data-ruolo="principale" disabled>Inizia la prova</button>\n',
       '  <button id="esame-start" data-ruolo="principale" disabled>Inizia la prova</button>\n  <button>Quiz base</button><button>Quiz vela</button><button>Argomenti</button><button>Filtri</button>\n')],
     'bersagli nel primo schermo'),
    ('«Inizia» dei Segnali sotto la piega a 375×667', ['T-12:primo-schermo'],
     [('    <h1>Riconosci fanali e segnali</h1>', '    <h1 style="margin-top:420px">Riconosci fanali e segnali</h1>')],
     'su 667'),
]



# Frammenti indipendenti dalla pagina vera: ogni rottura chiede solo la parte.
_SCALA_FINE = '/* P-94: punto delle rotture */'
def rottura_scala(cosa, parte, css, motivo):
    return (cosa, ['T-13:' + parte], [(_SCALA_FINE, css + '\n' + _SCALA_FINE)], motivo)


def rottura_volto(cosa, parte, css, motivo):
    """Una rottura del volto scritta come CSS nel punto delle rotture (P-97)."""
    return (cosa, ['T-15:' + parte], [(_SCALA_FINE, css + '\n' + _SCALA_FINE)], motivo)

ROTTURE_RIFINITURA += [
    rottura_scala('un corpo a 13 px', 'corpi', '#home-anonima>p{font-size:13px}', 'corpo 13 px'),
    rottura_scala('un clamp fuori scala', 'corpi', '#home-anonima>p{font-size:clamp(13px,1vw,13px)}', 'corpo 13 px'),
    # P-97: rifatta sui numeri della Regata, 20 al posto di 19 (volto §6.1).
    ('sei corpi nel primo schermo', ['T-13:corpi'], [('<div id="home-anonima">', '<div id="home-anonima"><span style="font-size:12px">Uno</span><span style="font-size:14px">Due</span><span style="font-size:20px">Tre</span><span style="font-size:24px">Quattro</span>')], '6 corpi'),
    rottura_scala('un corpo a 19 px, il giro 2 che la Regata non ha piu\'', 'corpi', '#home-anonima>p{font-size:19px}', 'corpo 19 px'),
    rottura_scala('un titolo di sezione a 13 sopra testo a 16', 'titoli', '#anteprime h2{font-size:13px}', '13 px introduce'),
    rottura_scala('testo corrente a 14 px', 'testo', '#home-anonima>p{font-size:14px}', '14 px < 16'),
    rottura_scala('interlinea troppo stretta', 'testo', '#home-anonima>p{line-height:1.1}', 'interlinea 1.100'),
    rottura_scala('un paragrafo giustificato', 'testo', '#home-anonima>p{text-align:justify}', 'giustificato'),
    rottura_scala('maiuscolo su piu righe', 'testo', '#home-anonima>p{text-transform:uppercase;max-width:180px}', 'maiuscolo oltre una riga'),
    rottura_scala('un margine CSS a 10 px', 'spazi', '#home-anonima>p{margin-top:10px}', 'margin-top 10 px'),
    ('un margine a 10 scritto da script', ['T-13:spazi'], [('<body>', '<body><script>addEventListener("load",()=>{document.querySelector("#home-anonima p").style.marginTop="10px"})</script>')], 'margin-top 10 px'),
    rottura_scala('sezioni attaccate con figli distanziati', 'spazi', '#anteprime,#non-torna{margin:0;padding:8px}', 'fra sezioni 0.0 px'),
    rottura_scala('un peso 650', 'pesi', '#home-anonima>p{font-weight:650}', 'peso 650'),
    rottura_scala('una frase intera in grassetto', 'pesi', '#home-anonima>p{font-weight:700}', 'grassetto'),
    rottura_scala('i tag a 6 px', 'distanze', '#r-tag button{margin:0}#r-tag button+button{margin-left:6px}', '6.00 px'),
    rottura_scala('una riga oltre 90 caratteri', 'righe', '#home-anonima>p{max-width:none;width:900px}', 'caratteri per riga'),
    rottura_scala('accento sul testo non interattivo', 'colori', '#home-anonima>p{color:var(--acc)}', 'accento su testo non interattivo'),
    rottura_scala('rosso senza errore', 'colori', '#home-anonima>p{color:var(--ko)}', 'colore errore fuori ruolo'),
    rottura_scala('verde senza risposta giusta', 'colori', '#home-anonima>p{color:var(--ok)}', 'colore giusto fuori ruolo'),
    rottura_scala('ambra senza avviso', 'colori', '#home-anonima>p{color:var(--warn)}', 'ambra fuori avviso'),
    ('la Home supera 78 parole', ['T-13:home'], [('<div id="home-anonima">', '<div id="home-anonima"><p>' + 'Parola ' * 79 + '</p>')], 'parole nel primo schermo'),
    # P-95: lo strato e il dialogo non diventano un lasciapassare. Dentro la
    # barra fissa e dentro il dialogo una coppia vicina resta rossa.
    rottura_scala('due voci della barra fissa a 2 px', 'distanze', _BARRA_FISSA + '#barra a{margin:0 2px 0 0}', '«Home» / a.da-solo «Esame»: 2.00 px'),
    rottura_scala('i pulsanti del dialogo senza margine', 'distanze', _DIALOGO_SOPRA + '#account button{margin:0}', '«Continua» / button «Ho dimenticato'),
]


# --- P-97: le diciotto rotture del volto (docs/volto-progetto.md §6.6) ----------------------
# Ognuna e' un modo in cui la Home al computer puo' sembrare a posto e non
# esserlo, e ognuna chiede la sola parte che rompe.
_RIF_TESTO = RIFERIMENTO_CLIENT.read_text(encoding='utf-8') if RIFERIMENTO_CLIENT.exists() else ''
_PERCORSO = (_RIF_TESTO[_RIF_TESTO.index('  <nav id="percorso"'):_RIF_TESTO.index('</nav>\n', _RIF_TESTO.index('  <nav id="percorso"')) + 7]
             if '  <nav id="percorso"' in _RIF_TESTO else '<nav id="percorso" mancante>')
# H-1 (P-104): «Ferma il movimento» sta nella testata, non nella scheda del faro.
_FERMA = '  <button id="ferma-movimento" aria-pressed="false">Ferma il movimento</button>\n'
_SCHEDA = '<div id="scheda-luce" aria-live="polite"></div>'
ROTTURE_RIFINITURA += [
    # P-101: la terra e' un tracciato dell'SVG della carta, non un riquadro: la
    # rottura della U («la terra ancorata in percentuale», un CSS su #terra) non
    # la toccherebbe piu'. Il guasto e' lo stesso — la costa che non segue il
    # bordo destro —, rifatto sull'ancora della carta.
    ('la carta ancorata a sinistra', ['T-15:costa'], [('preserveAspectRatio="xMaxYMid slice"', 'preserveAspectRatio="xMinYMid slice"')], 'a 1280×1024 triangoli fuori dalla terra'),
    # P-101: con la Home a pannelli sotto la colonna c'e' il mare, e un velo piu'
    # stretto da solo non rompe niente (misurato: la rottura della U passava
    # verde). Il guasto e' quello che il velo copre: gli scandagli fin sotto il
    # testo, che il prototipo tiene fra la rotta e la costa.
    ('gli scandagli sotto la colonna, senza il velo', ['T-15:velo'],
     [('const y = caso() * HP * NP, x = 940 + caso() * (costaX(y) - 960);', 'const y = caso() * HP * NP, x = 20 + caso() * (costaX(y) - 40);'),
      (_SCALA_FINE, '#velo{display:none}\n' + _SCALA_FINE)], 'sotto 4.5:1'),
    ('una cifra di scandaglio sotto l\'h1', ['T-15:velo'], [('<div id="velo"></div>', '<div id="velo"></div><span class="cifra" style="left:96px;top:150px;font-size:56px">37</span>')], '«La patente nautica'),
    rottura_volto('la scheda della sigla sopra la colonna', 'luci', '#scheda-luce{right:auto;left:64px}', 'copre la colonna del testo'),
    ('il percorso con href che cambia l\'indirizzo', ['T-15:percorso'],
     [("  e.preventDefault(); e.stopPropagation();\n  const p = document.getElementById(a.getAttribute('href').slice(1));",
       "  e.preventDefault(); e.stopPropagation();\n  history.pushState(history.state, '', a.getAttribute('href'));\n  const p = document.getElementById(a.getAttribute('href').slice(1));")],
     'l\'indirizzo cambia'),
    ('il percorso prima dell\'azione nel fuoco', ['T-15:fuoco'],
     [(_PERCORSO, ''), ('  <section id="tappa-1">\n', _PERCORSO + '  <section id="tappa-1">\n')], 'non l\'azione principale'),
    rottura_volto('i triangoli in --boa sul beige', 'percorso', '#percorso polygon{stroke:var(--boa)}#percorso a.passata polygon,#percorso a[aria-current] polygon{fill:var(--boa);stroke:var(--boa)}', 'sulla terra (rgb(255, 106, 26))'),
    rottura_volto('i bersagli di 13×14 px', 'percorso', '#percorso a{width:13px;height:14px}', 'non 44×44'),
    rottura_volto('il contenitore della carta con overflow:auto che prende il fuoco', 'fuoco',
                  'html[data-volto="carta"] #carta{overflow:auto}#carta::after{content:"";display:block;height:200vh}', 'che non fa niente'),
    ('le luci che lampeggiano anche con il movimento ridotto', ['T-15:movimento'],
     [('@media (prefers-reduced-motion: reduce){[data-luce],[data-rotta]{animation:none}[data-luce]{opacity:1}}', '@media (prefers-reduced-motion: reduce){[data-rotta]{animation:none}}')],
     'con il movimento ridotto si muovono ancora'),
    ('nessun comando per fermare il movimento', ['T-15:movimento'], [(_FERMA, '')], 'Ferma il movimento» nella testata'),
    # P-104: il comando c'e', ma nella scheda del faro, dove la U lo metteva: H-1 lo vuole nella testata.
    ('il comando solo nella scheda del faro', ['T-15:movimento'], [(_FERMA, ''), (_SCHEDA, _SCHEDA[:-6] + _FERMA.strip() + '</div>')], 'non sta nella testata'),
    # P-104: «27 fanali e segnali» del mock U non c'e' piu' nei sei pannelli; il
    # numero che resta da sbagliare e' «1.722», scritto senza il punto (§5, nota 4).
    ('«1722 domande» senza il punto delle migliaia', ['T-15:numeri'],
     [('${migliaia(S.banca.length + S.vela.length)} domande del Ministero', '${S.banca.length + S.vela.length} domande del Ministero')], '«1.722 domande»'),
    ('lo strato fisso che resta in Allenati', ['T-15:documento'],
     [("  const su = VOLTO.matches && !!S.tappa && S.tappa.sezione === 'home';", '  const su = VOLTO.matches;')], 'in Allenati resta'),
    ('lo scorrimento a scatti su tutto il documento', ['T-15:soglia', 'T-15:documento'],
     [('html[data-volto="carta"]{scroll-snap-type:y mandatory}', 'html{scroll-snap-type:y mandatory}')], 'in Allenati resta lo scorrimento a scatti'),
    ('la frase della conservazione parafrasata in una tappa', ['T-12:avviso'],
     [('<span class="solo-anonimo">Per cominciare non serve registrarsi: bastano dieci domande.</span>', '<span class="solo-anonimo">Per cominciare non serve registrarsi: bastano dieci domande. Senza account le risposte valgono finché la pagina resta aperta.</span>')],
     'c\'e\' l\'avviso'),
    ('l\'invito in H0', ['N-01:invito'],
     [('  const invito = !conto && !!API && r > 0 && offerte > (S.rinunciaHome || 0);', '  const invito = !conto && !!API;')],
     'H0: la Home senza risposte non invita'),
    # Una in piu' delle diciotto del §6.6, per T-15:stati: un numero scritto a mano
    # quando la banca non risponde.
    ('con la banca che non risponde «1.722 quesiti» scritti a mano', ['T-15:stati'],
     [("'La banca non risponde: le domande si contano da lì, e senza non le scriviamo.'", "'Qui ci sono le 1.722 domande del Ministero.'")],
     'con la banca che non risponde la Home scrive'),
    rottura_scala('un 56 px fuori dall\'h1 della Home', 'corpi', 'html[data-volto="carta"] #tappa-3 h2{font-size:var(--t-56);line-height:var(--lh-titoli-grandi)}', 'corpo 56 px fuori dal suo ruolo'),
    rottura_scala('la sottolineatura del link in --boa', 'colori', '#anteprime a{border-bottom:2px solid var(--boa)}', 'segno del sito su un comando'),
]

# --- P-101: le rotture della Home a pannelli (docs/volto-progetto.md §14.8) ------------------
# Ognuna e' un modo in cui la Home a pannelli puo' sembrare a posto e non
# esserlo; ognuna chiede la sola parte che rompe, e una almeno fa rossa ogni
# verifica che la pagina vera dichiara aperta.
_TOCCO = "  p.scrollIntoView({ block: 'start' });\n  const t = [...p.querySelectorAll('h1, h2')]"
_FERMO_VENTO = "const fermo = RIDOTTO.matches || document.documentElement.classList.contains('luci-ferme') || "
_COSTA_JS = "  document.getElementById('costa').style.transform = `translateY(${-HP * k}px)`;"
ROTTURE_RIFINITURA += [
    # T-15:scatti
    ('lo scorrimento a scatti di prossimita\'', ['T-15:scatti'],
     [('html[data-volto="carta"]{scroll-snap-type:y mandatory}', 'html[data-volto="carta"]{scroll-snap-type:y proximity}')], "a meta' fra due pannelli"),
    rottura_volto('un pannello piu\' alto dello schermo', 'scatti', 'html[data-volto="carta"] #v-home>#tappa-6{height:130vh}', "(«tappa-6») e' alto"),
    ('un tocco sul percorso che si ferma a un terzo del pannello', ['T-15:scatti'],
     [(_TOCCO, "  document.documentElement.style.scrollSnapType = 'none'; scrollTo(0, p.getBoundingClientRect().top + scrollY - innerHeight / 3);\n  const t = [...p.querySelectorAll('h1, h2')]")],
     'un tocco sulla tappa'),
    # T-15:movimento, il vento e la costruzione
    ('«Ferma il movimento» che non ferma il vento', ['T-15:movimento'], [(_FERMO_VENTO, 'const fermo = RIDOTTO.matches || ')],
     'le particelle del vento si muovono ancora'),
    ('il vento che non soffia', ['T-15:movimento'], [("  requestAnimationFrame(() => requestAnimationFrame(() => $s('carta').classList.add('costruita')));\n  vento();", "  requestAnimationFrame(() => requestAnimationFrame(() => $s('carta').classList.add('costruita')));")],
     'il vento non si muove'),
    ('le particelle del vento con il movimento ridotto', ['T-15:movimento'], [(_FERMO_VENTO, "const fermo = document.documentElement.classList.contains('luci-ferme') || ")],
     'le particelle del vento si muovono (con il movimento ridotto'),
    ('la costruzione che si disegna anche con il movimento ridotto', ['T-15:movimento'], [('#carta .costr{transition:none;opacity:1}', '')],
     'non mostra subito «Rv 165°»'),
    rottura_volto('la barca nascosta con il movimento ridotto', 'movimento', '@media (prefers-reduced-motion: reduce){[data-barca]{opacity:0}}', 'la barca non si vede'),
    # T-15:carteggio, i numeri del 2° problema
    ('la rotta di superficie con il segno sbagliato', ['T-15:carteggio'], [('const rs = rv + dRs,', 'const rs = rv - dRs,')], 'la carta dice Rs 146,'),
    ('la prua con lo scarroccio sommato', ['T-15:carteggio'], [('pv = rs - sc;', 'pv = rs + sc;')], 'la carta dice Pv 179,'),
    ('la velocita\' effettiva scritta a mano', ['T-15:carteggio'], [('`Ve ${d1(ve)} kn`', '`Ve 6,0 kn`')], 'la carta dice Ve 6,0'),
    rottura_volto('le scritte del carteggio sbiadite', 'carteggio', '#carta #carteggio text{opacity:.3!important}', "c'e' nella pagina ma non si vede"),
    # T-15:velo, mentre la costa scorre
    # A riposo la costa sta a destra e il velo copre la colonna: la rottura fa
    # passare la terra sotto il testo, e spegnere il velo, solo mentre scorre.
    ('la costa che scorre sotto la colonna, con il velo spento', ['T-15:velo'],
     [(_COSTA_JS, "  const cz = document.getElementById('costa'); cz.animate([{ transform: cz.style.transform || 'none' }, { transform: `translate(-760px, ${-HP * k + HP / 2}px)` }, { transform: `translateY(${-HP * k}px)` }], 700);\n"
       "  document.getElementById('velo').animate([{ opacity: 1 }, { opacity: 0 }, { opacity: 1 }], 700);\n" + _COSTA_JS)],
     "a meta' dello scorrimento"),
    ('la costa che salta senza scorrere', ['T-15:velo'], [('#costa{transition:transform 700ms cubic-bezier(.22,.61,.36,1)}', '')], 'la carta non scorre'),
]

# --- P-104: la Home a 6 pannelli (piano-2026-11 §4, A-1) -------------------------------------
# «7 pannelli» esiste per prendere un posto del banco che conti ancora i
# pannelli a mano: il conto sta in TAPPE_U, e le altre misure li prendono dal
# percorso. Poi D-36 (un titolo e il suo h1), H-3 e H-7 (i numeri in parole),
# H-10 (la frase dell'inizio a chi ha l'account).
_ULTIMA_TAPPA = '<span class="nome">Con l\'account</span></a>\n  </nav>'
_SESTO = '  <section id="anteprime" class="solo-telefono">'
ROTTURE_RIFINITURA += [
    ('7 pannelli', ['T-15:percorso', 'T-15:costa'],
     [(_ULTIMA_TAPPA, '<span class="nome">Con l\'account</span></a>\n    <a href="#tappa-7" aria-label="Ancora"><svg aria-hidden="true" viewBox="0 0 13 13"><polygon points="6.5,1 12,12 1,12"/></svg><span class="nome">Ancora</span></a>\n  </nav>'),
      (_SESTO, '  <section id="tappa-7" class="solo-volto">\n    <h2 tabindex="-1">Un pannello in piu\'</h2>\n    <p>Il settimo, che l\'autore non ha voluto.</p>\n  </section>\n' + _SESTO)],
     ', non 6'),
    # Con gli indici di P-97 ([0, 4, 10]) a sei tappe l'ultima non si guardava piu'.
    ('l\'ultima tappa che non si accende mai', ['T-15:percorso'],
     [("if (p && p.getBoundingClientRect().top <= innerHeight * 0.4) k = i; });", "if (p && p.getBoundingClientRect().top <= innerHeight * 0.4) k = Math.min(i, as.length - 2); });")],
     'con il pannello 6 in vista'),
    ('un titolo che finisce con una parola sola', ['T-15:titoli'],
     [('<h2 tabindex="-1">Quello che non torna</h2>', '<h2 tabindex="-1">Quello che non<br>torna</h2>')], 'finisce con una parola sola, «torna»'),
    ('l\'h1 di prima, su quattro righe', ['T-15:titoli'],
     [('<h1>La patente nautica, un passo alla volta.</h1>', '<h1>Preparati alla patente nautica, un passo alla volta.</h1>')], 'righe, non in tre'),
    ('i numeri del carteggio solo dentro il disegno', ['T-15:carteggio'],
     [('<p id="volto-esempio"></p>', '<p id="volto-esempio" aria-hidden="true"></p>')], 'solo dentro il disegno'),
    ('la velocita\' effettiva della frase scritta a mano', ['T-15:carteggio'],
     [('velocità effettiva ${d1(ve)} nodi', 'velocità effettiva 6,0 nodi')], 'non dice 5,7 nodi'),
    ('«Per cominciare non serve registrarsi» anche in HA', ['T-15:stati'],
     [("  for (const x of document.querySelectorAll('.solo-anonimo')) x.hidden = conto;\n", '')], 'in HA la Home dice ancora'),
]

# T-16 e T-17 (I-31, R-RIF-31 e R-RIF-32): cambiare la scelta in simulazione, e
# «Avanti da solo» che si spiega quando agisce. Due modi per ciascuno in cui la
# pagina torna com'era prima del 29 ottobre 2026, piu' due in cui il passaggio
# automatico c'e' ma non si spiega o non si ferma.
ROTTURE_RIFINITURA += [
    ('la prima scelta della simulazione resta', ['T-16'],
     [("    R.scelta = j;\n", "    if (R.scelta != null) return;\n    R.scelta = j;\n")], 'la scelta non si cambia'),
    ('la scelta in sospeso non conta alla consegna', ['T-16'],
     [("  clearInterval(rTick); fermaPassaggio();\n  registraSim();\n  if (R.tec)", "  clearInterval(rTick); fermaPassaggio();\n  if (R.tec)")],
     'il risultato della consegna dice'),
    ('l\'interruttore che dice solo «auto»', ['T-17'],
     [('role="switch" aria-checked="true">Avanti da solo</button>', 'role="switch" aria-checked="true">auto</button>')], '«Avanti da solo»'),
    ('il passaggio che non dice dove va', ['T-17'],
     [("    $('r-next').textContent = R.i + 1 < R.lista.length ? 'Passo alla prossima…' : 'Passo al riepilogo…';\n", "")], 'Passo alla prossima'),
    ('si passa da soli anche con la nota', ['T-17'], [('autoAcceso && !it.nb) {', 'autoAcceso) {')], 'ha la nota dopo la risposta'),
    ('«Fermati qui» che non ferma', ['T-17'],
     [("  if (t.id === 'r-ferma') { fermaPassaggio(); return $('r-next').focus(); }", "  if (t.id === 'r-ferma') { $('r-ferma').hidden = true; return; }")],
     'dopo «Fermati qui»'),
]


def dichiarati_rifinitura(parte=None):
    """[(parte, verifica)] dei difetti dichiarati dell'area 6, o di una parte sola."""
    return [(p, x) for p, x in (difetti_dichiarati() or []) if p.startswith('T-') and (parte is None or p == parte)]


def esame_rifinitura(v, parte):
    """[(nome, ok, extra)] di una parte sulla pagina vera: ogni verifica verde,
    tranne quelle dichiarate, che devono esserci ed essere rosse — il difetto
    ancora vero, misurato per il suo motivo. Da P-117 con la regola del taglio
    (esame_dichiarati): una riga su una verifica di B-5a non spegne niente."""
    return esame_dichiarati(parte, [x for x in v if x['gruppo'] == parte])


def registra_rifinitura(parte):
    _, out, _ = banco_client()
    v = out.get('app', [])
    for x in v:
        if x['gruppo'] == 'banco':
            check('rifinitura banco: %s' % x['nome'], x['ok'], x.get('extra', ''))
    for nome, ok, extra in esame_rifinitura(v, parte):
        check('rifinitura %s: %s' % (parte, nome), ok, extra)
    n = sum(1 for x in v if x['gruppo'] == parte)
    check('rifinitura %s: il giro sulla pagina vera e\' arrivato in fondo' % parte, n >= VERIFICHE_RIFINITURA[parte],
          'troppo poche verifiche (%d su %d): il banco non l\'ha eseguito per intero' % (n, VERIFICHE_RIFINITURA[parte]))


def test_rifinitura_senza_account():
    """R-RIF-01 e R-RIF-03 senza account: nessuna frase di conservazione nella
    prova, e il numero di Info dalle risposte della pagina (T-01)."""
    registra_rifinitura('T-01')


def test_rifinitura_invio():
    """R-RIF-02 e R-RIF-03 con l'account: con la rete che tace o assente, da
    inviare e non sul server, e i numeri dalla coda e dalla copia (T-02)."""
    registra_rifinitura('T-02')


def test_rifinitura_guasto():
    """R-RIF-04: una scrittura fallita si vede, si annuncia, e Info non si spegne (T-03)."""
    registra_rifinitura('T-03')


def test_rifinitura_identita():
    """R-RIF-05: dopo un 401 chi entra non vede le righe di chi c'era (T-04)."""
    registra_rifinitura('T-04')


def test_rifinitura_finestra():
    """R-RIF-06: la finestra prende, tiene e rende il fuoco, ed e' esposta con un nome (T-05:finestra)."""
    registra_rifinitura('T-05:finestra')


def test_rifinitura_fuoco():
    """R-RIF-07: ogni arresto di Tab ha un indicatore, e non resta coperto (T-05:arresti)."""
    registra_rifinitura('T-05:arresti')


def test_rifinitura_avvisi():
    """R-RIF-08: un avviso si vede davvero e si legge, non solo nel DOM (T-06)."""
    registra_rifinitura('T-06')


def test_rifinitura_larghezze():
    """R-RIF-09: a 1280, 768, 640, 375 e 320 px nessuna superficie sborda, nei due regimi (T-07)."""
    registra_rifinitura('T-07:prova')
    registra_rifinitura('T-07:conto')


def test_rifinitura_contrasto():
    """R-RIF-11: il contrasto di ogni testo che si vede, dai colori calcolati (T-08)."""
    registra_rifinitura('T-08')


def test_rifinitura_bersagli():
    """R-RIF-12: i bersagli di tocco, 24 px il minimo AA e 44 l'obiettivo (T-09)."""
    registra_rifinitura('T-09')


def test_rifinitura_proseguire():
    """R-RIF-17 (D-29): nel runner dei quiz, dopo una risposta giusta e dopo una
    sbagliata, a 375×812 e a 375×667, con i due quesiti piu' lunghi, il
    pulsante per proseguire si vede o ci si arriva scorrendo, e niente gli sta
    sopra (T-10)."""
    registra_rifinitura('T-10')


def test_rifinitura_scelta_simulazione():
    """R-RIF-31 (I-31): in simulazione la scelta si dice, si cambia fino ad
    «Avanti» senza correzione, e alla consegna contano la scelta cambiata e
    quella in sospeso (T-16)."""
    registra_rifinitura('T-16')


def test_rifinitura_avanti_da_solo():
    """R-RIF-32 (I-31): «Avanti da solo» e' un interruttore con il suo nome e il
    suo stato; dopo una risposta giusta dice dove va e offre «Fermati qui», che
    lo ferma; con una nota dopo la risposta non scatta (T-17)."""
    registra_rifinitura('T-17')


def test_rifinitura_figura():
    """R-RIF-18 (D-01, D-02, D-14): nel runner dei quiz, a 375×812 e prima di
    rispondere, con base-828 e base-829 aperti per numero, la figura si vede
    intera nel primo schermo, con l'inizio della domanda e della prima
    risposta, e niente le sta sopra (T-11)."""
    registra_rifinitura('T-11')


def test_scala_corpi():
    """P-94: T-13:corpi sui valori calcolati, con difetti nominati."""
    registra_rifinitura('T-13:corpi')

def test_scala_titoli():
    """P-94: T-13:titoli sui valori calcolati, con difetti nominati."""
    registra_rifinitura('T-13:titoli')

def test_scala_testo():
    """P-94: T-13:testo sui valori calcolati, con difetti nominati."""
    registra_rifinitura('T-13:testo')

def test_scala_spazi():
    """P-94: T-13:spazi sui valori calcolati, con difetti nominati."""
    registra_rifinitura('T-13:spazi')

def test_scala_pesi():
    """P-94: T-13:pesi sui valori calcolati, con difetti nominati."""
    registra_rifinitura('T-13:pesi')

def test_scala_distanze():
    """P-94: T-13:distanze sui valori calcolati, con difetti nominati."""
    registra_rifinitura('T-13:distanze')

def test_scala_righe():
    """P-94: T-13:righe sui valori calcolati, con difetti nominati."""
    registra_rifinitura('T-13:righe')

def test_scala_colori():
    """P-94: T-13:colori sui valori calcolati, con difetti nominati."""
    registra_rifinitura('T-13:colori')

def test_scala_home():
    """P-94: T-13:home sui valori calcolati, con difetti nominati."""
    registra_rifinitura('T-13:home')

def test_disegno_principale():
    """R-RIF-19 (D-12): in ogni superficie della prova un solo fondo pieno nel
    primo schermo, ed e' l'azione principale; anche nel riepilogo con un errore
    (T-12:principale)."""
    registra_rifinitura('T-12:principale')


def test_disegno_primo_schermo():
    """R-RIF-20 (D-01): a 375×812 e a 375×667 l'azione principale sta nel primo
    schermo, sotto il dito; in Esame le prove vengono prima del modulo, che sta
    chiuso con la scelta nel sommario (T-12:primo-schermo, T-12:esame)."""
    registra_rifinitura('T-12:primo-schermo')
    registra_rifinitura('T-12:esame')


def test_disegno_avviso():
    """R-RIF-21 (D-14, D-24, D-30): l'avviso «senza account» detto una volta,
    accanto a «Inizia», come testo e non come riquadro; e la pagina lo
    dichiara con data-ruolo (T-12:avviso, T-12:aggancio)."""
    registra_rifinitura('T-12:avviso')
    registra_rifinitura('T-12:aggancio')


def test_disegno_scelte():
    """R-RIF-22 (D-13): al piu' quattro bersagli nel primo schermo della Home e
    delle preparazioni (T-12:scelte)."""
    registra_rifinitura('T-12:scelte')


def test_disegno_superfici():
    """R-RIF-33 (P-117): T-12 apre e misura ogni superficie a se', e una che non si
    apre e' rossa da sola, con il suo nome e il suo taglio (T-12:superfici)."""
    registra_rifinitura('T-12:superfici')


def test_scala_superfici():
    """R-RIF-34 (P-117): T-13 apre e misura ogni superficie a se', al posto della
    verifica di gruppo «T-13 misura le superfici richieste senza intoppi»
    (T-13:superfici)."""
    registra_rifinitura('T-13:superfici')


def test_volto_soglia():
    """R-VOLTO-01: sotto la soglia della U (1.200 × 680 px) nessuno strato fisso,
    nessun fondo scuro e nessuno scorrimento a scatti; sopra, la carta (T-15:soglia)."""
    registra_rifinitura('T-15:soglia')


def test_volto_costa():
    """R-VOLTO-02: a 1200×700, 1280×800, 1280×1024, 1440×900 e 1920×1080 i sei
    triangoli stanno sulla terra, letta sui pixel, e il faro e la boa dentro lo
    schermo e fuori dalla colonna del testo (T-15:costa)."""
    registra_rifinitura('T-15:costa')


def test_volto_velo():
    """R-VOLTO-03 e 16: ogni testo sopra la carta ha il contrasto minimo contro il
    pixel peggiore dietro di lui, pannello per pannello, alle cinque dimensioni,
    e a 1280×1024 anche a meta' dello scorrimento della costa (T-15:velo; P-101)."""
    registra_rifinitura('T-15:velo')


def test_volto_percorso():
    """R-VOLTO-04: il percorso e' una navigazione — sei link con un nome,
    aria-current sul pannello in vista, il tocco al pannello e al titolo senza
    indirizzo ne' cronologia, bersagli di 44 px a 8 px, triangoli a 3:1 (T-15:percorso)."""
    registra_rifinitura('T-15:percorso')


def test_volto_fuoco():
    """R-VOLTO-05: dopo la testata il primo fuoco e' l'azione principale, e nessun
    fuoco su cio' che non si vede o non fa niente (T-15:fuoco)."""
    registra_rifinitura('T-15:fuoco')


def test_volto_luci():
    """R-VOLTO-06: il faro e la boa sono pulsanti con aria-expanded; la sigla in
    testo vero, in un aria-live, e la scheda non copre la colonna (T-15:luci)."""
    registra_rifinitura('T-15:luci')


def test_volto_movimento():
    """R-VOLTO-07, 13 e 14: con il movimento ridotto niente si muove e la
    costruzione e' gia' intera; senza, «Ferma il movimento», nella testata,
    ferma le luci e il vento (T-15:movimento; WCAG 2.2.2 e 2.3.3; il vento e la
    costruzione da P-101, il comando nella testata da P-104, H-1)."""
    registra_rifinitura('T-15:movimento')


def test_volto_numeri():
    """R-VOLTO-08: i numeri della Home al computer vengono dalla banca e dal motore (T-15:numeri)."""
    registra_rifinitura('T-15:numeri')


def test_volto_stati():
    """R-VOLTO-09: la Home al computer tiene H1, HA, gli avvisi sopra il titolo e la
    banca non raggiungibile senza numeri inventati (T-15:stati)."""
    registra_rifinitura('T-15:stati')


def test_volto_scatti():
    """R-VOLTO-12: nessun pannello piu' alto dello schermo, e con la rotella, i
    tasti e un tocco sul percorso lo scorrimento non si ferma mai a meta' fra
    due pannelli (T-15:scatti, P-101)."""
    registra_rifinitura('T-15:scatti')


def test_volto_carteggio():
    """R-VOLTO-15 e 18: i numeri del 2° problema delle correnti e dello scarroccio,
    nel testo che si vede sulla carta, sono quelli del calcolo (P-101); e si
    leggono anche in parole, fuori dal disegno, con «un esempio, non un
    esercizio della banca» (T-15:carteggio; P-104, H-3 e H-7)."""
    registra_rifinitura('T-15:carteggio')


def test_volto_titoli():
    """R-VOLTO-17 (D-36): nessun titolo della Home finisce con una parola sola
    sulla sua ultima riga, e l'h1 sta in tre righe al piu', a 375×812 e a
    1280×800, misurato sulle righe vere con un Range (T-15:titoli, P-104)."""
    registra_rifinitura('T-15:titoli')


def test_volto_documento():
    """R-VOLTO-01 e R-VOLTO-10: la carta c'e' solo con la Home aperta, e Indietro
    torna allo stesso pannello nello stesso documento (T-15:documento)."""
    registra_rifinitura('T-15:documento')


def test_rifinitura_provata_al_contrario():
    """Il banco dell'area 6 contro sé stesso: la pagina di riferimento passa
    ogni parte per intero, ogni rottura e' rossa per il suo motivo, e ogni
    difetto dichiarato della pagina vera nomina una verifica che la pagina di
    riferimento passa e che una rottura fa diventare rossa."""
    _, out, applicate = banco_client()
    rif = out.get('riferimento', [])
    for g in PARTI_RIFINITURA:
        vg = [x for x in rif if x['gruppo'] == g]
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vg if not x['ok']]
        check('rifinitura %s: la pagina di riferimento la passa' % g, not rossi, '; '.join(rossi[:3]))
        check('rifinitura %s: il giro sulla pagina di riferimento e\' arrivato in fondo' % g, len(vg) >= VERIFICHE_RIFINITURA[g],
              'troppo poche verifiche (%d su %d)' % (len(vg), VERIFICHE_RIFINITURA[g]))
    for cosa, gruppi, _, atteso in ROTTURE_RIFINITURA:
        check('rottura della rifinitura «%s»: si applica alla pagina di riferimento' % cosa, applicate.get(cosa),
              'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
        vr = out.get('rottura: ' + cosa)
        if vr is None:
            continue
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura della rifinitura «%s»: il banco diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura della rifinitura «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(rossi[:3]))
    # Una riga «Lo chiude B-5b» nomina una superficie delle porte nuove (P-117): si
    # prova sulla pagina di riferimento e sulle rotture del menu nuovo. Fino a P-118
    # c'era una prova «porte» a parte, perche' la pagina di riferimento del ridisegno
    # non aveva le porte nuove.
    b5b = {(p, v) for p, v, perche in righe_dichiarate() if CHIUDE_B5B in perche}
    for parte, verifica in dichiarati_rifinitura():
        porte_ = (parte, verifica) in b5b
        dove = rif
        rotture = (['porte: rottura: ' + cosa for cosa, _, _, _ in ROTTURE_CLIENT_PORTE] if porte_
                   else ['rottura: ' + cosa for cosa, _, _, _ in ROTTURE_RIFINITURA])
        x = [y for y in dove if y['gruppo'] == parte and y['nome'] == verifica]
        check('difetto dichiarato %s «%s»: sulla pagina di riferimento la verifica c\'e\' ed e\' verde' % (parte, verifica),
              bool(x) and x[0]['ok'], 'la dichiarazione nomina una verifica che il banco non fa, o che non si puo\' passare')
        rossa = any(y['gruppo'] == parte and y['nome'] == verifica and not y['ok']
                    for r in rotture for y in out.get(r, []))
        check('difetto dichiarato %s «%s»: una rottura la fa diventare rossa' % (parte, verifica), rossa,
              'nessuna rottura della pagina di riferimento la fa fallire: la verifica dichiarata non ha mai mostrato di saper vedere il difetto')


# --- 5-quater. il regime della pagina, la porta e il banco del ridisegno (P-80) ---
#
# docs/ridisegno-progetto.md §10.1, «Contratto consegnato da P-80». Il regime si
# legge dalla pagina (tests/regime_pagina.py): il canonico e' index.html con
# quattro sezioni, app.html e' una porta, e il banco tests/ridisegno.mjs esegue
# navigazioneSito() e i cinque raccordi aggiuntivi contro il motore vero. Fino a
# P-89, sulla pagina di prima del ridisegno questi controlli dicevano che non si
# applicavano; da li' una pagina che non e' nel ridisegno e' rossa.

BANCO_RIDISEGNO = RADICE / 'tests' / 'ridisegno.mjs'
# La pagina di riferimento del banco sotto Node (P-113, docs/porte-progetto.md
# §7.8): le cinque sezioni, navigazioneSito(), velaDiPartenza() e i raccordi.
# Fino a P-118 accanto c'era tests/pagina-ridisegno.html, nel regime del
# ridisegno, con le sue rotture: sono passate qui (CHANGELOG, P-118).
RIFERIMENTO_PORTE = RADICE / 'tests' / 'pagina-porte.html'
RIFERIMENTO_RIDISEGNO = RIFERIMENTO_PORTE
GRUPPI_RIDISEGNO = ['regime', 'struttura', 'navigazione', 'simulazione', 'ricerca', 'gesto', 'vela']
GRUPPI_PORTE = GRUPPI_RIDISEGNO


def test_regime_pagina():
    """R-NAV-09: il regime si legge da navigazioneSito() e VISTE_RIDISEGNO
    insieme, mai dal nome di un pulsante; la lista e' quella del menu nuovo, nel
    suo ordine. Una pagina senza nessuna delle due dichiarazioni (P-89) e una con
    la lista del ridisegno di ottobre (P-118) sono pagine di prima, rosse con il
    motivo, come una a meta'; il documento di studio vive in index.html e
    app.html non dichiara il regime. Provato al contrario su pagine finte, e su
    copie dei siti di v0.31.0 e di v0.36.0 in test_copia_del_sito()."""
    c = canonico()
    check('il documento di studio e\' nel regime del menu nuovo: «%s», canonico %s' % (c['regime'], c['nome']), not c['motivo'], c['motivo'])
    check('site/app.html non dichiara il regime', regime_della_pagina(leggi('app.html'))[0] != 'porte',
          'il documento di studio vive in index.html: app.html e\' la porta (ridisegno §3.2)')
    check('il canonico e\' index.html', c['nome'] == 'index.html', c['nome'])
    porte = "function navigazioneSito(r) { return r; }\nconst VISTE_RIDISEGNO = ['home', 'esame', 'allenati', 'carteggio', 'statistiche'];"
    check('il regime si riconosce dalle due dichiarazioni insieme, con la lista del menu nuovo', regime_della_pagina(porte)[0] == 'porte', regime_della_pagina(porte))
    di_prima = regime_della_pagina("function altro() {}")
    check('e senza nessuna delle due e\' la pagina di prima, con il motivo', di_prima[0] == 'di prima' and 'P-81' in di_prima[1], di_prima)
    ottobre = porte.replace("'home', 'esame', 'allenati', 'carteggio', 'statistiche'", "'home', 'allenati', 'esame', 'progressi'")
    del_ridisegno = regime_della_pagina(ottobre)
    check('e con la lista del ridisegno di ottobre e\' la pagina di prima, con il motivo (P-118)',
          del_ridisegno[0] == 'di prima' and 'ridisegno di ottobre' in del_ridisegno[1] and 'B-5a' in del_ridisegno[1], del_ridisegno)
    check('e con una sola e\' a meta\'', regime_della_pagina(porte.split('\n')[1])[0] == 'a metà'
          and regime_della_pagina("function navigazioneSito(r) { return r; }")[0] == 'a metà')
    check('e la lista di ottobre senza navigazioneSito() e\' a meta\'', regime_della_pagina(ottobre.split('\n')[1])[0] == 'a metà')
    check('e una dichiarazione in un commento non conta', regime_della_pagina('// ' + porte.replace('\n', '\n// '))[0] == 'di prima')
    altro = porte.replace("'esame', 'allenati'", "'allenati', 'esame'")
    check('e le stesse cinque in un altro ordine sono a meta\', con il motivo', regime_della_pagina(altro)[0] == 'a metà' and 'ordine' in regime_della_pagina(altro)[1], regime_della_pagina(altro))
    check('e con una lista diversa e\' a meta\'', regime_della_pagina(porte.replace("'carteggio', ", ''))[0] == 'a metà')
    check('e la lista di C-0 (Simulazione · Quiz · Carteggio · Statistiche) e\' a meta\'',
          regime_della_pagina(porte.replace("'esame', 'allenati', 'carteggio'", "'simulazione', 'quiz', 'carteggio'"))[0] == 'a metà')
    # Il banco sotto Node legge il regime con la stessa regola: sulla pagina di
    # riferimento le due dichiarazioni, e con una tolta il suo rosso lo dice.
    check('la pagina di riferimento del banco della navigazione e\' nel regime del menu nuovo', regime_della_pagina(RIFERIMENTO_PORTE.read_text(encoding='utf-8'))[0] == 'porte')
    check('e quella del client anche', regime_della_pagina(RIFERIMENTO_CLIENT.read_text(encoding='utf-8'))[0] == 'porte')


def test_porta_app():
    """R-NAV-12: site/app.html e' una porta statica di compatibilita' —
    niente banca, archivio o client, un location.replace() verso
    /?sezione=allenati, il frammento letto in memoria e tolto, il link «Apri
    Allenati» per chi non ha lo script, il suo titolo. Fino a P-89 c'era anche
    il regime di prima, dove app.html era l'app; fino a P-118 la porta del
    ridisegno, verso Allenati · Quiz. La regola e' provata al contrario su una
    porta finta, sulla porta del ridisegno e, in test_copia_del_sito(),
    sull'app di v0.31.0 messa al posto della porta."""
    app = leggi('app.html')
    difetti = e_porta(app)
    check('site/app.html e\' la porta di compatibilita\'', not difetti, '; '.join(difetti))
    porta_rif = PORTA_RIFERIMENTO.read_text(encoding='utf-8')
    check('la porta di riferimento passa la regola della porta', not e_porta(porta_rif), '; '.join(e_porta(porta_rif)))
    porta = ('<!doctype html><title>Apri Allenati · Rotta Giusta</title>'
             '<p><a href="/?sezione=allenati">Apri Allenati</a></p>'
             '<script>const h = location.hash; history.replaceState(null, "", location.pathname);'
             'location.replace("/?sezione=allenati" + h);</script>')
    check('una porta finta passa la regola della porta', not e_porta(porta), '; '.join(e_porta(porta)))
    # La porta del ridisegno, verso il segmento Quiz (v0.32.0–v0.36.0): non e' piu' la porta.
    del_ridisegno = porta.replace('/?sezione=allenati', '/?sezione=allenati&amp;segmento=quiz', 1).replace(
        'location.replace("/?sezione=allenati"', 'location.replace("/?sezione=allenati&segmento=quiz"')
    check('la regola della porta prende la porta del ridisegno, verso Allenati · Quiz',
          any('/?sezione=allenati' in d for d in e_porta(del_ridisegno)), e_porta(del_ridisegno))
    for cosa, rotta in (('senza il link', porta.replace('Apri Allenati</a>', 'Vai</a>')),
                        ('con il client', porta.replace('<script>', '<script>\nfunction indirizzoApi(l) {}\n')),
                        ('senza replace', porta.replace('location.replace(', 'console.log(')),
                        ('con un altro titolo', porta.replace('Apri Allenati · Rotta Giusta', 'La palestra · Rotta Giusta')),
                        ('che non toglie il frammento', porta.replace('history.replaceState(null, "", location.pathname);', ''))):
        check('la regola della porta prende una porta %s' % cosa, bool(e_porta(rotta)))


# --- RG_SITO, provato contro se' stesso (P-84) -------------------------------------
#
# P-81 si e' fermato il 17 ottobre 2026 (ridisegno-progetto §10.1, «P-81 —
# blocco del collaudo sulla copia»): con RG_PAGINA sulla pagina di riferimento
# del ridisegno, test_porta_app leggeva ancora site/app.html, cioe' l'app di
# oggi, e il banco del client serviva /app da site/. Una copia del canonico non
# si collaudava insieme alla sua porta, al manifest e alle pagine legali. Da qui
# RG_SITO=<cartella>, che sta per site/ intera; e questo controllo lo tiene fermo
# a ogni esecuzione: le due suite che leggono il sito lo leggono dalla copia, il
# regime si legge dalla copia, una porta rotta e la porta di oggi sono rosse per
# la porta, e una copia che non c'e' e' un rosso detto, non un ripiego su site/.

def copia_del_sito(cartella, index=None, app=None):
    """Una copia di site/ in `cartella`. Con `index`, una copia nel ridisegno: il
    canonico e la porta dati, `start_url` a / e le pagine legali che tornano a /,
    come P-81 le scrivera'. Restituisce la cartella."""
    import shutil
    d = Path(cartella)
    shutil.copytree(RADICE / 'site', d)
    if index is not None:
        (d / 'index.html').write_text(index, encoding='utf-8')
        man = json.loads((d / 'manifest.json').read_text(encoding='utf-8'))
        man['start_url'] = '/'
        (d / 'manifest.json').write_text(json.dumps(man, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        for f in ('privacy.html', 'avvertenza.html'):
            t = (d / f).read_text(encoding='utf-8')
            (d / f).write_text(t.replace('href="/app"', 'href="/"'), encoding='utf-8')
    if app is not None:
        (d / 'app.html').write_text(app, encoding='utf-8')
    return d


SONDA_INTERFACCIA = r'''
import json, sys
sys.path.insert(0, sys.argv[1])
import test_interfaccia as t
t.test_porta_app()
print(json.dumps({'sito': str(t.SITE), 'regime': t.regime(), 'nome': t.nome_canonico(),
                  'porta': t.leggi('app.html'), 'falliti': t.falliti}))
'''
SONDA_REGIME = r'''
import json, sys
sys.path.insert(0, sys.argv[1])
import test_interfaccia as t
t.test_viste_dichiarate()
t.test_regime_pagina()
print(json.dumps({'sito': str(t.SITE), 'regime': t.regime(), 'falliti': t.falliti}))
'''
SONDA_DATI = r'''
import json, sys
sys.path.insert(0, sys.argv[1])
import test_dati as t
t.test_indirizzi()
print(json.dumps({'sito': str(t.SITE), 'falliti': t.falliti}))
'''
SONDA_BANCO = "import('./tests/sito.mjs').then((s) => console.log(JSON.stringify({ sito: s.SITE, motore: s.MOTORE })))" \
              ".catch((e) => { console.log(JSON.stringify({ errore: e.message })); })"


def sonda(comando, ambiente, json_out=True):
    """Un processo a parte con RG_SITO e RG_PAGINA come dice `ambiente`, e
    nient'altro di quelli di chi lancia: (codice d'uscita, uscita). Il processo
    ha un gruppo suo, e a tempo scaduto si ferma tutto il gruppo: un banco in
    Node rimasto acceso terrebbe la 8620 (misurato, alla prima stesura)."""
    import signal
    env = {k: v for k, v in os.environ.items() if k not in ('RG_SITO', 'RG_PAGINA')}
    env.update(ambiente)
    env['RG_SONDA'] = '1'
    try:
        p = subprocess.Popen(comando, env=env, cwd=str(RADICE), stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                             text=True, start_new_session=True)
        out, err = p.communicate(timeout=120)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        p.communicate()
        return None, ('' if not json_out else {'errore': 'a tempo scaduto: 120 s'})
    except OSError as e:
        return None, (str(e) if not json_out else {'errore': str(e)})
    if not json_out:
        return p.returncode, out + err
    try:
        return p.returncode, json.loads(out.strip().splitlines()[-1])
    except (ValueError, IndexError):
        return p.returncode, {'errore': (err or out)[-600:]}


SONDA_FERMO = r'''
import sys
sys.path.insert(0, sys.argv[1])
import test_interfaccia as t
t.fermati_se_il_sito_manca()
print('nessun errore del sito')
'''


def test_copia_del_sito():
    import tempfile
    if os.environ.get('RG_SONDA'):
        # Dentro una sonda non si rifanno le sonde: alla prima stesura una suite
        # lanciata in una sonda rilanciava le sue, senza fine.
        return
    tests = str(RADICE / 'tests')
    rif = RIFERIMENTO_CLIENT.read_text(encoding='utf-8')
    porta = PORTA_RIFERIMENTO.read_text(encoding='utf-8')
    with tempfile.TemporaryDirectory(prefix='rg-sito-') as tmp:
        tmp = Path(tmp).resolve()
        # 1. Il blocco di P-81: la pagina di riferimento del client e la sua
        # porta in una copia di site/. Tutto si legge dalla copia.
        copia = copia_del_sito(tmp / 'riferimento', index=rif, app=porta)
        _, i = sonda([sys.executable, '-c', SONDA_INTERFACCIA, tests], {'RG_SITO': str(copia)})
        check('RG_SITO: test_interfaccia legge il sito dalla copia', i.get('sito') == str(copia), i.get('sito') or i.get('errore'))
        check('RG_SITO: il regime si legge dalla copia, ed e\' quello del menu nuovo', i.get('regime') == 'porte', i.get('regime'))
        check('RG_SITO: il canonico della copia e\' index.html', i.get('nome') == 'index.html', i.get('nome'))
        check('RG_SITO: la porta letta e\' quella della copia, non site/app.html', i.get('porta') == porta,
              'site/app.html di oggi' if i.get('porta') == leggi_repo('app.html') else (i.get('errore') or 'un\'altra'))
        check('RG_SITO: test_porta_app e\' verde sulla porta della copia', i.get('falliti') == [], i.get('falliti') or i.get('errore'))
        _, d = sonda([sys.executable, '-c', SONDA_DATI, tests], {'RG_SITO': str(copia)})
        check('RG_SITO: test_dati legge il sito dalla copia', d.get('sito') == str(copia), d.get('sito') or d.get('errore'))
        check('RG_SITO: test_indirizzi e\' verde sulla copia, manifest compreso', d.get('falliti') == [], d.get('falliti') or d.get('errore'))
        _, b = sonda(['node', '-e', SONDA_BANCO], {'RG_SITO': str(copia)})
        check('RG_SITO: i banchi in Node leggono e servono la copia', b.get('sito') == str(copia), b.get('sito') or b.get('errore'))
        check('RG_SITO: i banchi in Node prendono il motore della copia',
              b.get('motore') == (copia / 'engine.js').as_uri(), b.get('motore') or b.get('errore'))
        # 2. Al contrario: una porta rotta e' rossa per la porta, nelle due suite.
        rotta = copia_del_sito(tmp / 'porta-rotta', index=rif, app=porta.replace('Apri Allenati</a>', 'Vai</a>'))
        _, i = sonda([sys.executable, '-c', SONDA_INTERFACCIA, tests], {'RG_SITO': str(rotta)})
        check('RG_SITO al contrario: una porta senza «Apri Allenati» e\' rossa per la porta',
              any('porta di compatibilita' in f and 'Apri Allenati' in f for f in i.get('falliti', [])), i.get('falliti') or i.get('errore'))
        _, d = sonda([sys.executable, '-c', SONDA_DATI, tests], {'RG_SITO': str(rotta)})
        check('RG_SITO al contrario: e test_indirizzi la nomina',
              any('porta di compatibilita' in f and 'Apri Allenati' in f for f in d.get('falliti', [])), d.get('falliti') or d.get('errore'))
        # 3. E l'app di prima del ridisegno al posto della porta: rossa come lo
        # era per P-81, perche' e' l'app e non una porta. Si prende dal tag
        # v0.31.0, l'ultimo rilascio con l'app, e non da site/app.html: dopo la
        # merge di P-81 site/app.html e' la porta, e la controprova pretendeva
        # che la porta giusta fosse rossa (§10.1 del progetto, 20 ottobre 2026).
        try:
            vecchia = subprocess.run(['git', 'show', 'v0.31.0:site/app.html'], cwd=str(RADICE),
                                     capture_output=True, text=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError) as e:
            vecchia = None
            check('RG_SITO al contrario: l\'app di prima si legge dal tag v0.31.0', False,
                  'git show v0.31.0:site/app.html: %s' % (getattr(e, 'stderr', '') or e))
        oggi = copia_del_sito(tmp / 'porta-di-oggi', index=rif, app=vecchia)
        _, i = sonda([sys.executable, '-c', SONDA_INTERFACCIA, tests], {'RG_SITO': str(oggi)})
        check('RG_SITO al contrario: con l\'app di prima (v0.31.0) come porta e\' rosso come per P-81',
              any('porta di compatibilita' in f and 'importa /engine.js' in f and 'indirizzoApi' in f for f in i.get('falliti', [])),
              i.get('falliti') or i.get('errore'))
        _, d = sonda([sys.executable, '-c', SONDA_DATI, tests], {'RG_SITO': str(oggi)})
        check('RG_SITO al contrario: e test_indirizzi lo dice',
              any('porta di compatibilita' in f for f in d.get('falliti', [])), d.get('falliti') or d.get('errore'))
        # 4. Il sito di prima del ridisegno, quello di v0.31.0 — la Home, l'app,
        # il manifest e le pagine legali che P-81 ha sostituito —: dalla merge
        # di P-81 e' rosso, con il motivo, in tutte e due le suite (P-89). Prima
        # di togliere il regime di prima passava l'interfaccia con 3.002
        # verifiche su 3.015 e i dati con 230 su 230.
        prima = copia_del_sito(tmp / 'prima')
        letti = True
        for f in ('index.html', 'app.html', 'manifest.json', 'privacy.html', 'avvertenza.html'):
            try:
                (prima / f).write_text(subprocess.run(['git', 'show', 'v0.31.0:site/' + f], cwd=str(RADICE),
                                                      capture_output=True, text=True, check=True).stdout, encoding='utf-8')
            except (OSError, subprocess.CalledProcessError) as e:
                letti = False
                check('il sito di prima si legge dal tag v0.31.0: %s' % f, False, getattr(e, 'stderr', '') or str(e))
        if letti:
            _, i = sonda([sys.executable, '-c', SONDA_REGIME, tests], {'RG_SITO': str(prima)})
            check('il sito di prima del ridisegno (v0.31.0) e\' rosso: il regime letto e\' «di prima»', i.get('regime') == 'di prima',
                  i.get('regime') or i.get('errore'))
            check('e il rosso dice perche\', in test_interfaccia', any('P-81' in f and 'navigazioneSito' in f for f in i.get('falliti', [])),
                  i.get('falliti') or i.get('errore'))
            _, d = sonda([sys.executable, '-c', SONDA_DATI, tests], {'RG_SITO': str(prima)})
            check('e in test_dati, al primo controllo di test_indirizzi', any('P-81' in f and 'navigazioneSito' in f for f in d.get('falliti', [])),
                  d.get('falliti') or d.get('errore'))
        # 4-bis. Il sito del ridisegno, quello di v0.36.0 — l'ultimo rilascio a
        # quattro sezioni, la Home, la porta, il manifest e le pagine legali che
        # P-116 ha sostituito —: dalla merge di B-5a e' rosso, con il motivo, in
        # tutte e due le suite (P-118). Prima di togliere il regime del ridisegno
        # passava l'interfaccia con 6.797 verifiche su 6.915 — i 118 rossi tutti
        # delle righe «Lo chiude B-5b», che su quella pagina non valgono, e del
        # motore di v0.36.0 senza il modo «scelta» di P-115 — e i dati con 268 su 268.
        ridisegno = copia_del_sito(tmp / 'ridisegno')
        letti = True
        for f in ('index.html', 'app.html', 'manifest.json', 'privacy.html', 'avvertenza.html'):
            try:
                (ridisegno / f).write_text(subprocess.run(['git', 'show', 'v0.36.0:site/' + f], cwd=str(RADICE),
                                                          capture_output=True, text=True, check=True).stdout, encoding='utf-8')
            except (OSError, subprocess.CalledProcessError) as e:
                letti = False
                check('il sito del ridisegno si legge dal tag v0.36.0: %s' % f, False, getattr(e, 'stderr', '') or str(e))
        if letti:
            _, i = sonda([sys.executable, '-c', SONDA_REGIME, tests], {'RG_SITO': str(ridisegno)})
            check('il sito del ridisegno (v0.36.0) e\' rosso: il regime letto e\' «di prima»', i.get('regime') == 'di prima',
                  i.get('regime') or i.get('errore'))
            check('e il rosso dice perche\', in test_interfaccia', any('ridisegno di ottobre' in f and 'B-5a' in f for f in i.get('falliti', [])),
                  i.get('falliti') or i.get('errore'))
            _, d = sonda([sys.executable, '-c', SONDA_DATI, tests], {'RG_SITO': str(ridisegno)})
            check('e in test_dati, al primo controllo di test_indirizzi', any('ridisegno di ottobre' in f and 'B-5a' in f for f in d.get('falliti', [])),
                  d.get('falliti') or d.get('errore'))
            check('e la porta del ridisegno, verso Allenati · Quiz, e\' rossa per la porta', any('porta di compatibilita' in f and '/?sezione=allenati' in f for f in d.get('falliti', [])),
                  d.get('falliti') or d.get('errore'))
        # 5. Una copia che non c'e', una senza index.html, e le due variabili
        # insieme: un rosso che lo dice, in tutte e due le suite e nei banchi.
        vuota = tmp / 'senza-index'
        vuota.mkdir()
        casi = [('una cartella che non esiste', {'RG_SITO': str(tmp / 'non-esiste')}, 'non esiste'),
                ('una cartella senza index.html', {'RG_SITO': str(vuota)}, 'index.html'),
                ('RG_SITO e RG_PAGINA insieme', {'RG_SITO': str(copia), 'RG_PAGINA': str(RIFERIMENTO_CLIENT)}, 'insieme')]
        for cosa, amb, parola in casi:
            # test_interfaccia si ferma prima di ogni controllo: si prova la
            # guardia che main() chiama per prima, non la suite intera.
            c, out = sonda([sys.executable, '-c', SONDA_FERMO, tests], amb, json_out=False)
            check('RG_SITO: %s e\' un rosso detto da test_interfaccia' % cosa,
                  c == 1 and parola in out and 'nessun errore del sito' not in out, '%s: %s' % (c, out[-300:]))
            c, out = sonda([sys.executable, str(RADICE / 'tests' / 'test_dati.py')], amb, json_out=False)
            check('RG_SITO: %s e\' un rosso detto da test_dati' % cosa,
                  c == 1 and parola in out and 'verifiche passate' not in out, '%s: %s' % (c, out[-300:]))
            _, b = sonda(['node', '-e', SONDA_BANCO], amb)
            check('RG_SITO: %s e\' un errore detto anche dai banchi in Node' % cosa,
                  parola in (b.get('errore') or '') and not b.get('sito'), json.dumps(b))


def leggi_repo(p):
    """Un file di site/ del repo, qualunque sia RG_SITO."""
    return (RADICE / 'site' / p).read_text(encoding='utf-8')


def banco_ridisegno(testo):
    """Le verifiche del ridisegno, eseguite sotto Node sulla pagina data (tests/ridisegno.mjs)."""
    try:
        p = subprocess.run(['node', str(BANCO_RIDISEGNO)], input=json.dumps({'pagina': testo}),
                           capture_output=True, text=True, timeout=120)
        out = json.loads(p.stdout) if p.returncode == 0 else None
    except (OSError, ValueError, subprocess.TimeoutExpired) as e:
        return [{'gruppo': 'regime', 'nome': 'il banco del ridisegno parte', 'ok': False, 'extra': str(e)}]
    if out is None:
        return [{'gruppo': 'regime', 'nome': 'il banco del ridisegno parte', 'ok': False,
                 'extra': (p.stderr or '').strip()[-400:]}]
    return out


_RID_APP = None
_RID_RIF = None


def ridisegno_app():
    global _RID_APP
    if _RID_APP is None:
        _RID_APP = banco_ridisegno(pagina())
    return _RID_APP


def ridisegno_riferimento():
    global _RID_RIF
    if _RID_RIF is None:
        _RID_RIF = banco_ridisegno(RIFERIMENTO_RIDISEGNO.read_text(encoding='utf-8'))
    return _RID_RIF


def registra_ridisegno(gruppi):
    """Le verifiche della pagina vera e il conto contro la pagina di riferimento.
    Fino a P-89, sulla pagina di prima del ridisegno un controllo solo diceva che
    il banco non si applicava."""
    v, rif = ridisegno_app(), ridisegno_riferimento()
    for x in v:
        if x['gruppo'] in gruppi:
            check('ridisegno %s: %s' % (x['gruppo'], x['nome']), x['ok'], x.get('extra', ''))
    for g in gruppi:
        n, attese = sum(x['gruppo'] == g for x in v), sum(x['gruppo'] == g for x in rif)
        check('ridisegno: il gruppo «%s» ha fatto tutte le verifiche' % g, attese > 0 and n >= attese,
              'troppo poche verifiche (%d su %d): il banco si e\' fermato prima' % (n, attese))


def test_ridisegno_navigazione():
    """R-NAV-10: navigazioneSito() come funzione — le cinque sezioni, gli alias
    del §2.3, /app, /allenati, il gettone, i legali, l'attivita' in corso —, e la
    statica delle cinque sezioni, della barra, di Esame e del Carteggio."""
    registra_ridisegno(('regime', 'struttura', 'navigazione'))


def test_ridisegno_raccordi():
    """R-NAV-11: i raccordi aggiuntivi eseguiti contro il motore vero — la
    simulazione da Esame, con E.simulazione() e la vela di meta.prove.vela.n, la
    ricerca per numero com'e' digitata, il permesso di un gesto con il server che
    si ha davanti. Fino a B-5b c'erano anche il breve e i segnalibri (P-119): le
    loro porte sono uscite, e le tengono i raccordi delle due porte."""
    registra_ridisegno(('simulazione', 'ricerca', 'gesto'))


# Le rotture della pagina di riferimento del ridisegno: (che cosa, sostituzioni,
# parola che il rosso deve contenere). Sono quelle del §10.1 che un banco sotto
# Node vede; quelle del browser — documento che ricarica, filtri e scroll
# perduti, dati in storage, timer nel legale — sono di P-82.
# Fino a P-118 stavano sulla pagina di riferimento del ridisegno, a quattro
# sezioni; sono passate su quella del menu nuovo. Delle ventotto, ventuno si
# applicano com'erano; sei sono riscritte sulla pagina nuova (gli alias diag e
# cart, il gettone, la vista di prima, «Inizia la prova» fuori da Esame, la lista
# delle viste); una e' tolta, «un segmento in meno», perche' il menu nuovo non ha
# segmenti, e «un segmento rimasto» di ROTTURE_PORTE prende il suo posto. Una e'
# nuova: la lista di ottobre. Le otto della barra (ROTTURE_BARRA) vanno con lei:
# cinque com'erano, tre riscritte sulla barra a cinque link.
ROTTURE_RIDISEGNO = [
    ('produce /allenati, che una ricarica paga con un 404',
     [("const canon = sezione === 'home' && pezzi.length === 1 ? '/' : '/?' +", "const canon = sezione === 'home' && pezzi.length === 1 ? '/' : '/' + sezione + '?' +")],
     'rotta che il server non serve'),
    ('l\'alias diag porta alla Home', [("diag: { sezione: 'statistiche' },", "diag: { sezione: 'home' },")], '/?sezione=diag'),
    ('l\'alias cart apre Allenati', [("cart: { sezione: 'carteggio' },", "cart: { sezione: 'allenati' },")], '/?sezione=cart'),
    ('il gettone resta nell\'indirizzo',
     [("return { sezione, attivita, fase: faseOut, pannello, ritorno: c.tappa || null, effetto, motivo, url: canon, gettone };",
       "return { sezione, attivita, fase: faseOut, pannello, ritorno: c.tappa || null, effetto, motivo, url: canon + u.hash, gettone };")],
     'gettone'),
    ('un runner si apre da un indirizzo',
     [("if (fase != null && fase !== 'preparazione') { effetto = 'indisponibile'; motivo = 'attivita non disponibile'; }", "")],
     'attivita non disponibile'),
    ('un parametro sconosciuto si ignora',
     [("for (const k of u.searchParams.keys()) if (!PARAMETRI.includes(k)) return indisponibile('parametro sconosciuto');", "")],
     'parametro sconosciuto'),
    ('con l\'attivita\' in corso un tocco non chiede di uscire',
     [("if (c.attivita && c.attivita.stato === 'in corso') effetto = 'chiedi-uscita';\n    else if", "if (false) effetto = 'chiedi-uscita';\n    else if")],
     'chiede di uscire'),
    ('un legale caricato lo serve il canonico',
     [("if (evento === 'carica') return indisponibile('rotta non servita');\n    const t = c.tappa", "const t = c.tappa")],
     'file autonomo'),
    # Le due rotture della simulazione che teneva il banco delle cinque
    # intenzioni (ROTTURE, P-06), uscito con MODI in B-5b (P-119).
    ('la simulazione base pesca a caso con estrai', [('E.simulazione(items, prog, oggi, fonte.pesi, conf.seme)', 'E.estrai(items, prog, oggi, 20, conf.seme)')],
     'una E.simulazione()'),
    ('la prova vela scrive 5 a mano', [('fonte.prove.vela.n, conf.seme)', '5, conf.seme)')], 'meta.prove.vela.n'),
    ('la ricerca perde un numero ripetuto',
     [("return E.cercaNumero(banca, testo, { kind });\n}", "const r = E.cercaNumero(banca, testo, { kind });\n  return { ...r, esatti: r.esatti.slice(0, 1), quanti: r.esatti.slice(0, 1).length + r.parziali.length };\n}")],
     'duplicati'),
    ('la ricerca perde gli oscurati', [("return E.cercaNumero(banca, testo, { kind });\n}", "return { ...E.cercaNumero(banca, testo, { kind }), oscurati: [] };\n}")], 'oscurati'),
    ('la ricerca normalizza il testo in pagina', [("return E.cercaNumero(banca, testo, { kind });\n}", "return E.cercaNumero(banca, String(testo).trim(), { kind });\n}")], 'nessun parser'),
    ('«Svista» scritta a un server di prima',
     [("const tipi = fonte.accesso === 'account' ? (fonte.io && Array.isArray(fonte.io.tipi_riga) ? fonte.io.tipi_riga : null) : fonte.tipiRiga;", "const tipi = fonte.tipiRiga;")],
     'tipi del server'),
    ('un gesto rifiutato detto scrivibile', [("return { scrivibile: motivo === null, motivo };", "return { scrivibile: true, motivo };")], 'scrivibile false'),
    ('una vista di prima lasciata nel file',
     [('<section class="view" id="v-statistiche">', '<section class="view" id="v-quiz"></section>\n<section class="view" id="v-statistiche">')],
     'nessun\'altra'),
    *ROTTURE_BARRA,
    ('la simulazione fuori da Esame',
     [('  <button id="esame-start" data-ruolo="principale">Inizia la prova</button>\n', '')],
     'Inizia la prova'),
    ('una porta verso niente', [('<button data-breve>Allenati con 10 domande</button>', '<button data-v="rotta">Rotta</button>')], 'porte verso niente'),
    ('VISTE_RIDISEGNO con quattro sezioni', [("const VISTE_RIDISEGNO = ['home', 'esame', 'allenati', 'carteggio', 'statistiche'];",
                                             "const VISTE_RIDISEGNO = ['home', 'esame', 'allenati', 'statistiche'];")], 'VISTE_RIDISEGNO'),
    ('VISTE_RIDISEGNO con la lista del ridisegno di ottobre', [("const VISTE_RIDISEGNO = ['home', 'esame', 'allenati', 'carteggio', 'statistiche'];",
                                                               "const VISTE_RIDISEGNO = ['home', 'allenati', 'esame', 'progressi'];")], 'ridisegno di ottobre'),
    ('navigazioneSito() che manca', [("function navigazioneSito(richiesta) {", "function navigazioneSitoAltrove(richiesta) {")], 'navigazioneSito'),
    ('un raccordo che manca', [("function permessoGesto(riga, fonte) {", "function permessoGestoAltrove(riga, fonte) {")], 'permessoGesto'),
    ('un raccordo che legge uno stato globale',
     [("const { items, prog, oggi } = fonte;\n  const prova", "const { items, oggi } = fonte; const prog = S.prog;\n  const prova")],
     'lancia'),
]


def test_ridisegno_provato_al_contrario():
    """R-NAV-13: il banco della navigazione contro se' stesso — la pagina di
    riferimento lo passa per intero, ogni rottura e' rossa per il suo motivo, e
    il regime letto da Python e dal banco coincide anche sulle rotture che lo
    toccano. Fino a P-118 la pagina di riferimento era quella del ridisegno."""
    rif = RIFERIMENTO_PORTE.read_text(encoding='utf-8')
    v = ridisegno_riferimento()
    rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in v if not x['ok']]
    check('la pagina di riferimento passa il banco della navigazione', not rossi, '; '.join(rossi[:3]))
    check('il banco della navigazione ha eseguito navigazione e raccordi, non solo letto i nomi', len(v) >= 150, 'solo %d verifiche' % len(v))
    for g in GRUPPI_RIDISEGNO:
        check('il banco della navigazione ha verifiche del gruppo «%s»' % g, any(x['gruppo'] == g for x in v))
    for cosa, sostituzioni, atteso in ROTTURE_RIDISEGNO:
        rotta = rif
        for vecchio, nuovo in sostituzioni:
            check('rottura della navigazione «%s»: si applica alla pagina di riferimento' % cosa, vecchio in rotta,
                  'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
            rotta = rotta.replace(vecchio, nuovo, 1)
        if rotta == rif:
            continue
        vr = banco_ridisegno(rotta)
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura della navigazione «%s»: il banco diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura della navigazione «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi), 'rossi: ' + '; '.join(rossi[:3]))
        if 'VISTE_RIDISEGNO' in cosa or 'navigazioneSito' in cosa:
            atteso_py = 'di prima' if 'ottobre' in cosa else 'a metà'
            check('rottura della navigazione «%s»: anche il regime letto da Python e\' «%s»' % (cosa, atteso_py), regime_della_pagina(rotta)[0] == atteso_py,
                  regime_della_pagina(rotta)[0])


# --- 5-quinquies. il regime «porte», sotto Node (P-113, B-4a) ---------------------
#
# docs/porte-progetto.md §7.1, §7.2 e §7.8: il banco del ridisegno legge il
# regime dalla lista di VISTE_RIDISEGNO, e nel regime «porte» guarda le cinque
# sezioni, la barra a cinque link, nessun segmento, Esame come preparazione con
# il selettore della vela, il Carteggio con la Simulazione d'esame come prima
# porta; esegue navigazioneSito() sulla tabella del §2.3 — gli alias della
# stesura di P-107 compresi — e velaDiPartenza() sulle scelte. La pagina vera e'
# ancora nel «ridisegno»: qui gira sulla pagina di riferimento e sulle sue
# rotture, e fino alla merge di B-5a la pagina vera passa i controlli di prima.

_RID_PORTE = None


def porte_riferimento():
    global _RID_PORTE
    if _RID_PORTE is None:
        _RID_PORTE = banco_ridisegno(RIFERIMENTO_PORTE.read_text(encoding='utf-8'))
    return _RID_PORTE


def test_porte_navigazione():
    """R-NAV-03, 06, 10 nel regime «porte»: la pagina di riferimento passa la
    statica e navigazioneSito() sui casi del §2.3 e del §7.1, e i raccordi di
    oggi, che restano fino a B-5b."""
    v = porte_riferimento()
    rossi = [x['gruppo'] + ' ' + x['nome'] + ' — ' + x.get('extra', '') for x in v if not x['ok']]
    check('porte: la pagina di riferimento passa il banco del ridisegno nel regime «porte»', not rossi, '; '.join(rossi[:3]))
    for g in GRUPPI_PORTE:
        check('porte: il banco ha verifiche del gruppo «%s»' % g, any(x['gruppo'] == g for x in v))
    check('porte: il banco ha eseguito la tabella del §2.3, non solo letto i nomi', sum(x['gruppo'] == 'navigazione' for x in v) >= 45,
          'solo %d verifiche di navigazione' % sum(x['gruppo'] == 'navigazione' for x in v))


def test_porte_vela_di_partenza():
    """R-ESAME-01, la funzione: velaDiPartenza(scelte) acceso solo con «Anche
    vela», un booleano, senza il conseguimento, senza lo stato della pagina."""
    v = porte_riferimento()
    vv = [x for x in v if x['gruppo'] == 'vela']
    check('porte: velaDiPartenza() si esegue sulle nove combinazioni di scelte', len(vv) >= 18, '%d verifiche' % len(vv))
    for x in vv:
        check('porte vela: %s' % x['nome'], x['ok'], x.get('extra', ''))


_VELA = "  return !!scelte && scelte.abilitazione === 'vela';"
ROTTURE_PORTE = [
    ('la barra senza Carteggio', [('<a href="/?sezione=carteggio" data-v="carteggio"><span>Carteggio</span></a>', '')], 'cinque voci'),
    ('la barra nell\'ordine di ottobre', [('<a href="/?sezione=esame" data-v="esame"><span>Esame</span></a><a href="/?sezione=allenati" data-v="allenati"><span>Allenati</span></a>',
                                          '<a href="/?sezione=allenati" data-v="allenati"><span>Allenati</span></a><a href="/?sezione=esame" data-v="esame"><span>Esame</span></a>')], 'cinque voci, in ordine'),
    ('Statistiche verso l\'indirizzo di Progressi', [('<a href="/?sezione=statistiche" data-v="statistiche">', '<a href="/?sezione=progressi" data-v="statistiche">')], 'diverso dal canonico /?sezione=statistiche'),
    ('un segmento rimasto in Allenati', [('<section class="view" id="v-allenati"><h1>Allenati</h1>', '<section class="view" id="v-allenati"><h1>Allenati</h1>\n  <div role="tablist"><button data-segmento="quiz">Quiz</button></div>')], 'nessun segmento'),
    ('la vista di Progressi lasciata nel file', [('<section class="view" id="v-statistiche">', '<section class="view" id="v-progressi"></section>\n<section class="view" id="v-statistiche">')], 'nessuna vista di ieri'),
    ('il selettore della vela e\' un pulsante senza stato', [('<button id="esame-vela" role="switch" aria-checked="false" data-vela></button>', '<button id="esame-vela" data-vela></button>')], 'interruttore'),
    ('il «5» scritto a mano', [("b.textContent = 'Aggiungi le ' + n + ' domande di vela';", "b.textContent = 'Aggiungi le 5 domande di vela';")], 'scritto a mano'),
    ('la prova di carteggio resta in Esame', [('  <button id="esame-start" data-ruolo="principale">Inizia la prova</button>', '  <button id="esame-start" data-ruolo="principale">Inizia la prova</button>\n  <button data-cporta="prova">Prova di carteggio</button>')], 'si simula nel Carteggio'),
    ('Esame apre ancora una preparazione', [('  <button id="esame-start" data-ruolo="principale">Inizia la prova</button>', '  <button id="esame-start" data-ruolo="principale">Inizia la prova</button>\n  <button data-modo="sim" data-prova="base">Simula il quiz base</button>')], 'preparazione a parte'),
    ('in Esame manca la riga sul carteggio', [('<p><a href="/?sezione=carteggio" data-v="carteggio" data-esame-carteggio>Il carteggio ha la sua Simulazione d\'esame nel Carteggio.</a></p>', '')], 'decisione 20'),
    ('nel Carteggio la Simulazione non e\' la prima porta', [('  <button data-cporta="prova" data-ruolo="principale">Prepara la simulazione</button>\n  <button data-cporta="allenati">Esercizi consigliati</button>',
                                                             '  <button data-cporta="allenati">Esercizi consigliati</button>\n  <button data-cporta="prova" data-ruolo="principale">Prepara la simulazione</button>')], 'prima porta'),
    ('nel Carteggio due porte piene', [('<button data-cporta="allenati">Esercizi consigliati</button>', '<button data-cporta="allenati" data-ruolo="principale">Esercizi consigliati</button>')], 'sola con data-ruolo'),
    ('nel Carteggio manca Scegli tu', [('  <button data-cporta="scegli">Scegli tu</button>\n', '')], 'Scegli tu'),
    ('«Sei tu a giudicare» dopo le porte', [('  <p>Tu svolgi gli esercizi sulla carta. Sei tu a giudicare: il sito non corregge il carteggio.</p>\n', ''),
                                           ('  <button id="c-start">Inizia la prova</button><button id="t-start">', '  <p>Sei tu a giudicare.</p>\n  <button id="c-start">Inizia la prova</button><button id="t-start">')], 'R-UX-03'),
    ('i Segnali fuori da Allenati', [('  <section id="segnali-riquadro"><h2>Segnali</h2><p>Extra banca.</p><button id="s-start">Gioca ai Segnali</button></section>\n', '')], 's-start'),
    ('l\'alias progressi porta alla Home', [("progressi: { sezione: 'statistiche' },", "progressi: { sezione: 'home' },")], '/?sezione=progressi'),
    ('il segmento Segnali di ieri perde la preparazione', [("segnali: { sezione: 'allenati', attivita: 'segnali' } };", "segnali: { sezione: 'allenati' } };")], 'segmento=segnali'),
    ('la prova di carteggio di P-107 diventa parametro sconosciuto', [("'prova-carteggio': { sezione: 'carteggio', attivita: 'prova' }, ", '')], 'prova-carteggio'),
    ('il ritorno porta ancora segmento', [("return { sezione, attivita, fase: faseOut, pannello, ritorno: c.tappa || null, effetto, motivo, url: canon, gettone };",
                                          "return { sezione, segmento: null, attivita, fase: faseOut, pannello, ritorno: c.tappa || null, effetto, motivo, url: canon, gettone };")], 'segmento esce'),
    ('un link di P-107 accende la vela', [("'quiz-vela': { sezione: 'esame' },", "'quiz-vela': { sezione: 'esame', attivita: 'vela' },"),
                                         ("const ATTIVITA = { allenati:", "const ATTIVITA = { esame: ['vela'], allenati:")], 'non accende la vela'),
    ('un segmento tradotto anche con una sezione nuova', [("if (sezione !== 'allenati' || !SEGMENTI_DI_IERI[segmento])", "if (!SEGMENTI_DI_IERI[segmento])")], 'sezione nuova'),
    ('un\'attivita\' in Esame accettata', [("const ATTIVITA = { allenati:", "const ATTIVITA = { esame: ['prova'], allenati:")], 'Esame e\' la preparazione'),
    ('/app al segmento Quiz di ieri', [("    sezione = 'allenati';\n  } else {", "    return { ...base, sezione: 'allenati', url: '/?sezione=allenati&segmento=quiz' };\n  } else {")], '/app'),
    ('velaDiPartenza guarda il conseguimento', [(_VELA, "  return !!scelte && (scelte.abilitazione === 'vela' || scelte.conseguimento === 'estensione_e12');")], 'conseguimento non conta'),
    ('velaDiPartenza ignora le scelte', [(_VELA, '  return false;')], 'acceso'),
    ('velaDiPartenza legge lo stato della pagina', [(_VELA, "  return !!S.vela.vela || (!!scelte && scelte.abilitazione === 'vela');")], 'lancia'),
    ('velaDiPartenza non restituisce un booleano', [(_VELA, "  return scelte && scelte.abilitazione === 'vela';")], 'booleano'),
    ('velaDiPartenza che manca', [('function velaDiPartenza(scelte) {', 'function velaDiPartenzaAltrove(scelte) {')], 'velaDiPartenza'),
    ('VISTE_RIDISEGNO con le cinque in un altro ordine', [("const VISTE_RIDISEGNO = ['home', 'esame', 'allenati', 'carteggio', 'statistiche'];",
                                                         "const VISTE_RIDISEGNO = ['home', 'allenati', 'esame', 'carteggio', 'statistiche'];")], 'con la lista del menu nuovo'),
]


def test_porte_provato_al_contrario():
    """R-NAV-13 nel regime «porte»: ogni rottura della pagina di riferimento si
    applica ed e' rossa per il suo motivo; sulla lista in un altro ordine anche
    il regime letto da Python e' a meta'."""
    rif = RIFERIMENTO_PORTE.read_text(encoding='utf-8')
    for cosa, sostituzioni, atteso in ROTTURE_PORTE:
        rotta = rif
        for vecchio, nuovo in sostituzioni:
            check('rottura del regime «porte» «%s»: si applica alla pagina di riferimento' % cosa, vecchio in rotta,
                  'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
            rotta = rotta.replace(vecchio, nuovo, 1)
        if rotta == rif:
            continue
        vr = banco_ridisegno(rotta)
        rossi = [x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura del regime «porte» «%s»: il banco diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura del regime «porte» «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi), 'rossi: ' + '; '.join(rossi[:3]))
        if 'VISTE_RIDISEGNO' in cosa:
            check('rottura del regime «porte» «%s»: anche il regime letto da Python e\' a meta\'' % cosa, regime_della_pagina(rotta)[0] == 'a metà', regime_della_pagina(rotta)[0])


# --- 5-sexies. il banco del client nel regime «porte» (P-113, B-4a) -----------------------
#
# docs/porte-progetto.md §7.8: la pagina di riferimento del client nel regime
# «porte», tests/pagina-client-porte.html, ha le cinque viste, la barra a cinque
# parole, Esame come preparazione con il selettore della vela, la Simulazione
# d'esame come prima porta del Carteggio e il modulo unico. Le porte dei quiz e
# della carta sono quelle di oggi, spostate sotto Allenati e Carteggio: le
# cambia B-4b. Ci girano i controlli che B-4a scrive — C-24 (R-ACC-87/88),
# N-01:esame con N-01:scelte esteso (R-ESAME-01), M-01 (R-PORTE-05, le righe del
# menu), i compiti 01, 05, 07, 08, 09, 10 e 12 di N-01, C-04, C-05, C-08, C-11
# e C-20 sul modulo unico, T-12 sulle superfici nuove, T-07 e T-13:distanze
# sulla barra a cinque voci —, ognuno provato contro se' stesso sulle rotture
# qui sotto. La pagina di riferimento del ridisegno resta finche' la pagina vera
# e' in quel regime: e' il precedente di P-82, che ha aggiunto la sua accanto a
# quella di prima, tolta da P-89 alla scadenza. Gli altri gruppi del client sulla
# pagina «porte» sono lavoro di B-4b e B-5a, e il §7.9 del progetto dice quali
# oggi non passano.
GRUPPI_PORTE_CLIENT = ['C-04', 'C-05', 'C-08', 'C-11', 'C-20', 'C-24', 'M-01', 'T-12', 'T-07:prova', 'T-13:distanze',
                       'N-01:scelte', 'N-01:esame', 'N-01:tragitti-H0', 'N-01:tragitti-H1', 'N-01:tragitti-HA',
                       # B-4b (P-114): le attivita' sulle porte nuove, che il §7.9 dava rosse.
                       'C-01', 'C-02', 'T-16', 'N-01:invito', 'N-01:ricerca',
                       # P-117: le parti di N-01 e T-15:fuoco che fino a qui erano solo del
                       # ridisegno (porte-progetto §7.11, famiglia 3).
                       'N-01:documento', 'N-01:indirizzi', 'N-01:cronologia', 'N-01:registrazione', 'N-01:stati', 'N-01:gesti', 'T-15:fuoco',
                       # P-117: le superfici di T-13 una per una, perche' una riga «Lo chiude
                       # B-5b» su T-13:superfici nomini una verifica che qui c'e' ed e' verde.
                       'T-13:superfici']
# Quante verifiche fa ogni gruppo arrivando in fondo, sulla pagina «porte».
VERIFICHE_PORTE = {'C-04': 20, 'C-05': 13, 'C-08': 18, 'C-08:cancella': 8, 'C-11': 8, 'C-20': 5,
                   'C-24:intestazione': 5, 'C-24:esistente': 1, 'C-24:invito': 2, 'C-24:ritorno': 1, 'M-01': 24,
                   'T-12:principale': 1, 'T-12:primo-schermo': 4, 'T-12:esame': 2, 'T-12:avviso': 4, 'T-12:scelte': 1, 'T-12:aggancio': 2,
                   'T-12:superfici': 15, 'T-07:prova': 6, 'T-13:distanze': 1, 'N-01:scelte': 11, 'N-01:esame': 15,
                   'N-01:tragitti-H0': 24, 'N-01:tragitti-H1': 24, 'N-01:tragitti-HA': 24,
                   'C-01': 28, 'C-02': 16, 'T-16': 4, 'N-01:invito': 11, 'N-01:ricerca': 11,
                   'N-01:documento': 16, 'N-01:indirizzi': 24, 'N-01:cronologia': 12, 'N-01:registrazione': 9,
                   'N-01:stati': 8, 'N-01:gesti': 15, 'T-15:fuoco': 1, 'T-13:superfici': 19}
# Le rotture della pagina di riferimento «porte»: (che cosa, gruppi, sostituzioni,
# parola che il rosso deve contenere).
ROTTURE_CLIENT_PORTE = [
    ('dall\'intestazione «Continua» prova prima la registrazione', ['C-24:intestazione'],
     [("return S.modulo.origine === 'invito' ? registra() : accedi();", 'return registra();')], 'prova prima l\'accesso'),
    ('dopo il 401 l\'account si crea da solo', ['C-24:intestazione'],
     [("if (r.codice === 401 && S.modulo && S.modulo.origine === 'intestazione') return offriCreazione();",
       "if (r.codice === 401 && S.modulo && S.modulo.origine === 'intestazione') return registra();")], 'POST /v1/registrazione 1'),
    ('l\'offerta di creare l\'account senza le condizioni', ['C-24:intestazione'],
     [('value="${esc(password || \'\')}"></label>\n    ${FRASE_CONDIZIONI}\n', 'value="${esc(password || \'\')}"></label>\n')], 'condizioni visibili prima'),
    ('accanto a «Continua» un secondo pulsante «Crea un account»', ['C-24:intestazione'],
     [('    <button data-account="avanti">Continua</button>', '    <button data-account="avanti">Continua</button><button data-account="registra">Crea un account</button>')], 'un modulo solo'),
    ('un invito che prova prima l\'accesso', ['C-24:invito'],
     [("return S.modulo.origine === 'invito' ? registra() : accedi();", "return S.modulo.origine === 'invito' ? accedi().then(() => registra()) : accedi();")], 'prima la registrazione'),
    ('il ritorno del modulo dice «Torna al riepilogo» senza un riepilogo', ['C-24:ritorno'],
     [("  return ritornoDi(S.tappa || { sezione: 'home' });", "  return 'Torna al riepilogo';")], 'mai «Torna al riepilogo»'),
    ('dal 409 di un invito «Accedi con questa password» riapre il modulo vuoto', ['C-05'],
     [("if (a === 'accedi-stessa') return accedi();", "if (a === 'accedi-stessa') return moduloUnico('intestazione', S.modulo.email);")], 'senza chiederla di nuovo'),
    ('il modulo unico senza le condizioni', ['C-20'],
     [('    ${FRASE_CONDIZIONI}\n    <p id="account-esito" role="status"></p>\n    <button data-account="avanti">Continua</button>',
       '    <p id="account-esito" role="status"></p>\n    <button data-account="avanti">Continua</button>')], '/avvertenza#condizioni'),
    ('il selettore della vela ignora le scelte', ['N-01:esame'],
     [('S.velaSel = { vela: velaDiPartenza(sc), toccato: false, chiave };', 'S.velaSel = { vela: false, toccato: false, chiave };')], 'parte acceso'),
    ('il selettore della vela guarda il conseguimento', ['N-01:esame'],
     [("  return !!scelte && scelte.abilitazione === 'vela';", "  return !!scelte && scelte.abilitazione === 'vela' && scelte.conseguimento !== 'estensione_e12';")], 'Estensione dalla entro 12'),
    ('il tocco del selettore scrive le scelte', ['N-01:esame'],
     [("S.velaSel = { ...S.velaSel, vela: !S.velaSel.vela, toccato: true }; dipingiEsame(); return true;",
       "S.velaSel = { ...S.velaSel, vela: !S.velaSel.vela, toccato: true }; S.scelte = { ...S.scelte, abilitazione: S.velaSel.vela ? 'vela' : 'motore' }; "
       "S.velaSel.chiave = S.scelte.abilitazione + '|' + S.scelte.conseguimento; dipingiEsame(); return true;")], 'non scrive le scelte'),
    ('il selettore della vela nell\'indirizzo', ['N-01:esame'],
     [("S.velaSel = { ...S.velaSel, vela: !S.velaSel.vela, toccato: true }; dipingiEsame(); return true;",
       "S.velaSel = { ...S.velaSel, vela: !S.velaSel.vela, toccato: true }; history.replaceState(history.state, '', '/?sezione=esame&vela=' + (S.velaSel.vela ? 1 : 0)); dipingiEsame(); return true;")], 'indirizzo'),
    ('il «5» del selettore scritto a mano', ['N-01:esame'],
     [("$('esame-vela').textContent = `Aggiungi le ${p ? p.vela.n : ''} domande di vela`;", "$('esame-vela').textContent = 'Aggiungi le 5 domande di vela';")], 'meta.prove.vela.n'),
    ('la prova di carteggio soltanto in Esame', ['M-01', 'N-01:tragitti-H0'],
     [('    <button id="c-prepara" data-cporta="prova" data-ruolo="principale">Prepara la simulazione</button>', '    <button id="c-prepara" data-cporta="prova" data-ruolo="principale" hidden>Prepara la simulazione</button>')], 'Prova di carteggio'),
    ('il pulsante dell\'intestazione apre un menu prima del modulo', ['N-01:tragitti-H0'],
     [("if (t.id === 'conto-porta') return S.conto && !S.scaduto ? pannelloConto() : moduloUnico('intestazione', '', { voci: true });",
       "if (t.id === 'conto-porta') return S.conto && !S.scaduto ? pannelloConto() : pannello('<h2>Profilo</h2><button data-conto=\"accedi\">Accedi o crea un account</button><button data-account=\"torna\">Torna alla Home</button>');")],
     'Registrarsi dalla Home'),
    ('Esame senza la riga sulla sola vela', ['M-01'],
     [('  <p id="esame-sola-vela">La sola vela, senza il quiz base, si allena in Allenati, con i quiz vela.</p>', '')], 'sola vela'),
    ('il segmento Segnali di ieri arriva in Allenati senza i Segnali', ['M-01'],
     [("segnali: { sezione: 'allenati', attivita: 'segnali' } };", "segnali: { sezione: 'allenati' } };")], 'segmento=segnali'),
    ('Esame si apre con il modulo aperto', ['T-12:esame'],
     [('<details id="esame-modulo">', '<details id="esame-modulo" open>')], 'details chiuso'),
    # B-4b (P-114): le quattro rotture del §7.7 sulle righe delle porte, e il compito
    # 11 che pretende le dieci domande di allenati({ n: 10 }).
    ('la scorciatoia «Segnate» tolta da Allenati', ['M-01'],
     [('<button data-scorciatoia="segnate" hidden></button>', '')], 'I miei segnalibri'),
    ('«Da rifare · N» apre Scegli tu con «Tutte»', ['M-01'],
     [("apriPreparazione({ modo: 'scegli', cosa: t.dataset.scorciatoia, n: 0 })", "apriPreparazione({ modo: 'scegli', cosa: 'tutte', n: 0 })")], 'Ripassa gli errori'),
    ('il Carteggio senza «Che tecnica serve?»', ['M-01'],
     [('    <section class="cart-porta"><h2>Che tecnica serve?</h2>', '    <section class="cart-porta" hidden><h2>Che tecnica serve?</h2>')], 'Che tecnica serve?'),
    ('«Allenati con 10 domande» apre ancora la preparazione del breve', ['N-01:tragitti-H0'],
     [("  apriPreparazione({ modo: 'allenati', kind: 'base', n: S.conto && !S.scaduto ? 25 : 10 });", "  apriPreparazione({ modo: S.conto && !S.scaduto ? 'allenati' : 'breve', kind: 'base', n: 25 });")], 'allenati({ n: 10 })'),
    ('la barra a cinque colonne uguali', ['T-13:distanze'],
     [('/* P-94: punto delle rotture */', '@media (max-width: 899px){#barra{grid-template-columns:repeat(5,1fr)}#barra a{min-width:0}}\n/* P-94: punto delle rotture */')], '0.00 px'),
    ('la barra che non va a capo e sborda a 320 px', ['T-07:prova'],
     [('/* P-94: punto delle rotture */', '@media (max-width: 899px){#barra a{min-width:80px}}\n/* P-94: punto delle rotture */')], '320'),
    # P-117: le parti di N-01 e T-15:fuoco portate al regime «porte» (porte-progetto
    # §7.11, famiglia 3), rosse ognuna per il suo motivo sulla pagina di riferimento.
    ('la voce Statistiche nascosta nella barra', ['N-01:documento'],
     [('<a class="da-solo" href="/?sezione=statistiche" data-v="statistiche">Statistiche</a>', '<a class="da-solo" href="/?sezione=statistiche" data-v="statistiche" hidden>Statistiche</a>')],
     '[data-v="statistiche"] → statistiche'),
    ('il primo caricamento lascia l\'indirizzo di ieri', ['N-01:indirizzi'],
     [("  history.replaceState({ nav: id }, '', d.effetto === 'indisponibile' && d.motivo !== 'attivita non disponibile' ? '/' : d.url);\n  if (d.effetto === 'indisponibile') mostraIndisponibile(d);",
       "  history.replaceState({ nav: id }, '', d.effetto === 'indisponibile' && d.motivo !== 'attivita non disponibile' ? '/' : location.pathname + location.search);\n  if (d.effetto === 'indisponibile') mostraIndisponibile(d);")],
     'indirizzo canonico'),
    ('il ritorno dal riepilogo va sempre alla Home', ['N-01:cronologia'],
     [("  if (u && u.origineNav && tornaA(u.origineNav)) return;\n  vai('/');", "  vai('/');")], 'ritorno riporta'),
    ('dall\'invito della Home il modulo unico prova prima l\'accesso', ['N-01:registrazione'],
     [("return S.modulo.origine === 'invito' ? registra() : accedi();", "return S.modulo.origine === 'invito' ? accedi() : accedi();")], 'salvate'),
    ('le Statistiche senza la legenda dei cinque stati', ['N-01:stati'],
     [('    <p>In base alle ultime risposte. Ogni quesito sta in un solo stato.</p>', '    <p>Ogni quesito sta in un solo stato.</p>')], 'In base alle ultime risposte'),
    ('i tag di prima riconvertiti', ['N-01:gesti'],
     [("L: 'Classificazione precedente: Letto male'", "L: 'Svista'")], 'classificazione precedente'),
    # P-117: le superfici di B-5b che non si aprono, rosse da sole in T-12:superfici e
    # T-13:superfici; sono le rotture che provano le righe «Lo chiude B-5b» di quelle parti.
    ('le preparazioni delle due porte non si aprono', ['T-12:superfici', 'T-13:superfici'],
     [('function apriPreparazione(cfg) {\n', "function apriPreparazione(cfg) {\n  if (cfg.modo === 'allenati' || cfg.modo === 'scegli') return;\n"),
      ('function apriPrepCarta(che) {\n', "function apriPrepCarta(che) {\n  if (che === 'allenati' || che === 'scegli') return;\n")], 'non si apre'),
    ('Allenati senza la porta dell\'Allenamento consigliato', ['T-12:superfici'],
     [('<button data-porta="allenati" data-ruolo="principale">Prepara l’allenamento</button>', '<button data-ruolo="principale">Prepara l’allenamento</button>')],
     'Allenati non si apre'),
    ('«Simula il quiz base» fuori dal giro del fuoco', ['T-15:fuoco'],
     [('<button data-sim-home data-ruolo="principale">Simula il quiz base</button>', '<button data-sim-home data-ruolo="principale" tabindex="-1">Simula il quiz base</button>')], 'azione principale'),
]


def prove_porte(applicate):
    """Le rotture dei controlli del menu nuovo, per il banco del client. Fino a
    P-118 c'era anche la prova «porte», con la pagina di riferimento del menu
    nuovo e i soli gruppi di B-4a e B-4b: ora quella pagina e' la pagina di
    riferimento del client, e fa tutti i gruppi."""
    rif = RIFERIMENTO_CLIENT_PORTE.read_text(encoding='utf-8')
    base = {'ingresso': '/', 'regime': 'porte', 'sito': {'/app': PORTA_PORTE.read_text(encoding='utf-8')},
            'scala': SCALA_CSS, 'eccezioniScala': ECCEZIONI_SCALA}
    out = []
    for cosa, gruppi, sostituzioni, _ in ROTTURE_CLIENT_PORTE:
        rotta, ok = rif, True
        for vecchio, nuovo in sostituzioni:
            ok = ok and vecchio in rotta
            rotta = rotta.replace(vecchio, nuovo, 1)
        applicate['porte: ' + cosa] = ok
        if ok and rotta != rif:
            out.append({**base, 'nome': 'porte: rottura: ' + cosa, 'pagina': rotta, 'gruppi': gruppi})
    return out


def registra_porte(gruppi, etichetta, prova='riferimento'):
    """Le verifiche di alcuni gruppi su una prova — la pagina di riferimento, o la
    pagina vera —, una per una, e il conto contro quello della pagina di
    riferimento. Sulla pagina vera una verifica dichiarata «Lo chiude B-5b» si
    esamina con la regola della tabella; il menu, Esame e l'account non si
    dichiarano."""
    _, out, _ = banco_client()
    v = out.get(prova, [])
    dentro = lambda gr: gr in gruppi or any(gr.startswith(g + ':') for g in gruppi)
    for x in v:
        if x['gruppo'] == 'banco':
            check('%s banco: %s' % (etichetta, x['nome']), x['ok'], x.get('extra', ''))
    for gr in sorted({x['gruppo'] for x in v if dentro(x['gruppo'])}):
        vs = [x for x in v if x['gruppo'] == gr]
        esiti = (esame_dichiarati(gr, vs) if prova == 'app'
                 else [(x['nome'], x['ok'], x.get('extra', '')) for x in vs])
        for nome, ok, extra in esiti:
            check('%s %s: %s' % (etichetta, gr, nome), ok, extra)
    for g in VERIFICHE_PORTE:
        if g in gruppi or g.split(':')[0] in gruppi:
            n = sum(1 for x in v if x['gruppo'] == g)
            check('%s %s: il giro e\' arrivato in fondo' % (etichetta, g), n >= VERIFICHE_PORTE[g],
                  'troppo poche verifiche (%d su %d): il banco non l\'ha eseguito per intero' % (n, VERIFICHE_PORTE[g]))


def test_client_porte_regime():
    """La pagina di riferimento del client e' nel regime «porte», e la sua porta /app lo e' anche lei."""
    rif = RIFERIMENTO_CLIENT_PORTE.read_text(encoding='utf-8')
    check('porte: la pagina di riferimento del client e\' nel regime «porte»', regime_della_pagina(rif)[0] == 'porte', regime_della_pagina(rif)[1])
    difetti = e_porta(PORTA_PORTE.read_text(encoding='utf-8'))
    check('porte: la sua porta /app manda ad Allenati', not difetti, '; '.join(difetti))


def test_client_modulo_unico():
    """R-ACC-87: un pulsante nell'intestazione, un modulo, «Continua» nell'ordine
    dell'origine; dopo un 401 si offre di creare l'account e non lo si crea da
    solo (C-24:intestazione, esistente, invito). Sulla pagina di riferimento e,
    da P-118, sulla pagina vera, che deve fare almeno le stesse verifiche."""
    registra_porte(['C-24:intestazione', 'C-24:esistente', 'C-24:invito'], 'modulo unico, riferimento')
    registra_porte(['C-24:intestazione', 'C-24:esistente', 'C-24:invito'], 'modulo unico, pagina vera', prova='app')


def test_client_modulo_ritorno():
    """R-ACC-88: il ritorno del modulo nomina l'origine vera (C-24:ritorno), sulla
    pagina di riferimento e sulla pagina vera."""
    registra_porte(['C-24:ritorno'], 'ritorno del modulo, riferimento')
    registra_porte(['C-24:ritorno'], 'ritorno del modulo, pagina vera', prova='app')


def test_esame_selettore():
    """R-ESAME-01: il selettore della vela in Esame, per ogni combinazione delle
    scelte, dalla barra e dalla Home; il tocco che resta; il cambio di scelte che
    lo fa ripartire; Inizia; nessuno storage (N-01:esame), e con l'account le
    scelte del server (N-01:scelte esteso). Sulla pagina di riferimento e, da
    P-118, sulla pagina vera."""
    registra_porte(['N-01:esame', 'N-01:scelte'], 'selettore di Esame, riferimento')
    registra_porte(['N-01:esame', 'N-01:scelte'], 'selettore di Esame, pagina vera', prova='app')


def test_porte_di_prima():
    """R-PORTE-05, le righe del menu (porte-progetto §7.7): ogni porta di prima
    arriva al posto nuovo sulla pagina «porte», e sulla pagina vera le stesse
    righe lette con le porte di oggi sono verdi."""
    registra_porte(['M-01'], 'porte di prima, porte')
    _, out, _ = banco_client()
    v = [x for x in out.get('app', []) if x['gruppo'] in ('M-01', 'banco')]
    for x in v:
        if x['gruppo'] == 'banco':
            check('porte di prima, pagina vera con le porte di oggi banco: %s' % x['nome'], x['ok'], x.get('extra', ''))
    # Le righe delle porte si dichiarano fra B-5a e B-5b («M-01», P-117); quelle del menu no.
    for nome, ok, extra in esame_dichiarati('M-01', [x for x in v if x['gruppo'] == 'M-01']):
        check('porte di prima, pagina vera con le porte di oggi M-01: %s' % nome, ok, extra)
    n = sum(1 for x in v if x['gruppo'] == 'M-01')
    check('porte di prima, pagina vera: il giro e\' arrivato in fondo', n >= VERIFICHE_PORTE['M-01'], 'troppo poche verifiche (%d)' % n)


def test_porte_tragitti():
    """R-NAV-08 nel regime «porte»: i dodici compiti del §7.6 del progetto, nei tre
    stati, con i tocchi del contratto — 01, 05, 07, 08, 09, 10 e 12 da B-4a; 02, 03,
    04, 06 e 11 sulle due porte da B-4b, e in H0 il compito 11 apre le dieci
    domande di allenati({ n: 10 })."""
    registra_porte(['N-01:tragitti-H0', 'N-01:tragitti-H1', 'N-01:tragitti-HA'], 'tragitti, porte')


def test_porte_attivita():
    """B-4b (P-114): sulla pagina «porte» le attivita' passano dalle porte nuove —
    C-01 (l'argomento da Scegli tu, la simulazione da Esame), C-02 (la frase prima
    di «Inizia la prova»), T-16 (la scelta che si cambia in simulazione), il secondo
    posto dell'invito e la ricerca per numero di N-01. Il §7.9 le dava rosse."""
    registra_porte(['C-01', 'C-02', 'T-16', 'N-01:invito', 'N-01:ricerca'], 'attivita\' sulle porte, porte')


def test_porte_tragitti_del_ridisegno():
    """R-NAV-08 e R-STATI-06 nel regime «porte» (P-117): il documento che resta lo
    stesso attraverso la barra a cinque voci, gli indirizzi canonici del §2.3 — gli
    indirizzi di ieri compresi —, la cronologia con la simulazione da Esame, la
    registrazione dal modulo unico, i cinque stati e i gesti nelle Statistiche
    (N-01:documento, indirizzi, cronologia, registrazione, stati, gesti), e
    T-15:fuoco, con «Simula il quiz base» [data-sim-home] come azione principale."""
    registra_porte(['N-01:documento', 'N-01:indirizzi', 'N-01:cronologia', 'N-01:registrazione', 'N-01:stati', 'N-01:gesti', 'T-15:fuoco'],
                   'tragitti del ridisegno, porte')


def test_porte_client():
    """C-04, C-05, C-08, C-11 e C-20 sul modulo unico (R-ACC-41, 43, 45, 48, 75, 76)."""
    registra_porte(['C-04', 'C-05', 'C-08', 'C-11', 'C-20'], 'client, porte')


def test_porte_rifinitura():
    """T-12 sulle superfici nuove (R-RIF-19…22), T-07 e T-13:distanze sulla barra
    a cinque parole a 320 e 375 px (decisione 17)."""
    registra_porte(['T-12', 'T-07:prova', 'T-13:distanze', 'T-13:superfici'], 'rifinitura, porte')


def test_porte_client_provato_al_contrario():
    """I controlli di B-4a si provano contro se' stessi: ogni rottura della pagina
    di riferimento «porte» si applica, fa diventare rosso il gruppo che la
    riguarda e nomina il difetto."""
    _, out, applicate = banco_client()
    for cosa, gruppi, _, atteso in ROTTURE_CLIENT_PORTE:
        check('rottura «porte» «%s»: si applica alla pagina di riferimento' % cosa, applicate.get('porte: ' + cosa),
              'il testo da sostituire non c\'e\' piu\': la rottura non romperebbe niente')
        vr = out.get('porte: rottura: ' + cosa)
        if vr is None:
            continue
        rossi = [x['gruppo'] + ' ' + x['nome'] + ' — ' + x.get('extra', '') for x in vr if not x['ok']]
        check('rottura «porte» «%s»: il banco diventa rosso' % cosa, bool(rossi), 'e\' passata verde')
        check('rottura «porte» «%s»: e il rosso nomina il difetto' % cosa, any(atteso in r for r in rossi),
              'rossi: ' + '; '.join(r[:200] for r in rossi[:3]))


# --- 5z. la tabella dei difetti dichiarati si legge, e non spegne B-5a (P-117) ----

def test_difetti_dichiarati():
    """R-DICH-01: ogni riga di «Difetti aperti dichiarati» nomina una parte che la
    suite sa leggere; le parti delle due porte si dichiarano solo con «Lo chiude
    B-5b», e solo su una pagina nel regime «porte»; nessuna riga dichiara il menu,
    Esame o l'account, che sono di B-5a. Le verifiche le controlla ogni parte con
    esame_dichiarati(): qui le righe che nessuna parte leggerebbe."""
    righe = tabella('Difetti aperti dichiarati', 3)
    check('la tabella «Difetti aperti dichiarati» si legge', righe is not None,
          'manca «Difetti aperti dichiarati» in docs/eccezioni-interfaccia.md')
    for p, v, perche in righe or []:
        check('la riga dichiarata «%s / %s» nomina una parte che la suite legge' % (p, v), parte_dichiarabile(p) and not p.startswith(PARTI_B5A),
              'parti dichiarabili: scala-css, C-19:*, C-20, C-21, C-22, T-* e, per le porte di B-5b, %s. '
              'Il menu, Esame e l\'account (%s) sono di B-5a, e non si dichiarano' % (', '.join(sorted(PARTI_B5B)), ', '.join(PARTI_B5A)))
        if p in PARTI_B5B:
            check('la riga «%s / %s» dice «Lo chiude B-5b»' % (p, v), CHIUDE_B5B in perche, 'perche\': %s' % perche)
        if CHIUDE_B5B in perche:
            check('la riga «%s / %s» dichiara una porta di B-5b su una pagina nel regime «porte»' % (p, v), regime() == 'porte',
                  'regime letto: %s — fra B-5a e B-5b la pagina vera e\' nel regime «porte» (porte-progetto §7.8)' % regime())


def test_difetti_dichiarati_provati_al_contrario():
    """R-DICH-02: la regola della tabella provata contro se' stessa, su verifiche e
    righe finte: una verifica dichiarata e rossa e' spenta e pretesa rossa; una riga
    su una verifica che non esiste e' rossa; una su una verifica diventata verde e'
    rossa; una sul menu, su Esame o sull'account non spegne niente; e «Lo chiude
    B-5b» su una verifica che B-5b non tocca, pure."""
    porta = {'nome': 'Allenamento consigliato → la preparazione', 'ok': False, 'extra': 'non c\'e\'', 'taglio': 'B-5b'}
    menu = {'nome': 'Simula il quiz base → Esame', 'ok': False, 'extra': 'rosso del menu', 'taglio': 'B-5a'}
    verde = {'nome': 'I miei segnalibri → Scegli tu', 'ok': True, 'extra': '', 'taglio': 'B-5b'}
    vs = [porta, menu, verde]
    B = 'la preparazione non c\'e\' ancora. Lo chiude B-5b'

    def esiti(righe, parte='M-01', verifiche=vs):
        return {n: (ok, e) for n, ok, e in esame_dichiarati(parte, verifiche, righe)}

    # La riga giusta: la verifica esce dal conto ordinario, ed e' pretesa rossa.
    e = esiti([('M-01', porta['nome'], B)])
    check('tabella al contrario: una porta di B-5b dichiarata e rossa esce dal conto', porta['nome'] not in e and
          e.get('il difetto dichiarato e\' ancora vero sulla pagina («%s»)' % porta['nome'], (False,))[0] is True, e)
    check('tabella al contrario: e la verifica del menu accanto resta controllata, rossa', e.get(menu['nome'], (True,))[0] is False, e)
    # Una riga su una verifica che non esiste.
    e = esiti([('M-01', 'Una porta che non c\'e\' → da nessuna parte', B)])
    check('tabella al contrario: una riga su una verifica che non esiste e\' rossa',
          any(n.startswith('la verifica dichiarata «Una porta') and not ok for n, (ok, _) in e.items()), e)
    # Una riga su una verifica diventata verde.
    e = esiti([('M-01', verde['nome'], B)])
    check('tabella al contrario: una riga su una verifica diventata verde e\' rossa, e dice di toglierla',
          e.get('il difetto dichiarato e\' ancora vero sulla pagina («%s»)' % verde['nome'], (True, ''))[0] is False
          and 'Togli la riga' in e['il difetto dichiarato e\' ancora vero sulla pagina («%s»)' % verde['nome']][1], e)
    # Una riga sul menu: rossa, e la verifica resta rossa nel conto ordinario.
    e = esiti([('M-01', menu['nome'], B)])
    check('tabella al contrario: una riga sul menu e\' rossa', e.get('la verifica dichiarata «%s» si puo\' dichiarare' % menu['nome'], (True,))[0] is False, e)
    check('tabella al contrario: e non spegne niente: la verifica del menu resta rossa', e.get(menu['nome'], (True,))[0] is False, e)
    # Lo stesso con un perche' qualunque, e su Esame e l'account, per parte.
    e = esiti([('M-01', menu['nome'], 'un perche\' qualunque')])
    check('tabella al contrario: anche senza «B-5b» una riga sul menu non spegne niente', e.get(menu['nome'], (True,))[0] is False, e)
    esame = {'nome': 'in Esame «Inizia la prova» viene prima del modulo, nel primo schermo', 'ok': False, 'extra': ''}
    e = esiti([('T-12:esame', esame['nome'], B)], 'T-12:esame', [esame])
    check('tabella al contrario: una riga su Esame (T-12:esame) non spegne niente', e.get(esame['nome'], (True,))[0] is False, e)
    conto = {'nome': 'dall\'intestazione «Continua» prova prima l\'accesso', 'ok': False, 'extra': ''}
    e = esiti([('C-24:intestazione', conto['nome'], B)], 'C-24:intestazione', [conto])
    check('tabella al contrario: una riga sull\'account (C-24) non spegne niente', e.get(conto['nome'], (True,))[0] is False, e)
    # Una riga T-* con un perche' qualunque su una superficie di B-5a (la Home):
    # qui la prende soltanto la regola del taglio B-5a.
    home = {'nome': 'T-12 apre e misura la Home', 'ok': False, 'extra': '', 'taglio': 'B-5a'}
    e = esiti([('T-12:superfici', home['nome'], 'un perche\' qualunque')], 'T-12:superfici', [home])
    check('tabella al contrario: una riga T-* su una superficie di B-5a non spegne niente, qualunque sia il perche\'', e.get(home['nome'], (True,))[0] is False, e)
    # «Lo chiude B-5b» su una verifica senza taglio, e una parte nuova senza «B-5b».
    neutra = {'nome': 'la preparazione di «Che tecnica serve?»', 'ok': False, 'extra': ''}
    e = esiti([('T-12:superfici', neutra['nome'], B)], 'T-12:superfici', [neutra])
    check('tabella al contrario: «Lo chiude B-5b» su una verifica che B-5b non tocca non spegne niente', e.get(neutra['nome'], (True,))[0] is False, e)
    e = esiti([('M-01', porta['nome'], 'senza dire chi la chiude')])
    check('tabella al contrario: una parte delle porte dichiarata senza «Lo chiude B-5b» non spegne niente', e.get(porta['nome'], (True,))[0] is False, e)
    # Il conto delle verifiche toglie solo quelle spente davvero.
    check('tabella al contrario: spente_di() conta solo le righe giuste',
          spente_di('M-01', vs, [('M-01', porta['nome'], B), ('M-01', menu['nome'], B), ('M-01', 'niente', B)]) == {porta['nome']})
    # Il taglio dedotto: tutto il banco delle due porte e' di B-5b, in C-01 solo l'argomento.
    check('tabella al contrario: in C-01 solo «Quiz per argomento» e\' di B-5b',
          taglio_di('C-01', {'nome': 'Quiz per argomento: la porta dei Quiz apre la configurazione con Inizia'}) == CHIUDE_B5B
          and taglio_di('C-01', {'nome': 'Simulazione: la porta dei Quiz apre la configurazione con Inizia'}) is None)
    check('tabella al contrario: il banco delle due porte e\' di B-5b, Esame no',
          taglio_di('quiz-porte:raccordo', {'nome': 'x'}) == CHIUDE_B5B and taglio_di('N-01:esame', {'nome': 'x', 'taglio': 'B-5b'}) == 'B-5a')


# --- 6. il motore non ha funzioni orfane (R-NAV-02) --------------------------------

def orfani_dichiarati():
    """{funzione: motivo}, dal file neutro."""
    righe = tabella('Funzioni del motore che nessuno chiama', 2)
    return None if righe is None else {f: m for f, m in righe}


def chiamate_protette():
    """I nomi che la pagina deve continuare a consumare, dal file neutro."""
    righe = tabella('Chiamate al motore protette', 1)
    return None if righe is None else {f for (f,) in righe}


def test_motore_senza_orfani():
    motore = leggi('engine.js')
    testo = senza_commenti(pagina())
    corpo = senza_commenti(motore)
    orfani = orfani_dichiarati()
    check('l\'elenco degli orfani si legge', orfani is not None,
          'manca la tabella «Funzioni del motore che nessuno chiama» in '
          'docs/eccezioni-interfaccia.md')
    orfani = orfani or {}
    esportate = re.findall(r'^export function ([a-zA-Z]+)', motore, flags=re.M)
    check('il motore esporta qualcosa', len(esportate) > 10)
    consumate = set()
    for f in esportate:
        # Chiamata dalla pagina — anche solo nominata, perche' `componiProva()`
        # passa `E.estrai` come valore invece di chiamarla.
        dalla_pagina = re.search(r'\bE\.%s\b' % f, testo) is not None
        if dalla_pagina:
            consumate.add(f)
        # Oppure usata dentro il motore stesso: `semaforo()` la chiama
        # `traccia()`, `oscurato()` la chiama `simulazione()`.
        usi = len(re.findall(r'(?<![\w.])%s\s*\(' % f, corpo))
        interna = usi > 1
        check('«%s» ha un chiamante' % f,
              dalla_pagina or interna or f in orfani,
              'esportata, testata, e nessuno la chiama. Se e\' voluto, '
              'dichiarala fra le «Funzioni del motore che nessuno chiama» in '
              'docs/eccezioni-interfaccia.md, col motivo e con l\'area che la '
              'consumera\'.')
    # Una dichiarazione che non serve piu' nasconde il caso dopo. Due modi di
    # non servire piu', e il secondo mancava: la funzione non c'e' piu', oppure
    # **la pagina ha cominciato a chiamarla**. Il secondo si poteva controllare
    # solo da quando le eccezioni stanno in territorio neutro: prima l'unico
    # modo di spegnere il rosso sarebbe stato toccare tests/, precluso a ui/*.
    for f in orfani:
        check('l\'eccezione «%s» riguarda una funzione che esiste' % f,
              f in esportate,
              'dichiarata orfana ma non esportata: la riga va tolta')
        check('«%s» e\' ancora senza chiamanti' % f, f not in consumate,
              'la pagina la chiama: togli la riga dagli orfani e aggiungi il '
              'nome alle «Chiamate al motore protette», nello stesso commit')


# --- 7. la pagina non smette di consumare il motore in silenzio ---------------

def test_chiamate_al_motore_preservate():
    app = senza_commenti(pagina())
    protette = chiamate_protette()
    check('l\'elenco delle chiamate protette si legge', protette is not None,
          'manca la tabella «Chiamate al motore protette» in '
          'docs/eccezioni-interfaccia.md')
    protette = protette or set()
    trovate = set(re.findall(r'\bE\.([a-zA-Z]+)\b', app))
    for f in sorted(protette):
        check('la pagina chiama ancora «%s»' % f, f in trovate,
              'la chiamata e\' sparita. Se e\' voluto, togli la riga da '
              'docs/eccezioni-interfaccia.md e di\' nel commit perche\': quello '
              'che non va bene e\' che sparisca in silenzio.')
    nuove = trovate - protette
    check('le chiamate nuove sono dichiarate', not nuove,
          'la pagina chiama ora anche: ' + ', '.join(sorted(nuove))
          + ' — aggiungi una riga per ognuna alle «Chiamate al motore protette» '
            'in docs/eccezioni-interfaccia.md, cosi\' da domani sono protette')


# --- 7a. chi legge i cinque stati passa l'istante ad applica() (R-STATI-05) -----

def argomenti_chiamate(pagina, nome):
    """Per ogni chiamata `nome(…)` nel testo, quanti argomenti ha al primo livello.

    Euristica come `senza_commenti()`: segue le parentesi e salta le stringhe,
    non e' un parser. Basta per contare le virgole di una chiamata.
    """
    out = []
    for m in re.finditer(re.escape(nome) + r'\s*\(', pagina):
        i, prof, args, vuota, corda = m.end(), 1, 1, True, None
        while i < len(pagina) and prof:
            c = pagina[i]
            if corda:
                if c == '\\':
                    i += 1
                elif c == corda:
                    corda = None
            elif c in '\'"`':
                corda, vuota = c, False
            elif c in '([{':
                prof += 1
                vuota = False
            elif c in ')]}':
                prof -= 1
            elif c == ',' and prof == 1:
                args += 1
            elif not c.isspace():
                vuota = False
            i += 1
        out.append(0 if vuota else args)
    return out


def applica_senza_istante(pagina):
    """Le chiamate a E.applica() senza il sesto argomento, se la pagina legge i cinque stati.

    Lo specchio porta l'istante della prima e dell'ultima giusta della serie
    (`gp`, `gu`) solo se `applica()` lo riceve: senza, `statoQuesito()` non
    inventa conferme e il quesito resta «incerto». Nella pagina di oggi e'
    innocuo — nessuno legge i cinque stati —; il giorno che il ridisegno li
    legge, una risposta data adesso non conterebbe come conferma fino alla
    ricarica, senza un errore. Il guasto muto, in attesa: questo controllo si
    accende da solo con la prima chiamata ai cinque stati.
    """
    usa = re.search(r'\bE\.(statoQuesito|contaStati|STATI_QUESITO|STATI_IN_TRE)\b', pagina)
    if not usa:
        return None
    return [n for n in argomenti_chiamate(pagina, 'E.applica') if n < 6]


def test_applica_con_istante():
    corte = applica_senza_istante(senza_commenti(pagina()))
    check('se la pagina legge i cinque stati, ogni E.applica() porta l\'istante',
          not corte,
          '%d chiamate a E.applica() con meno di sei argomenti: passa il `ts` della '
          'riga come sesto, o le conferme dei cinque stati arrivano solo alla '
          'ricarica' % len(corte or []))
    # Provato contro se' stesso a ogni esecuzione: due pagine finte.
    oggi = "E.applica(S.prog, it.id, ok, ms, today());\nconst s = E.statoQuesito(S.prog[id]);"
    domani = "E.applica(S.prog, it.id, ok, ms, today(), riga.ts);\nE.contaStati(S.banca, S.prog, { kind });"
    check('il controllo dell\'istante prende una pagina che lo dimentica',
          applica_senza_istante(oggi) == [5])
    check('e lascia passare quella che lo passa', applica_senza_istante(domani) == [])
    check('e tace su una pagina che non legge i cinque stati',
          applica_senza_istante("E.applica(S.prog, it.id, ok, ms, f(a, 'b,c'));") is None)


# --- 7b. una lettura non ripiega su un dato plausibile ------------------------

def test_letture_che_non_mascherano():
    """Un ripiego silenzioso trasforma un errore in un dato credibile.

    `LS.get(k, d)` ha `catch { return d }`: usato per leggere l'archivio, un
    file illeggibile diventa una lista vuota, e la schermata del primo avvio
    compare a chi ha mesi di risposte. E' il guasto muto in forma pura, quindi
    non basta ripararlo dove sta: si nomina la forma.
    """
    righe = tabella('Letture che possono mascherare un guasto', 3)
    check('l\'elenco delle letture cieche si legge', righe is not None,
          'manca la tabella «Letture che possono mascherare un guasto» in '
          'docs/eccezioni-interfaccia.md')
    dichiarate = {(f, e) for f, e, _ in (righe or [])}
    cieche = []
    for nome, testo in pagine_del_sito():
        for espr in re.findall(r"LS\.get\(\s*'archivio'\s*,[^)]*\)",
                               senza_commenti(testo)):
            cieche.append((nome, ' '.join(espr.split())))
    for f, e in cieche:
        check('la lettura dell\'archivio in %s non ripiega in silenzio' % f,
              (f, e) in dichiarate,
              'questa lettura non distingue «assente» da «errore»: chi la usa '
              'non puo\' sapere se l\'archivio e\' vuoto o illeggibile. Se non '
              'la correggi adesso, dichiarala col perche\' e con l\'area.')
    presenti = set(cieche)
    for k in dichiarate:
        check('la dichiarazione per «%s» riguarda una lettura che esiste' % (k[1],),
              k in presenti,
              'la lettura e\' stata corretta: togli la riga, altrimenti nasconde '
              'la prossima')


# --- 8. i testi si possono leggere (R-A11Y) -----------------------------------

def piccoli(nome, t):
    """Ogni regola CSS con un font-size sotto la soglia, col suo selettore."""
    fuori = []
    for m in re.finditer(r'([^{};\n]*)\{[^{}]*font-size:\s*(\d+)px', t):
        px = int(m.group(2))
        if px < FONT_MINIMO:
            sel = m.group(1).strip().split('}')[-1].strip()
            fuori.append((nome, px, sel))
    return fuori


def test_testi_leggibili():
    righe = tabella('Testi sotto gli 11 px', 4)
    check('il file delle eccezioni si legge', righe is not None,
          'manca docs/eccezioni-interfaccia.md, o la sua tabella')
    dichiarati = {(f, px, sel) for f, px, sel, _ in (righe or [])}
    trovati = [x for nome, testo in pagine_del_sito() for x in piccoli(nome, testo)]
    for f, px, sel in trovati:
        check('«%s» in %s non e\' sotto i %d px' % (sel, f, FONT_MINIMO),
              (f, str(px), sel) in dichiarati,
              '%d px: sotto la soglia un testo non e\' piccolo, e\' illeggibile '
              'per una parte delle persone. Se e\' voluto, dichiaralo col '
              'perche\' e con l\'area che lo corregge.' % px)
    presenti = {(f, str(px), sel) for f, px, sel in trovati}
    for k in dichiarati:
        check('la dichiarazione per «%s» riguarda una regola che esiste' % (k[2],),
              k in presenti,
              'il difetto e\' stato corretto: togli la riga da '
              'docs/eccezioni-interfaccia.md, altrimenti nasconde il prossimo')


# --- 9. un'immagine di contenuto dice che cosa mostra -------------------------

def test_alt_di_contenuto():
    righe = tabella('Testi alternativi generici', 3)
    check('la tabella degli alt si legge', righe is not None)
    dichiarati = {(f, a) for f, a, _ in (righe or [])}
    trovati = []
    for nome, testo in pagine_del_sito():
        for a in re.findall(r'alt="([^"]*)"', testo):
            if a.strip().lower() in ALT_GENERICI:
                trovati.append((nome, a.strip().lower()))
    for f, a in trovati:
        check('l\'alt «%s» in %s dice che cosa mostra' % (a, f),
              (f, a) in dichiarati,
              'un alt generico e\' peggio di nessuno: dichiara che c\'e\' '
              'un\'immagine e non dice quale. `alt=""` va bene per una '
              'decorativa; un\'immagine che porta contenuto deve descriverlo.')
    for k in dichiarati:
        check('la dichiarazione per l\'alt «%s» riguarda un caso che esiste' % (k[1],),
              k in trovati,
              'corretto: togli la riga da docs/eccezioni-interfaccia.md')


def test_trasloco():
    # R-STA-09. Il 25 settembre 2026 il sito si e' spostato da
    # open-patente-nautica.pages.dev a rottagiusta.it. L'archivio delle risposte
    # e' legato all'origine, quindi non segue da solo; e misurato: un redirect
    # sul vecchio indirizzo congela chi ha l'app installata su una copia
    # in cache, con il service worker che non si aggiorna piu' («The script
    # resource is behind a redirect, which is disallowed»), **senza un avviso**.
    # Quindi, prima del redirect, la versione che resta congelata deve gia'
    # contenere l'avviso: l'app, fuori casa, dice dove andare e offre di
    # scaricare i progressi; la Home manda all'app nuova, cosi' chi
    # arriva adesso non comincia a salvare risposte sull'indirizzo vecchio.
    # Un documento solo: la Home e l'app sono la stessa pagina, e fuori casa
    # l'avviso offre di scaricare le risposte e porta alla Home di casa. Fino a
    # P-89 c'era anche la pagina di prima, con CASA in index.html e in app.html.
    app = pagina()
    casa = re.search(r"const CASA = '([^']+)'", app)
    check('trasloco: il canonico dichiara CASA, ed e\' rottagiusta.it', casa is not None and casa.group(1) == 'rottagiusta.it',
          casa.group(1) if casa else 'manca')
    f = re.search(r'function fuoriCasa\(\)\s*\{(.*?)\n\}', app, re.S)
    check('trasloco: il canonico ha fuoriCasa()', f is not None)
    if f:
        corpo = f.group(1)
        check('trasloco: fuoriCasa() guarda location.hostname e CASA', 'location.hostname' in corpo and 'CASA' in corpo)
        check('trasloco: fuoriCasa() non scatta in locale', 'localhost' in corpo and '127.0.0.1' in corpo)
    i = app.find('fuoriCasa()', (f.end() if f else 0))
    blocco = app[i:i + 1500] if i >= 0 else ''
    check('trasloco: fuori casa l\'avviso offre di scaricare le risposte', 'data-route-export' in blocco, blocco[:120])
    check('trasloco: fuori casa l\'avviso porta alla Home su CASA', "'https://' + CASA + '/'" in blocco or '`https://${CASA}/`' in blocco, blocco[:120])


def fermati_se_il_sito_manca():
    """Il rosso di RG_SITO, prima di ogni controllo: una copia che non si puo'
    misurare non ripiega su site/, e la suite non comincia nemmeno."""
    if ERRORE_SITO:
        print('1 verifica FALLITA, e nessun\'altra eseguita:\n\n  ✗ ' + ERRORE_SITO)
        sys.exit(1)


def main():
    fermati_se_il_sito_manca()
    for t in (test_viste_dichiarate, test_ogni_vista_ha_una_porta,
              test_voci_barra, test_scala_css,
              test_porte_quiz, test_porte_allenamento, test_porte_scelta, test_porte_filtri, test_porte_quiz_provato_al_contrario,
              test_ciclo_riepilogo, test_ciclo_riprova, test_ciclo_provato_al_contrario,
              test_mappa_righe, test_mappa_azioni, test_mappa_stati, test_mappa_provata_al_contrario,
              test_porte_statistiche, test_porte_statistiche_provato_al_contrario,
              test_regime_pagina, test_porta_app, test_copia_del_sito, test_ridisegno_navigazione, test_ridisegno_raccordi, test_ridisegno_provato_al_contrario,
              test_porte_navigazione, test_porte_vela_di_partenza, test_porte_provato_al_contrario,
              test_client_porte_regime, test_client_modulo_unico, test_client_modulo_ritorno, test_esame_selettore, test_porte_di_prima,
              test_porte_tragitti, test_porte_tragitti_del_ridisegno, test_porte_client, test_porte_attivita, test_porte_rifinitura, test_porte_client_provato_al_contrario,
              test_carteggio_preparazione, test_carteggio_righe, test_carteggio_riepilogo,
              test_carteggio_senza_riprova, test_carteggio_ambito, test_carteggio_provato_al_contrario,
              test_porte_carteggio, test_porte_carteggio_provato_al_contrario,
              test_client_nella_pagina, test_client_primo_ingresso, test_client_senza_account, test_client_email_registrata,
              test_client_invito_e_viste, test_client_tutte_le_attivita, test_client_registrazione, test_riepilogo_frasi,
              test_client_dispositivo_condiviso, test_client_coda, test_client_uscita,
              test_client_verifica, test_client_password, test_client_archivio_di_prima, test_client_offline, test_client_file, test_client_import_avvio,
              test_client_limiti, test_client_azzeramento, test_client_ripristino, test_client_data,
              test_client_export, test_client_testi,
              test_client_scarica_dopo_azzeramento, test_client_cancella_dopo_recupero, test_client_conferma_mancante, test_client_uscita_segnali,
              test_client_specchio, test_client_coda_segnalibro,
              test_carteggio_ripresa, test_carteggio_home_ripresa, test_carteggio_fuoco, test_carteggio_testi, test_carteggio_esito,
              test_esame_testi, test_esame_con_account, test_runner_al_computer, test_riepilogo_titolo_uscite,
              test_simulazione_tempo_consegna, test_risultato_simulazione_uscite, test_ritorno_tecniche,
              test_preparazioni_scelte, test_preparazioni_uscite, test_runner_termina, test_titolo_selezione, test_statistiche_allena,
              test_porte_pulsanti, test_nome_consigliato, test_scelte_pillole, test_allenati_temi, test_segnali_riquadro,
              test_carta_in_colonna, test_ricerca_titoli,
              test_home_parti_esame, test_home_una_piena, test_statistiche_mancano, test_statistiche_ultime,
              test_statistiche_sessioni, test_statistiche_temi_chiusi, test_statistiche_nomi,
              test_modulo_primo_schermo, test_accesso_sbagliato, test_striscia_conferma, test_profilo_gruppi,
              test_profilo_porte, test_info_parole, test_legali_aspetto, test_uscita_carteggio,
              test_client_condizioni, test_client_modulo_visto,
              test_client_bozza_senza_account, test_client_bozza,
              test_client_provato_al_contrario,
              test_ridisegno_tragitti, test_ridisegno_stati_in_schermata, test_ridisegno_tragitti_provati_al_contrario,
              test_rifinitura_senza_account, test_rifinitura_invio, test_rifinitura_guasto, test_rifinitura_identita,
              test_rifinitura_finestra, test_rifinitura_fuoco, test_rifinitura_avvisi, test_rifinitura_larghezze,
              test_rifinitura_contrasto, test_rifinitura_bersagli, test_rifinitura_proseguire, test_rifinitura_figura,
              test_rifinitura_scelta_simulazione, test_rifinitura_avanti_da_solo,
              test_scala_corpi, test_scala_titoli, test_scala_testo, test_scala_spazi, test_scala_pesi, test_scala_distanze, test_scala_righe, test_scala_colori, test_scala_home, test_scala_superfici, test_disegno_principale, test_disegno_primo_schermo, test_disegno_avviso, test_disegno_scelte, test_disegno_superfici,
              test_volto_soglia, test_volto_costa, test_volto_velo, test_volto_percorso, test_volto_fuoco, test_volto_luci,
              test_volto_movimento, test_volto_numeri, test_volto_stati, test_volto_documento, test_volto_scatti, test_volto_carteggio, test_volto_titoli, test_rifinitura_provata_al_contrario,
              test_raccordo_riconosciuto, test_esito_senza_account, test_esito_quando, test_esito_salvato,
              test_avvio_registrato, test_avvio_non_si_vede, test_avvio_non_e_una_risposta, test_avvio_server_di_prima,
              test_avvio_con_un_errore, test_raccordo_provato_al_contrario,
              test_difetti_dichiarati, test_difetti_dichiarati_provati_al_contrario,
              test_motore_senza_orfani, test_chiamate_al_motore_preservate, test_applica_con_istante,
              test_letture_che_non_mascherano,
              test_testi_leggibili, test_alt_di_contenuto, test_trasloco):
        t()
    su = (' — sulla copia %s, NON su site/%s' % (PAGINA, nome_canonico())) if PAGINA else ''
    su += (' — sulla copia del sito %s, NON su site/' % SITE) if SITO else ''
    su += ' (regime %s)' % regime()
    if falliti:
        print('%d verifiche FALLITE su %d%s:\n' % (len(falliti), fatti, su))
        for f in falliti:
            print('  ✗ ' + f)
        if su:
            print('\n' + su.lstrip(' —'))
        sys.exit(1)
    print('%d verifiche passate%s' % (fatti, su))


if __name__ == '__main__':
    main()
