# -*- coding: utf-8 -*-
"""Gera o SVG animado do mapa do Brasil com conexões saindo de Limeira/SP."""
import math

BORDER = [(-51.65,4.2),(-51.0,3.6),(-50.7,2.9),(-50.0,1.9),(-49.9,1.0),(-50.4,0.0),(-49.4,-0.2),(-48.4,-0.3),(-48.0,-0.8),
(-47.2,-0.7),(-46.2,-1.0),(-45.0,-1.5),(-44.3,-2.4),(-43.3,-2.4),(-42.2,-2.8),(-41.2,-2.9),(-40.0,-2.85),(-38.6,-3.6),(-37.3,-4.6),
(-36.5,-5.1),(-35.4,-5.2),(-35.1,-6.0),(-34.85,-7.2),(-34.9,-8.2),(-35.4,-9.0),(-36.0,-10.0),(-36.9,-10.8),(-37.6,-11.8),(-38.5,-13.0),
(-39.0,-14.3),(-39.1,-15.8),(-39.3,-17.4),(-39.7,-18.6),(-39.8,-19.6),(-40.4,-20.5),(-41.0,-21.5),(-41.8,-22.6),(-42.6,-23.0),(-43.6,-23.1),
(-44.6,-23.4),(-45.4,-23.8),(-46.6,-24.2),(-47.5,-24.8),(-48.3,-25.6),(-48.6,-26.6),(-48.6,-27.8),(-48.9,-28.7),(-49.8,-29.5),(-50.5,-30.6),
(-51.3,-31.6),(-52.3,-32.4),(-53.4,-33.75),(-53.5,-33.2),(-53.2,-32.6),(-53.8,-32.1),(-54.6,-31.5),(-55.6,-30.85),(-56.0,-30.9),(-57.0,-30.2),
(-57.6,-30.2),(-56.0,-28.7),(-55.3,-28.1),(-54.5,-27.5),(-53.8,-27.1),(-53.6,-26.3),(-53.9,-25.6),(-54.6,-25.6),(-54.3,-24.5),(-54.3,-24.0),
(-55.4,-23.9),(-55.6,-22.6),(-57.0,-22.2),(-57.9,-22.1),(-57.9,-21.0),(-57.9,-20.0),(-57.6,-19.0),(-58.1,-17.6),(-58.4,-16.3),(-60.2,-16.2),
(-60.3,-15.1),(-60.5,-13.8),(-61.8,-13.5),(-63.1,-12.6),(-64.4,-12.4),(-65.3,-11.4),(-65.3,-10.0),(-66.6,-9.8),(-67.6,-10.5),(-68.6,-11.0),
(-69.6,-10.9),(-70.6,-11.0),(-70.6,-9.5),(-72.2,-10.0),(-72.9,-9.4),(-73.9,-7.6),(-73.2,-6.6),(-72.9,-5.2),(-71.4,-4.4),(-70.0,-4.4),
(-69.9,-4.2),(-69.4,-1.1),(-69.6,0.6),(-69.3,1.0),(-68.2,1.4),(-67.2,1.2),(-66.9,1.25),(-66.3,0.8),(-65.5,0.7),(-64.2,1.4),(-64.0,1.9),
(-63.4,2.2),(-64.0,2.6),(-64.6,3.6),(-64.2,4.1),(-62.8,4.0),(-62.0,4.2),(-60.7,5.2),(-60.0,4.5),(-59.6,3.4),(-59.8,2.6),(-59.4,1.6),
(-58.8,1.2),(-57.6,1.7),(-56.8,1.9),(-56.0,1.9),(-55.0,2.5),(-54.1,2.1),(-53.0,2.2),(-52.4,2.6),(-51.9,3.9)]

