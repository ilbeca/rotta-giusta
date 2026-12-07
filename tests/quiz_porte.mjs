// Il banco dei quiz sulle due porte: l'Allenamento consigliato e Scegli tu
// (docs/porte-progetto.md §4 e §7.2, P-114, B-4b).
//
// Lo chiama tests/test_interfaccia.py, e non gira da solo sotto `node --test`:
// legge da stdin `{"pagina": "<testo di una pagina>"}` e scrive su stdout la
// lista delle verifiche, `[{gruppo, nome, ok, extra}]`.
//
// Perche' non bastano i test del motore. `allenati()` (P-105), `coda()` con i
// cinque stati, `daAllenare()` e `codaSegnalibri()` contano giusto. Ma la pagina
// puo' chiamarle con il tetto sui numeri accanto a «Che cosa», aprire
// `soloSbagliate` sotto «Da rifare», filtrare i segnalibri per tema da se',
// passare «Solo con figura» all'Allenamento consigliato, scegliere da uno
// storico vuoto quando la lettura non e' completa — e nessun test del motore se
// ne accorge. E' il difetto di casa, il numero promesso e la lista che si apre
// da due fonti, nella colla fra pagina e motore: P-06 lo ha chiuso per le cinque
// intenzioni, questo per le due porte. tests/quiz_intenzioni.mjs resta finche'
// la pagina vera ha MODI, e lo toglie la regia dopo B-5b.
//
// Che cosa fa. Estrae dalla pagina i quattro raccordi — `preparaAllenati`,
// `avviaAllenati`, `preparaScelta`, `avviaScelta` — con le funzioni e le
// costanti in maiuscolo che nominano, mai lo stato `S`, e li esegue con la banca
// vera, uno storico sintetico con tutti e cinque gli stati in ogni tema e un `E`
// che registra ogni chiamata di selezione e poi esegue quella vera. Le porte si
// leggono dai raccordi, con la lezione di P-51, mai dal nome di un pulsante.
// Poi misura i due conti del §7.2: «mai», «rifare» e «confermare» di Scegli tu
// contro `contaStati()` su ogni tema e ogni voce, e Scegli tu da «Rifai» contro
// `rifai` di `quadro()`, riga per riga.
//
// Che cosa NON fa. Non guarda i testi, la gerarchia, il fuoco, i ritorni e il
// primo schermo: sono del banco del client in Chrome (N-01, T-12). Una pagina
// che scrivesse in schermata numeri presi da un'altra parte invece che dal
// risultato del raccordo passerebbe: del collegamento il banco legge solo che
// `E.allenati` si chieda dentro i raccordi.

import { readFileSync } from 'node:fs';
import { MOTORE, nelSito } from './sito.mjs';
// Il motore e la banca della cartella del sito: site/, o la copia di RG_SITO (P-84).
const REALE = await import(MOTORE);
import { funzioni, dipendenze, scriptModulo, conTutto, codice } from './pagina_js.mjs';

const RACCORDO = ['preparaAllenati', 'avviaAllenati', 'preparaScelta', 'avviaScelta'];
const PORTE = ['allenati', 'scegli'];
const COSE = ['tutte', 'mai', 'rifare', 'confermare', 'segnate'];
// Le funzioni del motore che scelgono domande. Solo queste si registrano.
const SELEZIONI = ['allenati', 'mirata', 'daAllenare', 'coda', 'codaSegnalibri', 'screening', 'lunghezzaScreening',
  'simulazione', 'simulazioneVela', 'estrai', 'estraiNuoviPrima', 'segnalibri'];

const verifiche = [];
function check(gruppo, nome, ok, extra = '') {
  verifiche.push({ gruppo, nome, ok: !!ok, extra: ok ? '' : extra });
}

// --- la fonte: la banca vera, uno storico con i cinque stati -------------------

function congela(x) {
  if (x && typeof x === 'object' && !Object.isFrozen(x)) {
    Object.freeze(x);
    for (const v of Object.values(x)) congela(v);
  }
  return x;
}
const items = congela(JSON.parse(readFileSync(nelSito('dati/quiz.json'), 'utf8')));
const OGGI = '2026-12-07';
const base = items.filter((x) => x.k === 'base');
const vela = items.filter((x) => x.k === 'vela');
const ts = (giorno, ora) => `${giorno}T${ora}:00+01:00`;

/**
 * Uno storico con tutti e cinque gli stati in ogni tema e quasi ogni voce: il
 * quesito i-esimo, nell'ordine della banca, prende lo stato i % 6 — mai visto,
 * debole, incerto, acquisito (due giuste a 26 ore), recuperato (un errore, poi
 * due giuste a 26 ore), mai visto. Con le date: senza, nessuna conferma si
 * inventa e «da confermare» assorbirebbe tutto.
 */
