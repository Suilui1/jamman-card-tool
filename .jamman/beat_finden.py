"""Tempo, Schlag und Eins aus einer WAV-Datei — reines Python (ohne numpy).

Gemessen 7.12.2026 an 6 synthetischen Stücken und 19 Pedal-Loops.
Tempo: Autokorrelation des Spektralflusses, Kandidat auch der eingetragene
Wert, Auswahl mit Tempo-Vorwissen und Schlag-Trefferquote; bei Loops
zusätzlich Abgleich mit der Länge (ganze Takte).
Eins: Bass-Anschlag je Schlag; bei kurzen Loops gilt der Loop-Anfang als
Eins (das Pedal nimmt mit Zählzeit auf), bei langen Aufnahmen entscheidet
die Messung, mit Zuversichtswert.
"""
import array, math, wave

def lies(pfad, max_sekunden=90.0, von=0.0):
    with wave.open(pfad, "rb") as w:
        rate = w.getframerate(); kanaele = w.getnchannels()
        breite = w.getsampwidth(); gesamt = w.getnframes()
        if breite != 2:
            raise ValueError("nur 16-Bit-WAV (%d Bit)" % (breite * 8))
        anfang = max(0, min(gesamt, int(rate * max(0.0, von))))
        w.setpos(anfang)
        anzahl = min(gesamt - anfang, int(rate * max_sekunden))
        roh = w.readframes(anzahl)
    daten = array.array("h"); daten.frombytes(roh)
    q = max(1, round(rate / 8000.0)); rate_neu = rate / q
    werte = []
    if kanaele >= 2:
        links = daten[0::kanaele]; rechts = daten[1::kanaele]
        for i in range(0, len(links) - q + 1, q):
            werte.append((sum(links[i:i + q]) + sum(rechts[i:i + q])) / (2.0 * q))
    else:
        for i in range(0, len(daten) - q + 1, q):
            werte.append(sum(daten[i:i + q]) / float(q))
    return werte, rate_neu, gesamt / float(rate)

def _fft(a):
    n = len(a); j = 0
    for i in range(1, n):
        bit = n >> 1
        while j & bit:
            j ^= bit; bit >>= 1
        j |= bit
        if i < j: a[i], a[j] = a[j], a[i]
    ln = 2
    while ln <= n:
        winkel = -2.0 * math.pi / ln
        wl = complex(math.cos(winkel), math.sin(winkel)); halb = ln >> 1
        for i in range(0, n, ln):
            w = 1.0 + 0j
            for k in range(i, i + halb):
                u = a[k]; v = a[k + halb] * w
                a[k] = u + v; a[k + halb] = u - v; w *= wl
        ln <<= 1

