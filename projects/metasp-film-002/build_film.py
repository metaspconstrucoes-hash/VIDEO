#!/usr/bin/env python3
"""Generate the HyperFrames project for one voice from timelines/<voice>.json.
usage: python3 build_film.py <voice>   -> hf-<voice>/ (index.html + assets) and timelines/<voice>.events.json
Every picture event is derived from the measured word/clause times, so a different voice = a different timeline,
same design. Events are also written out so mix_film.py puts each sound on the same instant as its picture cause."""
import json, os, shutil, sys, math
H = os.path.dirname(os.path.abspath(__file__)); voice = sys.argv[1]
TL = json.load(open(f"{H}/timelines/{voice}.json")); C = TL["clauses"]
w = lambda c, i: C[c]["words"][i]["s"]
cs = lambda c: C[c]["start"]; ce = lambda c: C[c]["end"]
R = lambda x: round(x, 3)
B = [R((ce(1)+cs(2))/2), R((ce(5)+cs(6))/2), R((ce(11)+cs(12))/2), R((ce(13)+cs(14))/2), R((ce(14)+cs(15))/2)]
D = R(ce(17) + 1.45)
EV = dict(B=B, D=D,
  hk=[w(0,1), w(0,2), w(0,4)], hk_p=w(1,0), hk_click=R(w(1,2)+0.14),
  logo=cs(2), frame=cs(3), dive=R(w(3,5)+0.1), chips=[w(4,4), w(4,6), w(4,9)], brick=w(5,3),
  v=[cs(i) for i in range(6, 12)], stamp=R(w(7,2)+0.02), refo=w(9,2), elec=w(10,2), canal=w(10,5), key=R(w(11,1)+0.1), pronta=w(11,4),
  p1=w(12,0), plus=w(12,1), p2=w(12,2), merge=R(w(12,4)-0.05), grid=cs(13),
  partner=cs(14), start=w(14,4), trace=w(14,5), chaves=w(14,9),
  end_logo=cs(15), end_word=w(15,1), tag=cs(16), tag_w=[x["s"] for x in C[16]["words"]], cta=cs(17), click=R(w(17,2)+0.25), wa=R(w(17,6)-0.05), final=R(ce(17)+0.2))
json.dump(EV, open(f"{H}/timelines/{voice}.events.json", "w"), indent=1)

# stage path for S5 (cubic bezier, nodes at 1/3 and 2/3 of arc length)
P = [(250, 970), (250, 690), (770, 860), (800, 520)]
def bez(t):
    u = 1 - t; return tuple(u**3*P[0][k] + 3*u*u*t*P[1][k] + 3*u*t*t*P[2][k] + t**3*P[3][k] for k in (0, 1))
pts = [bez(i/400) for i in range(401)]; L = [0]
for a, b in zip(pts, pts[1:]): L.append(L[-1] + math.dist(a, b))
at = lambda f: pts[min(range(401), key=lambda i: abs(L[i]/L[-1]-f))]
N1, N2 = at(1/3), at(2/3)
PATH = f"M{P[0][0]} {P[0][1]} C {P[1][0]} {P[1][1]}, {P[2][0]} {P[2][1]}, {P[3][0]} {P[3][1]}"

out = f"{H}/hf-{voice}"
if os.path.exists(out): shutil.rmtree(out)
os.makedirs(out); shutil.copytree(f"{H}/hf/assets", f"{out}/assets", ignore=shutil.ignore_patterns("src", "*.wav", "vo"))
shutil.copy(f"{H}/hf/hyperframes.json", out)
sb = f"{H}/hf/assets/audio/soundtrack_{voice}.wav"
os.makedirs(f"{out}/assets/audio", exist_ok=True)
if os.path.exists(sb): shutil.copy(sb, f"{out}/assets/audio/soundtrack.wav")
json.dump({"id": f"metasp-film-002-{voice}", "name": f"METASP Film 002 ({voice})", "createdAt": "2026-12-16T09:00:00.000Z"}, open(f"{out}/meta.json", "w"))
json.dump({"name": f"metasp-film-002-{voice}", "private": True, "type": "module"}, open(f"{out}/package.json", "w"))

def cap_html():
    s = ""
    for i in range(0, 15):
        s += f'<div class="cap" id="cap{i}">' + "".join(f'<span id="cw{i}_{j}">{x["w"]}</span> ' for j, x in enumerate(C[i]["words"])) + "</div>\n"
    return s
tiles = "".join(f'<div class="tile" id="tile{i}"><i></i><b>{t}</b></div>' for i, t in enumerate(["Construir", "Ampliar", "Reformar"]))
tiles += '<div class="tile" id="tile3"><div id="tile3fill"></div><i></i><b>Projecto</b></div>'
grid = "".join(f'<div class="g" id="g{i}"><img src="assets/img/{n}" alt=""/></div>' for i, n in enumerate(["w1-pintura.jpg", "w2-estucagem.jpg", "w3-carpintaria.jpg", "w4-iluminacao.jpg", "w5-nichos.jpg", "w6-reforma.jpg"]))
dots = "".join(f'<span class="dot" id="dot{i}"></span>' for i in range(6))
html = open(f"{H}/film_template.html").read()
for k, v in {"%%DUR%%": str(D), "%%B1%%": str(B[0]), "%%B2%%": str(B[1]), "%%B3%%": str(B[2]), "%%B4%%": str(B[3]), "%%B5%%": str(B[4]),
             "%%FONTS%%": open(f"{H}/hf/assets/fonts/fonts.css").read(), "%%CAPS%%": cap_html(), "%%TILES%%": tiles, "%%GRID%%": grid, "%%DOTS%%": dots, "%%PATH%%": PATH,
             "%%N1X%%": str(round(N1[0])), "%%N1Y%%": str(round(N1[1])), "%%N2X%%": str(round(N2[0])), "%%N2Y%%": str(round(N2[1])),
             "%%ENDX%%": str(round(P[3][0])), "%%ENDY%%": str(round(P[3][1])), "%%STARTX%%": str(P[0][0]), "%%LABX%%": str(P[0][0]+44), "%%STARTY%%": str(P[0][1]),
             "%%TLJSON%%": json.dumps(C, ensure_ascii=False), "%%EVJSON%%": json.dumps(EV), "%%VOICE%%": voice,
             "%%S1D%%": str(B[0]), "%%S2D%%": str(R(B[1]-B[0])), "%%S3D%%": str(R(B[2]-B[1])), "%%S4D%%": str(R(B[3]-B[2])), "%%S5D%%": str(R(B[4]-B[3])), "%%S6D%%": str(R(D-B[4]))}.items():
    html = html.replace(k, v)
open(f"{out}/index.html", "w").write(html)
print("built", out, "duration", D, "scene bounds", B)