function storico(lista) {
  const p = {};
  lista.forEach((it, i) => {
    const r = (ok, g, o) => REALE.applica(p, it.id, ok, 9000, g, ts(g, o));
    switch (i % 6) {
      case 1: r(false, '2026-12-01', '10:00'); break;
      case 2: r(true, '2026-12-01', '10:00'); break;
      case 3: r(true, '2026-12-01', '10:00'); r(true, '2026-12-02', '12:00'); break;
      case 4: r(false, '2026-11-30', '09:00'); r(true, '2026-12-01', '10:00'); r(true, '2026-12-02', '12:00'); break;
      default: break;
    }
  });
  return p;
}
const PROG = congela(storico(items));
const T1 = 'METEOROLOGIA', T2 = 'MOTORI';
const V1 = base.find((x) => x.t === T1).v;
const vociVela = [...new Set(vela.map((x) => x.v))];
// I segnalibri: quattro quesiti base di temi diversi, uno della vela, uno tolto,
// e un segno su un quesito che la banca non ha.
const seg = (item_id, segnato, o) => ({ _t: 'b', uid: `b-${item_id}-${o}`, item_id, segnato, ts: ts('2026-12-03', o) });
const segnati = [base[10], base.find((x) => x.t === T1), base.find((x) => x.t === T2), base.find((x) => x.t === 'NORMATIVA DIPORTISTICA E AMBIENTALE') || base[400]];
const RIGHE = congela([
  ...segnati.map((it, i) => seg(it.id, 1, `0${i}:00`)),
  seg(vela[3].id, 1, '05:00'),
  seg(base[20].id, 1, '06:00'), seg(base[20].id, 0, '07:00'),
  seg('base-99999', 1, '08:00'),
]);
const fonte = (extra = {}) => congela({ items, prog: PROG, righe: RIGHE, oggi: OGGI, lettura: 'completa', accesso: 'anonimo', ...extra });

// --- l'esecuzione ----------------------------------------------------------------

let chiamate = [];
const E = new Proxy(REALE, {
  get(t, k) {
    if (!SELEZIONI.includes(k)) return t[k];
    return (...args) => { const r = t[k](...args); chiamate.push({ f: k, args, r }); return r; };
  },
});

function esegui(fn, ...args) {
  chiamate = [];
  try {
    return { esito: fn(...args), chiamate };
  } catch (e) {
    return { errore: e, chiamate };
  }
}

const ids = (l) => (Array.isArray(l) ? l.map((x) => x && x.id) : l);
const stessa = (a, b) => Array.isArray(a) && Array.isArray(b) && a.length === b.length && a.every((x, i) => x && b[i] && x.id === b[i].id);
const insieme = (a, b) => Array.isArray(a) && a.length === b.length && b.every((x) => a.includes(x));
const vuoto = (a) => a == null || (Array.isArray(a) && a.length === 0);
const nomi = (cs) => cs.map((c) => c.f).join(', ') || 'nessuna';
const breve = (x) => { const s = JSON.stringify(x); return s && s.length > 160 ? s.slice(0, 160) + '…' : s; };
const chiavi = (o) => Object.keys(o || {}).filter((k) => o[k] !== undefined);

function riuscita(g, nome, run) {
  if (!run.errore) return true;
  const m = run.errore.message;
  check(g, nome + ': si esegue', false, 'lancia: ' + m
    + (run.errore instanceof ReferenceError ? ' — il raccordo deve dipendere solo da configurazione e fonte, '
      + 'piu\' E, le funzioni di primo livello e le costanti in maiuscolo' : '')
    + (run.errore instanceof TypeError && /read.only|frozen|not extensible|Cannot (assign|add|delete)/i.test(m)
      ? ' — ha provato a scrivere nella fonte: il raccordo non cambia i dati' : ''));
  return false;
}

// --- 1. l'Allenamento consigliato (R-PORTE-01, R-NAV-04, R-NAV-05) --------------

// Chiavi che non appartengono a questa porta, messe apposta: «Che cosa», «Solo
// con figura» e gli argomenti stanno solo in Scegli tu (R-NAV-05).
const INTRUSI = { cosa: 'rifare', soloFigura: true, temi: [T1], voci: [V1] };

function allenatiAtteso(conf, f) {
  return REALE.allenati(f.items, f.prog, f.oggi, { n: conf.n, kind: conf.kind, seme: conf.seme });
}

