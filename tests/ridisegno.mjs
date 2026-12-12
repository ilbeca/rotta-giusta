// Il banco della navigazione: il regime letto da due dichiarazioni, la
// navigazione come funzione, e i cinque raccordi aggiuntivi del §10.1 di
// docs/ridisegno-progetto.md (il contratto consegnato da P-80). Il nome del file
// e' quello del ridisegno di ottobre, che l'ha fatto nascere; dal 12 dicembre
// 2026 (P-118) il regime e' uno, quello del menu nuovo (docs/porte-progetto.md
// §7.1), e la statica e la navigazione a quattro sezioni sono uscite.
//
// Lo chiama tests/test_interfaccia.py, e non gira da solo sotto `node --test`:
// legge da stdin `{"pagina": "<testo di una pagina>"}` e scrive su stdout la
// lista delle verifiche, `[{gruppo, nome, ok, extra}]`.
//
// Perche' non bastano i nomi. Una pagina puo' dichiarare cinque sezioni e poi
// mandare `cart` su Allenati, produrre `/allenati` con un pushState — che una
// ricarica paga con un 404 —, lasciare un gettone nell'URL, aprire un runner da
// un link, pescare due volte il breve, tagliare i segnalibri a 20, perdere un
// numero ripetuto o un oscurato dalla ricerca, scrivere «Svista» a un server
// che non la accoglie: nessun test del motore se ne accorge. E' il difetto di
// casa — il numero promesso e la lista che si apre da due fonti — spostato
// nella colla fra pagina e motore, come per i quiz (P-06), il ciclo (P-31), la
// mappa (P-44) e il Carteggio (P-35).
//
// Che cosa fa. Legge il regime (tests/regime_pagina.py ha la stessa regola, e
// test_interfaccia.py confronta i due); in statica guarda le cinque sezioni,
// la barra, gli alias, Esame e il Carteggio; poi estrae dallo script `navigazioneSito()`
// e i raccordi `selezioneSimulazione`, `ricercaNumero`, `permessoGesto`, con
// le funzioni di primo livello che
// nominano, e li esegue contro il motore vero con un `E` che registra ogni
// chiamata **e poi esegue quella vera**, sui casi del §3 e del §8 del progetto.
//
// Che cosa NON fa. Non guida un browser: che il documento resti lo stesso, che
// la cronologia riporti allo stesso punto, che i legali si aprano sopra il
// lavoro, che i testi si vedano sono il banco dei tragitti (E, P-82). La
// navigazione qui e' una funzione — un indirizzo entra, una destinazione esce.

import { readFileSync } from 'node:fs';
import { MOTORE, nelSito } from './sito.mjs';
// Il motore e la banca della cartella del sito: site/, o la copia di RG_SITO (P-84).
const REALE = await import(MOTORE);
import { funzioni, dipendenze, scriptModulo, chiusa, costanti, conTutto } from './pagina_js.mjs';

// Il menu nuovo (docs/porte-progetto.md §7.1, P-113): cinque sezioni
// nell'ordine della barra, nessun segmento, gli alias del §2.3. Fino a P-118
// accanto c'erano le quattro sezioni del ridisegno di ottobre, i tre segmenti di
// Allenati e la tabella C del §10.1: il regime del ridisegno e' scaduto con la
// merge di B-5a (P-116, 11 dicembre 2026).
const VISTE_PORTE = ['home', 'esame', 'allenati', 'carteggio', 'statistiche'];
const VISTE_DEL_RIDISEGNO = ['home', 'allenati', 'esame', 'progressi'];
const ALIAS_PORTE = { quiz: ['allenati', null, null], simulazione: ['esame', null, null], cart: ['carteggio', null, null],
  seg: ['allenati', 'segnali', null], tec: ['carteggio', 'tecniche', null], diag: ['statistiche', null, null],
  progressi: ['statistiche', null, null], oggi: ['home', null, null], info: ['home', null, 'info'] };
// Fino a B-5b (P-119) c'erano anche preparaBreve, preparaSegnalibri e
// avviaSegnalibri: le loro porte sono uscite con le due porte di Allenati, e le
// tengono i raccordi delle due porte (tests/quiz_porte.mjs). La simulazione da
// Esame, che teneva il banco delle cinque intenzioni, e' entrata qui.
const RACCORDI = ['selezioneSimulazione', 'ricercaNumero', 'permessoGesto'];
// Le funzioni del motore che scelgono, contano o decidono: solo queste si
// registrano, le altre passano dritte.
const REGISTRATE = ['coda', 'estraiNuoviPrima', 'estrai', 'codaSegnalibri', 'segnalibri', 'cercaNumero', 'rigaScrivibile',
  'validaRiga', 'mirata', 'daAllenare', 'screening', 'lunghezzaScreening', 'simulazione', 'simulazioneVela',
  'giroTecniche', 'tappeto', 'provaCarteggio', 'erroriSessione', 'quadro', 'dovePesa', 'contaStati', 'rimescola'];
// I tipi di riga che il server dichiara: la v0.30.0 non li dice (null), il main
// di P-73 dice 'a' e non 'b', il server di oggi li dice tutti.
const TIPI_P73 = ['q', 'c', 't', 's', 'g', 'a'];


const verifiche = [];
function check(gruppo, nome, ok, extra = '') {
  verifiche.push({ gruppo, nome, ok: !!ok, extra: ok ? '' : extra });
}

