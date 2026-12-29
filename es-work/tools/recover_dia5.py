#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
recover.py — Recupera las lineas ES del Dia 5 (Never7 PSP) desde las escenas
extraidas de mac_dia5.afs (EXTR/<CAP>_es.txt), validando cada lineas con el
preproc oficial (prepareTlLines) antes de escribirla.

Metodo por bloque:
  1. entrada i de la escena ES  <->  bloque i del .txt  (1:1 verificado)
  2. se decodifica la escena con r11_bytes_to_str(..., 'es')
  3. se invierte la transformacion del preproc (meta JP/EN, prefijo de hablante,
     corchetes, limpieza de comillas, %N de es_wrap)
  4. se reconstruye la linea ES y se re-ejecuta prepareTlLines:
       Tier A: bytes identicos a la escena
       Tier B: identico salvo la colocacion de %N (requiere es-glyph-widths)
  5. regla del validador: controls_of(es) == controls_of(en)

Uso (WSL, desde cualquier sitio):
  python3 es-work/tools/recover_dia5.py --dry     # analisis, no escribe nada
  python3 es-work/tools/recover_dia5.py --write   # escribe SOLO sobre 'ES PLACEHOLDER'
  python3 es-work/tools/recover_dia5.py --write --only C_IL1D5_7