function preparaA(preparaAllenati, nome, conf, f) {
  const g = 'allenati';
  const run = esegui(preparaAllenati, congela({ ...INTRUSI, ...conf }), f);
  if (!riuscita(g, nome, run)) return null;
  const p = run.esito || {};
  const sel = run.chiamate;
  const c = sel[0];
  check(g, `${nome}: una sola selezione, E.allenati(), con la banca, lo storico e il giorno della fonte`,
    sel.length === 1 && c.f === 'allenati' && c.args[0] === f.items && c.args[1] === f.prog && c.args[2] === f.oggi,
    `chiamate: ${nomi(sel)} — la porta che decide il sito compone screening() e mirata() nel motore (P-105), non nella pagina`);
  if (!(sel.length === 1 && c.f === 'allenati')) return p;
  const o = c.args[3] || {};
  check(g, `${nome}: quante, banca e seme della configurazione`, o.n === conf.n && o.kind === conf.kind && o.seme === conf.seme,
    'opzioni: ' + breve({ n: o.n, kind: o.kind, seme: o.seme }));
  const altre = chiavi(o).filter((k) => !['n', 'kind', 'seme'].includes(k));
  check('filtri', `${nome}: «Che cosa», «Solo con figura» e gli argomenti non arrivano all'Allenamento consigliato`, !altre.length,
    'in piu\': ' + altre.join(', ') + ' — esistono solo in Scegli tu (R-NAV-05, §7.2)');
  const r = c.r;
  check(g, `${nome}: la lista e i perche' sono quelli di allenati(), domanda per domanda`,
    stessa(p.lista, r.lista.map((x) => x.it)) && Array.isArray(p.perche) && p.perche.length === r.lista.length
      && r.lista.every((x, i) => p.perche[i] === x.perche),
    `lista ${breve(ids(p.lista))}, perche' ${breve(p.perche && p.perche.slice(0, 2))}`);
  check(g, `${nome}: fase, fasi, voci e «mancano» dallo stesso risultato`,
    p.fase === r.fase && JSON.stringify(p.fasi) === JSON.stringify(r.fasi) && JSON.stringify(p.voci) === JSON.stringify(r.voci) && p.mancano === r.mancano,
    breve({ fase: p.fase, fasi: p.fasi, mancano: p.mancano }) + ' invece di ' + breve({ fase: r.fase, fasi: r.fasi, mancano: r.mancano })
      + ' — «Ti mancano N risposte» e la fase sono un fatto contato dal motore (decisione 10)');
  check(g, `${nome}: «Ne aprirai N» e' la lunghezza della lista`, p.quanti === r.lista.length && p.stato === (r.lista.length ? 'pronta' : 'vuota'),
    `quanti ${p.quanti}, stato ${p.stato}, lista del motore ${r.lista.length}`);
  return p;
}

