# Genera assets/crt.svg: monitor CRT que teclea hacia www.dgongut.com
import html, sys
W, H = 860, 470
SX, SY, SW, SH = 40, 36, 780, 370      # pantalla
FS, CW, LH = 14, 8.4, 21               # tamaño, ancho de carácter, interlineado
X0, Y0 = SX + 28, SY + 40
C = dict(fg="#d4d4d8", muted="#71717a", prompt="#f5a524", cmd="#4ade80", link="#7dd3fc", a1="#c4b5fd", a2="#7dd3fc")

L = {
 "D": ["██████╗ ","██╔══██╗","██║  ██║","██║  ██║","██████╔╝","╚═════╝ "],
 "G": [" ██████╗ ","██╔════╝ ","██║  ███╗","██║   ██║","╚██████╔╝"," ╚═════╝ "],
 "O": [" ██████╗ ","██╔═══██╗","██║   ██║","██║   ██║","╚██████╔╝"," ╚═════╝ "],
 "N": ["███╗   ██╗","████╗  ██║","██╔██╗ ██║","██║╚██╗██║","██║ ╚████║","╚═╝  ╚═══╝"],
 "U": ["██╗   ██╗","██║   ██║","██║   ██║","██║   ██║","╚██████╔╝"," ╚═════╝ "],
 "T": ["████████╗","╚══██╔══╝","   ██║   ","   ██║   ","   ██║   ","   ╚═╝   "],
}
banner = ["".join(L[c][r] for c in "DGONGUT") for r in range(6)]

out, clips = [], []
y, t = Y0, 1.2
cid = 0

def esc(s): return html.escape(s, quote=False)

def text(s, x, y, color, extra=""):
    n = len(s)
    return (f'<text x="{x:.1f}" y="{y}" fill="{color}" textLength="{n*CW:.1f}" '
            f'lengthAdjust="spacingAndGlyphs"{extra}>{esc(s)}</text>')

def show(el, at):
    return f'<g opacity="0">{el}<set attributeName="opacity" to="1" begin="{at:.2f}s" fill="freeze"/></g>'

def prompt(cmd, speed=0.06, pause=0.5, cursor_after=False):
    """línea con hora + >> + comando tecleado carácter a carácter"""
    global y, t, cid
    ts = "21:42:07"
    px = X0 + len(ts) * CW + CW * 0.5
    cx = px + 3 * CW
    head = text(ts, X0, y, C["prompt"]) + text(">>", px, y, C["prompt"])
    out.append(show(head, t))
    n = len(cmd)
    vals = ";".join(f"{i*CW:.1f}" for i in range(n + 1))
    dur = n * speed
    cid += 1
    clips.append(f'<clipPath id="c{cid}"><rect x="{cx:.1f}" y="{y-FS-2}" height="{LH}" width="0">'
                 f'<animate attributeName="width" values="{vals}" calcMode="discrete" '
                 f'begin="{t+0.25:.2f}s" dur="{dur:.2f}s" fill="freeze"/></rect></clipPath>')
    out.append(f'<g clip-path="url(#c{cid})">{text(cmd, cx, y, C["cmd"])}</g>')
    # cursor que sigue al texto
    end = t + 0.25 + dur
    cur_x = ";".join(f"{cx + i*CW:.1f}" for i in range(n + 1))
    blink = ('<animate attributeName="opacity" values="1;0" dur="1s" calcMode="discrete" repeatCount="indefinite" '
             f'begin="{end:.2f}s"/>' if cursor_after else
             f'<set attributeName="visibility" to="hidden" begin="{end+pause:.2f}s" fill="freeze"/>')
    out.append(f'<rect class="cur" y="{y-FS+1}" width="{CW:.1f}" height="{FS+3}" fill="{C["cmd"]}" x="{cx:.1f}" opacity="0">'
               f'<set attributeName="opacity" to="1" begin="{t:.2f}s"/>'
               f'<animate attributeName="x" values="{cur_x}" calcMode="discrete" begin="{t+0.25:.2f}s" dur="{dur:.2f}s" fill="freeze"/>'
               f'{blink}</rect>')
    y += LH
    t = end + pause

def line(s, color, gap=0.12, extra=""):
    global y, t
    out.append(show(text(s, X0, y, color, extra), t))
    y += LH
    t += gap

prompt("ssh visitante@dgongut.com")
line("Conectando a www.dgongut.com ... OK", C["muted"], 0.5)
y += 6
by = y
for r in banner:
    out.append(show(text(r, X0, y, "url(#g)", ' filter="url(#glow)"'), t))
    y += 17; t += 0.07
