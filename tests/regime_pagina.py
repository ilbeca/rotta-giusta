"""Il regime della pagina di studio: il menu nuovo, e nessun altro.

Un modulo solo, letto da `tests/test_interfaccia.py` e da `tests/test_dati.py`:
due copie della stessa regola divergerebbero, e il giorno in cui una delle due
riconoscesse la pagina e l'altra no, meta' dei controlli guarderebbero la
pagina sbagliata senza un rosso.

La regola (docs/porte-progetto.md §7.1, e prima ridisegno-progetto §10.1, A):
una pagina e' nel regime **«porte»** se il suo script dichiara, al primo livello
e fuori dai commenti, `function navigazioneSito(` **e** `const VISTE_RIDISEGNO
= ['home', 'esame', 'allenati', 'carteggio', 'statistiche']`, esattamente
quelle cinque in quell'ordine, l'ordine della barra. Mai dal nome di un
pulsante. La costante della pagina si chiama ancora `VISTE_RIDISEGNO`, il nome
che le ha dato il ridisegno di ottobre: e' un nome, e cambiarlo vorrebbe un
giro della pagina per niente.

**Un regime solo, dal 12 dicembre 2026 (P-118).** Dal 7 dicembre (P-113, B-4a)
i regimi erano due, con il meccanismo di P-80: accanto al regime «porte» c'era
quello del **ridisegno** — `['home', 'allenati', 'esame', 'progressi']`, quattro
sezioni, la pagina della v0.32.0 fino alla v0.36.0 —, perche' i controlli del
menu nuovo si scrivessero sulle pagine di riferimento mentre la pagina vera
passava ancora i suoi. P-116 (B-5a) e' fuso con `5aad4e3` l'11 dicembre, e il
regime del ridisegno e' scaduto (specifica §6.2): una pagina con la lista di
ottobre e' **di prima**, cioe' un rosso con il motivo, come una senza nessuna
delle due dichiarazioni — la pagina di prima del ridisegno, che P-89 ha tolto
il 20 ottobre 2026 — e come una a meta'. Misurata prima di toglierlo, la pagina
di v0.36.0 aveva nell'interfaccia 118 rossi su 6.915, nessuno del regime, e i
dati 268 su 268; dopo, e' rossa al primo controllo in tutte e due le suite
(CHANGELOG, P-118).

Il documento canonico e' `site/index.html`, e `site/app.html` la porta di
compatibilita', verso `/?sezione=allenati` (porte-progetto §2.3, decisione 1).
Un `app.html` che dichiara il regime e' rosso: il documento di studio vive in
`index.html`. `RG_PAGINA=<file>` sostituisce il canonico: il regime si legge
dalla copia.

`RG_SITO=<cartella>` (P-84) sostituisce site/ intera — canonico, porta,
manifest, pagine legali, dati, figure —, e il regime si legge dalla cartella
con la stessa regola. Le due variabili insieme sono un errore, non una
precedenza: chi le mette tutte e due non sa piu' che cosa sta misurando.
`cartella_del_sito()` e' la sola che le legge, per le due suite in Python;
tests/sito.mjs dice lo stesso ai banchi in Node.
"""

import os
import re
from pathlib import Path


def cartella_del_sito(radice, ambiente=None):
    """(cartella, copia, errore): la cartella del sito che le suite leggono.

    Senza RG_SITO e' site/ del repo e `copia` e' None. Con RG_SITO e' quella
    cartella, risolta; `errore` dice perche' non si misura — una cartella che non
    esiste, una senza index.html, RG_PAGINA accanto —, e chi chiama lo fa
    diventare un rosso. Mai un ripiego su site/: un verde di site/ scambiato per
    il verde di una copia e' il guasto muto che RG_SITO deve evitare.
    """
    ambiente = os.environ if ambiente is None else ambiente
    site = Path(radice) / 'site'
    sito = ambiente.get('RG_SITO')
    if not sito:
        return site, None, ''
    c = Path(sito).expanduser().resolve()
    if ambiente.get('RG_PAGINA'):
        return c, sito, ('RG_SITO e RG_PAGINA insieme: la prima sostituisce site/ intera, la seconda il solo '
                         'canonico, e non si sceglie per te quale valga. Usane una.')
    if not c.is_dir():
        return c, sito, 'RG_SITO=%s: la cartella non esiste. Non si ripiega su site/.' % sito
    if not (c / 'index.html').is_file():
        return c, sito, 'RG_SITO=%s: nella cartella non c\'e\' index.html, quindi non e\' una copia del sito. Non si ripiega su site/.' % sito
    return c, sito, ''

