# -*- coding: utf-8 -*-
"""Test dei dati pubblicati: la forma dei JSON e le invarianti che nessuno ricalcola piu'.

    python3 tests/test_dati.py     # da qualsiasi cwd; esce con 1 se una verifica fallisce

Senza pytest, nello stile del progetto originario: `check(nome, cond, extra)`,
un contatore e la lista dei falliti. Solo libreria standard, Python 3.9.

Nel progetto originario molte di queste cose venivano ricalcolate all'avvio
del server (le figure doppione, le annotazioni, gli abbinamenti corretti a
mano). Qui i JSON sono file committati e nessuno li rigenera: se qualcuno li
tocca «per sistemarli», l'unico posto dove si vede e' questo.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent

# Le frasi spia sono una sola cosa, e stanno nel guardiano.
sys.path.insert(0, str(RADICE / 'strumenti'))
sys.path.insert(0, str(RADICE / 'tests'))
from controlla import SPIA, controlla_testo, file_di_testo  # noqa: E402
import controlla  # noqa: E402
import regime_pagina  # noqa: E402

# RG_SITO=<cartella> (P-84): i dati, il manifest, le pagine e gli indirizzi si
# misurano su quella copia di site/, con la regola di tests/regime_pagina.py —
# perche' test_indirizzi e la versione nel manifest dicano la copia che P-81
# sta per sostituire, non il sito di oggi. Una copia che non si puo' misurare e'
# un rosso detto qui, prima di leggere un file: mai un ripiego su site/. Il
# guardiano e i documenti restano quelli del repo.
SITE, SITO, ERRORE_SITO = regime_pagina.cartella_del_sito(RADICE)
if ERRORE_SITO:
    print('1 verifica FALLITA, e nessun\'altra eseguita:\n   ' + ERRORE_SITO)
    sys.exit(1)
DATI = SITE / 'dati'

ok = 0
falliti = []


def check(nome, cond, extra=''):
    global ok
    if cond:
        ok += 1
    else:
        # (extra,) e non extra: con una tupla come dettaglio, '%s' % extra lanciava
        # TypeError e la suite cadeva invece di dire rosso (trovato da P-103).
        falliti.append('%s%s' % (nome, (': %s' % (extra,)) if extra != '' else ''))


def leggi(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


# --- il guardiano deve girare nella suite --------------------------------------

def test_controlla():
    esito = subprocess.run([sys.executable, str(RADICE / 'strumenti' / 'controlla.py')],
                           capture_output=True, text=True)
    righe = [r for r in esito.stdout.splitlines() if not r.startswith('   ')]
    check('strumenti/controlla.py esce 0', esito.returncode == 0,
          ' | '.join(righe[-12:]) + (esito.stderr.strip() and ' | ' + esito.stderr.strip()))


def test_worktree_esclusi():
    """P-108: il guardiano non entra nei worktree delle sessioni, e solo in quelli.

    Dal checkout principale os.walk scendeva in .claude/worktrees/<nome>/, copie
    intere del repo con dentro anche controlla.py, che contiene le frasi che
    cerca: un rosso che non riguarda il repo, e un rosso che si impara a
    ignorare e' un guasto muto in arrivo. L'altra meta' conta di piu': lo stesso
    file fuori da .claude/worktrees/ — anche dentro .claude/, che ha le skill
    committate, o in un'altra cartella che si chiama worktrees — resta preso.
    Saltare la cartella sbagliata e' il modo di spegnere il controllo.
    """
    import tempfile
    nota = 'Questo materiale viene dalla Lega ' + 'Navale.\n'  # spezzato: questo file non e' esente
    vietato = controlla.VIETATI[0]
    with tempfile.TemporaryDirectory() as tmp:
        radice = Path(tmp)
        (radice / 'README.md').write_text('repo di prova\n', encoding='utf-8')
        dentro = radice / '.claude' / 'worktrees' / 'prova'
        fuori = [radice / '.claude' / 'skills' / 'prova', radice / 'altro' / 'worktrees' / 'prova',
                 radice / 'docs']
        for d in [dentro] + fuori:
            d.mkdir(parents=True)
            (d / 'nota.md').write_text(nota, encoding='utf-8')
            (d / vietato).write_bytes(b'xlsx finto')
        esaminati, guai = controlla.esamina(radice)
        rel_dentro = dentro.relative_to(radice).as_posix()
        check('il guardiano non legge i file di .claude/worktrees/',
              not any(r.startswith(rel_dentro) for r, _ in esaminati),
              [r for r, _ in esaminati if r.startswith(rel_dentro)])
        check('il guardiano non riporta guai da .claude/worktrees/',
              not any(rel_dentro in g for g in guai), [g for g in guai if rel_dentro in g])
        for d in fuori:
            rel = d.relative_to(radice).as_posix()
            check('il guardiano trova il nome di terzi in %s/' % rel,
                  any('nome di terzi' in g and rel + '/nota.md' in g for g in guai), guai)
            check('il guardiano trova il file vietato in %s/' % rel,
                  any('provenienza non dichiarata' in g and rel + '/' + vietato in g for g in guai), guai)


def test_titolare():
    """Il nome del titolare sta nell'informativa, e in nessun altro file.

    L'art. 13.1.a del GDPR chiede l'identita' del titolare, e il guardiano
    rifiuta il nome dell'autore: l'eccezione e' una sola, site/privacy.html,
    e vale solo per il nome, mai per gli identificatori delle macchine
    (account-progetto.md §15.4). Il nome vero non si scrive qui — farebbe
    fallire il guardiano —: le impronte si sostituiscono con quelle di un nome
    finto, e si prova il meccanismo."""
    check('controlla.py dichiara il file dell\'informativa',
          getattr(controlla, 'TITOLARE_FILE', None) == 'site/privacy.html')
    check('controlla.py cerca anche il cognome', len(controlla.IMPRONTE) >= 7)
    if not hasattr(controlla, 'TITOLARE_K'):
        check('controlla.py dichiara quali impronte sono del titolare', False)
        return
    vere = dict(controlla.IMPRONTA_K)
    finte = {controlla.impronta('pinco'): 6, controlla.impronta('pallino'): 7,
             controlla.impronta('macchinetta'): 2}
    controlla.IMPRONTA_K.clear(); controlla.IMPRONTA_K.update(finte)
    try:
        nome = '<p>Il titolare e\' Pinco Pallino.</p>'
        check('il nome del titolare passa nell\'informativa',
              controlla_testo('site/privacy.html', nome) == [], controlla_testo('site/privacy.html', nome))
        for altrove in ('README.md', 'site/app.html', 'site/avvertenza.html', 'docs/account-progetto.md'):
            check('il nome del titolare non passa in %s' % altrove,
                  len(controlla_testo(altrove, nome)) == 2, controlla_testo(altrove, nome))
        check('nell\'informativa una macchina resta un identificatore privato',
              any('#2' in g for g in controlla_testo('site/privacy.html', 'host macchinetta')))
    finally:
        controlla.IMPRONTA_K.clear(); controlla.IMPRONTA_K.update(vere)


def test_segreti():
    """Il guardiano guarda anche il server, e riconosce una chiave di Scaleway.

    I segreti stanno sulla macchina, mai nel repo (account-progetto.md §16.2). Le
    chiavi qui sotto si compongono a pezzi apposta: scritte intere, questo file
    farebbe fallire il guardiano che le cerca."""
    esaminati = {rel for rel, _ in file_di_testo()}
    check('controlla.py esamina server/', 'server/server.mjs' in esaminati and 'server/db.mjs' in esaminati,
          'server/ non e\' fra i file di testo esaminati')

    accesso = 'SCW' + 'X7K2M9Q4R8T1V5W3Z'           # 20 caratteri, la forma di una access key
    segreta = '3f2a9c1e-' + '7b4d-4e8a-9c21-5d6f0a8b1e47'  # un UUID, la forma di una secret key

    def trova(testo, dove='server/configura.mjs'):
        return controlla_testo(dove, testo)

    casi = [
        ('una access key in un modulo', "const chiave = '%s';" % accesso),
        ('una access key in un file di configurazione', 'SCW_ACCESS_KEY=%s' % accesso),
        ('una secret key accanto al suo nome', 'SCW_SECRET_KEY=%s' % segreta),
        ('una secret key in un header', "headers: { 'X-Auth-Token': '%s' }" % segreta),
        ('una secret key in JSON', '{"secret_key": "%s"}' % segreta),
    ]
    for nome, testo in casi:
        guai = trova(testo)
        check('controlla.py trova %s' % nome, any('Scaleway' in g for g in guai), guai or 'nessun guaio')
        check('controlla.py non stampa %s' % nome, not any(accesso in g or segreta in g for g in guai),
              'il messaggio finisce nei log quanto il repo')
    check('controlla.py trova la chiave anche fuori da server/',
          any('Scaleway' in g for g in trova('SCW_SECRET_KEY=%s' % segreta, 'docs/appunti.md')))

    # Niente falsi allarmi: un UUID da solo non e' una chiave, e il nome della
    # variabile senza un valore e' documentazione.
    for nome, testo in [
        ('un UUID da solo', "sim_uid: '%s'" % segreta),
        ('il nome della variabile senza valore', 'la chiave sta in SCW_SECRET_KEY, sulla macchina'),
        ('una parola che comincia con SCW', 'SCWIPPY e SCW_DEFAULT_REGION=nl-ams'),
    ]:
        check('controlla.py non scambia per chiave %s' % nome, not any('Scaleway' in g for g in trova(testo)))


def test_materiale_dichiarato():
    """Un file del server che non e' codice e' materiale di qualcun altro, e si dichiara.

    `server/password-comuni.txt` viene da SecLists (account-progetto.md §5.2): il
    README ne dichiara la fonte, la licenza e l'impronta. Il guardiano pretende
    che ogni file di `server/` che non e' un modulo compaia nel README con il
    suo percorso e la sua impronta SHA-256: un file nuovo non dichiarato, o uno
    cambiato senza aggiornare la dichiarazione, fa fallire la suite."""
    import hashlib
    check('controlla.py sa dire che cosa manca nel README',
          hasattr(controlla, 'dichiarazioni'), 'manca controlla.dichiarazioni()')
    if not hasattr(controlla, 'dichiarazioni'):
        return
    readme = (RADICE / 'README.md').read_text(encoding='utf-8')
    veri = {p.relative_to(RADICE).as_posix(): p.read_bytes()
            for p in (RADICE / 'server').iterdir() if p.is_file() and p.suffix != '.mjs'}
    check('c\'e\' almeno l\'elenco delle password comuni', 'server/password-comuni.txt' in veri, sorted(veri))
    check('il materiale del server e\' dichiarato', controlla.dichiarazioni(veri, readme) == [],
          controlla.dichiarazioni(veri, readme))
    nuovo = {'server/altro-elenco.txt': b'una\ndue\n'}
    check('un file non dichiarato si trova', any('altro-elenco' in g for g in controlla.dichiarazioni(nuovo, readme)))
    cambiato = {'server/password-comuni.txt': veri.get('server/password-comuni.txt', b'') + b'aggiunta\n'}
    check('un file cambiato senza la dichiarazione si trova',
          any('impronta' in g for g in controlla.dichiarazioni(cambiato, readme)))
    impronta = hashlib.sha256(nuovo['server/altro-elenco.txt']).hexdigest()
    check('dichiarato con percorso e impronta, passa',
          controlla.dichiarazioni(nuovo, 'server/altro-elenco.txt ' + impronta) == [])


# --- caricamento ----------------------------------------------------------------

VERSION = (RADICE / 'VERSION').read_text(encoding='utf-8').strip()
quiz = leggi(DATI / 'quiz.json')
meta = leggi(DATI / 'meta.json')
tecniche = leggi(DATI / 'tecniche.json')
carteggio = leggi(DATI / 'carteggio.json')
carteggio_e12 = leggi(DATI / 'carteggio_e12.json')
indice_figure = leggi(SITE / 'figure' / 'index.json')
risultato = leggi(RADICE / 'strumenti' / 'tecniche-carteggio' / 'risultato.json')
per_id = {q['id']: q for q in quiz}


def esatta(qid):
    q = per_id[qid]
    return q['r'][q['x']]


# --- forma dei quiz ---------------------------------------------------------------

def test_quiz():
    base = [q for q in quiz if q['k'] == 'base']
    vela = [q for q in quiz if q['k'] == 'vela']
    check('quiz: 1722 quesiti', len(quiz) == 1722, len(quiz))
    check('quiz: 1472 base', len(base) == 1472, len(base))
    check('quiz: 250 vela', len(vela) == 250, len(vela))
    check('quiz: solo base e vela', len(base) + len(vela) == len(quiz))
    check('quiz: id unici', len(per_id) == len(quiz))
    campi = {'id', 'k', 't', 'v', 'd', 'r', 'x', 'f', 'p'}
    check('quiz: ogni quesito ha id,k,t,v,d,r,x,f,p',
          all(campi <= set(q) for q in quiz),
          [q.get('id') for q in quiz if not campi <= set(q)][:5])
    check('quiz: 0 <= x < len(r)',
          all(isinstance(q['x'], int) and 0 <= q['x'] < len(q['r']) for q in quiz),
          [q['id'] for q in quiz if not (isinstance(q['x'], int) and 0 <= q['x'] < len(q['r']))][:5])
    check('quiz base: 3 risposte', all(len(q['r']) == 3 for q in base),
          [q['id'] for q in base if len(q['r']) != 3][:5])
    check('quiz vela: 2 risposte Vero/Falso', all(q['r'] == ['Vero', 'Falso'] for q in vela),
          [q['id'] for q in vela if q['r'] != ['Vero', 'Falso']][:5])


# --- meta -------------------------------------------------------------------------

def test_meta():
    s = meta['stats']
    con_figura = [q for q in quiz if q['f']]
    con_fm = [q for q in quiz if q.get('fm')]
    check('meta.stats.quiz_base', s['quiz_base'] == sum(1 for q in quiz if q['k'] == 'base') == 1472, s['quiz_base'])
    check('meta.stats.quiz_vela', s['quiz_vela'] == sum(1 for q in quiz if q['k'] == 'vela') == 250, s['quiz_vela'])
    check('meta.stats.carteggio_sl', s['carteggio_sl'] == len(carteggio) == 135, s['carteggio_sl'])
    check('meta.stats.carteggio_e12', s['carteggio_e12'] == len(carteggio_e12) == 50, s['carteggio_e12'])
    check('meta.stats.quiz_con_figura', s['quiz_con_figura'] == len(con_figura) == 119, (s['quiz_con_figura'], len(con_figura)))
    check('meta.stats.quiz_figura_mancante', s['quiz_figura_mancante'] == len(con_fm) == 1, (s['quiz_figura_mancante'], len(con_fm)))
    check('meta.stats.temi', s['temi'] == len(meta['temi']) == 8, (s['temi'], len(meta['temi'])))
    voci = sum(len(t['voci']) for t in meta['temi'])
    check('meta.stats.voci', s['voci'] == voci == 44, (s['voci'], voci))
    check('meta.stats.tecniche', s['tecniche'] == len(meta['tecniche']) == 12, (s['tecniche'], len(meta['tecniche'])))

    pesi = meta['pesi_esame']
    check('meta.pesi_esame: 8 temi', len(pesi) == 8, len(pesi))
    check('meta.pesi_esame: somma 20', sum(pesi.values()) == 20, sum(pesi.values()))
    check('meta.pesi_esame: gli stessi temi di meta.temi',
          set(pesi) == {t['tema'] for t in meta['temi']})
    check('meta.prove.base', meta['prove']['base'] == {'n': 20, 'minuti': 30, 'errori_max': 4}, meta['prove']['base'])
    check('meta.prove.vela', meta['prove']['vela'] == {'n': 5, 'minuti': 15, 'errori_max': 1}, meta['prove']['vela'])
    check('meta.versione == VERSION', meta['versione'] == VERSION, (meta['versione'], VERSION))

    png = sorted(p.name for p in (SITE / 'figure').glob('*.png'))
    check('meta.figure == 102 (la n. 8 era un doppione della 99: tolta)', meta['figure'] == 102, meta['figure'])
    check('meta.figure == PNG in site/figure/', meta['figure'] == len(png), (meta['figure'], len(png)))
    check('meta.figure == len(figure/index.json)', meta['figure'] == len(indice_figure), (meta['figure'], len(indice_figure)))


# --- figure -----------------------------------------------------------------------

def test_figure():
    cartella = SITE / 'figure'
    riferite = [q['f'] for q in quiz if q['f']]
    distinte = sorted(set(riferite))
    check('figure: 119 quiz con figura', len(riferite) == 119, len(riferite))
    check('figure: 102 file distinti referenziati', len(distinte) == 102, len(distinte))
    mancanti = [f for f in distinte if not (cartella / f).is_file()]
    check('figure: ogni file referenziato esiste', not mancanti, mancanti)

    # Nel progetto originario il doppione (base-59) lo scovava il server a ogni
    # avvio confrontando gli md5; qui e' un dato, e va difeso.
    md5 = {}
    for p in cartella.glob('*.png'):
        md5.setdefault(hashlib.md5(p.read_bytes()).hexdigest(), []).append(p.name)
    doppioni = sorted(f for f in distinte
                      if (cartella / f).is_file()
                      and len(md5[hashlib.md5((cartella / f).read_bytes()).hexdigest()]) > 1)
    check('figure: nessun file referenziato e\' il doppione md5 di un altro', not doppioni, doppioni)


# --- le invarianti del progetto originario -------------------------------------------

# a) I dieci abbinamenti quiz -> figura corretti a mano: il decreto numera le
#    figure in un ordine che non e' quello dei quesiti, e chi «rimette in
#    ordine» i numeri rompe proprio queste coppie.
ABBINAMENTI = {
    'base-177': 'figura-012.png', 'base-178': 'figura-011.png',
    'base-647': 'figura-045.png', 'base-650': 'figura-042.png',
    'base-662': 'figura-056.png', 'base-679': 'figura-053.png',
    'base-1062': 'figura-102.png', 'base-1063': 'figura-103.png',
    'vela-130': 'figura-099.png', 'vela-131': 'figura-098.png',
}

# d) I 37 quesiti oscurati (superati dalla normativa, non escono all'esame).
OSCURATI = {
    'base-106', 'base-144', 'base-146', 'base-232', 'base-276', 'base-278', 'base-281',
    'base-283', 'base-286', 'base-295', 'base-297', 'base-298', 'base-304', 'base-305',
    'base-307', 'base-308', 'base-313', 'base-314', 'base-405', 'base-408', 'base-446',
    'base-455', 'base-466', 'base-468', 'base-505', 'base-593', 'base-599', 'base-517',
    'base-607', 'base-699', 'base-822', 'base-730', 'base-1032', 'base-1093', 'base-1260',
    'base-1310', 'base-1342',
}

# e) Gli 11 quesiti toccati dal DM 133/2024 (dotazioni di sicurezza).
DM_133_2024 = [
    'base-295', 'base-313', 'base-314', 'base-304', 'base-277', 'base-278', 'base-281',
    'base-308', 'base-274', 'base-293', 'base-297',
]

# f) La risposta esatta dei quesiti annotati (gli 11 del DM 133/2024, base-405,
#    base-763 e i 37 oscurati), fissata da una tabella e non riletta dai dati. Verificata
#    contro il seed originario dal test del progetto sorgente il 4 settembre
#    2026. E' una guardia di regressione: l'annotazione dice che il decreto e'
#    superato, ma la risposta del decreto resta quella. Se questa tabella non
#    torna piu', qualcuno ha «sistemato» una risposta, e non si deve.
RISPOSTE_ANNOTATI = {
    'base-106': 1,
    'base-144': 0,
    'base-146': 2,
    'base-232': 1,
    'base-274': 0,
    'base-276': 0,
    'base-277': 1,
    'base-278': 1,
    'base-281': 1,
    'base-283': 2,
    'base-286': 1,
    'base-293': 2,
    'base-295': 2,
    'base-297': 1,
    'base-298': 0,
    'base-304': 1,
    'base-305': 1,
    'base-307': 2,
    'base-308': 0,
    'base-313': 1,
    'base-314': 1,
    'base-405': 0,
    'base-408': 1,
    'base-763': 0,   # P-103: l'esatta senza i gruppi e' quella del decreto, pagina 128
    'base-446': 2,
    'base-455': 1,
    'base-466': 0,
    'base-468': 1,
    'base-505': 2,
    'base-517': 2,
    'base-593': 1,
    'base-599': 0,
    'base-607': 1,
    'base-699': 1,
    'base-730': 1,
    'base-822': 1,
    'base-1032': 2,
    'base-1093': 0,
    'base-1260': 2,
    'base-1310': 2,
    'base-1342': 2,
}


# g) I progressivi `p` del decreto, letti sull'immagine delle pagine dell'Allegato A
#    (fonte/allegato-A-DD-131-2022.pdf, la colonna PROGRESSIVO, a 300 dpi) il
#    13 ottobre 2026 (P-77). Il testo estratto non basta: e' proprio lui ad aver
#    prodotto l'unico errore.
#
#    Corretto, perche' il PDF smentisce la banca: base-8, pagina 2, riga 8.
#    Il decreto scrive «1.1.1-8»; l'estrazione aveva intrecciato il numero con
#    le lettere della domanda accanto («specchio di poppa») e scritto
#    «zzetto1 d.1i. 1p-o8ppa.». Nessun altro quesito porta 1.1.1-8.
PROGRESSIVI_CORRETTI = {'base-8': '1.1.1-8'}

#    Non corretti, perche' il PDF li scrive cosi': un punto dove gli altri
#    hanno il trattino, e un numero che non e' quello della serie. Non si
#    ricostruisce il numero «giusto» dal contesto: all'esame vale il decreto, e
#    questi tre non si trovano per numero (cercaNumero(), R-NUM-02).
PROGRESSIVI_DEL_DECRETO = {
    'base-385': '1.3.2.113',   # pagina 65, riga 385, voce «Centro Internazionale Radio Medico (CIRM).»
    'base-943': '1.6.1.97',    # pagina 158, riga 943, fra 1.6.2-33 e 1.6.1-42
    'base-1326': '1.8.1.38',   # pagina 222, riga 1326, fra 1.8.1-37 e 1.8.1-39
}

#    Ripetuti nel decreto, tutti e undici: due righe del PDF con lo stesso
#    progressivo. Nessuno e' un errore di estrazione, quindi restano, e
#    cercaNumero() apre tutti e due i quesiti. Le sette di 1.2.2 sono le righe
#    pari di «Calcolo dell'autonomia» (pagine 27-29), che il decreto numera
#    1.2.2 alternate alle 1.2.3: le 1.2.2-2…8 vere sono «Irregolarita', piccole
#    avarie» alle pagine 25-26.
RIPETUTI_DEL_DECRETO = {
    '1.2.2-2': ['base-145', 'base-156'],    # pagine 25 e 27
    '1.2.2-3': ['base-146', 'base-158'],    # pagine 25 e 27
    '1.2.2-4': ['base-147', 'base-160'],    # pagine 25 e 27
    '1.2.2-5': ['base-148', 'base-162'],    # pagine 25 e 28
    '1.2.2-6': ['base-149', 'base-164'],    # pagine 25 e 28
    '1.2.2-7': ['base-150', 'base-166'],    # pagine 26 e 28
    '1.2.2-8': ['base-151', 'base-168'],    # pagine 26 e 29
    '1.5.2-3': ['base-665', 'base-666'],    # pagine 111 e 112
    '1.6.3-17': ['base-920', 'base-921'],   # pagina 154
    '1.6.1-38': ['base-925', 'base-926'],   # pagina 155
    '1.7.5-63': ['base-1192', 'base-1193'], # pagina 199
}


def test_progressivi():
    for qid, p in PROGRESSIVI_CORRETTI.items():
        check('progressivo %s == %s (PDF)' % (qid, p), per_id[qid]['p'] == p, per_id[qid]['p'])
    for qid, p in PROGRESSIVI_DEL_DECRETO.items():
        check('progressivo %s resta %s, come nel PDF' % (qid, p), per_id[qid]['p'] == p, per_id[qid]['p'])
    forma = re.compile(r'^\d+\.\d+\.\d+-\d+$')
    illeggibili = sorted(q['id'] for q in quiz if not forma.match(q['p']))
    check('progressivi illeggibili: solo quelli che il decreto scrive cosi\'',
          illeggibili == sorted(PROGRESSIVI_DEL_DECRETO), illeggibili)
    per_p = {}
    for q in quiz:
        per_p.setdefault(q['p'], []).append(q['id'])
    ripetuti = {p: ids for p, ids in per_p.items() if len(ids) > 1}
    check('progressivi ripetuti: esattamente quelli del decreto',
          ripetuti == RIPETUTI_DEL_DECRETO, sorted(set(ripetuti) ^ set(RIPETUTI_DEL_DECRETO)))


def test_invarianti():
    # a) abbinamenti corretti a mano
    for qid, fig in ABBINAMENTI.items():
        check('abbinamento %s -> %s' % (qid, fig), per_id[qid]['f'] == fig, per_id[qid]['f'])

    # b) le due risposte rotte dall'estrazione del PDF, corrette a mano
    check('base-226: x == 0', per_id['base-226']['x'] == 0, per_id['base-226']['x'])
    check('base-226: la risposta 0 contiene «piedino»', 'piedino' in per_id['base-226']['r'][0],
          per_id['base-226']['r'][0])
    check('base-1418: x == 1', per_id['base-1418']['x'] == 1, per_id['base-1418']['x'])

    # c) l'unica figura mancante
    con_fm = [q['id'] for q in quiz if q.get('fm')]
    check('base-59: f == None', per_id['base-59']['f'] is None, per_id['base-59']['f'])
    check('base-59: fm valorizzato', bool(per_id['base-59'].get('fm')))
    check('fm: solo base-59', con_fm == ['base-59'], con_fm)

    # d) oscurati
    osc = [q for q in quiz if q.get('osc')]
    check('osc: 37 quesiti', len(osc) == 37, len(osc))
    check('osc: tutti base', all(q['k'] == 'base' for q in osc), [q['id'] for q in osc if q['k'] != 'base'])
    check('osc: l\'insieme atteso', {q['id'] for q in osc} == OSCURATI,
          sorted({q['id'] for q in osc} ^ OSCURATI))
    nbp = {q['id'] for q in quiz if q.get('nbp')}
    check('osc e nbp marcano gli stessi quesiti', nbp == {q['id'] for q in osc}, sorted(nbp ^ {q['id'] for q in osc}))
    check('nbp: ogni nota contiene «non uscirà»',
          all('non uscirà' in q['nbp'] for q in quiz if q.get('nbp')),
          [q['id'] for q in quiz if q.get('nbp') and 'non uscirà' not in q['nbp']])
    check('nbp: nessuno senza osc', not [q['id'] for q in quiz if q.get('nbp') and not q.get('osc')],
          [q['id'] for q in quiz if q.get('nbp') and not q.get('osc')])

    # e) note dopo la risposta: i DM 133/2024 non oscurati, piu' il dubbio sui flap
    #    e la risposta senza i gruppi di base-763 (P-103)
    attesi_nb = sorted((set(DM_133_2024) - OSCURATI) | {'base-405', 'base-763'})
    con_nb = sorted(q['id'] for q in quiz if q.get('nb'))
    check('nb: esattamente 5 quesiti', len(con_nb) == 5, con_nb)
    check('nb: DM 133/2024 non oscurati + base-405 + base-763', con_nb == attesi_nb, (con_nb, attesi_nb))
    for qid in set(DM_133_2024) - OSCURATI:
        nb = per_id[qid].get('nb') or ''
        check('nb %s: contiene «non è stata cambiata» e «DM 133/2024»' % qid,
              'non è stata cambiata' in nb and 'DM 133/2024' in nb, nb[:160])
    check('nb base-405: contiene «lato sinistro»', 'lato sinistro' in (per_id['base-405'].get('nb') or ''))
    # base-763 (1.5.3-37), «Oc (3) W 5s»: l'esatta non dice i gruppi, e il decreto
    # la scrive cosi' (pagina 128, riga 763, letta a 300 dpi il 18 novembre 2026,
    # P-103). Quindi una nota, e la risposta resta quella del decreto.
    nb763 = per_id['base-763'].get('nb') or ''
    check('nb base-763: dice i gruppi di 3, la pagina del decreto e che non è cambiata',
          'gruppi di 3' in nb763 and 'pagina 128' in nb763 and 'non è stata cambiata' in nb763, nb763[:200])
    check('nb base-763: nessuna nota prima di rispondere', not per_id['base-763'].get('nbp'),
          per_id['base-763'].get('nbp'))

    # f) nessuna risposta modificata rispetto al decreto
    attesi = sorted(set(DM_133_2024) | {'base-405', 'base-763'} | OSCURATI)
    check('tabella risposte annotati: copre esattamente gli annotati',
          sorted(RISPOSTE_ANNOTATI) == attesi, sorted(set(RISPOSTE_ANNOTATI) ^ set(attesi)))
    diversi = {qid: (per_id[qid]['x'], x) for qid, x in RISPOSTE_ANNOTATI.items() if per_id[qid]['x'] != x}
    check('risposte annotati: nessuna cambiata rispetto al decreto', not diversi, diversi)

    # g) due risposte che la normativa nuova contraddice, e che restano del decreto
    check('base-304: esatta contiene «diverse dotazioni luminose»',
          'diverse dotazioni luminose' in esatta('base-304'), esatta('base-304'))
    check('base-405: esatta inizia con «di inclinare lo scafo verso il lato dritto»',
          esatta('base-405').startswith('di inclinare lo scafo verso il lato dritto'), esatta('base-405'))
    check('base-763: esatta == «intermittente bianco, periodo 5 secondi.», come a pagina 128',
          esatta('base-763') == 'intermittente bianco, periodo 5 secondi.', esatta('base-763'))


# --- carteggio ----------------------------------------------------------------------

def test_carteggio():
    check('tecniche.json: 135 esercizi', len(tecniche) == 135, len(tecniche))
    check('tecniche.json: ogni esercizio ha almeno una tecnica',
          all(e['tecniche'] for e in tecniche), [e['id'] for e in tecniche if not e['tecniche']])
    # meta.tecniche e' una lista di {tecnica, n}: il nome e quanti esercizi la usano.
    conteggi = {}
    for e in tecniche:
        for t in e['tecniche']:
            conteggi[t] = conteggi.get(t, 0) + 1
    nomi = {t['tecnica'] for t in meta['tecniche']}
    check('tecniche.json: le tecniche sono esattamente meta.tecniche',
          set(conteggi) == nomi, sorted(set(conteggi) ^ nomi))
    check('meta.tecniche: 12 nomi', len(nomi) == len(meta['tecniche']) == 12, len(meta['tecniche']))
    check('meta.tecniche: n == esercizi che usano la tecnica',
          all(conteggi.get(t['tecnica']) == t['n'] for t in meta['tecniche']),
          [(t['tecnica'], t['n'], conteggi.get(t['tecnica'])) for t in meta['tecniche']
           if conteggi.get(t['tecnica']) != t['n']])
    check('meta.tecniche == risultato.tecniche_metodo',
          nomi == set(risultato['tecniche_metodo']),
          sorted(nomi ^ set(risultato['tecniche_metodo'])))
    diversi = [e['id'] for e in tecniche
               if e['tecniche'] != risultato['esercizi'].get(e['id'], {}).get('metodo')]
    check('tecniche.json: tecniche == risultato.esercizi[id].metodo', not diversi, diversi)

    check('carteggio.json: 135 esercizi', len(carteggio) == 135, len(carteggio))
    id_c = {e['id'] for e in carteggio}
    id_t = {e['id'] for e in tecniche}
    check('carteggio.json: stessi id di tecniche.json', id_c == id_t, sorted(id_c ^ id_t))
    check('carteggio.json: id unici', len(id_c) == len(carteggio))
    check('carteggio.json: risposta_ufficiale non vuota',
          all(e.get('risposta_ufficiale') for e in carteggio),
          [e['id'] for e in carteggio if not e.get('risposta_ufficiale')])
    argomenti = {'navigazione costiera', 'correnti', 'scarroccio', 'carburante'}
    check('carteggio.json: argomento noto', all(e['argomento'] in argomenti for e in carteggio),
          sorted({e['argomento'] for e in carteggio} - argomenti))
    check('carteggio.json: carta 5/D o 42/D', all(e['carta'] in {'5/D', '42/D'} for e in carteggio),
          sorted({e['carta'] for e in carteggio} - {'5/D', '42/D'}))
    check('carteggio_e12.json: 50 esercizi', len(carteggio_e12) == 50, len(carteggio_e12))

    # Le annotazioni dei docenti stavano dopo un doppio a-capo (cinque) o attaccate
    # (una): si controllano entrambe le cose.
    doppio = [e['id'] for e in carteggio if '\n\n' in e['risposta_ufficiale']]
    check('carteggio.json: nessun doppio a-capo nelle risposte', not doppio, doppio)
    spia = [e['id'] for e in carteggio if SPIA.search(e['risposta_ufficiale'])]
    check('carteggio.json: nessuna frase spia nelle risposte', not spia, spia)


# --- service worker ----------------------------------------------------------------

def guscio(testo):
    m = re.search(r'const GUSCIO = \[([\s\S]*?)\]', testo)
    return re.findall(r"'(/[^']*)'", m.group(1)) if m else None


def test_sw():
    # Fino al 3 ottobre 2026 qui si controllava il guscio offline: il nome della
    # cache uguale a VERSION, la stessa lista in sw.js e in app.html, ogni voce
    # esistente e senza `.html`. L'ADR-005 ha tolto l'offline: sw.js e' un
    # service worker che si disinstalla (i suoi test, eseguendolo, sono in
    # tests/test_engine.mjs, «sw.js: si toglie di mezzo»). Qui resta la
    # forma: niente guscio, niente cache, nessun gestore di fetch.
    sw = (SITE / 'sw.js').read_text(encoding='utf-8')
    check('sw.js: niente guscio', guscio(sw) is None)
    check('sw.js: niente nome di cache', 'const CACHE' not in sw)
    check('sw.js: nessun gestore di fetch', "addEventListener('fetch'" not in sw)
    check('sw.js: si disinstalla', 'registration.unregister()' in sw)
    # Gli indirizzi puliti nei link, in tutte le pagine. La regola e' nata da un
    # host che rispondeva 308 al percorso con l'estensione (Cloudflare Pages,
    # fino alla 0.26): una risposta rediretta messa nella cache del service
    # worker non si poteva servire a una navigazione, e la pagina moriva con
    # ERR_FAILED anche online. Non c'e' piu' ne' quell'host ne' quella cache;
    # la regola resta perche' e' lei che rende il sito indifferente all'host, e
    # un test che la tiene ferma costa meno di riscoprirla al prossimo trasloco.
    for nome in ('index.html', 'app.html', 'privacy.html', 'avvertenza.html'):
        testo = (SITE / nome).read_text(encoding='utf-8')
        cattivi = re.findall(r'href="(/[A-Za-z0-9._-]+\.html)"', testo)
        check('%s: nessun link interno con .html' % nome, not cattivi, cattivi)


# --- il rinomino: nessun residuo del nome vecchio ----------------------------
#
# Un rinomino lascia residui invisibili, e questo ne aveva due che il conteggio
# a mano non aveva distinto: il nome del database IndexedDB e il marcatore nel
# file esportato. Il primo non si toccava — rinominarlo avrebbe fatto cercare
# alla pagina un archivio che non c'e', e ogni risposta di prima sarebbe
# sparita dal passaggio senza un errore —, quindi il controllo lo dichiarava
# come eccezione invece di fingere che non esista. Dall'ADR-005 la pagina non
# lo legge piu', e l'eccezione si spegne con la lettura: eccezioni_rinomino().

NOME_VECCHIO = 'Open Patente Nautica'
PREFISSO_VECCHIO = 'opn-'


def eccezioni_rinomino():
    """L'unica occorrenza ammessa del vecchio identificativo: il nome del
    database di prima, nella costante della lettura che l'ADR-005 toglie.

    Fino al 3 ottobre 2026 valeva sempre, perche' la pagina leggeva quel
    database per il passaggio nell'account (R-ARCH-07 di allora). Dall'ADR-005
    nessuno lo legge piu': l'eccezione vale solo finche' la lettura e' un
    difetto aperto dichiarato, la riga C-21 di docs/eccezioni-interfaccia.md.
    P-61 toglie la costante e la riga nello stesso commit, e da li' il nome non
    torna in site/ — una pagina che lo rimette, anche per «solo guardare», e'
    rossa qui prima ancora che nel browser."""
    testo = (RADICE / 'docs' / 'eccezioni-interfaccia.md').read_text(encoding='utf-8')
    return ("NOME: 'open-patente-nautica'",) if re.search(r'^\|\s*C-21\s*\|', testo, re.M) else ()


def test_rinomino():
    ECCEZIONI = eccezioni_rinomino()
    for f in sorted(SITE.rglob('*')):
        if not f.is_file() or f.suffix not in ('.html', '.js', '.json'):
            continue
        testo = f.read_text(encoding='utf-8')
        rel = 'site/' + f.relative_to(SITE).as_posix()
        check('%s: nessun "%s"' % (rel, NOME_VECCHIO), NOME_VECCHIO not in testo)
        check('%s: nessun prefisso di cache "%s"' % (rel, PREFISSO_VECCHIO),
              PREFISSO_VECCHIO not in testo)
        residuo = [r for r in testo.split('\n')
                   if 'open-patente-nautica' in r
                   and not any(e in r for e in ECCEZIONI)
                   and 'github.com/ilbeca/open-patente-nautica' not in r]
        check('%s: nessun identificativo vecchio fuori dalle eccezioni' % rel,
              not residuo, residuo[:3])


# --- il prefisso della cache e' uno solo: uscito il 3 ottobre 2026 -----------
#
# test_prefisso_cache (R-ARCH-08) teneva lo stesso prefisso in sw.js e nei
# punti di app.html che cercavano la cache per dire quale versione gira. Con
# l'ADR-005 non c'e' piu' una cache: il prefisso in sw.js non c'e', e quei punti
# di app.html escono con P-61. Che la pagina non crei una cache lo tiene C-22,
# nel browser.


# --- il manifest dichiara delle icone, ed esistono ---------------------------
#
# Fino alla 0.20.0 `icons` era una lista vuota: la PWA si installava senza
# faccia, e niente lo diceva. Un manifest che elenca un file che non c'e'
# fallisce nello stesso modo silenzioso, quindi si controllano tutti e due.

def test_manifest_icone():
    man = json.loads((SITE / 'manifest.json').read_text(encoding='utf-8'))
    icone = man.get('icons') or []
    check('manifest: dichiara delle icone', bool(icone), icone)
    for i in icone:
        f = SITE / i['src'].lstrip('/')
        check('manifest: %s esiste' % i['src'], f.is_file())
        check('manifest: %s ha sizes e type' % i['src'], bool(i.get('sizes')) and bool(i.get('type')), i)
    # Android ritaglia le icone con forme diverse: senza una maskable il segno
    # viene tagliato dal ritaglio di sistema invece che dal disegno.
    check('manifest: almeno una icona maskable',
          any('maskable' in (i.get('purpose') or '') for i in icone),
          [i.get('purpose') for i in icone])
    # E la pagina deve dichiarare la favicon e l'apple-touch-icon: iOS il
    # manifest non lo legge, quindi senza quel link l'icona sulla Home e' uno
    # screenshot della pagina.
    # La pagina che si apre come documento: il solo canonico — la porta app.html
    # rimanda e non si installa (P-80). Fino alla merge di P-81 erano due, la Home
    # e l'app; da P-89 il regime di prima non c'e' piu'.
    for pagina in ('index.html',):
        testo = (SITE / pagina).read_text(encoding='utf-8')
        for rel in ('icon', 'apple-touch-icon'):
            check('%s: <link rel="%s">' % (pagina, rel), ('rel="%s"' % rel) in testo)
        for meta in ('og:title', 'og:description', 'og:image'):
            check('%s: <meta property="%s">' % (pagina, meta), ('property="%s"' % meta) in testo)
    for f in ('og-card.png', 'favicon.svg', 'apple-touch-icon.png'):
        check('site/%s esiste' % f, (SITE / f).is_file())


# --- la Home sta su /, l'app su /app --------------------------------------------
#
# La trappola non e' spostare il file: e' `start_url`. Se l'app si sposta
# e start_url resta '/', chi ha l'icona sulla schermata Home la tocca e si
# ritrova sulla pagina di presentazione invece che sui suoi quiz — e non c'e'
# nessun errore che lo dica.

TERZI_NELLE_PAGINE = re.compile(
    r'<(?:link|script|img|iframe)\b[^>]*\b(?:href|src)\s*=\s*["\']?(?:https?:)?//'
    r'|url\(\s*["\']?(?:https?:)?//'
    r'|@import\s+(?:url\()?\s*["\']?(?:https?:)?//', re.I)


def risorse_di_terzi(testo):
    """Le risorse che una pagina caricherebbe da un altro host: [(riga, testo)]."""
    return [(n, r.strip()[:90]) for n, r in enumerate(testo.split('\n'), 1)
            if TERZI_NELLE_PAGINE.search(r)]


def test_nessuna_risorsa_di_terzi():
    """Le pagine non caricano niente da un altro host: ogni richiesta del genere
    manda l'IP di chi visita a un terzo che l'informativa non nomina. Google
    Fonts nella Home l'ha fatto fino al 1° ottobre 2026 senza che niente lo
    dicesse (account-progetto.md §15.4, il primo parere). I collegamenti <a>
    non contano: li apre chi li tocca. L'API degli account la chiama lo script,
    non un tag, e l'informativa la nomina."""
    for f in sorted(SITE.glob('*.html')):
        trovate = risorse_di_terzi(f.read_text(encoding='utf-8'))
        check('%s non carica risorse da altri host' % f.name, not trovate, trovate[:3])
    # Provato al contrario: le forme che deve vedere, e quelle che non deve.
    for riga in ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Manrope">',
                 '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>',
                 '<script src="//cdn.esempio.net/x.js"></script>',
                 '<img src="https://esempio.net/pixel.gif">',
                 'body{background:url("https://esempio.net/a.png")}',
                 '@import url(https://esempio.net/a.css);'):
        check('una risorsa di terzi si vede: %s' % riga[:40], bool(risorse_di_terzi(riga)))
    for riga in ('<a href="https://github.com/ilbeca/rotta-giusta">codice</a>',
                 '<link rel="preload" href="/caratteri/manrope-latin-wght-normal.woff2" as="font">',
                 'src:url(/caratteri/manrope-latin-wght-normal.woff2) format("woff2");'):
        check('una risorsa di casa non e\' di terzi: %s' % riga[:40], not risorse_di_terzi(riga))