function porteAllenati(sel) {
  const { preparaAllenati, avviaAllenati } = sel;
  const g = 'allenati';
  const casi = [
    ['Allenamento consigliato, base, 25', { kind: 'base', n: 25, seme: 11 }, fonte()],
    ['Allenamento consigliato, vela, 10', { kind: 'vela', n: 10, seme: 12 }, fonte()],
    ['Allenamento consigliato, base, 10, a pagina vuota', { kind: 'base', n: 10, seme: 13 }, fonte({ prog: congela({}) })],
    ['Allenamento consigliato, base, 50', { kind: 'base', n: 50, seme: 14 }, fonte()],
  ];
  const prep = {};
  for (const [nome, conf, f] of casi) prep[nome] = preparaA(preparaAllenati, nome, conf, f);
  const vuota = prep['Allenamento consigliato, base, 10, a pagina vuota'];
  check(g, 'il banco: a pagina vuota la fase e\' «esplora» e mancano risposte', vuota && vuota.fase === 'esplora' && vuota.mancano > 0,
    breve(vuota && { fase: vuota.fase, mancano: vuota.mancano }));

  // La lettura incompleta e la banca assente: «bloccata», senza chiedere niente al motore.
  for (const [nome, f] of [['con la lettura incompleta', fonte({ lettura: 'incompleta', prog: congela({}) })],
    ['senza la banca', fonte({ items: congela([]) })]]) {
    const run = esegui(preparaAllenati, congela({ kind: 'base', n: 25, seme: 1 }), f);
    if (!riuscita(g, 'Allenamento consigliato ' + nome, run)) continue;
    const p = run.esito || {};
    check(g, `Allenamento consigliato ${nome}: «bloccata», senza chiamare il motore`, p.stato === 'bloccata' && !run.chiamate.length
      && Array.isArray(p.lista) && !p.lista.length,
      `stato ${breve(p.stato)}, chiamate ${nomi(run.chiamate)} — l'Allenamento consigliato sceglie dalle risposte, e da un vuoto di ripiego sceglierebbe il falso (§4.2)`);
  }

  // Inizia: la stessa lista, una volta, con il modo 'allenati' e i perche'; o niente.
  const p = prep['Allenamento consigliato, base, 25'];
  if (p && p.lista && p.lista.length) {
    const avvii = [];
    const run = esegui(avviaAllenati, p, fonte(), (...a) => avvii.push(a));
    if (riuscita(g, 'Inizia l\'allenamento', run)) {
      const [lista, modo, opt] = avvii[0] || [];
      check(g, 'Inizia l\'allenamento: avvia una volta la lista annunciata', avvii.length === 1 && stessa(lista, p.lista) && run.esito && run.esito.avviata === true,
        `${avvii.length} avvii, lista ${breve(ids(lista))}`);
      check(g, 'Inizia l\'allenamento: le righe portano mode «allenati» (§7.4)', modo === 'allenati', `modo ${breve(modo)}`);
      check(g, 'Inizia l\'allenamento: il runner riceve i perche\' della preparazione', !!opt && JSON.stringify(opt.perche) === JSON.stringify(p.perche),
        `perche' ${breve(opt && opt.perche)} — nel runner ogni domanda porta il suo perche' (§4.2)`);
      const al = run.chiamate.filter((c) => c.f === 'allenati');
      check(g, 'Inizia l\'allenamento: rifa\' E.allenati() per confrontare, e nient\'altro', al.length === 1 && run.chiamate.length === 1,
        `chiamate all'avvio: ${nomi(run.chiamate)}`);
    }
    // Fra la preparazione e Inizia la prima domanda e' stata risposta altrove: la lista cambia.
    const dopo = JSON.parse(JSON.stringify(PROG));
    REALE.applica(dopo, p.lista[0].id, false, 9000, OGGI, ts(OGGI, '09:00'));
    const cambia = !stessa(REALE.allenati(items, dopo, OGGI, { n: 25, kind: 'base', seme: 11 }).lista.map((x) => x.it), p.lista);
    check(g, 'il banco: dopo una risposta alla prima domanda la lista dell\'Allenamento consigliato cambia', cambia, '');
    const avvii2 = [];
    const run2 = esegui(avviaAllenati, p, fonte({ prog: congela(dopo) }), (...a) => avvii2.push(a));
    if (riuscita(g, 'Inizia dopo una risposta altrove', run2)) {
      check(g, 'Inizia dopo una risposta altrove: non avvia niente e dice «cambiata»', !avvii2.length && run2.esito
        && run2.esito.avviata === false && run2.esito.stato === 'cambiata',
        `${avvii2.length} avvii, ${breve(run2.esito)} — nessun avvio diverso sotto lo stesso numero (§4.2)`);
    }
    const avvii3 = [];
    const run3 = esegui(avviaAllenati, p, fonte({ lettura: 'incompleta', prog: congela({}) }), (...a) => avvii3.push(a));
    if (riuscita(g, 'Inizia con la lettura incompleta', run3)) {
      check(g, 'Inizia con la lettura incompleta: non avvia niente', !avvii3.length && run3.esito && run3.esito.avviata === false,
        `${avvii3.length} avvii, ${breve(run3.esito)}`);
    }
  }
}

// --- 2. Scegli tu (R-PORTE-02, R-NAV-04, R-NAV-05) ---------------------------------

/** Le cinque selezioni attese, dal motore sugli stessi dati: il riferimento, non una seconda implementazione. */
function sceltaAttesa(conf, f) {
  const temi = conf.kind === 'vela' ? undefined : conf.temi;
  const g = { kind: conf.kind, temi, voci: conf.voci, soloFigura: !!conf.soloFigura };
  const liste = {
    tutte: REALE.daAllenare(f.items, f.prog, f.oggi, conf.kind, { temi, voci: conf.voci, soloFigura: !!conf.soloFigura }).lista,
    mai: REALE.coda(f.items, f.prog, f.oggi, { ...g, stati: ['nuovo'], n: 0 }),
    rifare: REALE.coda(f.items, f.prog, f.oggi, { ...g, soloDaRifare: true, n: 0 }),
    confermare: REALE.coda(f.items, f.prog, f.oggi, { ...g, statiQuesito: ['incerto'], n: 0 }),
    segnate: REALE.codaSegnalibri(f.items, f.righe, { kind: conf.kind }).lista,
  };
  return { liste, fuori: REALE.codaSegnalibri(f.items, f.righe, { kind: conf.kind }).fuori };
}