y += 12; t += 0.4
line("Telecom Engineer · Software Developer · Málaga", C["fg"], 0.7)
y += 4
prompt("ls /Projects", pause=0.3)
line("docker-controller-bot  dropbot  torrent-controller-bot", C["link"], 0.08)
line("wakebot  intrubot  malaga-cam-bot  filmaffinity-api", C["link"], 0.7)
y += 4
prompt("open https://www.dgongut.com", cursor_after=True)
cta = "[ pulsa la pantalla para entrar ▸ ]"
out.append(f'<g opacity="0">{text(cta, X0, y + 6, C["prompt"])}'
           f'<set attributeName="opacity" to="1" begin="{t:.2f}s"/>'
           f'<animate attributeName="opacity" values="1;0.25;1" dur="1.6s" begin="{t:.2f}s" repeatCount="indefinite"/></g>')
END = t

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="Terminal CRT conectándose a www.dgongut.com">
<title>ssh visitante@dgongut.com</title>
<defs>
  <linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="{C["a1"]}"/><stop offset="1" stop-color="{C["a2"]}"/></linearGradient>
  <radialGradient id="scr" cx="50%" cy="50%" r="75%"><stop offset="0" stop-color="#1c211d"/><stop offset=".55" stop-color="#121513"/><stop offset="1" stop-color="#070807"/></radialGradient>
  <radialGradient id="vig" cx="50%" cy="50%" r="70%"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".65"/></radialGradient>
  <linearGradient id="bez" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3a3a3f"/><stop offset="1" stop-color="#1d1d21"/></linearGradient>
  <linearGradient id="glare" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".07"/><stop offset=".4" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse"><rect width="4" height="1" fill="#000" opacity=".35"/></pattern>
  <filter id="glow" x="-5%" y="-30%" width="110%" height="160%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  <filter id="soft"><feGaussianBlur stdDeviation=".35"/></filter>
  <clipPath id="screen"><rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" rx="26"/></clipPath>
  {"".join(clips)}
</defs>
<style>
  text {{ font-family: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, "DejaVu Sans Mono", monospace; font-size: {FS}px; white-space: pre; }}
  .on {{ transform-origin: {SX+SW/2}px {SY+SH/2}px; animation: on 1s cubic-bezier(.2,.8,.2,1) both; }}
  @keyframes on {{ 0% {{ transform: scale(1,.004); filter: brightness(6); opacity: 0 }} 12% {{ opacity: 1 }} 45% {{ transform: scale(1,.004); filter: brightness(4) }} 100% {{ transform: scale(1,1); filter: brightness(1) }} }}
  .flick {{ animation: flick 6s steps(1) infinite {END+2:.1f}s; }}
  @keyframes flick {{ 0%,100% {{ opacity: 1 }} 50% {{ opacity: .93 }} 51% {{ opacity: 1 }} 80% {{ opacity: .96 }} 81% {{ opacity: 1 }} }}
  .roll {{ animation: roll 7s linear infinite; }}
  @keyframes roll {{ from {{ transform: translateY(-80px) }} to {{ transform: translateY({SH+80}px) }} }}
  .led {{ animation: led 2.4s ease-in-out infinite; }}
  @keyframes led {{ 50% {{ opacity: .45 }} }}
  @media (prefers-reduced-motion: reduce) {{ .on, .flick, .roll, .led {{ animation: none }} }}
</style>
<!-- carcasa -->
<rect x="8" y="6" width="{W-16}" height="{H-12}" rx="34" fill="url(#bez)" stroke="#000" stroke-opacity=".6"/>
<rect x="{SX-10}" y="{SY-10}" width="{SW+20}" height="{SH+20}" rx="32" fill="#0b0b0d"/>
<!-- pantalla -->
<g clip-path="url(#screen)">
  <rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" fill="#050605"/>
  <g class="on"><g class="flick">
    <rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" fill="url(#scr)"/>
    <g filter="url(#soft)">{"".join(out)}</g>
    <rect class="roll" x="{SX}" y="{SY}" width="{SW}" height="60" fill="#fff" opacity=".025"/>
  </g></g>
  <rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" fill="url(#scan)"/>
  <rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" fill="url(#vig)"/>
  <rect x="{SX}" y="{SY}" width="{SW}" height="{SH}" fill="url(#glare)"/>
</g>
<!-- frontal -->
<text x="{SX+4}" y="{H-24}" fill="#8a8a92" style="font-size:11px;letter-spacing:3px">DGONGUT·CRT</text>
<circle class="led" cx="{W-58}" cy="{H-28}" r="4" fill="{C["cmd"]}"/>
<circle cx="{W-58}" cy="{H-28}" r="8" fill="{C["cmd"]}" opacity=".15"/>
<rect x="{W-110}" y="{H-33}" width="30" height="10" rx="3" fill="#141417"/>
</svg>
'''
open(sys.argv[1], "w").write(svg)
print("ok, fin de animación ~", round(END, 1), "s")