def test_indirizzi():
    """R-ARCH-06 e R-ARCH-09 (docs/ridisegno-progetto.md §3.2): un documento solo
    su `/`, `start_url` `/`, `app.html` una porta di compatibilita' con il suo
    titolo, e le pagine legali che tornano a `/`. Il regime si legge dalla
    pagina, con la regola di tests/regime_pagina.py: la pagina di prima del
    ridisegno (P-89), quella del ridisegno di ottobre (P-118), o una a meta', e'
    rossa anche qui.

    Fino alla merge di P-81 c'era un secondo ramo, quello della pagina di prima:
    la Home su `/`, l'app su `/app`, `start_url` l'app e i legali che tornavano
    a `/app`. Misurato prima di toglierlo, la pagina di v0.31.0 lo passava
    intero; ora e' rossa al primo controllo, con il motivo."""
    import re as _re
    man = json.loads((SITE / 'manifest.json').read_text(encoding='utf-8'))
    canonico = regime_pagina.canonico(SITE)
    check('il documento di studio e\' nel regime del menu nuovo (regime letto: %s)' % canonico['regime'], not canonico['motivo'], canonico['motivo'])
    titolo = lambda f: (_re.search(r'<title>(.*?)</title>',
                        (SITE / f).read_text(encoding='utf-8'), _re.S) or [None, ''])[1].strip()
    tv, tp = titolo('index.html'), titolo('app.html')
    check('manifest: scope copre tutto il sito', man.get('scope') == '/', man.get('scope'))
    check('site/app.html esiste', (SITE / 'app.html').is_file())
    check('manifest: start_url e\' il documento di studio, /', man.get('start_url') == '/', man.get('start_url'))
    check('il titolo del canonico e\' «Rotta Giusta — quiz e carteggio per la patente nautica»',
          tv == 'Rotta Giusta — quiz e carteggio per la patente nautica', tv)
    check('il titolo della porta e\' «Apri Allenati · Rotta Giusta»', tp == 'Apri Allenati · Rotta Giusta', tp)
    # La porta va a `/?sezione=allenati`, senza segmento (porte-progetto §2.3,
    # decisione 1). Fino a P-117 qui si chiamava e_porta() senza il regime, e la
    # porta giusta del regime «porte» era rossa; fino a P-118 la destinazione
    # dipendeva dal regime, e nel ridisegno era Allenati · Quiz.
    difetti = regime_pagina.e_porta((SITE / 'app.html').read_text(encoding='utf-8'))
    check('site/app.html e\' la porta di compatibilita\'', not difetti, '; '.join(difetti))
    # Le pagine legali tornano al documento di studio, che e' la Home.
    for f in ('privacy.html', 'avvertenza.html'):
        testo = (SITE / f).read_text(encoding='utf-8')
        check('%s: torna a /' % f, 'href="/"' in testo and 'href="/app"' not in testo)