/** Le chiamate di Scegli tu: una per «cosa», ognuna con i suoi parametri e senza tetto. */
function chiamateScelta(g, nome, run, conf, f) {
  const cs = run.chiamate;
  const per = (f0, test) => cs.filter((c) => c.f === f0 && test(c));
  const opz = (c) => c.args[3] || {};
  const dove = (o) => (conf.kind === 'vela' ? vuoto(o.temi) : (vuoto(conf.temi) ? vuoto(o.temi) : insieme(o.temi, conf.temi)))
    && (vuoto(conf.voci) ? vuoto(o.voci) : insieme(o.voci, conf.voci));
  const base0 = (c) => c.args[0] === f.items && c.args[1] === f.prog && c.args[2] === f.oggi;
  const tutte = per('daAllenare', (c) => base0(c) && c.args[3] === conf.kind);
  const mai = per('coda', (c) => insieme(opz(c).stati, ['nuovo']));
  const rifare = per('coda', (c) => opz(c).soloDaRifare === true);
  const confermare = per('coda', (c) => insieme(opz(c).statiQuesito, ['incerto']));
  const segnate = per('codaSegnalibri', () => true);
  const attese = tutte.length + mai.length + rifare.length + confermare.length + segnate.length;
  check(g, `${nome}: una selezione per ogni «Che cosa», e nessun'altra`, tutte.length === 1 && mai.length === 1 && rifare.length === 1
    && confermare.length === 1 && segnate.length === 1 && cs.length === attese && cs.length === 5,
    `chiamate: ${nomi(cs)} — «Tutte» da daAllenare(), «Mai viste» coda({ stati: ['nuovo'] }), «Da rifare» coda({ soloDaRifare }), `
      + '«Da confermare» coda({ statiQuesito: [\'incerto\'] }), «Segnate» codaSegnalibri(): §7.2');
  if (cs.length !== 5 || tutte.length !== 1 || mai.length !== 1 || rifare.length !== 1 || confermare.length !== 1 || segnate.length !== 1) return;
  const g4 = [mai[0], rifare[0], confermare[0]];
  const t4 = tutte[0].args[4] || {};
  check(g, `${nome}: le quattro selezioni dei quiz con la banca, lo storico, il giorno, gli argomenti e il filtro figure`,
    g4.every((c) => base0(c) && opz(c).kind === conf.kind && dove(opz(c)) && !!opz(c).soloFigura === !!conf.soloFigura)
      && base0(tutte[0]) && dove(t4) && !!t4.soloFigura === !!conf.soloFigura,
    breve(g4.map((c) => ({ kind: opz(c).kind, temi: opz(c).temi, voci: opz(c).voci, soloFigura: opz(c).soloFigura })).concat([t4]))
      + (conf.kind === 'vela' ? ' — per la vela si passano solo le voci (R-SEL-09)' : ''));
  check(g, `${nome}: i numeri accanto a «Che cosa» senza tetto`, g4.every((c) => opz(c).n === 0) && t4.n === undefined,
    `n passati: ${breve(g4.map((c) => opz(c).n))} — il numero accanto a ogni scelta e' il «disponibili» della sua selezione, `
      + 'senza tetto (§7.2): con il tetto di 20 «Mai viste · 20» mentirebbe');
  check(g, `${nome}: «Da rifare» apre i deboli, non gli errori di sempre`, !g4.some((c) => opz(c).soloSbagliate) && !opz(rifare[0]).soloSbagliate,
    '«Da rifare» e\' soloDaRifare: soloSbagliate aprirebbe anche gli errori gia\' ripresi (decisione 11)');
  const s = segnate[0];
  check(g, `${nome}: «Segnate» per banca, senza argomenti e senza figure`, s.args[0] === f.items && s.args[1] === f.righe
    && JSON.stringify(s.args[2]) === JSON.stringify({ kind: conf.kind }),
    `argomenti: ${breve(s.args.slice(2))} — i segnalibri si scelgono per banca (§4.3): il motore non li filtra per tema`);
  check('filtri', `${nome}: «Solo con figura» ${conf.soloFigura ? 'acceso arriva' : 'spento non arriva'} alle selezioni dei quiz`,
    g4.every((c) => !!opz(c).soloFigura === !!conf.soloFigura) && !!t4.soloFigura === !!conf.soloFigura,
    breve(g4.map((c) => opz(c).soloFigura)));
}

function preparaS(preparaScelta, nome, conf, f) {
  const g = 'scelta';
  const run = esegui(preparaScelta, congela({ ...conf }), f);
  if (!riuscita(g, nome, run)) return null;
  const p = run.esito || {};
  chiamateScelta(g, nome, run, conf, f);
  const a = sceltaAttesa(conf, f);
  const intera = a.liste[conf.cosa];
  const attesa = conf.n > 0 ? intera.slice(0, conf.n) : intera;
  check(g, `${nome}: la lista e' quella della selezione di «${conf.cosa}»` + (conf.n > 0 ? `, tagliata a ${conf.n}` : ', intera'),
    stessa(p.lista, attesa), `lista di ${Array.isArray(p.lista) ? p.lista.length : '—'} invece di ${attesa.length}: ${breve(ids(p.lista))}`
      + (conf.cosa === 'segnate' ? ' — la lista di codaSegnalibri(), senza filtrarla in pagina per tema' : ''));
  check(g, `${nome}: «disponibili» e «Ne aprirai N» dalla stessa selezione`, p.disponibili === intera.length && p.quanti === attesa.length,
    `disponibili ${p.disponibili} (attesi ${intera.length}), quanti ${p.quanti} (attesi ${attesa.length})`);
  const conti = Object.fromEntries(COSE.map((c) => [c, a.liste[c].length]));
  check(g, `${nome}: i cinque numeri accanto a «Che cosa», senza tetto`, !!p.conteggi && COSE.every((c) => p.conteggi[c] === conti[c]),
    `conteggi ${breve(p.conteggi)} invece di ${breve(conti)}`);
  if (conf.cosa === 'segnate') {
    check(g, `${nome}: i segni su quesiti che la banca non ha si nominano`, JSON.stringify(p.fuori) === JSON.stringify(a.fuori),
      `fuori ${breve(p.fuori)} invece di ${breve(a.fuori)} (R-SEGNO-02)`);
  }
  check(g, `${nome}: stato «${attesa.length ? 'pronta' : 'vuota'}»`, p.stato === (attesa.length ? 'pronta' : 'vuota'), `stato ${breve(p.stato)}`);
  return p;
}

