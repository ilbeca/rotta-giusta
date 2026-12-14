#!/usr/bin/env python3
"""Il sito in locale, servito come lo serve statichost.eu su rottagiusta.it.

`python3 -m http.server --directory site` non basta, e non e' un dettaglio di
comodita': i link del sito sono `/privacy`, `/avvertenza` e `/app`, indirizzi
che `http.server` non conosce, e la differenza fra locale e produzione
tornerebbe invisibile — che e' esattamente il guasto che questo sito insegue.
Fino alla 0.29.0 lo chiedeva anche il guscio offline, che elencava quegli
indirizzi; dall'ADR-005 il guscio non c'e' piu'.

Le regole sono quelle **misurate** su rottagiusta.it il 25 settembre 2026
(docs/migrazione-hosting.md), non quelle che ci si aspetterebbe:

  /                -> index.html
  /privacy         -> privacy.html        e /privacy.html -> privacy.html, 200
  /index           -> index.html          nessun redirect, in nessuna direzione
  /figure, /figure/ -> 404                 una cartella non si elenca e non si apre
  inesistente      -> 404 con site/404.html, se c'e' (dal P-125); senza, «404 Not
                      Found» in testo semplice, come risponde l'host di suo
  Cache-Control    -> quello di site/_headers se c'e' una regola, altrimenti
                      `public, max-age=0, must-revalidate`; `no-cache` sul 404
  riconvalida      -> 304 a una richiesta con If-Modified-Since, se il file e'
                      quello di prima (misurato il 3 ottobre 2026: l'host
                      risponde 304 anche a If-None-Match, perche' manda un
                      ETag; qui l'ETag non c'e', e per il browser e' lo stesso
                      giro). Senza service worker (ADR-005) e' questo che fa
                      arrivare fresche le pagine e la banca.

Fino alla 0.26 l'host precedente rispondeva **308** al percorso con
l'estensione, e questo file riproduceva quel 308 (la storia e' nel CHANGELOG). Sul nuovo host non esiste
piu', quindi non lo riproduce: simulare in locale un redirect che la produzione
non fa sarebbe la stessa divergenza, girata al contrario. La regola che quel 308
aveva fatto nascere — indirizzi senza `.html` nel guscio e nei link — resta, e la
tengono ferma i test, non questo file.

Niente dipendenze, niente build step, niente processo da tenere vivo: si avvia
e si spegne con Ctrl-C.

    python3 strumenti/serve.py            # http://127.0.0.1:8787
    python3 strumenti/serve.py 9000
"""

import functools
import http.server
import os
import sys

RADICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.pardir, 'site')
CACHE_PREDEFINITA = 'public, max-age=0, must-revalidate'


def leggi_headers(radice):
    """Le regole di site/_headers, per percorso esatto: {percorso: [(nome, valore)]}.

    Il formato e' quello che statichost.eu applica (e Pages prima di lui): una
    riga col percorso, poi le intestazioni rientrate. Qui basta il percorso
    esatto, perche' il file oggi non usa caratteri jolly — se un giorno li usa,
    il test su serve.py e' il posto dove accorgersene.
    """
    regole, corrente = {}, None
    try:
        righe = open(os.path.join(radice, '_headers'), encoding='utf-8').read().splitlines()
    except OSError:
        return regole
    for riga in righe:
        if not riga.strip() or riga.lstrip().startswith('#'):
            continue
        if not riga[0].isspace():
            corrente = riga.strip()
            regole.setdefault(corrente, [])
        elif corrente and ':' in riga:
            nome, valore = riga.strip().split(':', 1)
            regole[corrente].append((nome.strip(), valore.strip()))
    return regole


class Statichost(http.server.SimpleHTTPRequestHandler):
    silenzioso = False

    def send_head(self):
        percorso = self.path.split('?', 1)[0].split('#', 1)[0]
        self._percorso = percorso
        disco = os.path.join(self.directory, percorso.lstrip('/'))
        if percorso == '/':
            self.path = '/index.html'
        elif os.path.isdir(disco) or percorso.endswith('/'):
            # Una cartella non si apre: statichost.eu risponde 404 anche a
            # /figure/, dove http.server mostrerebbe l'elenco dei file.
            return self._non_trovato()
        elif not os.path.isfile(disco):
            # L'indirizzo pulito: se esiste il .html corrispondente, e' lui.
            if not os.path.splitext(percorso)[1] and os.path.isfile(disco + '.html'):
                self.path = percorso + '.html'
            else:
                return self._non_trovato()
        return super().send_head()

    def _non_trovato(self):
        # La pagina d'errore nostra, se c'e': statichost.eu usa /404.html (docs/routing,
        # «Custom 404 Not Found pages», letto il 14 dicembre 2026) e risponde 404 con lei.
        # Senza il file, il testo semplice che l'host manda da se'.
        nostra = os.path.join(self.directory, '404.html')
        if os.path.isfile(nostra):
            corpo, tipo = open(nostra, 'rb').read(), 'text/html; charset=utf-8'
        else:
            corpo, tipo = b'404 Not Found', 'text/plain; charset=utf-8'
        self.send_response(404)
        self.send_header('Content-Type', tipo)
        self.send_header('Content-Length', str(len(corpo)))
        self._cache = 'no-cache'
        self.end_headers()
        self.wfile.write(corpo)
        return None

    def end_headers(self):
        regole = self.server.headers_sito.get(getattr(self, '_percorso', None), [])
        if not any(n.lower() == 'cache-control' for n, _ in regole):
            self.send_header('Cache-Control', getattr(self, '_cache', CACHE_PREDEFINITA))
        for nome, valore in regole:
            self.send_header(nome, valore)
        super().end_headers()

    def log_message(self, formato, *argomenti):
        if not self.silenzioso:
            super().log_message(formato, *argomenti)


def server(porta, silenzioso=False, cartella=RADICE):
    """`cartella` e' site/; tests/test_dati.py passa la copia di RG_SITO (P-84)."""
    gestore = functools.partial(type('Gestore', (Statichost,), {'silenzioso': silenzioso}),
                                directory=cartella)
    s = http.server.ThreadingHTTPServer(('127.0.0.1', porta), gestore)
    s.headers_sito = leggi_headers(cartella)
    return s


def main():
    porta = int(sys.argv[1]) if len(sys.argv) > 1 else 8787
    with server(porta) as s:
        print('http://127.0.0.1:%d  (Ctrl-C per fermare)' % porta)
        try:
            s.serve_forever()
        except KeyboardInterrupt:
            print()


if __name__ == '__main__':
    main()