const items = JSON.parse(readFileSync(nelSito('dati/quiz.json'), 'utf8'));
const meta = JSON.parse(readFileSync(nelSito('dati/meta.json'), 'utf8'));
const OGGI = '2026-10-15';
const base = items.filter((x) => x.k === 'base');
const vela = items.filter((x) => x.k === 'vela');

let chiamate = [];
const E = new Proxy(REALE, {
  get(t, k) {
    if (!REGISTRATE.includes(k)) return t[k];
    return (...args) => { const r = t[k](...args); chiamate.push({ f: k, args, r }); return r; };
  },
});

function congela(x) {
  if (x && typeof x === 'object' && !Object.isFrozen(x)) { Object.freeze(x); for (const v of Object.values(x)) congela(v); }
  return x;
}
function esegui(fn, ...args) {
  chiamate = [];
  try { return { esito: fn(...args), chiamate }; } catch (e) { return { errore: e, chiamate }; }
}
const uguale = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const breve = (x) => { const s = JSON.stringify(x); return s && s.length > 200 ? s.slice(0, 200) + '…' : s; };
const nomi = (cs) => cs.map((c) => c.f).join(', ') || 'nessuna';
const ids = (l) => (Array.isArray(l) ? l.map((x) => x && x.id) : l);

function riuscita(g, nome, run) {
  if (!run.errore) return true;
  check(g, nome + ': si esegue', false, 'lancia: ' + run.errore.message
    + (run.errore instanceof ReferenceError ? ' — il raccordo dipende solo dai suoi argomenti, da E e dalle funzioni di primo livello' : '')
    + (run.errore instanceof TypeError && /read.only|frozen|not extensible|Cannot (assign|add|delete)/i.test(run.errore.message)
      ? ' — ha scritto nella richiesta o nel contesto, che sono dati e non si toccano' : ''));
  return false;
}

// --- 1. la statica (porte-progetto §2.1, §5.1, §6.1, §7.1) -------------------