function porteScelta(sel) {
  const { preparaScelta, avviaScelta } = sel;
  const g = 'scelta';
  const prep = {};
  const casi = [
    ['Scegli tu, base, tutti gli argomenti, Tutte, 20', { kind: 'base', temi: [], voci: [], cosa: 'tutte', soloFigura: false, n: 20 }],
    ['Scegli tu, base, un tema, Mai viste, 20', { kind: 'base', temi: [T1], voci: [], cosa: 'mai', soloFigura: false, n: 20 }],
    ['Scegli tu, base, due temi con figura, Da rifare, Tutte', { kind: 'base', temi: [T1, T2], voci: [], cosa: 'rifare', soloFigura: true, n: 0 }],
    ['Scegli tu, base, un tema e una voce, Da confermare, 50', { kind: 'base', temi: [T1], voci: [V1], cosa: 'confermare', soloFigura: false, n: 50 }],
    ['Scegli tu, base, Segnate con un tema scelto', { kind: 'base', temi: [T1], voci: [], cosa: 'segnate', soloFigura: false, n: 0 }],
    ['Scegli tu, vela, due voci, Tutte, 100', { kind: 'vela', temi: [], voci: vociVela.slice(0, 2), cosa: 'tutte', soloFigura: false, n: 100 }],
    ['Scegli tu, vela, Mai viste, Tutte', { kind: 'vela', temi: [], voci: [], cosa: 'mai', soloFigura: false, n: 0 }],
  ];
  for (const [nome, conf] of casi) prep[nome] = preparaS(preparaScelta, nome, conf, fonte());
  const t = prep['Scegli tu, base, tutti gli argomenti, Tutte, 20'];
  check(g, 'il banco: «Tutte» ha piu\' quesiti del tetto, e quindi il tetto si vede', t && t.conteggi && t.conteggi.tutte > 20, breve(t && t.conteggi));
  const sgn = prep['Scegli tu, base, Segnate con un tema scelto'];
  check(g, 'il banco: i segnalibri sono di temi diversi, e uno sta fuori dalla banca',
    sgn && Array.isArray(sgn.lista) && new Set(sgn.lista.map((x) => x.t)).size > 1, breve(sgn && ids(sgn.lista)));

  // La lettura incompleta e la banca assente: nessuna delle cinque, nemmeno «Tutte».
  for (const [nome, f] of [['con la lettura incompleta', fonte({ lettura: 'incompleta', prog: congela({}), righe: congela([]) })],
    ['senza la banca', fonte({ items: congela([]) })]]) {
    const run = esegui(preparaScelta, congela({ kind: 'base', temi: [], voci: [], cosa: 'tutte', soloFigura: false, n: 20 }), f);
    if (!riuscita(g, 'Scegli tu ' + nome, run)) continue;
    const p = run.esito || {};
    check(g, `Scegli tu ${nome}: «bloccata», senza chiamare il motore`, p.stato === 'bloccata' && !run.chiamate.length && Array.isArray(p.lista) && !p.lista.length,
      `stato ${breve(p.stato)}, chiamate ${nomi(run.chiamate)} — «Tutte» mette prima gli errori, e quindi legge le risposte (§4.3)`);
  }

  // Inizia: la stessa lista, una volta, con il modo 'scegli'; o niente.
  const p = prep['Scegli tu, base, un tema, Mai viste, 20'];
  if (p && p.lista && p.lista.length) {
    const avvii = [];
    const run = esegui(avviaScelta, p, fonte(), (...a) => avvii.push(a));
    if (riuscita(g, 'Inizia i quiz', run)) {
      const [lista, modo] = avvii[0] || [];
      check(g, 'Inizia i quiz: avvia una volta la lista annunciata', avvii.length === 1 && stessa(lista, p.lista) && run.esito && run.esito.avviata === true,
        `${avvii.length} avvii, lista ${breve(ids(lista))}`);
      check(g, 'Inizia i quiz: le righe portano mode «scegli» (§7.4)', modo === 'scegli', `modo ${breve(modo)}`);
    }
    // Una risposta in un altro tema non cambia «Mai viste» in Meteorologia.
    const altrove = JSON.parse(JSON.stringify(PROG));
    const fuori = base.find((x) => x.t === T2 && !PROG[x.id]);
    REALE.applica(altrove, fuori.id, true, 9000, OGGI, ts(OGGI, '09:00'));
    const avvii2 = [];
    const run2 = esegui(avviaScelta, p, fonte({ prog: congela(altrove) }), (...a) => avvii2.push(a));
    if (riuscita(g, 'Inizia dopo una risposta in un altro tema', run2)) {
      check(g, 'Inizia dopo una risposta in un altro tema: la lista e\' la stessa, e parte', avvii2.length === 1 && run2.esito && run2.esito.avviata === true,
        `${avvii2.length} avvii, ${breve(run2.esito)}`);
    }
    // Una risposta alla prima domanda della lista: non e' piu' «mai vista».
    const dopo = JSON.parse(JSON.stringify(PROG));
    REALE.applica(dopo, p.lista[0].id, true, 9000, OGGI, ts(OGGI, '09:00'));
    const avvii3 = [];
    const run3 = esegui(avviaScelta, p, fonte({ prog: congela(dopo) }), (...a) => avvii3.push(a));
    if (riuscita(g, 'Inizia dopo una risposta alla prima domanda', run3)) {
      check(g, 'Inizia dopo una risposta alla prima domanda: non avvia niente e dice «cambiata»', !avvii3.length && run3.esito
        && run3.esito.avviata === false && run3.esito.stato === 'cambiata',
        `${avvii3.length} avvii, ${breve(run3.esito)}`);
    }
    const avvii4 = [];
    const run4 = esegui(avviaScelta, p, fonte({ lettura: 'incompleta', prog: congela({}) }), (...a) => avvii4.push(a));
    if (riuscita(g, 'Inizia con la lettura incompleta', run4)) {
      check(g, 'Inizia i quiz con la lettura incompleta: non avvia niente', !avvii4.length && run4.esito && run4.esito.avviata === false,
        `${avvii4.length} avvii, ${breve(run4.esito)}`);
    }
  }

  // L'origine: il titolo «da Statistiche» resta finche' il filtro e' quello della riga (§4.4).
  const origine = { da: 'statistiche', filtro: { kind: 'base', temi: [T1], voci: [], cosa: 'rifare' } };
  const conO = esegui(preparaScelta, congela({ kind: 'base', temi: [T1], voci: [], cosa: 'rifare', soloFigura: false, n: 0, origine }), fonte());
  const cambiata = esegui(preparaScelta, congela({ kind: 'base', temi: [T1, T2], voci: [], cosa: 'rifare', soloFigura: false, n: 0, origine }), fonte());
  if (riuscita(g, 'Scegli tu da Statistiche', conO) && riuscita(g, 'Scegli tu da Statistiche con un tema in piu\'', cambiata)) {
    check(g, 'Scegli tu da Statistiche tiene l\'origine con il filtro della riga, e la perde appena il filtro cambia',
      conO.esito && conO.esito.origine && conO.esito.origine.da === 'statistiche' && cambiata.esito && cambiata.esito.origine == null,
      `origine ${breve(conO.esito && conO.esito.origine)} poi ${breve(cambiata.esito && cambiata.esito.origine)} — «Scegli tu · da Statistiche» diventa «Scegli tu» (§4.4)`);
  }
}