def _mittel_ab(werte, k):
    n = len(werte); halb = max(1, k // 2); pr = [0.0]
    for v in werte: pr.append(pr[-1] + v)
    out = []
    for i in range(n):
        a = max(0, i - halb); b = min(n, i + halb + 1)
        m = (pr[b] - pr[a]) / (b - a)
        out.append(max(0.0, werte[i] - m))
    m = max(out) or 1.0
    return [v / m for v in out]

def huellen(werte, rate, win=512, hop=128, nbands=16, fmax=1000.0):
    """Rückgabe: (onset_voll, onset_tief, bass, bass_on, fps)."""
    werte = [0.0] * (win // 2) + werte      # Anschlag bei 0 in die Fenstermitte
    hann = [0.5 - 0.5 * math.cos(2 * math.pi * i / (win - 1)) for i in range(win)]
    n = len(werte); nf = 1 + max(0, (n - win)) // hop; nbin = win // 2 + 1
    kanten = []
    for b in range(nbands + 1):
        f = 40.0 * (fmax / 40.0) ** (b / float(nbands))
        kanten.append(round(f * win / float(rate)))
    kanten = [min(nbin - 1, max(1, k)) for k in kanten]
    for i in range(1, len(kanten)):
        kanten[i] = max(kanten[i], kanten[i - 1] + 1)
    kanten = [min(nbin - 1, k) for k in kanten]
    bass_bis = max(2, int(200.0 * win / rate))
    # Tonhöhenklassen für die Taktart-Schätzung (7.12.2026)
    pc_von_bin = []
    for i in range(nbin):
        f = i * rate / float(win)
        pc_von_bin.append(
            round(69 + 12 * math.log2(f / 440.0)) % 12
            if 40.0 <= f <= 2000.0 else -1)
    vorher = None; band_vorher = None
    voll = []; tief = []; bass = []; chroma = []
    for f in range(nf):
        off = f * hop
        a = [complex(werte[off + i] * hann[i], 0.0) for i in range(win)]
        _fft(a)
        mag = [0.0] * nbin
        ch = [0.0] * 12
        for i in range(nbin):
            b = abs(a[i])
            mag[i] = math.log1p(b)
            pc = pc_von_bin[i]
            if pc >= 0:
                ch[pc] += b
        chroma.append(ch)
        band = []
        for b in range(nbands):
            a0, z0 = kanten[b], kanten[b + 1]
            band.append(sum(mag[a0:z0]) if z0 > a0 else 0.0)
        if vorher is None:
            voll.append(sum(mag[1:])); tief.append(sum(band))
        else:
            voll.append(sum(max(0.0, mag[i] - vorher[i]) for i in range(1, nbin)))
            tief.append(sum(max(0.0, band[b] - band_vorher[b]) for b in range(nbands)))
        vorher = mag; band_vorher = band
        bass.append(sum(mag[1:bass_bis]))
    k = max(1, int(0.5 * rate / hop))
    ons_voll = _mittel_ab(voll, k); ons_tief = _mittel_ab(tief, k)
    bass_on = [bass[0]] + [max(0.0, bass[i] - bass[i - 1]) for i in range(1, len(bass))]
    return ons_voll, ons_tief, bass, bass_on, rate / hop, chroma

def _acf(onset, fps, lo=35.0, hi=260.0):
    n = len(onset); m = sum(onset) / n; x = [v - m for v in onset]
    norm = sum(v * v for v in x) / n or 1e-12
    l0 = max(2, int(fps * 60.0 / hi)); l1 = min(n - 2, int(fps * 60.0 / lo))
    ac = {}
    for lag in range(l0, l1 + 1):
        s = 0.0
        for i in range(n - lag):
            s += x[i] * x[i + lag]
        ac[lag] = s / (n - lag) / norm
    return ac, l0, l1

def acf_kandidaten(onset, fps, lo=40.0, hi=240.0, anzahl=8):
    ac, l0, l1 = _acf(onset, fps, lo, hi); sp = []
    for lag in range(l0 + 1, l1):
        if ac[lag] > ac[lag - 1] and ac[lag] >= ac[lag + 1]:
            y0, y1, y2 = ac[lag - 1], ac[lag], ac[lag + 1]
            nen = y0 - 2 * y1 + y2
            d = 0.5 * (y0 - y2) / nen if abs(nen) > 1e-12 else 0.0
            sp.append((60.0 * fps / (lag + d), y1))
    sp.sort(key=lambda t: -t[1])
    return sp[:anzahl]

def intervall_kandidaten(onset, fps, lo=40.0, hi=240.0, anzahl=6):
    """Tempokandidaten aus den ABSTÄNDEN der Anschläge (7.12.2026).

    Die Autokorrelation ist bei schwankendem Material empfindlich; die Abstände
    zwischen den stärksten Anschlägen sind robuster. Die Intervalle werden auf
    40–240 BPM gefaltet (Oktaven) und nach Häufigkeit sortiert.
    """
    if not onset or len(onset) < 32 or fps <= 0:
        return []
    schwelle = sorted(onset)[int(len(onset) * 0.85)]
    stark = [i / fps for i, v in enumerate(onset) if v >= schwelle]
    if len(stark) < 8:
        return []
    ab = [b - a for a, b in zip(stark, stark[1:]) if 0.05 < b - a < 2.0]
    if not ab:
        return []
    zaehler = {}
    for d in ab:
        bpm = 60.0 / d
        while bpm < lo:
            bpm *= 2.0
        while bpm > hi:
            bpm /= 2.0
        k = round(bpm)
        zaehler[k] = zaehler.get(k, 0) + 1
    gruppen = []
    for k in sorted(zaehler):
        if gruppen and k - gruppen[-1][0][-1] <= 2:
            gruppen[-1][0].append(k)
            gruppen[-1][1] += zaehler[k]
        else:
            gruppen.append([[k], zaehler[k]])   # Liste, nicht Tupel (wird fortgeschrieben)
    gesamt = sum(zaehler.values()) or 1
    ergebnis = []
    for ks, h in gruppen:
        summe = sum(zaehler[k] for k in ks)
        gewichtet = sum(k * zaehler[k] for k in ks) / max(1, summe)
        ergebnis.append((gewichtet, h / gesamt))
    ergebnis.sort(key=lambda t: -t[1])
    return ergebnis[:anzahl]


def acf_wert(onset, fps, bpm):
    ac, _, _ = _acf(onset, fps)
    lag = fps * 60.0 / bpm; a = math.floor(lag); f = lag - a
    return ac.get(a, 0.0) * (1 - f) + ac.get(a + 1, 0.0) * f

def schlage(onset, fps, bpm, tight=20.0):
    p = 60.0 / bpm * fps; n = len(onset)
    lo = max(1, round(p * 0.55)); hi = max(lo + 1, round(p * 1.8))
    score = list(onset); back = [-1] * n
    for i in range(n):
        best = 0.0; bj = -1
        for j in range(max(0, i - hi), i - lo + 1):
            r = (i - j) / p
            v = score[j] - tight * math.log(r) ** 2
            if v > best:
                best = v; bj = j
        score[i] = onset[i] + best; back[i] = bj
    i = max(range(n), key=lambda k: score[k]); tr = []
    while i >= 0:
        tr.append(i); i = back[i]
    tr.reverse(); period = 60.0 / bpm; z = [t / fps for t in tr]
    while z and z[0] - period > 0:
        z.insert(0, z[0] - period)
    if z and z[0] > 0:
        z.insert(0, z[0] - period)
    return z

def treffer(onset, fps, zeiten):
    if not zeiten:
        return 0.0, 0.0
    w = []
    for t in zeiten:
        i = round(t * fps); s = onset[max(0, i - 2):i + 3]
        w.append(max(s) if s else 0.0)
    return sum(w) / len(w), sum(1 for v in w if v > 0.25) / len(w)

def _prior(bpm, hinweis):
    if hinweis:
        return math.exp(-0.5 * (math.log2(bpm / float(hinweis)) / 0.30) ** 2)
    return math.exp(-0.5 * (math.log2(bpm / 120.0) / 1.0) ** 2)

def tempo_aus_laenge(dauer, bpm, takt, toleranz=0.15, abweichung=0.04):
    """Tempo aus der Länge, wenn sie auf ganze Takte fällt (Pedal-Loop)."""
    if not dauer or dauer <= 0 or not bpm or bpm <= 0:
        return None
    roh = dauer * bpm / (60.0 * takt)
    takte = round(roh)
    if takte < 1 or abs(roh - takte) > toleranz:
        return None
    neu = takte * takt * 60.0 / dauer
    if abs(neu / bpm - 1.0) > abweichung:
        return None
    return neu

def taktphase(onset_tief, bass_on, fps, zeiten, takt):
    if len(zeiten) < takt:
        return 0, 0.0, []
    w = max(1, int(0.06 * fps)); wb = []; wo = []
    for t in zeiten:
        i = max(0, round(t * fps))
        s1 = bass_on[max(0, i - w):i + w + 1]
        s2 = onset_tief[max(0, i - 2):i + 3]
        wb.append(max(s1) if s1 else 0.0); wo.append(max(s2) if s2 else 0.0)
    mb = max(wb) or 1.0; mo = max(wo) or 1.0
    sc = []
    for p in range(takt):
        i1 = list(range(p, len(wb), takt)); i2 = list(range(p, len(wo), takt))
        sc.append(0.7 * (sum(wb[i] for i in i1) / max(1, len(i1)) / mb)
                  + 0.3 * (sum(wo[i] for i in i2) / max(1, len(i2)) / mo))
    p = max(range(takt), key=lambda i: sc[i]); rest = sorted(sc, reverse=True)
    zu = (rest[0] - rest[1]) / (rest[0] + 1e-9) if len(rest) > 1 else 0.0
    return p, zu, sc

def laengen_bonus(dauer, bpm, takt, toleranz=0.10, abweichung=0.04):
    """Belohnung, wenn Dauer × BPM auf ganze Takte fällt (Pedal-Loop).

    Rückgabe: (Faktor, genaueres Tempo oder None). Anlaß 7.12.2026:
    Patch18 stand auf 120, die Länge 12,5 s fällt bei 154,1 BPM auf 8,03
    Takte (also 153,6) — ohne diesen Bonus gewann ein Kandidat mit 5,36
    Takten.
    """
    if not dauer or dauer <= 0 or not bpm or bpm <= 0:
        return 1.0, None
    roh = dauer * bpm / (60.0 * takt)
    takte = round(roh)
    if takte < 1 or abs(roh - takte) > toleranz:
        return 1.0, None
    neu = takte * takt * 60.0 / dauer
    if abs(neu / bpm - 1.0) > abweichung:
        return 1.0, None
    return 2.0, neu

def takt_vorschlag(chroma, fps, zeiten, kandidaten=(3, 4, 5, 7)):
    """Taktart aus der Harmonik schätzen: bei welchem Abstand wiederholt sie sich?

    Rückgabe (Takt, Zuversicht) oder (None, 0). 7.12.2026 an Wildflower
    gemessen: 7 Schläge 0,951, 4 Schläge 0,938 — der Abstand ist klein,
    deshalb nur ein Vorschlag.
    """
    # Erst ab 32 Schlägen ist die Wiederholung überhaupt beobachtbar;
    # kürzere Loops liefern nur Zufall (7.12.2026 an Patch14 gesehen).
    # Früher: unter 32 Schlägen gar kein Vorschlag. Julius (8.12.2026):
    # »auch wenn vielleicht ungenau will ich es sehen« — deshalb liefern wir
    # ab zwei Kandidatenlängen einen Vorschlag, aber mit kleinere Zuversicht.
    if len(zeiten) < 2 * min(kandidaten):
        return None, 0.0
    C = []
    for t in zeiten:
        i = round(t * fps)
        if i < 0:
            C.append([0.0] * 12)
            continue
        stueck = chroma[max(0, i - 2):i + 3]
        if not stueck:
            C.append([0.0] * 12)
            continue
        m = [sum(s[k] for s in stueck) / len(stueck) for k in range(12)]
        n = math.sqrt(sum(v * v for v in m)) or 1.0
        C.append([v / n for v in m])

    def aehnlich(lag):
        s = 0.0; c = 0
        for i in range(len(C) - lag):
            s += sum(C[i][k] * C[i + lag][k] for k in range(12))
            c += 1
        return s / c if c else 0.0

    werte = []
    doppelt = {}
    for m in kandidaten:
        if len(C) < m:
            continue
        v = aehnlich(m)
        v2 = aehnlich(2 * m) if len(C) >= 2 * m else None
        doppelt[m] = v2
        if v2 is not None:
            v = 0.5 * v + 0.5 * v2
        werte.append((m, v))
    if not werte:
        return None, 0.0
    maxv = max(v for _, v in werte)
    # Kleinster Takt nahe am Maximum (3/4 statt 6/8, 4/4 statt 8/8)
    best = None
    for m, v in sorted(werte):
        if v >= maxv - 0.003:
            best = (m, v)
            break
    if best is None:
        best = max(werte, key=lambda x: x[1])
    m0 = best[0]
    # GRUPPIERUNG (8.12.2026): 3/4 gegen 6/8 und 4/4 gegen 8/8.
    # Ist der doppelte Abstand deutlich ähnlicher als der einfache, wiederholt
    # sich das Muster erst nach zwei Gruppen — dann ist 6 bzw. 8 der Takt.
    # Anlaß: Peace Punchy 6/8 bekam »3«, obwohl die zwei Dreiergruppen
    # verschieden sind.
    try:
        _v2 = doppelt.get(m0)
        if _v2 is not None and 2 * m0 <= 12:
            _v1 = dict((m, v) for m, v in werte).get(m0, 0.0)
            if _v2 - _v1 > 0.02:
                m0 = 2 * m0
                best = (m0, _v2)
    except Exception:
        pass
    # Zuversicht: Abstand zum besten Kandidaten, der kein Vielfaches/Teiler ist
    rest = [v for m, v in werte
            if m % m0 != 0 and m0 % m != 0]
    zu = best[1] - max(rest) if rest else 0.0
    # Wenig Material → wenig Zuversicht (nie mehr ganz schweigen).
    zu = zu * min(1.0, len(zeiten) / 32.0)
    return m0, zu

def finde(pfad, bpm_hinweis=None, takt=4, max_sekunden=90.0,
          gesamt_dauer=None, ist_loop=None):
    werte, rate, dauer_datei = lies(pfad, max_sekunden)
    if not werte or max(abs(v) for v in werte) < 1:
        return {"stille": True}
    ov, ot, _bass, bon, fps, chroma = huellen(werte, rate)
    if not ov:
        return {"stille": True}
    dauer = gesamt_dauer or dauer_datei
    # Bei kurzen Loops: Länge auf ganze Takte prüfen (Pedal nimmt so auf)
    if ist_loop is None:
        ist_loop = dauer <= 60.0
    # DER EINGETRAGENE WERT IST EIN KANDIDAT, KEIN GESETZ (7.12.2026, Julius:
    # »ziehe die testreihe durch«): Bisher zählte er nur bei kurzen Loops; bei
    # langen Aufnahmen wurde er ignoriert — Patch08 lief dann auf 188 statt 120.
    # Jetzt ist er immer im Rennen, aber nur MIT Gewicht; ist er falsch
    # (Wildflower stand auf 90, richtig 160), kann die Messung ihn überstimmen.
    hinweis = bpm_hinweis if bpm_hinweis else None
    # JEDER KANDIDAT MIT GEWICHT (7.12.2026, Julius: »mögliche variablen in finden
    # integrieren«): Die ACF bleibt die Hauptquelle (1,0); die Anschlagsabstände
    # ergänzen sie (0,5) und sollen sie nicht überstimmen — sonst gewann 144
    # gegen 180 (gemessen an Patch03).
    kand = [(bpm, ac, 1.0) for bpm, ac in acf_kandidaten(ov, fps)]
    kand += [(bpm, ac, 0.5) for bpm, ac in intervall_kandidaten(ov, fps)]
    if hinweis:
        # Der eingetragene Wert ist VORWISSEN, nicht nur ein Kandidat (7.12.2026):
        # Mit dem schwachen ACF-Wert bei dieser Periode verlor er gegen
        # Nachbarpeaks (Patch04: 134 statt 120). Er startet deshalb mit 0,6 —
        # hoch genug, um zu gewinnen, wenn die Messung ihn stützt; ein klar
        # stärkerer Messpeak (Wildflower: 160 statt 90) kann ihn weiter überstimmen.
        kand.append((float(hinweis), 0.6, 1.0))
    best = None
    for bpm, ac, gewicht in kand:
        if not (35.0 <= bpm <= 260.0):
            continue
        bonus, bpm_neu = laengen_bonus(dauer, bpm, takt) if ist_loop else (1.0, None)
        # TREFFER AUF DER VOLLEN HÜLLKURVE (7.12.2026, Julius: »mach dort weiter«):
        # treffer() las die TIEFE Hüllkurve; Snare/Hi-Hat liegen aber höher —
        # Patch01 kam damit auf 0,03 statt 0,25. Die vollen Onsets sind das
        # richtige Maß für »liegt der Schlag auf einem Anschlag«.
        z = schlage(ot, fps, bpm); m, hit = treffer(ov, fps, z)
        sc = (ac * gewicht + 0.01) * _prior(bpm, hinweis) * (0.5 + 0.5 * hit) * bonus
        if best is None or sc > best[0]:
            best = (sc, bpm, bpm_neu, ac, m, hit)
    if best is None:
        return {"stille": True}
    _, bpm, bpm_neu, ac, m, hit = best
    bpm_laenge = bpm_neu or tempo_aus_laenge(dauer, bpm, takt)
    if bpm_laenge:
        bpm = bpm_laenge
    elif ist_loop and bpm_hinweis:
        bpm_hinweis_laenge = tempo_aus_laenge(dauer, float(bpm_hinweis), takt)
        if bpm_hinweis_laenge:
            bpm = bpm_hinweis_laenge
    # FEINSCHLIFF (7.12.2026, Julius: »mach 3 den feinschliff«): Weicht die
    # Messung nur WENIG vom eingetragenen Wert ab (< 5 %), gilt der eingetragene
    # Wert — er ist die Vorlage, und eine kleine Abweichung ist meist ein
    # Meßfehler (Patch22/25: 122,9 statt 120). Bei großer Abweichung bleibt die
    # Messung (Patch17: 137,6 gegen 120; Wildflower: 160 gegen 90).
    if bpm_hinweis:
        try:
            if abs(bpm / float(bpm_hinweis) - 1.0) < 0.05:
                bpm = float(bpm_hinweis)
        except (TypeError, ValueError, ZeroDivisionError):
            pass
    z = schlage(ot, fps, bpm)
    tv, tz = takt_vorschlag(chroma, fps, z)
    p, zu, sc = taktphase(ot, bon, fps, z, takt)
    period = 60.0 / bpm; period * takt
    # Kurzer Loop: Anfang ist die Eins (mit Zählzeit aufgenommen).
    # Der gemessene Schlag dient als Rückfallweg für lange Aufnahmen.
    if ist_loop:
        z0 = schlage(ot, fps, bpm)
        if z0:
            k = min(range(len(z0)), key=lambda i: abs(z0[i]))
            if abs(z0[k]) < period * 0.5:
                versch = z0[k] - round(z0[k] / period) * period
                z = [t - versch for t in z]
        p = 0
        db = 0.0
    else:
        db = 0.0
        for i, t in enumerate(z):
            if i % takt == p and t >= -0.05:
                db = t; break
        else:
            db = z[p] if p < len(z) else 0.0
    return {"stille": False, "bpm": bpm, "schlag": z, "eins": db,
            "phase": p, "takt": takt, "hit": hit, "onset": m, "acf": ac,
            "phase_zuversicht": zu, "phase_scores": sc, "dauer": dauer,
            "bpm_laenge": bpm_laenge, "loop": bool(ist_loop),
            "takt_vorschlag": tv, "takt_zuversicht": tz}



def feines_tempo(pfad, bpm, dauer=None, fenster=60.0, schritte=7):
    """Das Tempo an mehreren Stellen nachmessen und den Fehler ausgleichen.

    Anlaß 7.12.2026 (Julius: »der klick geht kontinuierlich out of time ab ca.
    5 Minuten«): Das grobe Tempo kommt aus der Autokorrelation und ist nur auf
    wenige Zehntel genau. Mißt man an mehreren Stellen, wie weit die Anschläge
    vom Raster entfernt liegen, wächst diese Abweichung LINEAR mit der Zeit —
    ihre Steigung ist der relative Tempofehler. Gemessen an Wildflower
    (7:49, gespeichert 159,95): +0,013 s am Anfang, −0,092 s nach sechs Minuten,
    also 160,0 BPM statt 159,95.

    Rückgabe: (bpm, steigung, anzahl) — unverändert, wenn zu wenig meßbar ist.
    """
    import os
    import statistics

    try:
        bpm = float(bpm)
    except (TypeError, ValueError):
        return bpm, 0.0, 0
    if bpm <= 0 or not os.path.exists(pfad):
        return bpm, 0.0, 0
    if dauer is None:
        _, _, dauer = lies(pfad, 1.0)
    dauer = float(dauer or 0)
    # FENSTER AN DIE LÄNGE ANPASSEN (7.12.2026, Julius: »feines tempo optimieren«):
    # Feste 60-s-Fenster verlangten 4 Minuten; Patch03 (2:31) blieb deshalb mit
    # 0 Messungen ungemessen. Jetzt höchstens ein Drittel der Dauer, mindestens 15 s.
    if dauer < 30.0:
        return bpm, 0.0, 0
    fenster = max(15.0, min(float(fenster), dauer / 3.0))
    if dauer < 2 * fenster:
        return bpm, 0.0, 0
    period = 60.0 / bpm

    def phase_am(start, periode):
        """(Zeitpunkt, Abweichung vom Raster) — nur bei gleichmäßigem Puls."""
        werte, rate, _ = lies(pfad, fenster, von=start)
        if not werte:
            return None
        ov, ot, _bass, _bon, _fps, _chroma = huellen(werte, rate)
        if len(ot) < 20:
            return None
        schwelle = sorted(ov)[int(len(ov) * 0.85)]
        # ZEIT, NICHT STÄRKE (7.12.2026, beim Optimieren gefunden): Hier stand
        # »zip(ot, ov)« — dadurch war t die Onset-STÄRKE, und die Feinmessung
        # rechnete Stärken (0..1) als Sekunden. Die Zeiten sind Frame/fps.
        stark = [i / _fps for i, v in enumerate(ov) if v >= schwelle]
        if len(stark) < 20:
            return None
        abw = [((start + t) - round((start + t) / periode) * periode)
               for t in stark]
        # DRIFT HERAUSRECHNEN (7.12.2026, Julius: »feines tempo optimieren«):
        # Ist das Tempo leicht falsch, wächst die Abweichung im Fenster LINEAR.
        # pstdev hielt das für Streuung und verwarf ALLE Fenster (Patch03: 0,05 s
        # bei 180 BPM, Grenze 0,027 s). Geprüft wird jetzt die Streuung um die
        # Gerade — Fills und Ausklang bleiben draußen, echte Drift zählt als Signal.
        _zeiten = [start + t for t in stark]
        _n = len(abw)
        _mz = sum(_zeiten) / _n
        _ma = sum(abw) / _n
        _nen = sum((z - _mz) ** 2 for z in _zeiten)
        _steig = (sum((z - _mz) * (a - _ma) for z, a in zip(_zeiten, abw))
                  / _nen) if _nen else 0.0
        _rest = [a - (_ma + _steig * (z - _mz))
                 for z, a in zip(_zeiten, abw)]
        # Die Streuung wird MITGEGEBEN statt als harte Grenze verworfen
        # (7.12.2026): Bei Drums streuen Snare/Hi-Hat um 0,04 s — mit der alten
        # 8-%-Grenze fiel JEDES Fenster weg (Patch03: 0 Messungen). Die Auswahl
        # der saubersten Fenster macht der Aufrufer.
        return (start + statistics.median(ot), statistics.median(abw),
                statistics.pstdev(_rest))

    periode = period
    punkte = []
    for i in range(schritte):
        anteil = 0.12 + 0.66 * i / max(1, schritte - 1)
        start = min(dauer - fenster - 0.5, dauer * anteil)
        if start < 0:
            continue
        treffer_punkt = phase_am(start, periode)
        if treffer_punkt is not None:
            punkte.append(treffer_punkt)
    if len(punkte) < 3:
        return bpm, 0.0, 0
    # Die saubersten Fenster nehmen (7.12.2026): Die Streuung der Anschläge um
    # die Gerade unterscheidet ein ruhiges Fenster von einem Fill.
    punkte.sort(key=lambda q: q[2])
    punkte = punkte[:max(3, (len(punkte) + 1) // 2)]
    punkte.sort(key=lambda q: q[0])
    xs = [q[0] for q in punkte]
    ys = [q[1] for q in punkte]
    mx = sum(xs) / len(xs)
    my = sum(ys) / len(ys)
    nenner = sum((x - mx) ** 2 for x in xs)
    if nenner <= 0:
        return bpm, 0.0, 0
    steigung = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / nenner
    genau = period * (1.0 + steigung)
    if not (0.9 * period <= genau <= 1.1 * period):
        return bpm, 0.0, 0
    return 60.0 / genau, steigung, len(punkte)

# ---------------------------------------------------------------- Prüfstand
def _bericht(pfad, bpm=None, takt=4, sekunden=90.0):
    e = finde(pfad, bpm, takt, sekunden)
    if e.get("stille"):
        return "still (keine verwertbaren Anschläge)"
    zeilen = [
        "Datei:        %s" % pfad,
        "Dauer:        %.3f s" % e["dauer"],
        "Tempo:        %.2f BPM%s" % (
            e["bpm"], "" if not bpm else " (eingetragen %.2f)" % float(bpm)),
        "Eins:         %.3f s" % e["eins"],
        "Takt:         %d Schläge, Phase %d" % (e["takt"], e["phase"] + 1),
        "Vorschlag:    %s" % (
            "%d Schläge" % e["takt_vorschlag"]
            if e.get("takt_vorschlag") else "keiner"),
        "Schläge:      %d" % len(e["schlag"]),
        "Treffer:      %.0f %%" % (100.0 * e["hit"]),
        "Zuversicht:   %.2f" % e["phase_zuversicht"],
        "Längenabgleich: %s" % (
            "%.2f BPM" % e["bpm_laenge"] if e["bpm_laenge"] else "keiner"),
        "Behandlung:   %s" % ("kurzer Loop (Anfang = Eins)" if e["loop"]
                              else "lange Aufnahme (Eins gemessen)"),
    ]
    return "\n".join(zeilen)

if __name__ == "__main__":
    import argparse, json
    ap = argparse.ArgumentParser(
        description="Tempo, Schlag und Eins aus einer WAV-Datei schätzen.")
    ap.add_argument("--wav", required=True, help="Pfad zur WAV-Datei")
    ap.add_argument("--bpm", type=float, default=None,
                    help="eingetragenes Tempo als Hinweis")
    ap.add_argument("--takt", type=int, default=4, help="Schläge je Takt")
    ap.add_argument("--sekunden", type=float, default=90.0,
                    help="so viele Sekunden höchstens untersuchen")
    ap.add_argument("--json", action="store_true", help="Ergebnis als JSON")
    a = ap.parse_args()
    if a.json:
        e = finde(a.wav, a.bpm, a.takt, a.sekunden)
        print(json.dumps(e, ensure_ascii=False, indent=2, default=str))
    else:
        print(_bericht(a.wav, a.bpm, a.takt, a.sekunden))
