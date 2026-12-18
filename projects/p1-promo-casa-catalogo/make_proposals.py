#!/usr/bin/env python3
"""Generate 3 spec JSONs (proposals A/B/C) for the recorded VO "Humpata 9" (49.56 s) + words.json from the transcript.
Run:  python3 make_proposals.py   -> build/spec.<id>.json , build/words.json , build/events.<id>.json
Then: python3 ../../templates/project-explainer/build_explainer.py build/spec.A.json --out build/A --aspects 9x16
Timing = transcript segment starts (replace with tools/align_words.py output when the audio file is at hand: same schema)."""
import json, re
from pathlib import Path
HERE = Path(__file__).parent; BD = HERE / "build"; BD.mkdir(exist_ok=True)
ASSETS = str((HERE / "../../templates/project-explainer/examples/assets-real").resolve())
END = 49.56; OV = 0.45
# (start, text) from the owner's transcript (Humpata 9.m4a). Second phone number is spoken but not shown on screen (owner rule: one contact).
# Phrase windows MEASURED from the recorded audio (e30211ea Humpata_9.m4a, 49.557 s): speech-energy segments (20 ms, gap<.18 s merged) mapped to the transcript
# text; inside a window words are spread by syllable weight (+-0.15 s). Windows that share one energy segment were split by syllable count.
WIN = [(0.22, 3.34, "Quer começar a casa dos seus *sonhos* e não sabe por onde começar?"), (3.68, 4.72, "Todos começam assim:"), (5.06, 5.70, "uma ideia,"),
       (6.04, 6.70, "um terreno"), (6.92, 7.92, "e muitas *dúvidas*."), (8.26, 8.96, "Quem desenha?"), (9.30, 10.08, "Quem acompanha?"), (10.42, 11.30, "Quanto vai custar?"),
       (11.70, 15.00, "Na *Metasp* Construções, tudo começa num projeto de arquitetura."), (15.30, 16.78, "Ouvimos o que você precisa"), (17.04, 20.15, "e desenhamos uma casa pensada para a sua família."),
       (20.35, 23.34, "Espaços amplos, muita *luz* e conforto de verdade."), (23.68, 24.54, "Veja esta casa."), (25.02, 26.90, "Antes de erguer uma única parede,"),
       (27.10, 30.52, "você já pode *ver*, *percorrer* e imaginar a viver nela."), (31.00, 32.24, "Do desenho à obra,"), (32.58, 34.90, "o mesmo caminho, a mesma equipa."),
       (34.95, 36.08, "*Metasp* Construções:"), (36.34, 37.52, "a sua casa começa aqui."), (37.92, 39.32, "Fale connosco no WhatsApp:"), (39.90, 42.90, "947 923 813")]
def syl(w): return max(1, len(re.findall(r"[aeiouáéíóúâêôãõà]+", re.sub(r"[^a-záéíóúâêôãõàç0-9]", "", w.lower()))) + (2 if re.search(r"\d", w) else 0))
def words():
    out = []
    for s0, e0, tx in WIN:
        toks = tx.split(); w = [syl(t) for t in toks]; tot = sum(w); acc = s0
        for t, wl in zip(toks, w):
            d = (e0 - s0) * wl / tot; out.append(dict(t=t.replace("*", ""), s=round(acc, 3), e=round(acc + d * .93, 3), emph="*" in t)); acc += d
    return out
T1, T2, T3, T4, T5, T6, T7, T8 = 3.68, 8.26, 11.70, 15.30, 20.35, 23.68, 31.0, 35.0   # picture beats = phrase starts (see WIN)
PLAN = dict(type="plan", src="P1_Casa_Catalogo.pdf", page=1, crop=[0.1842, 0.1981, 0.4728, 0.5866],
            rooms=[{"name": "Sala, jantar e cozinha", "area": "", "rect": [0.5523, 0.1656, 0.4302, 0.8212]},
                   {"name": "Zona dos quartos", "area": "", "rect": [0.014, 0.2291, 0.3465, 0.6543]},
                   {"name": "Terraço", "area": "", "rect": [0.1453, 0.0132, 0.6884, 0.4967]}])
def R(src, crop, **k): return dict(type="render", src=src, crop=crop, badge="Estudo prévio", **k)
E1 = ("P1_E1_alcado_norte.jpg", {"default": [0, .28, 1, .5], "16x9": [0, .14, 1, .74]})
E2 = ("P1_E2_alcado_sul.jpg", {"default": [0, .27, 1, .5], "16x9": [0, .2, 1, .68]})
E3 = ("P1_E3_perspectiva.jpg", [0, .12, 1, .62])
I1 = ("P1_I1_interior_sala.jpg", [0, .09, 1, .79])
def timeline(plan):
    """plan = [(start, shot)] -> shots with dur so each scene starts at its VO beat (builder overlaps scenes by OV)."""
    shots = []
    for k, (s, sh) in enumerate(plan):
        nxt = plan[k + 1][0] if k + 1 < len(plan) else END
        sh = dict(sh); sh["dur"] = round(nxt - s + (OV if k + 1 < len(plan) else 0), 2); shots.append(sh)
    return shots