def test_serve():
    # `strumenti/serve.py` deve rispondere come l'host di produzione, altrimenti
    # la differenza fra locale e produzione torna invisibile — com'e' arrivato il
    # difetto della 0.19.1. La tabella e' quella **misurata** su rottagiusta.it
    # (statichost.eu) il 25 settembre 2026, non quella che ci si aspetta: niente
    # redirect in nessuna direzione, il file con l'estensione servito anche lui,
    # una cartella e' 404 in testo semplice, e `_headers` vale per sw.js.
    import http.client
    import threading
    import serve
    s = serve.server(0, silenzioso=True, cartella=str(SITE))
    t = threading.Thread(target=s.serve_forever, daemon=True)
    t.start()
    porta = s.server_address[1]

    def chiedi(p, intestazioni=None):
        c = http.client.HTTPConnection('127.0.0.1', porta, timeout=5)
        c.request('GET', p, headers=intestazioni or {})
        r = c.getresponse()
        corpo = r.read()
        c.close()
        return r.status, dict((k.lower(), v) for k, v in r.getheaders()), corpo

    try:
        attesi = [('/', 200), ('/index', 200), ('/index.html', 200), ('/app', 200),
                  ('/app.html', 200), ('/privacy', 200), ('/privacy.html', 200),
                  ('/avvertenza', 200), ('/avvertenza.html', 200), ('/sw.js', 200),
                  ('/dati/meta.json', 200), ('/app/', 404), ('/non-esiste', 404),
                  ('/figure/', 404), ('/figure', 404), ('/dati/', 404)]
        for p, codice in attesi:
            st, h, _ = chiedi(p)
            check('serve.py: %s -> %d, come statichost.eu' % (p, codice), st == codice,
                  '%d%s' % (st, (' -> ' + h['location']) if 'location' in h else ''))
        # La pagina d'errore nostra (P-125, P-121 n. 15, decisione 10): statichost.eu usa
        # /404.html se c'e' (https://www.statichost.eu/docs/routing/, «Custom 404 Not
        # Found pages», letta il 14 dicembre 2026), e il suo sito risponde 404 con la
        # pagina in HTML. Senza il file, il 404 resta il testo semplice dell'host:
        # e' il caso dei siti di prima che test_copia_del_sito serve.
        nostra = SITE / '404.html'
        for p in ('/non-esiste', '/allenati', '/esame/'):
            st, h, corpo = chiedi(p)
            if nostra.is_file():
                check('serve.py: %s -> 404 con site/404.html, come statichost.eu' % p,
                      st == 404 and corpo == nostra.read_bytes() and h.get('content-type', '').startswith('text/html'),
                      '%d %s %r' % (st, h.get('content-type'), corpo[:40]))
            else:
                check('serve.py: %s -> 404, «404 Not Found» in testo semplice' % p,
                      st == 404 and corpo == b'404 Not Found' and h.get('content-type', '').startswith('text/plain'),
                      '%d %r %s' % (st, corpo[:40], h.get('content-type')))
        check('serve.py: /sw.js no-cache, da site/_headers',
              chiedi('/sw.js')[1].get('cache-control') == 'no-cache', chiedi('/sw.js')[1].get('cache-control'))
        check('serve.py: il resto public, max-age=0, must-revalidate',
              chiedi('/app')[1].get('cache-control') == 'public, max-age=0, must-revalidate',
              chiedi('/app')[1].get('cache-control'))
        # Senza service worker (ADR-005) e' la cache del browser a decidere se una
        # pagina o la banca arrivano fresche: con `max-age=0, must-revalidate` il
        # browser chiede ogni volta, e l'host risponde 304 se il file e' quello
        # di prima. Misurato su rottagiusta.it il 3 ottobre 2026: 304 con
        # If-None-Match e con If-Modified-Since, su /app e /dati/quiz.json.
        # serve.py non manda un ETag, e riconvalida con la data: per il browser
        # e' lo stesso giro.
        for p in ('/app', '/dati/quiz.json', '/engine.js'):
            data = chiedi(p)[1].get('last-modified')
            st = chiedi(p, {'If-Modified-Since': data})[0] if data else None
            check('serve.py: %s si riconvalida con un 304, come statichost.eu' % p, st == 304,
                  'Last-Modified %r, poi %r' % (data, st))
        check('serve.py: /index.html e /index servono la Home, non l\'app',
              chiedi('/index.html')[2] == (SITE / 'index.html').read_bytes())
    finally:
        s.shutdown()
        s.server_close()
    doc = serve.__doc__ or ''
    check('serve.py: il docstring nomina l\'host che riproduce', 'statichost.eu' in doc)
    check('serve.py: il docstring non dichiara piu\' Cloudflare', 'Cloudflare' not in doc)