# Il menu nuovo (porte-progetto §2.1, §7.1): cinque sezioni nell'ordine della barra.
VISTE_PORTE = ['home', 'esame', 'allenati', 'carteggio', 'statistiche']
# La lista del ridisegno di ottobre (ridisegno-progetto §2): dalla merge di B-5a
# non e' un regime, e chi la dichiara e' una pagina di prima, con il suo motivo.
VISTE_DEL_RIDISEGNO = ['home', 'allenati', 'esame', 'progressi']
# Gli alias (porte-progetto §2.3): i valori di `sezione` che non sono una
# sezione e portano al posto giusto, compresi quelli della stesura di P-107
# (`simulazione`). alias -> (sezione, attivita o pannello).
ALIAS_PORTE = {
    'quiz': ('allenati', None),
    'simulazione': ('esame', None),
    'cart': ('carteggio', None),
    'seg': ('allenati', 'segnali'),
    'tec': ('carteggio', 'tecniche'),
    'diag': ('statistiche', None),
    'progressi': ('statistiche', None),
    'oggi': ('home', None),
    'info': ('home', 'info'),
}
# Dove porta /app (R-NAV-12): Allenati, senza segmento (decisione 1). Nel
# ridisegno portava a Allenati · Quiz, `/?sezione=allenati&segmento=quiz`, e una
# porta che ci porta ancora e' rossa.
DESTINAZIONE_PORTA = '/?sezione=allenati'
DESTINAZIONE_DEL_RIDISEGNO = '/?sezione=allenati&segmento=quiz'
# La pagina senza le due dichiarazioni: dalla merge di P-81 e' un rosso, non un regime.
DI_PRIMA = ('senza navigazioneSito() e VISTE_RIDISEGNO: e\' la pagina di prima del ridisegno, che dalla merge di P-81 '
            '(20 ottobre 2026) non passa piu\' — il documento di studio e\' quello del menu nuovo (specifica §6.2)')
# La pagina con la lista di ottobre: dalla merge di B-5a e' un rosso, non un regime.
DEL_RIDISEGNO = ('VISTE_RIDISEGNO e\' %s, la lista del ridisegno di ottobre: e\' la pagina di prima del menu nuovo, '
                 'il regime scaduto con la merge di B-5a (P-116, 11 dicembre 2026). Il documento di studio ha le cinque '
                 'sezioni %s (porte-progetto §2.1, specifica §6.2)' % (VISTE_DEL_RIDISEGNO, VISTE_PORTE))


def senza_commenti(testo):
    """Toglie i commenti, per non scambiare una citazione per un uso.

    Euristica dichiarata, non un parser: si tolgono i blocchi /* */ e le righe
    che cominciano con //, * o <!--. Basta per queste pagine e non pretende di
    piu'; se un giorno non bastasse, il sintomo sarebbe un falso allarme, che e'
    il verso giusto in cui sbagliare.
    """
    testo = re.sub(r'/\*.*?\*/', ' ', testo, flags=re.S)
    righe = [r for r in testo.split('\n')
             if not re.match(r'\s*(//|\*|<!--)', r)]
    return '\n'.join(righe)


def viste_dichiarate(testo):
    """La lista di `const VISTE_RIDISEGNO = [...]`, o None se non c'e'."""
    m = re.search(r'^const VISTE_RIDISEGNO = \[([^\]]*)\];', senza_commenti(testo), re.M)
    if not m:
        return None
    return re.findall(r"'([a-z]+)'", m.group(1))