COMMON = dict(assets_dir=ASSETS, brand={"mode": "wordmark"}, ghost_numbers=False, seed=11)
# ---- A "Luz" — cinematic, warm, calm: renders lead, slow pushes, serif accents, light type
A = [(0.0, dict(type="title", kicker="Projecto · Estudo prévio", head="A casa dos seus *sonhos*", src=E3[0], crop=E3[1])),
     (T1, R(*E3[:1], [0, .12, 1, .62], kicker="Ideia · Terreno", head="Tudo começa com uma *ideia*", sub="", zoom=1.2, focus=[.6, .5])),
     (T2, dict(type="title", kicker="Antes de tudo", head="Quem desenha? Quem acompanha? *Quanto custa?*", src="P1_E3_perspectiva.jpg", crop=[0, .12, 1, .62])),
     (T3, R(*E1, kicker="Projecto de arquitectura", head="A sua casa *desenhada*", zoom=1.18, focus=[.5, .5])),
     (T4, R(*I1, kicker="Ouvimos. Desenhamos.", head="Pensada para a sua *família*", zoom=1.16, focus=[.5, .55])),
     (T5, R(*E2, kicker="Espaços amplos", head="Muita *luz*", zoom=1.14, focus=[.4, .5])),
     (T6, dict(PLAN, kicker="Veja esta casa", head="Antes da primeira parede")),
     (T7, R(*E3[:1], [0, .12, 1, .62], kicker="Do desenho à obra", head="O mesmo *caminho*", zoom=1.2, focus=[.45, .5], move="pull")),
     (T8, dict(type="cta", head="Começa *aqui*", contact="WhatsApp +244 947 923 813"))]
# ---- B "Do traço à obra" — drawing-led: blueprint feel, plan travels room to room, strong grid/technical type
B = [(0.0, dict(type="title", kicker="Projecto · Estudo prévio", head="Por onde *começar*?", src=E3[0], crop=E3[1])),
     (T1, R(*E3[:1], [0, .12, 1, .62], kicker="Terreno · Ideia", head="Muitas *dúvidas*", zoom=1.1, move="drift")),
     (T2, dict(PLAN, kicker="Quem desenha? Quem acompanha?", head="Tudo começa no *desenho*")),
     (T5, R(*I1, kicker="Espaços amplos", head="Muita *luz*, conforto real", zoom=1.18, focus=[.5, .55])),
     (T6, R(*E1, kicker="Veja esta casa", head="Ver. *Percorrer.* Imaginar.", zoom=1.12, focus=[.5, .5], move="drift")),
     (T7, R(*E2, kicker="Do desenho à obra", head="A mesma *equipa*", zoom=1.12, move="pull")),
     (T8, dict(type="cta", head="Começa *aqui*", contact="WhatsApp +244 947 923 813"))]
# ---- C "Ritmo" — kinetic: type-led questions on the dark environment, then a fast render montage on the beat
C = [(0.0, dict(type="title", kicker="Estudo prévio", head="A casa dos *sonhos*?", src=E3[0], crop=E3[1])),
     (T1, dict(type="title", kicker="Todos começam assim", head="Ideia. Terreno. *Dúvidas.*")),
     (T2, dict(type="title", kicker="Mas…", head="Quem desenha? Quem acompanha? *Quanto custa?*")),
     (T3, R(E1[0], {"default": [0, .12, 1, .76], "16x9": E1[1]["16x9"]}, kicker="Metasp Construções", head="Tudo começa no *projecto*", fit="scan", dir="ltr", layout="full")),
     (T4, R(*I1, kicker="Ouvimos o que precisa", head="Pensada para a *família*", zoom=1.2, focus=[.5, .55], layout="full")),
     (T5, R(E2[0], {"default": [0, .12, 1, .76], "16x9": E2[1]["16x9"]}, kicker="Espaços amplos", head="Muita *luz*", fit="scan", dir="rtl", layout="full")),
     (T6, dict(PLAN, kicker="Veja esta casa · Percorra", head="Cada espaço *pensado*")),
     (T7, R(E3[0], [0, .1, 1, .8], kicker="Do desenho à obra", head="A mesma *equipa*", zoom=1.25, focus=[.5, .5], move="pull", layout="full")),
     (T8, dict(type="cta", head="Começa *aqui*", contact="WhatsApp +244 947 923 813"))]
THEME = {"A": dict(env="studio", accent="#e8c27a", accent2="#c9964a", ground="#0b0907", mid="#2a2118"),
         "B": dict(env="blueprint", accent="#6cc4f5", accent2="#4b86de", ground="#050b16", mid="#12315c"),
         "C": dict(env="ember", accent="#ff7a3d", accent2="#ffb27a", ground="#07080a", mid="#20242c")}
CAPS = {"A": dict(on=True, style="fade", font="editorial", max_words=4, max_chars=26, hide_sub=True),
        "B": dict(on=True, style="lower", font="clean", max_words=5, max_chars=34, hide_sub=True),
        "C": dict(on=True, style="pop", font="impact", max_words=3, max_chars=18, hide_sub=True)}
GRADE = {"A": "filmic", "B": "filmic", "C": "filmic"}
def fix_B(plan):
    """B: the plan scene runs 7 -> 19 (tour of rooms across 'quem desenha ... ouvimos ... espaços')."""
    return [(s, sh) for s, sh in plan]
def main():
    W = words(); (BD / "words.json").write_text(json.dumps(W, ensure_ascii=False, indent=1))
    for pid, plan in (("A", A), ("B", B), ("C", C)):
        shots = timeline(plan)
        spec = dict(COMMON, theme=THEME[pid], grade=GRADE[pid], captions=CAPS[pid], words=W, shots=shots)
        (BD / f"spec.{pid}.json").write_text(json.dumps(spec, ensure_ascii=False, indent=1))
        starts = [s for s, _ in plan]; print(pid, "scenes", len(shots), "starts", starts)
main()