def test_pagina_non_trovata():
    """R-ARCH-21 (P-125, P-121 n. 15, decisione 10): un indirizzo che il sito non ha non
    risponde piu' con «404 Not Found» in testo, senza barra ne' link e a 981 px su un
    telefono, ma con site/404.html: la pagina d'errore che statichost.eu serve se c'e'
    (https://www.statichost.eu/docs/error-pages/ e /docs/routing/, letti il 14 dicembre
    2026). Il meta viewport, il marchio, «Vai alla Home» verso /, gli indirizzi puliti
    (R-ARCH-05), nessuna risorsa da altri host (lo dice test_nessuna_risorsa_di_terzi, che
    legge tutte le pagine), e nessuno script: una pagina d'errore non ha niente da fare."""
    f = SITE / '404.html'
    check('site/404.html esiste', f.is_file())
    if not f.is_file():
        return
    t = f.read_text(encoding='utf-8')
    check('404.html: meta viewport', re.search(r'<meta name="viewport" content="width=device-width', t) is not None)
    check('404.html: lingua italiana', '<html lang="it">' in t)
    check('404.html: il titolo dice che la pagina non c\'e\'',
          re.search(r'<title>[^<]*(non c.e|non trovata)[^<]*Rotta Giusta</title>', t, re.I) is not None,
          (re.search(r'<title>(.*?)</title>', t) or [None, ''])[1])
    check('404.html: il marchio, verso la Home', re.search(r'<a [^>]*href="/"[^>]*>\s*<img [^>]*src="/marchio.svg"', t) is not None)
    check('404.html: «Vai alla Home», verso /', re.search(r'<a [^>]*href="/"[^>]*>\s*Vai alla Home\s*</a>', t) is not None)
    cattivi = re.findall(r'href="(/[A-Za-z0-9._/-]+\.html)"', t)
    check('404.html: nessun link interno con .html', not cattivi, cattivi)
    check('404.html: nessuno script', '<script' not in t)
    # I link interni portano a indirizzi che il sito serve.
    for h in re.findall(r'href="(/[^"#?]*)', t):
        pulito = h.strip('/')
        ok = pulito == '' or (SITE / pulito).is_file() or (SITE / (pulito + '.html')).is_file()
        check('404.html: %s e\' un indirizzo che il sito serve' % h, ok)