def regime_della_pagina(testo):
    """('porte' | 'di prima' | 'a metà', motivo).

    'di prima' e' la pagina senza nessuna delle due dichiarazioni (P-89) e quella
    con la lista del ridisegno di ottobre (P-118): non sono un regime, e chi legge
    le fa diventare un rosso con il motivo."""
    t = senza_commenti(testo)
    nav = re.search(r'^(?:async\s+)?function\s+navigazioneSito\s*\(', t, re.M) is not None
    viste = viste_dichiarate(testo)
    if not nav and viste is None:
        return 'di prima', DI_PRIMA
    if nav and viste == VISTE_PORTE:
        return 'porte', ''
    if nav and viste == VISTE_DEL_RIDISEGNO:
        return 'di prima', DEL_RIDISEGNO
    if not nav:
        return 'a metà', 'VISTE_RIDISEGNO senza navigazioneSito(): il regime si legge da tutte e due'
    if viste is None:
        return 'a metà', 'navigazioneSito() senza VISTE_RIDISEGNO: il regime si legge da tutte e due'
    return 'a metà', ('VISTE_RIDISEGNO e\' %s, non %s (porte-progetto §2.1, §7.1): la lista si riconosce esatta, '
                      'anche nell\'ordine' % (viste, VISTE_PORTE))


def canonico(site, pagina_env=None):
    """{nome, testo, regime, motivo, copia} del documento di studio.

    `nome` e' sempre `index.html`. `motivo` e' vuoto quando la pagina e' nel
    regime «porte» e `app.html` e' la porta; altrimenti dice che cosa non torna —
    la pagina di prima, quella del ridisegno, una a meta', un app.html che
    dichiara il regime —, e chi legge lo fa diventare un rosso.
    """
    site = Path(site)
    if pagina_env:
        testo = Path(pagina_env).read_text(encoding='utf-8')
        regime, motivo = regime_della_pagina(testo)
        return {'nome': 'index.html', 'testo': testo, 'regime': regime,
                'motivo': (('la copia %s: ' % pagina_env) + motivo) if motivo else '', 'copia': pagina_env}
    index = (site / 'index.html').read_text(encoding='utf-8')
    ri, mi = regime_della_pagina(index)
    app = (site / 'app.html').read_text(encoding='utf-8')
    ra, _ = regime_della_pagina(app)
    if ri != 'porte':
        return {'nome': 'index.html', 'testo': index, 'regime': ri, 'motivo': 'site/index.html: ' + mi, 'copia': None}
    motivo = '' if ra != 'porte' else ('anche site/app.html dichiara il regime, e dev\'essere la porta: '
                                       'una pagina sola e\' il documento di studio')
    return {'nome': 'index.html', 'testo': index, 'regime': ri, 'motivo': motivo, 'copia': None}


def e_porta(testo):
    """I difetti di `site/app.html` come porta di compatibilita' (ridisegno §3.2): [] se e' una porta.

    Porta a `/?sezione=allenati`, senza segmento (porte-progetto §2.3, decisione
    1), con il link «Apri Allenati» e il titolo di sempre. Fino a P-118 la
    destinazione dipendeva dal regime del canonico, e nel ridisegno era
    Allenati · Quiz: una porta che ci porta ancora e' rossa.
    """
    dest = DESTINAZIONE_PORTA
    t = senza_commenti(testo)
    difetti = []
    if re.search(r"import\s[^;]*from\s*['\"]/engine\.js['\"]|import\(['\"]/engine\.js", t):
        difetti.append('importa /engine.js: la porta non ha banca ne\' selezione')
    if re.search(r'^function indirizzoApi\(', t, re.M):
        difetti.append('dichiara indirizzoApi(): il client degli account non si duplica nella porta')
    if 'indexedDB' in t:
        difetti.append('apre indexedDB: la copia dell\'account la apre solo il canonico')
    if re.search(r"fetch\(\s*['\"]/dati/", t):
        difetti.append('chiede la banca: la porta non la carica')
    if 'location.replace(' not in t:
        difetti.append('non fa location.replace() verso il canonico')
    if not re.search(re.escape(dest) + r'(?![&\w])', t) or DESTINAZIONE_DEL_RIDISEGNO in t:
        difetti.append('non porta a %s' % dest)
    if not re.search(r'<a href="' + re.escape(dest) + r'"[^>]*>Apri Allenati</a>', testo):
        difetti.append('senza script non mostra il link «Apri Allenati» verso %s' % dest)
    if 'location.hash' not in t or 'replaceState(' not in t:
        difetti.append('non legge il frammento in memoria e non lo toglie con replaceState: un gettone resterebbe nell\'URL')
    m = re.search(r'<title>(.*?)</title>', testo, re.S)
    if not m or m.group(1).strip() != 'Apri Allenati · Rotta Giusta':
        difetti.append('il titolo non e\' «Apri Allenati · Rotta Giusta»: %r' % (m.group(1).strip() if m else None))
    return difetti