// --- 3. i due conti del §7.2, misurati sulla banca vera ---------------------------

function conti(preparaScelta) {
  const g = 'conti';
  const aggregati = [];
  for (const t of [...new Set(base.map((x) => x.t))]) aggregati.push(['il tema ' + t, { kind: 'base', temi: [t], voci: [] }]);
  for (const [k, lista] of [['base', base], ['vela', vela]]) {
    for (const v of [...new Set(lista.map((x) => x.v))]) {
      const tema = lista.find((x) => x.v === v).t;
      aggregati.push([`la voce «${v}» (${k})`, { kind: k, temi: k === 'vela' ? [] : [tema], voci: [v] }]);
    }
  }
  const coppie = [['mai', 'mai_visto'], ['rifare', 'debole'], ['confermare', 'incerto']];
  let diversi = 0;
  for (const [nome, dove] of aggregati) {
    const run = esegui(preparaScelta, congela({ ...dove, cosa: 'tutte', soloFigura: false, n: 0 }), fonte());
    if (!riuscita(g, 'Scegli tu su ' + nome, run)) continue;
    const c = (run.esito && run.esito.conteggi) || {};
    const s = REALE.contaStati(items, PROG, { kind: dove.kind, temi: dove.kind === 'vela' ? undefined : dove.temi, voci: dove.voci });
    const male = coppie.filter(([a, b]) => c[a] !== s[b]);
    if (male.length) diversi++;
    check(g, `«Mai viste», «Da rifare» e «Da confermare» di Scegli tu su ${nome} coincidono con contaStati()`, !male.length,
      male.map(([a, b]) => `${a} ${c[a]} contro ${b} ${s[b]}`).join('; '));
  }
  check(g, 'il banco: ha misurato ogni tema e ogni voce della banca vera', aggregati.length === 8 + new Set(items.map((x) => x.k + x.v)).size,
    `${aggregati.length} aggregati`);
  // Scegli tu da «Rifai» contro `rifai` di quadro(), riga per riga, base e vela.
  for (const k of ['base', 'vela']) {
    const q = REALE.quadro(items, PROG, OGGI, k, null);
    const righe = k === 'base' ? q.righe.flatMap((r) => [r, ...r.voci]) : q.righe;
    for (const r of righe) {
      const f = r.filtro;
      const conf = { kind: k, temi: f.tema && k === 'base' ? [f.tema] : [], voci: f.voce ? [f.voce] : [], cosa: 'rifare', soloFigura: false, n: 0 };
      const run = esegui(preparaScelta, congela(conf), fonte());
      const nome = `Scegli tu da «Rifai ${r.daRifare} errori» su «${r.nome}» (${k})`;
      if (!riuscita(g, nome, run)) continue;
      const attesa = REALE.coda(items, PROG, OGGI, r.rifai);
      check(g, `${nome}: la lista e il numero di rifai di quadro()`, stessa(run.esito.lista, attesa) && run.esito.disponibili === r.daRifare,
        `${Array.isArray(run.esito.lista) ? run.esito.lista.length : '—'} quesiti, disponibili ${run.esito.disponibili}, `
          + `quadro ${r.daRifare}, rifai ${attesa.length} — R-MAPPA-15 spostato in Scegli tu (§7.2)`);
    }
  }
}