CAPITAIS = [("Manaus",-60.02,-3.12),("Belém",-48.50,-1.46),("Macapá",-51.07,0.03),("Boa Vista",-60.67,2.82),("Rio Branco",-67.81,-9.97),
("Porto Velho",-63.90,-8.76),("Palmas",-48.33,-10.18),("São Luís",-44.30,-2.53),("Teresina",-42.80,-5.09),("Fortaleza",-38.54,-3.72),
("Natal",-35.21,-5.79),("João Pessoa",-34.86,-7.12),("Recife",-34.88,-8.05),("Maceió",-35.74,-9.65),("Aracaju",-37.07,-10.91),
("Salvador",-38.50,-12.97),("Brasília",-47.88,-15.79),("Goiânia",-49.25,-16.68),("Cuiabá",-56.10,-15.60),("Campo Grande",-54.62,-20.47),
("Belo Horizonte",-43.94,-19.92),("Vitória",-40.31,-20.32),("Rio de Janeiro",-43.20,-22.91),("São Paulo",-46.63,-23.55),("Curitiba",-49.27,-25.43),
("Florianópolis",-48.55,-27.60),("Porto Alegre",-51.23,-30.03)]
LIMEIRA = (-47.40, -22.56)

K = 12.0; CX = math.cos(math.radians(15))
def P(lon, lat): return ((lon + 74.5) * K * CX, (5.8 - lat) * K)

def svg():
    W = round((74.5 - 34.2) * K * CX); H = round((5.8 + 34.3) * K)
    border = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in (P(*p) for p in BORDER)) + " Z"
    pts = [(n,) + P(lo, la) for n, lo, la in CAPITAIS]
    lx, ly = P(*LIMEIRA)
    # malha: cada capital ligada às 3 mais próximas
    edges = set()
    for i, (_, x, y) in enumerate(pts):
        near = sorted(range(len(pts)), key=lambda j: (pts[j][1]-x)**2 + (pts[j][2]-y)**2)[1:4]
        for j in near: edges.add(tuple(sorted((i, j))))
    mesh = "".join(f'<line x1="{pts[a][1]:.1f}" y1="{pts[a][2]:.1f}" x2="{pts[b][1]:.1f}" y2="{pts[b][2]:.1f}"/>' for a, b in sorted(edges))
    arcs = ""; nodes = ""
    for i, (n, x, y) in enumerate(pts):
        mx, my = (lx + x) / 2, (ly + y) / 2
        dx, dy = x - lx, y - ly; d = math.hypot(dx, dy) or 1
        off = min(90, d * 0.28)
        cx, cy = mx - dy / d * off, my + dx / d * off
        delay = (i * 0.37) % 4
        arcs += f'<path class="arc" d="M{lx:.1f},{ly:.1f} Q{cx:.1f},{cy:.1f} {x:.1f},{y:.1f}" pathLength="100"/>'
        arcs += f'<path class="pkt" style="animation-delay:{delay:.2f}s" d="M{lx:.1f},{ly:.1f} Q{cx:.1f},{cy:.1f} {x:.1f},{y:.1f}" pathLength="100"/>'
        nodes += f'<g class="node" style="animation-delay:{(delay+1.2)%4:.2f}s"><circle class="ring" cx="{x:.1f}" cy="{y:.1f}" r="4"/><circle class="dot" cx="{x:.1f}" cy="{y:.1f}" r="3.2"><title>{n}</title></circle></g>'
    return f'''<svg class="br-map" viewBox="-6 -6 {W+12} {H+12}" role="img" aria-label="Mapa do Brasil com conexões saindo de Limeira, SP, para todas as capitais">
  <defs>
    <linearGradient id="brFill" x1="0" y1="0" x2="1" y2="1"><stop class="s1" offset="0"/><stop class="s2" offset="1"/></linearGradient>
    <filter id="brGlow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="4" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <clipPath id="brClip"><path d="{border}"/></clipPath>
  </defs>
  <path class="br-shape" d="{border}"/>
  <g class="br-mesh" clip-path="url(#brClip)">{mesh}</g>
  <path class="br-edge" d="{border}" filter="url(#brGlow)"/>
  <g class="br-arcs">{arcs}</g>
  <g class="br-nodes">{nodes}</g>
  <g class="br-home"><circle class="wave" cx="{lx:.1f}" cy="{ly:.1f}" r="8"/><circle class="wave w2" cx="{lx:.1f}" cy="{ly:.1f}" r="8"/><circle class="core" cx="{lx:.1f}" cy="{ly:.1f}" r="7"/>
    <g class="label" transform="translate({lx+14:.1f},{ly+4:.1f})"><rect x="0" y="-15" width="104" height="26" rx="13"/><text x="12" y="3">Limeira · SP</text></g></g>
</svg>'''

if __name__ == "__main__":
    open("/tmp/br.svg", "w").write(svg())