// L'indirizzo canonico di ogni sezione (§2.1): query su `/`, e la Home `/`.
const INDIRIZZI_PORTE = { home: '/', esame: '/?sezione=esame', allenati: '/?sezione=allenati', carteggio: '/?sezione=carteggio', statistiche: '/?sezione=statistiche' };
/** null se `href` e' il canonico della sezione `dest`, altrimenti il motivo. */
function difettoIndirizzo(dest, href) {
  const canon = INDIRIZZI_PORTE[dest];
  if (href == null) return dest + ': link senza href — non si apre in una scheda nuova e non dice dove porta (§3.3)';
  const h = href.replace(/&amp;/g, '&');
  if (h === canon) return null;
  const u = new URL(h, 'https://rottagiusta.invalid/');
  if (/\.html$/.test(u.pathname)) return dest + ': href ' + h + ' con l\'estensione — gli indirizzi interni sono quelli puliti (R-ARCH-05)';
  if (u.origin !== 'https://rottagiusta.invalid' || /^[a-z]+:|^\/\//i.test(h)) return dest + ': href ' + h + ' fuori dal sito, o non relativo — il canonico e\' ' + canon;
  if (u.pathname !== '/') return dest + ': href ' + h + ', una rotta che il server non serve e che una ricarica paga con un 404 — le sezioni sono query su / (§3.1)';
  return dest + ': href ' + h + ' diverso dal canonico ' + canon;
}

function sezioneDi(pagina, id) {
  const m = pagina.match(new RegExp('<section class="[^"]*\\bview\\b[^"]*" id="' + id + '">([\\s\\S]*?)\\n</section>'));
  return m ? m[1] : null;
}
function staticaPorte(pagina) {
  const G = 'struttura';
  const sezioni = [...pagina.matchAll(/<section class="[^"]*\bview\b[^"]*" id="(v-[a-z]+)"/g)].map((m) => m[1]);
  check(G, 'cinque sezioni .view, con gli id del §2.1 e nessun\'altra', uguale([...sezioni].sort(), VISTE_PORTE.map((v) => 'v-' + v).sort()),
    'trovate: ' + sezioni.join(', ') + ' — Home, Esame, Allenati, Carteggio, Statistiche (R-NAV-06)');
  const nav = pagina.match(/<nav[^>]*>([\s\S]*?)<\/nav>/);
  check(G, 'una barra di navigazione', !!nav, 'nessun <nav>');
  if (nav) {
    const voci = [...nav[1].matchAll(/<(a|button)\b([^>]*)>([\s\S]*?)<\/\1>/g)]
      .map((m) => ({ tag: m[1], dest: (m[2].match(/\bdata-v="([a-z]+)"/) || [])[1], href: (m[2].match(/\bhref="([^"]*)"/) || [])[1], dentro: m[3] }))
      .filter((x) => x.dest);
    check(G, 'la barra ha le cinque voci, in ordine: Home · Esame · Allenati · Carteggio · Statistiche', uguale(voci.map((x) => x.dest), VISTE_PORTE),
      'voci: ' + voci.map((x) => x.dest).join(', '));
    const mute = voci.filter((x) => !x.dentro.replace(/<[^>]+>/g, '').trim()).map((x) => x.dest);
    check(G, 'ogni voce della barra ha la parola intera, non la sola icona', !mute.length, 'solo icona: ' + mute.join(', '));
    const pulsanti = voci.filter((x) => x.tag !== 'a').map((x) => x.dest);
    check(G, 'ogni voce della barra e\' un link, non un pulsante', !pulsanti.length, 'un pulsante al posto di un link: ' + pulsanti.join(', '));
    const storti = voci.filter((x) => x.tag === 'a').map((x) => difettoIndirizzo(x.dest, x.href)).filter(Boolean);
    check(G, 'ogni link della barra porta all\'indirizzo canonico della sua sezione (§2.1)', !storti.length, storti.join('; '));
  }
  const segmenti = [...pagina.matchAll(/data-segmento="([a-z]+)"/g)].map((m) => m[1]);
  check(G, 'nessun segmento: le sezioni nuove non ne hanno (§2.2)', !segmenti.length, 'segmenti: ' + segmenti.join(', '));
  const porte = [...new Set([...pagina.matchAll(/data-v="([a-z]+)"/g)].map((m) => m[1]))];
  const estranee = porte.filter((p) => !VISTE_PORTE.includes(p) && !ALIAS_PORTE[p]);
  check(G, 'ogni [data-v] e\' una sezione o un alias del §2.3', !estranee.length, 'porte verso niente: ' + estranee.join(', '));
  for (const v of VISTE_PORTE) check(G, 'la sezione «' + v + '» ha una porta', porte.includes(v), 'nessun [data-v="' + v + '"]');
  const vecchie = ['oggi', 'quiz', 'cart', 'diag', 'tec', 'seg', 'info', 'progressi'].filter((v) => new RegExp('id="v-' + v + '"').test(pagina));
  check(G, 'nessuna vista di ieri, nemmeno vuota: Progressi e\' Statistiche', !vecchie.length, 'ancora nel file: ' + vecchie.map((v) => '#v-' + v).join(', '));
  // Esame e' la preparazione (§6.1): il selettore, l'avviso e «Inizia la prova» nella sezione.
  const esame = sezioneDi(pagina, 'v-esame') || '';
  const sel = esame.match(/<button\b[^>]*\bdata-vela\b[^>]*>/);
  check(G, 'in Esame il selettore della vela: un interruttore con il suo stato (role="switch", aria-checked)',
    !!sel && /role="switch"/.test(sel[0]) && /aria-checked="(true|false)"/.test(sel[0]), sel ? sel[0] : 'nessun [data-vela] in #v-esame');
  check(G, 'in Esame «Inizia la prova» e\' l\'azione principale della sezione', /data-ruolo="principale"[^>]*>Inizia la prova</.test(esame), 'nessun «Inizia la prova» con data-ruolo="principale" in #v-esame');
  check(G, 'Esame non apre piu\' una preparazione a parte: nessuna porta data-modo="sim" nella sezione', !/data-modo="sim"/.test(esame),
    'Esame e\' la preparazione (§6.1, decisione 18)');
  const scritto = pagina.match(/Aggiungi le \d+ domande di vela/);
  check(G, 'il numero delle domande di vela non e\' scritto a mano: viene da meta.prove.vela.n', !scritto, 'nella pagina: «' + (scritto && scritto[0]) + '»');
  check(G, 'Esame nomina la Simulazione d\'esame del Carteggio, con un link alla sezione (decisione 20)',
    /data-v="carteggio"[^>]*>[^<]*Simulazione d'esame nel Carteggio/.test(esame), 'manca «… ha la sua Simulazione d\'esame nel Carteggio.» con data-v="carteggio"');
  check(G, 'in Esame nessuna «Prova di carteggio»: il carteggio si simula nel Carteggio', !/data-cporta="prova"/.test(esame), 'la prova sta ancora in Esame');
  // Il Carteggio (§5.1): la Simulazione d'esame e' la prima porta, la sola piena.
  const cart = sezioneDi(pagina, 'v-carteggio') || '';
  const cporte = [...cart.matchAll(/<button\b([^>]*\bdata-cporta="([a-z]+)"[^>]*)>([^<]*)</g)].map((m) => ({ attr: m[1], che: m[2], testo: m[3].trim() }));
  check(G, 'nel Carteggio la prima porta e\' la Simulazione d\'esame, «Prepara la simulazione»', cporte[0] && cporte[0].che === 'prova' && cporte[0].testo === 'Prepara la simulazione',
    'porte: ' + cporte.map((x) => x.che + ' «' + x.testo + '»').join(', '));
  check(G, 'ed e\' la sola con data-ruolo="principale"', cporte.filter((x) => /data-ruolo="principale"/.test(x.attr)).map((x) => x.che).join() === 'prova',
    'principali: ' + cporte.filter((x) => /data-ruolo="principale"/.test(x.attr)).map((x) => x.che).join(', '));
  const giudica = cart.indexOf('Sei tu a giudicare'), prima = cart.indexOf('data-cporta');
  check(G, 'nel Carteggio «Sei tu a giudicare» viene prima delle porte (R-UX-03)', giudica >= 0 && giudica < prima, 'non c\'e\', o viene dopo');
  // Le porte della carta di B-5b (porte-progetto §5.1): fino a P-119 il controllo
  // pretendeva quelle di ieri, «Esercizi su carta», che B-4a aveva spostato qui.
  check(G, 'nel Carteggio le porte Esercizi consigliati, Scegli tu e «Che tecnica serve?»', ['allenati', 'scegli', 'tecniche'].every((c) => cporte.some((x) => x.che === c)),
    'porte: ' + cporte.map((x) => x.che).join(', ') + ' (porte-progetto §5.1)');
  check(G, 'i Segnali sono un riquadro di Allenati', /id="s-start"/.test(sezioneDi(pagina, 'v-allenati') || ''), 'nessun #s-start in #v-allenati');
}

// --- 2. la navigazione come funzione (porte-progetto §2.3, §7.1) ---------------

function navigazionePorte(nav) {
  const G = 'navigazione';
  const chiedi = (url, evento = 'carica', contesto = {}) => {
    const run = esegui(nav, congela({ url, evento, contesto }));
    if (!riuscita(G, url + ' (' + evento + ')', run)) return null;
    return run.esito;
  };
  const come = (nome, d, atteso) => {
    if (!d) return;
    const diff = Object.keys(atteso).filter((k) => !uguale(d[k], atteso[k])).map((k) => `${k}: ${breve(d[k])} invece di ${breve(atteso[k])}`);
    check(G, nome, !diff.length, diff.join('; '));
  };
  const risultati = [];
  const q = (url, evento, contesto) => { const d = chiedi(url, evento, contesto); if (d) risultati.push([url, d]); return d; };
  const d0 = q('/');
  come('/ e\' la Home', d0, { sezione: 'home', attivita: null, pannello: null, effetto: 'apri', url: '/', gettone: null, motivo: null });
  check(G, 'segmento esce dal ritorno: le sezioni nuove non hanno segmenti (§7.1)', !!d0 && !('segmento' in d0), d0 ? 'il ritorno ha ancora segmento: ' + breve(d0.segmento) : '');
  for (const s of VISTE_PORTE.filter((x) => x !== 'home')) {
    come('/?sezione=' + s + ' apre ' + s + ', invariato', q('/?sezione=' + s), { sezione: s, attivita: null, url: '/?sezione=' + s, effetto: 'apri' });
  }
  // La tabella del §2.3: arriva, va, indirizzo canonico scritto.
  const TABELLA = [
    ['/?sezione=allenati&segmento=quiz', 'allenati', null, null, '/?sezione=allenati'],
    ['/?sezione=allenati&segmento=carteggio', 'carteggio', null, null, '/?sezione=carteggio'],
    ['/?sezione=allenati&segmento=segnali', 'allenati', 'segnali', null, '/?sezione=allenati&attivita=segnali'],
    ['/?sezione=progressi', 'statistiche', null, null, '/?sezione=statistiche'],
    ['/?sezione=quiz', 'allenati', null, null, '/?sezione=allenati'],
    ['/?sezione=simulazione', 'esame', null, null, '/?sezione=esame'],
    ['/?sezione=simulazione&attivita=prova-carteggio', 'carteggio', 'prova', null, '/?sezione=carteggio&attivita=prova'],
    ['/?sezione=simulazione&attivita=quiz-base', 'esame', null, null, '/?sezione=esame'],
    ['/?sezione=simulazione&attivita=quiz-vela', 'esame', null, null, '/?sezione=esame'],
    ['/?sezione=simulazione&attivita=base-e-vela', 'esame', null, null, '/?sezione=esame'],
    ['/?sezione=cart', 'carteggio', null, null, '/?sezione=carteggio'],
    ['/?sezione=seg', 'allenati', 'segnali', null, '/?sezione=allenati&attivita=segnali'],
    ['/?sezione=tec', 'carteggio', 'tecniche', null, '/?sezione=carteggio&attivita=tecniche'],
    ['/?sezione=diag', 'statistiche', null, null, '/?sezione=statistiche'],
    ['/?sezione=oggi', 'home', null, null, '/'],
    ['/?sezione=info', 'home', null, 'info', '/'],
    ['/app', 'allenati', null, null, '/?sezione=allenati'],
    ['/app?x=1', 'allenati', null, null, '/?sezione=allenati'],
  ];
  for (const [url, sezione, attivita, pannello, canon] of TABELLA) {
    come(url + ' → ' + sezione + (attivita ? ' · ' + attivita : '') + ', scritto ' + canon + ' (§2.3)', q(url), { sezione, attivita, pannello, url: canon, effetto: 'apri' });
  }
  come('le sezioni si leggono in minuscolo', q('/?sezione=Esame'), { sezione: 'esame' });
  come('/app#verifica=TOK porta il gettone in memoria e lo toglie dall\'indirizzo', q('/app#verifica=Abc-123_x'),
    { sezione: 'allenati', gettone: { tipo: 'verifica', valore: 'Abc-123_x' }, url: '/?sezione=allenati' });
  come('/#password=TOK sul canonico', q('/#password=tok9'), { sezione: 'home', gettone: { tipo: 'password', valore: 'tok9' }, url: '/' });
  come('#profilo apre il Profilo sopra la sezione chiesta', q('/?sezione=carteggio#profilo'), { sezione: 'carteggio', pannello: 'profilo', url: '/?sezione=carteggio' });
  // L'indirizzo non accende ne' spegne la vela: niente di chi studia sta nell'indirizzo (§2.3).
  const vela = q('/?sezione=simulazione&attivita=quiz-vela');
  check(G, 'un link di P-107 a «quiz-vela» non accende la vela: il ritorno non ne dice niente', !!vela && !Object.keys(vela).some((k) => /vela/i.test(k)) && !/vela/.test(vela.url || ''),
    breve(vela) + ' — il selettore viene dalle scelte, non dall\'indirizzo');
  come('un segmento con una sezione nuova e\' «parametro sconosciuto»', q('/?sezione=carteggio&segmento=quiz'), { effetto: 'indisponibile', motivo: 'parametro sconosciuto' });
  come('un segmento sconosciuto e\' «parametro sconosciuto»', q('/?sezione=allenati&segmento=boh'), { effetto: 'indisponibile', motivo: 'parametro sconosciuto' });
  come('un\'attivita\' in Esame e\' «parametro sconosciuto»: Esame e\' la preparazione', q('/?sezione=esame&attivita=prova'), { effetto: 'indisponibile', motivo: 'parametro sconosciuto' });
  come('un\'attivita\' che la sezione non ha e\' «parametro sconosciuto»', q('/?sezione=allenati&attivita=prova'), { effetto: 'indisponibile', motivo: 'parametro sconosciuto' });
  come('una sezione di ieri senza alias e\' «parametro sconosciuto»: /?sezione=vetrina', q('/?sezione=vetrina'), { effetto: 'indisponibile', motivo: 'parametro sconosciuto' });
  come('un parametro sconosciuto porta alla Home e lo dice', q('/?foo=1'), { effetto: 'indisponibile', motivo: 'parametro sconosciuto', sezione: 'home' });
  come('/allenati non e\' una rotta del sito', q('/allenati'), { effetto: 'indisponibile', motivo: 'rotta non servita', sezione: 'home', url: '/' });
  come('/esame non e\' una rotta del sito', q('/esame'), { effetto: 'indisponibile', motivo: 'rotta non servita', sezione: 'home', url: '/' });
  come('/qualcosa/altro e\' «rotta non servita»', q('/quiz/base'), { effetto: 'indisponibile', motivo: 'rotta non servita' });
  come('fase=runner non apre un runner: la preparazione della Simulazione d\'esame', q('/?sezione=carteggio&attivita=prova&fase=runner'),
    { effetto: 'indisponibile', motivo: 'attivita non disponibile', fase: 'preparazione', sezione: 'carteggio', attivita: 'prova' });
  come('fase=runner in Esame porta a Esame, non al runner', q('/?sezione=esame&fase=runner'), { effetto: 'indisponibile', motivo: 'attivita non disponibile', sezione: 'esame' });
  come('fase=risultato non mostra un risultato da un indirizzo', q('/?sezione=esame&fase=risultato'), { effetto: 'indisponibile', motivo: 'attivita non disponibile' });
  const tappa = { sezione: 'carteggio', attivita: null, pannello: null };
  come('/privacy toccata si apre sopra la tappa, che resta', q('/privacy', 'tocco', { tappa }), { pannello: 'privacy', sezione: 'carteggio', effetto: 'apri', ritorno: tappa, url: '/privacy' });
  come('/avvertenza#condizioni toccata e\' il pannello delle condizioni', q('/avvertenza#condizioni', 'tocco', { tappa: { sezione: 'allenati', attivita: null } }),
    { pannello: 'condizioni', sezione: 'allenati', url: '/avvertenza#condizioni' });
  come('/avvertenza toccata senza una tappa si apre sopra la Home', q('/avvertenza', 'tocco'), { pannello: 'avvertenza', sezione: 'home' });
  come('/privacy caricata la serve il file autonomo, non il canonico', q('/privacy', 'carica'), { effetto: 'indisponibile', motivo: 'rotta non servita' });
  come('/privacy dalla cronologia si ripristina', q('/privacy', 'cronologia', { tappa }), { pannello: 'privacy', effetto: 'ripristina' });
  const inCorso = { attivita: { stato: 'in corso', riferimento: 'r1' }, tappa: { sezione: 'esame', attivita: null } };
  come('con un\'attivita\' in corso un tocco che lascia la sezione chiede di uscire', q('/?sezione=statistiche', 'tocco', inCorso), { effetto: 'chiedi-uscita', sezione: 'statistiche' });
  come('con un\'attivita\' in corso Indietro chiede di uscire', q('/?sezione=allenati', 'cronologia', inCorso), { effetto: 'chiedi-uscita' });
  come('il profilo si apre sopra l\'attivita\' senza chiedere', q('/?sezione=esame#profilo', 'tocco', inCorso), { pannello: 'profilo', effetto: 'apri' });
  come('un legale si apre sopra l\'attivita\' senza chiedere', q('/privacy', 'tocco', inCorso), { pannello: 'privacy', effetto: 'apri' });
  come('un caricamento non chiede niente: il contesto non c\'e\' piu\'', q('/?sezione=home', 'carica', inCorso), { effetto: 'apri' });
  const conclusa = { attivita: { stato: 'conclusa', riferimento: 'r1' }, tappa: { sezione: 'home' } };
  come('Avanti su un tentativo concluso mostra il risultato', q('/?sezione=esame', 'cronologia', conclusa), { effetto: 'mostra-risultato' });
  come('un tocco con un\'attivita\' conclusa apre', q('/?sezione=statistiche', 'tocco', conclusa), { effetto: 'apri' });
  come('Indietro senza attivita\' ripristina la tappa', q('/?sezione=carteggio', 'cronologia', { tappa }), { effetto: 'ripristina', sezione: 'carteggio', ritorno: tappa });
  const prodotti = risultati.map(([, d]) => d.url).filter(Boolean);
  const non = prodotti.filter((u) => !(u === '/' || u.startsWith('/?') || u === '/privacy' || u === '/avvertenza' || u === '/avvertenza#condizioni'));
  check(G, 'nessun indirizzo prodotto e\' una rotta che il server non serve', !non.length, 'prodotti: ' + non.join(', '));
  const alias = prodotti.filter((u) => /sezione=(quiz|simulazione|cart|seg|tec|diag|progressi|oggi|info)\b|segmento=/.test(u));
  check(G, 'nessun indirizzo prodotto e\' un alias: si scrive il canonico (§2.3)', !alias.length, 'alias scritti: ' + alias.join(', '));
  check(G, 'nessun indirizzo prodotto porta un gettone', prodotti.every((u) => !/#(verifica|password)=/.test(u)), 'il gettone resta solo in memoria');
  // Pura: due chiamate uguali, uno stesso risultato; il contesto non si tocca.
  const c1 = congela({ attivita: { stato: 'in corso', riferimento: 'z' }, tappa: { sezione: 'esame', attivita: null, pannello: null } });
  const a = chiedi('/?sezione=home', 'tocco', c1), b = chiedi('/?sezione=home', 'tocco', c1);
  check(G, 'e\' una funzione: stesso ingresso, stessa uscita, e il contesto non cambia', !!a && uguale(a, b) && uguale(c1, { attivita: { stato: 'in corso', riferimento: 'z' }, tappa: { sezione: 'esame', attivita: null, pannello: null } }), breve(a) + ' / ' + breve(b));
}

// --- 2-ter. velaDiPartenza (porte-progetto §2.4, §7.2) ------------------------

function velaPartenza(fn) {
  const G = 'vela';
  const casi = [
    ['«Anche vela»', { abilitazione: 'vela', conseguimento: null }, true],
    ['«Anche vela» e prima patente', { abilitazione: 'vela', conseguimento: 'prima' }, true],
    ['«Anche vela» ed estensione dalla entro 12', { abilitazione: 'vela', conseguimento: 'estensione_e12' }, true],
    ['«Solo motore»', { abilitazione: 'motore', conseguimento: null }, false],
    ['«Solo motore» ed estensione dalla entro 12: il conseguimento non conta', { abilitazione: 'motore', conseguimento: 'estensione_e12' }, false],
    ['nessuna scelta', { abilitazione: null, conseguimento: null }, false],
    ['solo il conseguimento', { abilitazione: null, conseguimento: 'estensione_e12' }, false],
    ['scelte assenti (null)', null, false],
    ['scelte assenti (undefined)', undefined, false],
  ];
  for (const [nome, scelte, atteso] of casi) {
    const run = esegui(fn, scelte === null || scelte === undefined ? scelte : congela({ ...scelte }));
    if (!riuscita(G, nome, run)) continue;
    check(G, nome + ': ' + (atteso ? 'acceso' : 'spento'), run.esito === atteso,
      'velaDiPartenza ha dato ' + breve(run.esito) + ' — acceso solo con «Anche vela», un booleano, mai il conseguimento (§2.4)');
    check(G, nome + ': nessuna selezione del motore', !run.chiamate.length, 'chiamate: ' + nomi(run.chiamate));
  }
  const a = esegui(fn, congela({ abilitazione: 'vela' })), b = esegui(fn, congela({ abilitazione: 'vela' }));
  check(G, 'e\' una funzione: stesso ingresso, stessa uscita', !a.errore && !b.errore && a.esito === b.esito, breve([a.esito, b.esito]));
}

// --- 3. la simulazione da Esame: E.simulazione(), e con la vela E.simulazioneVela() ---

function simulazioni(selezioneSimulazione) {
  const G = 'simulazione';
  const prog = {};
  for (const it of base.slice(0, 30)) REALE.applica(prog, it.id, true, 9000, '2026-10-10');
  // Le condizioni della vela con sette domande: una pagina che le scrive a mano
  // (il «5» del decreto) esce rossa (P-06, N-01:esame).
  const prove = JSON.parse(JSON.stringify(meta.prove)); prove.vela = { ...prove.vela, n: 7 };
  const fonte = congela({ items, prog: congela(prog), oggi: OGGI, pesi: { ...meta.pesi_esame }, prove, esame: null });
  for (const vela of [false, true]) {
    const nome = vela ? 'Base e vela' : 'Il quiz base';
    const run = esegui(selezioneSimulazione, congela({ vela, seme: 42 }), fonte);
    if (!riuscita(G, nome, run)) continue;
    const r = run.esito || {};
    const ss = run.chiamate.filter((c) => c.f === 'simulazione'), sv = run.chiamate.filter((c) => c.f === 'simulazioneVela');
    const altre = run.chiamate.filter((c) => c.f !== 'simulazione' && c.f !== 'simulazioneVela');
    check(G, nome + ': il quiz base da una E.simulazione() con i pesi e il seme della configurazione',
      ss.length === 1 && ss[0].args[0] === fonte.items && ss[0].args[1] === fonte.prog && ss[0].args[3] === fonte.pesi && ss[0].args[4] === 42,
      ss.length + ' chiamate a simulazione — la prova pesca come il ministero, con la composizione dei pesi: E.estrai() o un filtro in pagina no');
    check(G, nome + (vela ? ': la vela da una E.simulazioneVela() con le domande di meta.prove.vela.n' : ': nessuna vela'),
      vela ? sv.length === 1 && sv[0].args[3] === 7 && sv[0].args[4] === 42 : sv.length === 0,
      sv.length + ' chiamate a simulazioneVela' + (sv[0] ? ', domande ' + sv[0].args[3] : '') + ' — il banco serve 7 domande di vela: un numero scritto a mano si vede');
    check(G, nome + ': nessun\'altra selezione', !altre.length, 'chiamate: ' + nomi(altre));
    check(G, nome + ': le fasi sono le liste del motore, con le loro condizioni',
      r.prova === (vela ? 'entrambe' : 'base') && Array.isArray(r.fasi) && r.fasi.length === (vela ? 2 : 1)
        && r.fasi[0].lista === (ss[0] && ss[0].r) && (!vela || r.fasi[1].lista === (sv[0] && sv[0].r))
        && uguale(r.fasi[0].condizioni, prove.base) && (!vela || uguale(r.fasi[1].condizioni, prove.vela)),
      'prova ' + breve(r.prova) + ', fasi ' + breve(Array.isArray(r.fasi) ? r.fasi.map((f) => f.nome) : r.fasi));
  }
}

// Una riga di segnalibro, per i gesti (§6 del banco).
const rb = (uid, item, ts, segnato = 1) => ({ _t: 'b', uid, item_id: item, ts, segnato });

// --- 5. la ricerca per numero: il testo com'e', il risultato com'e' -----------

function ricerca(ricercaNumero) {
  const G = 'ricerca';
  const osc = items.find((x) => x.osc);
  const casi = [
    ['un numero esatto, scritto con spazi e «N.»', ' N. 1.1.1 – 24 ', undefined],
    ['un numero ripetuto nel decreto: due quesiti', '1.2.2-2', undefined],
    ['una voce intera: i parziali', '1.1', undefined],
    ['un prefisso dopo il trattino', '1.1.1-2', undefined],
    ['un oscurato: si trova e si nomina', osc.p, undefined],
    ['un numero che non c\'e\'', '9.9.9-999', undefined],
    ['un testo che non e\' un numero', 'fanali', undefined],
    ['la sola vela', '2.1.1-1', 'vela'],
    ['un numero base cercato nella vela', '1.1.1-24', 'vela'],
    ['vuoto', '', undefined],
  ];
  for (const [nome, testo, kind] of casi) {
    const rich = congela({ banca: items, testo, kind });
    const run = esegui(ricercaNumero, rich);
    if (!riuscita(G, nome, run)) continue;
    const r = run.esito || {};
    const cc = run.chiamate.filter((c) => c.f === 'cercaNumero'), altre = run.chiamate.filter((c) => c.f !== 'cercaNumero');
    check(G, nome + ': una E.cercaNumero() con la banca, il testo com\'e\' digitato e kind', cc.length === 1 && cc[0].args[0] === items && cc[0].args[1] === testo && (cc[0].args[2] || {}).kind === kind,
      cc.length + ' chiamate' + (cc[0] ? ', testo ' + breve(cc[0].args[1]) + ', kind ' + breve((cc[0].args[2] || {}).kind) : '') + ' — nessun parser in pagina, nessuna normalizzazione');
    check(G, nome + ': nessun\'altra funzione', !altre.length, 'chiamate: ' + nomi(altre));
    const vera = REALE.cercaNumero(items, testo, { kind });
    const piatto = (x) => x && { ...x, esatti: ids(x.esatti), parziali: ids(x.parziali) };
    check(G, nome + ': il risultato e\' quello del motore, intero — valido, motivo, numero, esatti, parziali, quanti, oscurati', uguale(piatto(r), piatto(vera)),
      breve(piatto(r)) + ' invece di ' + breve(piatto(vera)) + ' — duplicati e oscurati compresi');
    check(G, nome + ': quanti e\' esatti piu\' parziali', r.quanti === (Array.isArray(r.esatti) ? r.esatti.length : NaN) + (Array.isArray(r.parziali) ? r.parziali.length : NaN), 'quanti ' + r.quanti);
  }
  check(G, 'il banco: i casi hanno due esatti, un oscurato e un testo non valido',
    REALE.cercaNumero(items, '1.2.2-2').esatti.length === 2 && REALE.cercaNumero(items, osc.p).oscurati.includes(osc.id) && REALE.cercaNumero(items, 'fanali').valido === false, '');
}

// --- 6. il permesso di un gesto: rigaScrivibile con il server che si ha davanti -

function gesto(permessoGesto) {
  const G = 'gesto';
  const S = congela({ _t: 'g', uid: 'g-s', attempt_uid: 'a-1', tag: 'S', ts: '2026-10-14T10:00:00+02:00' });
  const N = congela({ _t: 'g', uid: 'g-n', attempt_uid: 'a-1', tag: 'N', ts: '2026-10-14T10:00:00+02:00' });
  const B = congela(rb('b-1', base[0].id, '2026-10-14T10:00:00+02:00'));
  const rotta = congela({ _t: 'b', uid: 'b-x', item_id: base[0].id, ts: '2026-10-14T10:00:00+02:00', segnato: 2 });
  const casi = [
    ['anonimo, «Svista»', S, { accesso: 'anonimo', tipiRiga: REALE.TIPI_RIGA, io: null }, REALE.TIPI_RIGA],
    ['anonimo, un segnalibro', B, { accesso: 'anonimo', tipiRiga: REALE.TIPI_RIGA, io: null }, REALE.TIPI_RIGA],
    ['account, server di oggi, «Svista»', S, { accesso: 'account', tipiRiga: REALE.TIPI_RIGA, io: { tipi_riga: [...REALE.TIPI_RIGA] } }, 'io'],
    ['account, server di P-73 (a senza b), «Svista»', S, { accesso: 'account', tipiRiga: REALE.TIPI_RIGA, io: { tipi_riga: TIPI_P73 } }, 'io'],
    ['account, server di P-73, un segnalibro', B, { accesso: 'account', tipiRiga: REALE.TIPI_RIGA, io: { tipi_riga: TIPI_P73 } }, 'io'],
    ['account, server della v0.30.0 (senza tipi_riga), «Svista»', S, { accesso: 'account', tipiRiga: REALE.TIPI_RIGA, io: { esiti: [] } }, null],
    ['account, server della v0.30.0, «Non lo sapevo»', N, { accesso: 'account', tipiRiga: REALE.TIPI_RIGA, io: {} }, null],
    ['account, senza io (non ancora letto)', S, { accesso: 'account', tipiRiga: REALE.TIPI_RIGA, io: null }, null],
    ['anonimo, una riga rotta', rotta, { accesso: 'anonimo', tipiRiga: REALE.TIPI_RIGA, io: null }, REALE.TIPI_RIGA],
  ];
  for (const [nome, riga, fonte, tipiAttesi] of casi) {
    const f = congela(fonte);
    const run = esegui(permessoGesto, riga, f);
    if (!riuscita(G, nome, run)) continue;
    const r = run.esito || {};
    const cc = run.chiamate.filter((c) => c.f === 'rigaScrivibile'), altre = run.chiamate.filter((c) => c.f !== 'rigaScrivibile');
    const tipi = tipiAttesi === 'io' ? f.io.tipi_riga : tipiAttesi;
    check(G, nome + ': una E.rigaScrivibile() con la riga e i tipi del server che si ha davanti', cc.length === 1 && cc[0].args[0] === riga && cc[0].args[1] === tipi,
      cc.length + ' chiamate' + (cc[0] ? ', tipi ' + breve(cc[0].args[1]) + ' invece di ' + breve(tipi) : '')
        + ' — senza account i tipi del motore, con l\'account tipi_riga di GET /v1/io, e null per un server che non li dice');
    check(G, nome + ': nessun\'altra funzione', !altre.length, 'chiamate: ' + nomi(altre));
    const motivo = REALE.rigaScrivibile(riga, tipi);
    check(G, nome + ': scrivibile ' + (motivo === null) + (motivo ? ', con il motivo del motore' : ''), r.scrivibile === (motivo === null) && (r.motivo ?? null) === motivo,
      breve(r) + ' invece di ' + breve({ scrivibile: motivo === null, motivo }));
  }
  check(G, 'il banco: «Svista» passa oggi e non con i server di prima, un segnalibro non passa con P-73',
    REALE.rigaScrivibile(S, REALE.TIPI_RIGA) === null && REALE.rigaScrivibile(S, TIPI_P73) !== null && REALE.rigaScrivibile(S, null) !== null && REALE.rigaScrivibile(B, TIPI_P73) !== null, '');
}

// --- la pagina ---------------------------------------------------------------

const pagina = JSON.parse(readFileSync(0, 'utf8')).pagina;
const script = scriptModulo(pagina);
const tutte = funzioni(script);
const G = 'regime';
check(G, 'la pagina ha uno script', script.length > 0, 'nessun <script type="module">');
const senza = script.replace(/\/\*[\s\S]*?\*\//g, ' ').split('\n').filter((r) => !/^\s*(\/\/|\*)/.test(r)).join('\n');
const viste = (senza.match(/^const VISTE_RIDISEGNO = \[([^\]]*)\];/m) || [])[1];
const dichiarate = viste == null ? null : [...viste.matchAll(/'([a-z]+)'/g)].map((m) => m[1]);
// Il regime: la lista del menu nuovo (porte-progetto §7.1), esatta.
// tests/regime_pagina.py ha la stessa regola. Fino a P-118 valeva anche quella
// del ridisegno di ottobre, che dalla merge di B-5a e' una pagina di prima.
check(G, 'la pagina dichiara navigazioneSito()', !!tutte.navigazioneSito, 'il regime si legge da navigazioneSito() e VISTE_RIDISEGNO insieme (porte-progetto §7.1)');
check(G, 'la pagina dichiara VISTE_RIDISEGNO con la lista del menu nuovo', uguale(dichiarate, VISTE_PORTE),
  'dichiarate: ' + breve(dichiarate) + (uguale(dichiarate, VISTE_DEL_RIDISEGNO)
    ? ' — e\' la lista del ridisegno di ottobre, scaduta con la merge di B-5a (P-116): la pagina di prima del menu nuovo'
    : ' — home, esame, allenati, carteggio, statistiche, in quest\'ordine (porte-progetto §2.1)'));
for (const f of RACCORDI) {
  check(G, 'la pagina dichiara ' + f + '()', !!tutte[f], 'i raccordi sono al primo livello (ridisegno §10.1, C e D; porte-progetto §7.2)');
}
check(G, 'la pagina dichiara velaDiPartenza()', !!tutte.velaDiPartenza, 'lo stato di partenza del selettore della vela e\' una funzione pura di primo livello (porte-progetto §7.2)');
staticaPorte(pagina);
const fn = {};
for (const f of ['navigazioneSito', ...RACCORDI, 'velaDiPartenza']) {
  if (!tutte[f]) continue;
  try { fn[f] = new Function('E', '"use strict";\n' + conTutto(script, tutte, f) + '\nreturn ' + f + ';')(E); }
  catch (e) { check(G, f + ' si legge', false, e.message); }
}
if (fn.navigazioneSito) navigazionePorte(fn.navigazioneSito);
if (fn.velaDiPartenza) velaPartenza(fn.velaDiPartenza);
if (fn.selezioneSimulazione) simulazioni(fn.selezioneSimulazione);
if (fn.ricercaNumero) ricerca(fn.ricercaNumero);
if (fn.permessoGesto) gesto(fn.permessoGesto);

process.stdout.write(JSON.stringify(verifiche));