// --- la pagina -------------------------------------------------------------------

const pagina = JSON.parse(readFileSync(0, 'utf8')).pagina;
const script = scriptModulo(pagina);
const tutte = funzioni(script);
const G = 'porte';
check(G, 'la pagina ha uno script', script.length > 0, 'nessun <script type="module">');
const lista = (nome) => {
  const m = script.match(new RegExp('const ' + nome + ' = \\[([^\\]]*)\\];'));
  return m ? [...m[1].matchAll(/'([a-z]+)'/g)].map((x) => x[1]) : null;
};
check(G, 'la pagina dichiara PORTE = [\'allenati\', \'scegli\']', JSON.stringify(lista('PORTE')) === JSON.stringify(PORTE),
  'PORTE dichiara ' + breve(lista('PORTE')) + ' — sostituisce MODI (§7.2): le due porte, e nient\'altro');
check(G, 'la pagina dichiara COSE, le cinque scelte di «Che cosa»', JSON.stringify(lista('COSE')) === JSON.stringify(COSE),
  'COSE dichiara ' + breve(lista('COSE')) + ' — «Tutte», «Mai viste», «Da rifare», «Da confermare», «Segnate» (§4.3)');
for (const porta of PORTE) {
  check(G, `la porta «${porta}» ha un ingresso nella pagina`, pagina.includes(`data-porta="${porta}"`),
    `nessun elemento con data-porta="${porta}" (§4.1)`);
}
for (const f of RACCORDO) {
  check(G, 'la pagina dichiara ' + f + '()', !!tutte[f],
    'le due porte passano da quattro raccordi: il contratto e\' nel §7.2 di docs/porte-progetto.md. Una pagina «porte» '
      + 'senza i raccordi e\' lo stato di main fra B-5a e B-5b, e B-5a lo dichiara («Lo chiude B-5b»)');
}
if (RACCORDO.every((f) => tutte[f])) {
  const sel = {};
  try {
    for (const f of RACCORDO) sel[f] = new Function('E', '"use strict";\n' + conTutto(script, tutte, f) + '\nreturn ' + f + ';')(E);
  } catch (e) {
    check(G, 'i raccordi si leggono', false, e.message);
  }
  if (RACCORDO.every((f) => sel[f])) {
    porteAllenati(sel);
    porteScelta(sel);
    conti(sel.preparaScelta);
  }
  // E.allenati si chiede solo dentro i raccordi: fuori sarebbe una seconda fonte per la stessa lista.
  const dentro = new Set(RACCORDO.flatMap((f) => [...dipendenze(tutte, f)]));
  let resto = script;
  for (const f of dentro) resto = resto.replace(tutte[f], '');
  check('raccordo', 'E.allenati() si chiede solo dentro i raccordi delle due porte', !/\bE\.allenati\s*\(/.test(codice(resto)),
    'fuori dai raccordi: E.allenati — una seconda fonte per la lista dell\'Allenamento consigliato');
}

process.stdout.write(JSON.stringify(verifiche));