# --- i concetti: una sorgente per tema, composta in site/dati/concetti.json --------
# P-106, piano-2026-11 §4 B-2. Il file pubblicato non si scrive a mano: lo compone
# strumenti/concetti/componi.py dalle sorgenti presenti, e qui si pretende che sia
# esattamente quella composizione. Le regole le dice anche componi.py, che si
# rifiuta di scrivere con un guaio; qui si guardano sul file pubblicato, perche'
# un file ritoccato a mano dopo la composizione e' proprio il caso da prendere.
TEMI_CONCETTI = 9   # gli otto temi della base e la vela


def test_concetti():
    sys.path.insert(0, str(RADICE / 'strumenti' / 'concetti'))
    import componi
    quiz = leggi(DATI / 'quiz.json')
    meta = leggi(DATI / 'meta.json')
    per_id = {q['id']: q for q in quiz}
    sorgenti = componi.leggi_sorgenti(RADICE / 'strumenti' / 'concetti')
    check('concetti: almeno una sorgente in strumenti/concetti/', len(sorgenti) >= 1, len(sorgenti))
    check('concetti: le seconde letture non sono sorgenti',
          not any('seconda' in nome for nome, _ in sorgenti), [n for n, _ in sorgenti])

    dati, guai = componi.componi(sorgenti, quiz, meta)
    check('concetti: le sorgenti si compongono senza guai', not guai, guai[:5])
    if guai:
        return
    pubblicato = (DATI / 'concetti.json').read_text(encoding='utf-8')
    check('concetti.json e\' esattamente la composizione delle sorgenti (componi.py)',
          pubblicato == componi.testo_concetti(dati))
    check('meta.json porta il conteggio dei concetti, ed e\' la composizione',
          (DATI / 'meta.json').read_text(encoding='utf-8') == componi.testo_meta(componi.meta_con_conteggio(meta, dati)))

    pub = json.loads(pubblicato)
    s = meta['stats']
    check('meta.stats.concetti == concetti pubblicati', s.get('concetti') == len(pub['concetti']),
          (s.get('concetti'), len(pub['concetti'])))
    check('meta.stats.famiglie_concetti == famiglie pubblicate', s.get('famiglie_concetti') == len(pub['famiglie']),
          (s.get('famiglie_concetti'), len(pub['famiglie'])))
    check('meta.stats.quesiti_con_concetti == quesiti etichettati', s.get('quesiti_con_concetti') == len(pub['quesiti']),
          (s.get('quesiti_con_concetti'), len(pub['quesiti'])))

    ids = [c['id'] for c in pub['concetti']]
    check('concetti: id unici su tutta la banca', len(ids) == len(set(ids)))
    conto = {c: 0 for c in ids}
    for cs in pub['quesiti'].values():
        for c in cs:
            conto[c] = conto.get(c, 0) + 1
    pochi = {c: n for c, n in conto.items() if n < componi.MIN_QUESITI}
    check('concetti: ogni concetto ha almeno %d quesiti' % componi.MIN_QUESITI, not pochi, pochi)
    check('concetti: ogni tag nomina un concetto che c\'e\'', set(conto) == set(ids), sorted(set(conto) - set(ids)))
    check('concetti: il conto di ogni concetto e\' quello dei tag',
          all(c['quesiti'] == conto[c['id']] for c in pub['concetti']))
    ignoti = sorted(q for q in pub['quesiti'] if q not in per_id)
    check('concetti: nessun id di quesito che non c\'e\'', not ignoti, ignoti[:5])
    tag_male = sorted(q for q, cs in pub['quesiti'].items() if not 1 <= len(cs) <= componi.MAX_TAG)
    check('concetti: da 1 a %d concetti per quesito' % componi.MAX_TAG, not tag_male, tag_male[:5])

    nelle_famiglie = [c for f in pub['famiglie'] for c in f['concetti']]
    fuori = sorted(set(ids) - set(nelle_famiglie))
    doppi = sorted({c for c in nelle_famiglie if nelle_famiglie.count(c) > 1})
    check('concetti: ogni concetto sta in una famiglia', not fuori, fuori)
    check('concetti: nessun concetto in due famiglie', not doppi, doppi)
    fam = {f['id']: f for f in pub['famiglie']}
    check('concetti: la famiglia di un concetto lo contiene',
          all(c['famiglia'] in fam and c['id'] in fam[c['famiglia']]['concetti'] for c in pub['concetti']))

    testi = [f['nome'] for f in pub['famiglie']]
    for c in pub['concetti']:
        testi += [c['nome'], c['copre']] + list(c['parole_chiave'])
    vietati = [t for t in testi if controlla.ETICHETTE_RE.search(t) or controlla.TERZI.search(t)]
    check('concetti: nessun nome dalle etichette vietate di controlla.py', not vietati, vietati[:5])

    presenti = set(pub['temi'])
    scoperti = sorted(q['id'] for q in quiz if q['t'] in presenti and q['id'] not in pub['quesiti'])
    check('concetti: ogni quesito dei temi presenti ha almeno un concetto', not scoperti, scoperti[:5])
    # «Ogni quesito della banca ha un concetto» si accende con le nove sorgenti,
    # non prima: con meno, i quesiti dei temi mancanti sono scoperti per forza.
    if len(presenti) == TEMI_CONCETTI:
        tutti = sorted(q['id'] for q in quiz if q['id'] not in pub['quesiti'])
        check('concetti: ogni quesito della banca ha almeno un concetto', not tutti, tutti[:5])
    else:
        print('   concetti: %d sorgenti su %d; «ogni quesito della banca» si accende con tutte'
              % (len(presenti), TEMI_CONCETTI))

    # Provato al contrario, a ogni giro: ogni regola rompe una copia della prima
    # sorgente, e componi.py deve rifiutarla nominando il guaio.
    def rotta(cambia):
        copia = [(n, json.loads(json.dumps(x))) for n, x in sorgenti]
        cambia(copia)
        return componi.componi(copia, quiz, meta)[1]
    nome0, s0 = sorgenti[0]

    def id_nuovi(s):
        nuovo = lambda x: 'prova_doppione_' + x
        return dict(s, concetti=[dict(c, id=nuovo(c['id'])) for c in s['concetti']],
                    famiglie=[dict(f, id=nuovo(f['id']), concetti=[nuovo(c) for c in f['concetti']]) for f in s['famiglie']],
                    quesiti={q: [nuovo(c) for c in cs] for q, cs in s['quesiti'].items()})

    def due_quesiti(s):
        s['concetti'].append({'id': 'prova_due_quesiti', 'nome': 'prova', 'parole_chiave': ['prova'], 'copre': 'prova'})
        s['famiglie'][0]['concetti'].append('prova_due_quesiti')
        for q in [q for q, cs in s['quesiti'].items() if len(cs) < componi.MAX_TAG][:2]:
            s['quesiti'][q] = s['quesiti'][q] + ['prova_due_quesiti']
    c0 = s0['concetti'][0]['id']
    q0 = next(iter(s0['quesiti']))
    altro_tema = next(q['id'] for q in quiz if q['t'] != s0['tema'])
    prove = {
        'un concetto con due quesiti': (lambda cp: due_quesiti(cp[0][1]), 'ne servono almeno'),
        'un quesito che non c\'e\'': (lambda cp: cp[0][1]['quesiti'].update({'base-99999': [c0]}), 'non c\'e\' nella banca'),
        'un quesito di un altro tema': (lambda cp: cp[0][1]['quesiti'].update({altro_tema: [c0]}), 'e\' del tema'),
        'un quesito senza concetti': (lambda cp: cp[0][1]['quesiti'].pop(q0), 'non ha concetti'),
        'quattro concetti su un quesito': (lambda cp: cp[0][1]['quesiti'].update({q0: [c['id'] for c in cp[0][1]['concetti'][:4]]}), 'da 1 a'),
        'un concetto fuori dalle famiglie': (lambda cp: [f['concetti'].remove(c0) for f in cp[0][1]['famiglie'] if c0 in f['concetti']], 'nessuna famiglia'),
        'un\'etichetta vietata': (lambda cp: cp[0][1]['concetti'][0].update(nome=sorted(controlla.ETICHETTE_LNI)[0]), 'vietato'),
        # Le due rotture valgono con qualunque insieme di sorgenti: la prima ha un
        # tema che la banca non ha (quindi nessun tema reale ripetuto) e gli id
        # della prima sorgente; la seconda ripete il tema con id tutti nuovi.
        'lo stesso id in due sorgenti': (lambda cp: cp.append(('doppione.json', dict(cp[0][1], tema='TEMA DI PROVA'))), 'gli id sono globali'),
        'lo stesso tema in due sorgenti': (lambda cp: cp.append(('doppione.json', id_nuovi(cp[0][1]))), 'ha gia\' la sorgente'),
    }
    for descr, (cambia, attesa) in prove.items():
        guai_rotti = rotta(cambia)
        check('concetti, al contrario: componi.py rifiuta %s' % descr, any(attesa in g for g in guai_rotti),
              guai_rotti[:3] or 'nessun guaio')


def main():
    for t in (test_controlla, test_worktree_esclusi, test_titolare, test_segreti, test_materiale_dichiarato, test_quiz, test_meta, test_figure, test_progressivi, test_invarianti,
              test_carteggio, test_sw, test_nessuna_risorsa_di_terzi, test_rinomino, test_manifest_icone, test_indirizzi,
              test_serve, test_pagina_non_trovata, test_concetti):
        t()
    su = (' — sulla copia del sito %s, NON su site/' % SITE) if SITO else ''
    if falliti:
        print('%d verifiche passate, %d FALLITE%s:' % (ok, len(falliti), su))
        for f in falliti:
            print('  ', f)
        if su:
            print('\n' + su.lstrip(' —'))
        sys.exit(1)
    print('%d verifiche passate%s' % (ok, su))


if __name__ == '__main__':
    main()