Extracciones fuente: es-work/dia5_extr/{CAP}_es.txt y {CAP}_en.txt
(extraidas de tradux/es_parche/mac_dia5.afs con extract_scene_text_lenient;
ver ES_STATUS.md §0 novedades 2026-12-11). Historial: los 4.245 bloques del
Dia 5 se recuperaron el 2026-12-11 con --write (4.232 Tier A + 11 a mano + 2
solo-controles); volver a correrlo es inocuo (idempotente).
"""
import argparse
import contextlib
import io
import itertools
import os
import re
import sys

# ---------------- rutas (portable; corre en WSL) ----------------
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
PY_SRC = os.path.join(REPO, "py-src")
TXTD = os.path.join(REPO, "text", "chapters-psp-n7")
# extracciones de mac_dia5.afs incluidas en el repo (es-work/dia5_extr);
# se pueden regenerar con RECOVER_EXTR=<otro/dir>
EXTR = os.environ.get("RECOVER_EXTR") or os.path.join(REPO, "es-work", "dia5_extr")

if not os.path.isdir(PY_SRC):
    sys.exit("Ejecutar en WSL: no existe %s" % PY_SRC)

sys.path.insert(0, PY_SRC)
import r11
import r11.names as names
import translation_preproc as tp

names.init("n7")

CONTROL_RE = re.compile(r"%(?:TS[0-9]{3}|C[0-9A-Fa-f]{4}|[0-9]{3}|[A-Za-z])")
CJK_RE = re.compile(r"[\u3000-\u9fff\uff00-\uffef]")
CTRL_SET = {"K", "N", "O", "P", "V", "p", "s", "n", "S", "d", "TE", "FS",
            "LL", "LC", "LR", "FE", "XS", "XE", "W"}

PH_CN = "CN PLACEHOLDER"
PH_RU = "RU PLACEHOLDER"
PH_ES = "ES PLACEHOLDER"


def controls_of(line):
    return CONTROL_RE.findall(line)


def is_control_only(line):
    """Linea que solo contiene secuencias de control (puerto de validar_es.py)."""
    line = line.rstrip("\r")
    while line.startswith("%") and not line.startswith("%TS"):
        seq = line[1:3]
        if not seq.strip():
            return True
        if seq[0].isdigit():
            seq = line[1:4]
            if "d" in seq:
                seq = seq[:seq.index("d") + 1]
        elif seq in CTRL_SET:
            pass
        elif seq == "TS" or seq[0] == "C":
            seq = line[1:6]
        elif seq[0] == "T" or seq[0] == "X":
            seq = line[1:5]
        elif seq[0] in CTRL_SET:
            seq = seq[0]
        else:
            return False
        line = line[len(seq) + 1:]
    return line.strip() == ""


# ---------------- parseo ----------------

def parse_extr(path):
    """Formato del extractor: 3 lineas de cabecera + por entrada:
    '0x<toff>' / '<string>' / linea en blanco. Los strings son de una linea."""
    data = open(path, "rb").read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    if not lines or not lines[0].startswith(b"text area"):
        raise ValueError("%s: cabecera inesperada" % path)
    i = 3
    entries = []
    while i < len(lines):
        toff = lines[i]
        i += 1
        s = lines[i] if i < len(lines) else b""
        i += 1
        if i < len(lines) and lines[i] == b"":
            i += 1  # separador
        entries.append((toff, s))
    return entries


def load_chapter(path):
    raw = open(path, "rb").read()
    has_bom = raw.startswith(b"\xef\xbb\xbf")
    eol = b"\r\n" if b"\r\n" in raw else b"\n"
    text = raw.decode("utf-8-sig")
    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    trailing_nl = bool(lines) and lines[-1] == ""
    if trailing_nl:
        lines.pop()
    return {"raw": raw, "has_bom": has_bom, "eol": eol,
            "lines": lines, "trailing_nl": trailing_nl}


def render(ch):
    s = "\n".join(ch["lines"])
    if ch["trailing_nl"]:
        s += "\n"
    b = s.encode("utf-8")
    if ch["has_bom"]:
        b = b"\xef\xbb\xbf" + b
    if ch["eol"] == b"\r\n":
        b = b.replace(b"\n", b"\r\n")
    return b


def split_blocks(lines):
    """[(start, end)] de los grupos de lineas no vacias."""
    blocks = []
    start = None
    for i, ln in enumerate(lines):
        if ln.strip():
            if start is None:
                start = i
        else:
            if start is not None:
                blocks.append((start, i))
                start = None
    if start is not None:
        blocks.append((start, len(lines)))
    return blocks


def norm_loose(s):
    """Normalizacion laxa para comprobar alineacion EN .txt <-> escena EN."""
    s = s.replace("%N", " ")
    s = CONTROL_RE.sub("", s)
    for a, b in [("\u201c", '"'), ("\u201d", '"'), ("\u00ab", '"'), ("\u00bb", '"'),
                 ("\u2018", "'"), ("\u2019", "'"),
                 ("\u2015", "-"), ("\u2014", "-"), ("\u2013", "-"),
                 ("\u2026", "...")]:
        s = s.replace(a, b)
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def decode(b, lang):
    try:
        return r11.r11_bytes_to_str(b, lang)
    except Exception:
        return None


def classify_block(blk_lines, scene_en_str):
    """Devuelve dict(jp, en, cn, ru, es, ctl, flags) para un bloque."""
    d = {"jp": None, "en": None, "cn": None, "ru": None, "es": None,
         "ctl": False, "flags": []}
    # rapido: bloque canonico JP EN CN RU ES (o 4 lineas sin ES)
    if len(blk_lines) in (4, 5) and \
       blk_lines[2].strip() == PH_CN and blk_lines[3].strip() == PH_RU:
        d["jp"], d["en"], d["cn"], d["ru"] = blk_lines[0], blk_lines[1], blk_lines[2], blk_lines[3]
        if len(blk_lines) == 5:
            d["es"] = blk_lines[4]
        return d
    # lento: solo-controles o bloque barajado
    if len(blk_lines) == 1 and (CJK_RE.search(blk_lines[0]) is None):
        # podria ser solo-controles o un JP sin CJK
        if is_control_only(blk_lines[0]) or blk_lines[0].startswith("%"):
            d["ctl"] = True
            d["jp"] = blk_lines[0]
            return d
    rest = []
    for ln in blk_lines:
        s = ln.strip()
        if s == PH_CN:
            if d["cn"] is None: d["cn"] = ln
            else: d["flags"].append("dup-cn")
        elif s == PH_RU:
            if d["ru"] is None: d["ru"] = ln
            else: d["flags"].append("dup-ru")
        elif s == PH_ES:
            if d["es"] is None: d["es"] = ln
            else: d["flags"].append("dup-es")
        else:
            rest.append(ln)
    if not rest:
        d["ctl"] = True
        d["jp"] = blk_lines[0]
        return d

    def is_jp(l):
        return bool(CJK_RE.search(l)) or is_control_only(l)

    def match_en(l):
        if scene_en_str is None:
            return None
        n = norm_loose(l)
        return bool(n) and n in norm_loose(scene_en_str)

    jp_cand = [l for l in rest if is_jp(l)]
    lat_cand = [l for l in rest if not is_jp(l)]

    # decidir con la escena EN cuando la clasificacion es ambigua
    if len(rest) == 2:
        a, b = rest
        if len(jp_cand) == 1:
            d["jp"] = jp_cand[0]
            d["en"] = lat_cand[0]
        else:
            # ambos JP o ambos latinos: usa la escena EN
            if match_en(a) and not match_en(b):
                d["en"], d["jp"] = a, b
            elif match_en(b) and not match_en(a):
                d["en"], d["jp"] = b, a
            else:
                d["jp"], d["en"] = a, b  # por orden
                d["flags"].append("ambiguo")
    elif len(rest) == 3:
        # JP + EN + ES real (posiblemente barajado)
        if len(jp_cand) == 1:
            d["jp"] = jp_cand[0]
            lats = lat_cand
        else:
            # el JP se decide porque la escena EN no lo contiene
            if match_en(rest[0]) and not match_en(rest[1]):
                lats = [rest[1], rest[2]] if not match_en(rest[2]) else [rest[1], rest[2]]
                d["jp"] = rest[0]
            elif match_en(rest[1]):
                d["jp"] = rest[0] if not match_en(rest[0]) else rest[2]
                lats = [l for l in rest if l is not d["jp"]]
            else:
                d["jp"] = jp_cand[0] if jp_cand else rest[0]
                lats = [l for l in rest if l is not d["jp"]]
                d["flags"].append("ambiguo3")
        # de los dos latinos: EN = el que esta en la escena EN; el otro = ES real
        en_l = [l for l in lats if match_en(l)]
        if len(en_l) == 1:
            d["en"] = en_l[0]
            d["es"] = [l for l in lats if l is not en_l[0]][0]
        else:
            d["en"], d["es"] = lats[0], lats[1]
            d["flags"].append("es-real-ambiguo")
    else:
        d["jp"] = jp_cand[0] if jp_cand else rest[0]
        d["en"] = lat_cand[0] if lat_cand else None
        d["flags"].append("raro:%d" % len(rest))
    if d["jp"] is None and rest:
        d["jp"] = rest[0]
    return d


def canonical_lines(d, es_final):
    """Lineas canonicas [JP, EN, CN, RU, ES] (o [JP] si es solo-controles)."""
    if d["ctl"]:
        return [d["jp"]]
    out = [d["jp"], d["en"], d["cn"], d["ru"], es_final]
    return [x if x is not None else "" for x in out]


# ---------------- inversion de la transformacion ----------------

def conv_open(lbr):
    if not lbr:
        return ""
    if lbr in "\u300c\u300e":
        return "\u201c"
    if lbr == "\uff08":
        return "("
    return ""


def conv_close(tbr):
    if not tbr:
        return ""
    if tbr in "\u300d\u300f":
        return "\u201d"
    if tbr == "\uff09":
        return ")"
    return ""


def jp_context(jp_line):
    """Espejo de lo que el preproc hace con la linea JP."""
    jp0 = r11.clean_translation_enc_issues(jp_line)
    jp_a, jp_trail = r11.rm_trailing_control_sequence(jp0)
    jp_body, jp_lead = r11.rm_leading_control_sequence(jp_a)
    spk, lbr, tbr, tl_spk = names.detectJpSpeakerAndBrackets(jp_body, "es")
    if lbr == "\uff08" and not tbr and spk == "\u7a42\u9ce5":
        spk, lbr, tl_spk = "", "", ""
    if lbr == "\u300e" and spk == "\u5c11\u5e74" and jp_lead == "%LC":
        spk, lbr, tbr, tl_spk = "", "", "", ""
    return {"lead": jp_lead, "trail": jp_trail, "spk": tl_spk,
            "open": conv_open(lbr), "close": conv_close(tbr)}


def en_context(en_line):
    """Meta propia que la linea EN (y por regla del validador la ES) aporta."""
    en_a, en_trail = r11.rm_trailing_control_sequence(en_line)
    _, en_lead = r11.rm_leading_control_sequence(en_a)
    return {"lead": en_lead, "trail": en_trail}


def strip_pfx(s, pfx):
    if not pfx:
        return s
    if s.startswith(pfx):
        return s[len(pfx):]
    return None


def strip_sfx(s, sfx):
    if not sfx:
        return s
    if s.endswith(sfx):
        return s[:-len(sfx)]
    return None


def invert_body(S, case, jpc, enc):
    """S = texto decodificado de la escena. Devuelve lista de cuerpos posibles
    (todavia con los %N de es_wrap)."""
    bodies = []
    if case == "A":  # meta propia con lead: sin hablante ni corchetes
        b = strip_pfx(S, enc["lead"])
        if b is not None:
            b = strip_sfx(b, enc["trail"])
            if b is not None:
                bodies.append(b)
    elif case == "B":  # meta propia solo trail: hablante + “, sin ”
        b = strip_sfx(S, enc["trail"])
        if b is not None:
            if jpc["spk"]:
                pref = jpc["spk"] + jpc["open"]
                b2 = strip_pfx(b, pref)
                if b2 is not None:
                    bodies.append(b2)
                bodies.append(b)  # variante sin hablante
            else:
                bodies.append(b)
    elif case == "C":  # sin meta propia: meta JP + hablante + corchetes
        b0 = strip_pfx(S, jpc["lead"])
        if b0 is not None:
            b0 = strip_sfx(b0, jpc["trail"])
        if b0 is not None:
            if jpc["spk"]:
                pref = jpc["spk"] + jpc["open"]
                b1 = strip_pfx(b0, pref)
                if b1 is not None:
                    b2 = strip_sfx(b1, jpc["close"])
                    if b2 is not None:
                        bodies.append(b2)          # hablante + ambos corchetes
                    bodies.append(b1)              # hablante + open, sin close
                bodies.append(b0)                  # sin hablante
            else:
                # sin hablante: el preproc aun asi anade el corchete de cierre
                b2 = strip_sfx(b0, jpc["close"])
                if b2 is not None:
                    bodies.append(b2)
                bodies.append(b0)
    # unclean: invierte clean_translation_line()
    out = []
    for b in bodies:
        out.append(b.replace("%CAAAF", "<i>").replace("%CFFFF", "</i>"))
    return out


def gen_bodies_N(body, target_ctrls, cap=400):
    """body contiene los %N de la escena (literales de la linea ES + los que
    inserto es_wrap). La linea ES final debe tener exactamente target_ctrls.
    Genera variantes reemplazando por espacio los %N que no sean literales."""
    m_pos = [m.start() for m in re.finditer("%N", body)]
    m = len(m_pos)
    k = target_ctrls.count("%N")
    if [c for c in controls_of(body) if c != "%N"] != \
       [c for c in target_ctrls if c != "%N"]:
        return []
    if m < k:
        return []
    if m == k:
        return [body]
    if k and len(list(itertools.combinations(range(m), k))) > cap:
        return []  # demasiadas combinaciones: lo dejamos para revision manual
    res = []
    for keep in itertools.combinations(range(m), k):
        keepset = set(keep)
        parts = []
        last = 0
        for idx, p in enumerate(m_pos):
            parts.append(body[last:p])
            parts.append("%N" if idx in keepset else " ")
            last = p + 2
        parts.append(body[last:])
        res.append("".join(parts))
    return res


def build_es(case, body, enc):
    if case == "C":
        return body
    return enc["lead"] + body + enc["trail"]


def forward_line(es_line, jp_line, en_line):
    """Ejecuta el preproc oficial sobre un bloque. Devuelve bytes sin '\\n'."""
    tlb = tp.TlBucket()
    tlb.jp = jp_line
    tlb.en = en_line
    tlb.cn = PH_CN
    tlb.ru = PH_RU
    tlb.es = es_line
    try:
        with contextlib.redirect_stderr(io.StringIO()), \
             contextlib.redirect_stdout(io.StringIO()):
            out = tp.prepareTlLines([tlb], "es", "n7", "rec.txt", None)
    except Exception as e:
        return None, "exc:%s" % e
    b = out[0]
    if b.endswith(b"\n"):
        b = b[:-1]
    return b, None


def recover_block(jp_line, en_line, scene_es, scene_en_str):
    """Devuelve (es_line|None, tier, nota)."""
    if en_line is None:
        # bloque solo-controles: la salida oficial es el propio JP
        b, err = forward_line(None, jp_line, None)
        if err:
            return None, "fail", err
        if b == scene_es:
            return None, "ctl", ""
        return None, "fail", "ctl no calza"
    if scene_es == scene_en_str:
        return None, "en-identico", "la escena ES contiene texto EN"

    jpc = jp_context(jp_line)
    enc = en_context(en_line)
    ce = controls_of(en_line)

    # casos en orden de probabilidad segun la meta de la linea EN
    if enc["lead"]:
        cases = ["A", "C", "B"]
    elif enc["trail"]:
        cases = ["B", "C", "A"]
    else:
        cases = ["C", "A", "B"]

    best_b = None  # (tier, es_line, nota)
    S = decode(scene_es, "es")
    if S is None:
        return None, "fail", "no se pudo decodificar la escena ES"

    for case in cases:
        for body0 in invert_body(S, case, jpc, enc):
            target = ce if case == "C" else controls_of(
                (enc["lead"] or "") + "x" + (enc["trail"] or ""))
            # para A/B: los controles del cuerpo deben ser los de en_body
            if case == "C":
                target_body = ce
            else:
                en_body = en_line
                en_body = en_body[len(enc["lead"]):] if enc["lead"] and en_body.startswith(enc["lead"]) else en_body
                if enc["trail"] and en_body.endswith(enc["trail"]):
                    en_body = en_body[:-len(enc["trail"])]
                target_body = controls_of(en_body)
            for body in gen_bodies_N(body0, target_body):
                es_line = build_es(case, body, enc)
                if controls_of(es_line) != ce:
                    continue
                b, err = forward_line(es_line, jp_line, en_line)
                if err or b is None:
                    continue
                if b == scene_es:
                    return es_line, "A", case
                if best_b is None and b.replace(b"%N", b" ") == scene_es.replace(b"%N", b" "):
                    best_b = (es_line, "B", case)
        if best_b:
            # ya hay un candidato Tier B: seguimos buscando Tier A en otros casos
            continue
    if best_b:
        return best_b
    return None, "fail", "sin coincidencia"


# ---------------- orquestador ----------------

def process_chapter(cap, write, stats, samples, failures, max_samples=6):
    path = os.path.join(TXTD, cap + ".txt")
    if not os.path.exists(path):
        print("  %s: sin .txt" % cap)
        return
    ch = load_chapter(path)
    # fidelidad del render antes de tocar nada
    if render(ch) != ch["raw"]:
        print("  %s: AVISO render no identico, se omite escritura" % cap)
        stats["render-mal"] += 1
        write = False
    blocks = split_blocks(ch["lines"])
    try:
        es_entries = parse_extr(os.path.join(EXTR, cap + "_es.txt"))
        en_entries = parse_extr(os.path.join(EXTR, cap + "_en.txt"))
    except Exception as e:
        print("  %s: error leyendo extracciones: %s" % (cap, e))
        stats["extr-error"] += 1
        return
    if not (len(blocks) == len(es_entries) == len(en_entries)):
        print("  %s: DESALINEADO bloques=%d es=%d en=%d" %
              (cap, len(blocks), len(es_entries), len(en_entries)))
        stats["desalineado"] += 1
        return

    en_dec = [decode(s, "en") for _, s in en_entries]
    stats["bloques"] += len(blocks)
    changes = []  # (start, end, nuevas_lineas)
    align_ok = 0

    for i, (start, end) in enumerate(blocks):
        blk = ch["lines"][start:end]
        scene_es = es_entries[i][1]
        scene_en = en_entries[i][1]
        scene_en_str = en_dec[i]
        if scene_en_str is not None:
            d_en = classify_block(blk, scene_en_str)
        else:
            d_en = classify_block(blk, None)
        # alineacion EN (sanidad)
        if d_en["en"] and scene_en_str and norm_loose(d_en["en"]) in norm_loose(scene_en_str):
            align_ok += 1
        if d_en["flags"]:
            stats["flags"] += 1
            if len(failures) < 400:
                failures.append((cap, i, "flag:" + ",".join(d_en["flags"]), (d_en["jp"] or "")[:60]))

        # determinar la linea ES actual (o placeholder)
        old_es = d_en["es"]
        es_real = old_es is not None and old_es.strip() not in (PH_ES, "")
        rec = None
        if d_en["ctl"]:
            rec, tier, note = recover_block(d_en["jp"], None, scene_es, scene_en_str)
            stats["ctl" if tier == "ctl" else "ctl-fail"] += 1
            if tier != "ctl" and len(failures) < 400:
                failures.append((cap, i, note, (d_en["jp"] or "")[:60]))
            new_blk = canonical_lines(d_en, None)
        elif es_real:
            tier, note = "ya-real", ""
            stats["ya-real"] += 1
            new_blk = canonical_lines(d_en, old_es)
        else:
            rec, tier, note = recover_block(d_en["jp"], d_en["en"], scene_es, scene_en)
            if rec is not None:
                stats["tier-" + tier] += 1
                if len(samples) < max_samples:
                    samples.append((cap, i, rec[:100], note))
            elif tier == "en-identico":
                stats["en-identico"] += 1
            elif tier == "ctl":
                stats["ctl"] += 1
            else:
                stats["fail"] += 1
                if len(failures) < 400:
                    failures.append((cap, i, note, (d_en["jp"] or "")[:60]))
            if rec is not None:
                # solo se escribe donde la linea actual es placeholder
                if old_es is None:
                    stats["es-anadido"] += 1
                new_blk = canonical_lines(d_en, rec)
            elif old_es is not None:
                # sin recuperacion: reparar orden si el bloque ya tiene su ES
                new_blk = canonical_lines(d_en, old_es)
            else:
                new_blk = blk  # sin ES y sin recuperacion: no se toca

        if new_blk != blk:
            # guardia: nunca cambiar el numero de lineas sin recuperacion real
            if rec is None and len(new_blk) != len(blk):
                stats["sin-cambio-estructural"] += 1
            else:
                changes.append((start, end, new_blk))
                stats["bloques-reparados"] += 1

    stats["alineados"] += align_ok
    if write and changes:
        # de atras adelante para conservar los indices
        for start, end, new_blk in sorted(changes, key=lambda x: -x[0]):
            ch["lines"][start:end] = new_blk
        out = render(ch)
        tmp = path + ".tmp"
        with open(tmp, "wb") as f:
            f.write(out)
        os.replace(tmp, path)
        stats["archivos-escritos"] += 1
    elif changes:
        stats["cambios-pendientes"] += len(changes)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--only", default=None)
    ap.add_argument("--samples", type=int, default=6)
    args = ap.parse_args()
    if args.dry:
        args.write = False

    caps = sorted({os.path.basename(p)[:-7]
                   for p in __import__("glob").glob(os.path.join(EXTR, "*_es.txt"))})
    if args.only:
        caps = [c for c in caps if c == args.only]
    print("capitulos: %d" % len(caps))

    import collections
    stats = collections.Counter()
    samples, failures = [], []
    for cap in caps:
        process_chapter(cap, args.write, stats, samples, failures, args.samples)

    print("\n=== TOTALES ===")
    for k in sorted(stats):
        print("  %-22s %d" % (k, stats[k]))
    total_ok = stats["tier-A"] + stats["tier-B"]
    print("  recuperadas          %d" % total_ok)
    if samples:
        print("\n=== MUESTRAS ===")
        for cap, i, s, note in samples:
            print("  %s#%d [%s] %s" % (cap, i, note, s))
    if failures:
        print("\n=== FALLOS/FLAGS (%d) ===" % len(failures))
        for cap, i, note, jp in failures[:60]:
            print("  %s#%-4d %-24s %s" % (cap, i, note, jp))


if __name__ == "__main__":
    main()
