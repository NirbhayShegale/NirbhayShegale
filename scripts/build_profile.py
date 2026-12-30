"""Generate all Vidra Neo-Brutalist Swiss Kinetic SVG assets for Nirbhay Shegale's GitHub profile."""
from __future__ import annotations

import html
import math
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

# =============================================================================
# VIDRA NEO-BRUTALIST SWISS KINETIC DESIGN TOKENS (verbatim from Vidra Style.md)
# =============================================================================
VOID = "#000000"
DARK_SURFACE = "#0D0D0D"
PAPER = "#F4F4F4"
PAPER_MUTED = "#ECECEC"
WHITE = "#FFFFFF"
COBALT = "#0020EC"
COBALT_BRIGHT = "#0A2BFF"
COBALT_DEEP = "#0019BA"
VOLT = "#B8F400"
VOLT_HOVER = "#CCF933"
INK_STRONG = "#111111"
INK_BODY = "#1A1A1A"
INK_MUTED = "#525252"
DARK_MUTED = "#B3B3B3"
DARK_SUBTLE = "#8A8A8A"
BORDER_LIGHT = "#DCDCDC"
BORDER_DARK = "#262626"

# Cross-platform system font stacks (GitHub strips external @import fonts in <img>)
F_WIDE = "'Arial Black','Segoe UI Black','Helvetica Neue',Arial,sans-serif"
F_SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Helvetica Neue',Arial,sans-serif"
F_MONO = "ui-monospace,'SFMono-Regular','Cascadia Code',Consolas,'Liberation Mono',Menlo,monospace"

BASE_CSS = f"""
  text {{ font-family: {F_SANS}; }}
  .wide {{ font-family: {F_WIDE}; font-weight: 900; }}
  .cond {{ font-family: {F_SANS}; font-weight: 900; }}
  .mono {{ font-family: {F_MONO}; }}
  @keyframes reveal {{ from {{ opacity: 0; transform: translateY(12px); }} to {{ opacity: 1; transform: none; }} }}
  .up {{ animation: reveal .65s cubic-bezier(.22,1,.36,1) both; }}
  @keyframes pulse {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: .28; }} }}
  .blink {{ animation: pulse 1.2s steps(1) infinite; }}
  .pulse {{ animation: pulse 2.2s ease-in-out infinite; }}
  @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
  .spin-slow {{ animation: spin 26s linear infinite; }}
  @media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}
""".strip()


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def hazard_pattern(pid: str = "hz", stripe: int = 10) -> str:
    size = stripe * 2
    return (
        f'<pattern id="{pid}" width="{size}" height="{size}" patternUnits="userSpaceOnUse" '
        f'patternTransform="rotate(-45)">'
        f'<rect width="{stripe}" height="{size}" fill="{VOID}"/>'
        f'<rect x="{stripe}" width="{stripe}" height="{size}" fill="{VOLT}"/>'
        f"</pattern>"
    )


def starburst_points(cx: float, cy: float, points: int = 16, outer_r: float = 44, inner_r: float = 35) -> str:
    coords = []
    for i in range(points * 2):
        r = outer_r if i % 2 == 0 else inner_r
        angle = (math.pi * i) / points - math.pi / 2
        coords.append(f"{cx + r * math.cos(angle):.1f},{cy + r * math.sin(angle):.1f}")
    return " ".join(coords)


def pixel_x(x: float, y: float, cell: float = 7, color: str = VOID) -> str:
    c = cell
    return (
        f'<g transform="translate({x},{y})" fill="{color}">'
        f'<rect x="0" y="0" width="{c}" height="{c}"/>'
        f'<rect x="{2*c}" y="0" width="{c}" height="{c}"/>'
        f'<rect x="{c}" y="{c}" width="{c}" height="{c}"/>'
        f'<rect x="0" y="{2*c}" width="{c}" height="{c}"/>'
        f'<rect x="{2*c}" y="{2*c}" width="{c}" height="{c}"/>'
        f"</g>"
    )


def crosshair(x: float, y: float, size: float = 30, color: str = VOID) -> str:
    s = size / 36.0
    return (
        f'<g transform="translate({x},{y}) scale({s:.3f})" fill="none" stroke="{color}" stroke-width="1.8">'
        f'<circle cx="18" cy="18" r="11"/><circle cx="18" cy="18" r="3"/>'
        f'<line x1="18" y1="1" x2="18" y2="9"/><line x1="18" y1="27" x2="18" y2="35"/>'
        f'<line x1="1" y1="18" x2="9" y2="18"/><line x1="27" y1="18" x2="35" y2="18"/>'
        f"</g>"
    )


def wireframe_globe(x: float, y: float, size: float = 30, color: str = VOID) -> str:
    s = size / 36.0
    return (
        f'<g transform="translate({x},{y}) scale({s:.3f})" fill="none" stroke="{color}" stroke-width="1.8">'
        f'<circle cx="18" cy="18" r="14"/><ellipse cx="18" cy="18" rx="6.5" ry="14"/>'
        f'<line x1="4" y1="18" x2="32" y2="18"/>'
        f'<path d="M6.5 11.5C10 13 13.8 13.8 18 13.8C22.2 13.8 26 13 29.5 11.5"/>'
        f'<path d="M6.5 24.5C10 23 13.8 22.2 18 22.2C22.2 22.2 26 23 29.5 24.5"/>'
        f"</g>"
    )


def slash_ticks(x: float, y: float, count: int = 7, color: str = VOID, step: int = 11, h: int = 14) -> str:
    lines = "".join(
        f'<line x1="{i*step + 9}" y1="0" x2="{i*step}" y2="{h}"/>' for i in range(count)
    )
    return f'<g transform="translate({x},{y})" stroke="{color}" stroke-width="2.4">{lines}</g>'


def dot_matrix(x: float, y: float, cols: int = 2, rows: int = 5, color: str = VOID, size: int = 5, gap: int = 13) -> str:
    rects = "".join(
        f'<rect x="{c*gap}" y="{r*gap}" width="{size}" height="{size}"/>'
        for r in range(rows)
        for c in range(cols)
    )
    return f'<g transform="translate({x},{y})" fill="{color}">{rects}</g>'


def chamfer_tl_points(x: float, y: float, w: float, h: float, cut: float = 34) -> str:
    return f"{x+cut},{y} {x+w},{y} {x+w},{y+h} {x},{y+h} {x},{y+cut}"


def write_svg(filename: str, content: str) -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    path = ASSETS / filename
    path.write_text(content.strip() + "\n", encoding="utf-8")


# =============================================================================
# 1. HERO STAGE (1200 x 540)
# =============================================================================
def build_hero() -> None:
    w, h = 1200, 540
    extra_css = """
      @keyframes role {
        0%, 2% { opacity: 0; transform: translateY(10px); }
        6%, 30% { opacity: 1; transform: translateY(0); }
        34%, 100% { opacity: 0; transform: translateY(-10px); }
      }
      .role { opacity: 0; animation: role 9s cubic-bezier(.22,1,.36,1) infinite both; }
      @keyframes pkt1 { 0% { opacity: 0; transform: translate(0, 0); } 15% { opacity: 1; } 85% { opacity: 1; } 100% { opacity: 0; transform: translate(-102px, 68px); } }
      @keyframes pkt2 { 0% { opacity: 0; transform: translate(0, 0); } 15% { opacity: 1; } 85% { opacity: 1; } 100% { opacity: 0; transform: translate(0px, 68px); } }
      @keyframes pkt3 { 0% { opacity: 0; transform: translate(0, 0); } 15% { opacity: 1; } 85% { opacity: 1; } 100% { opacity: 0; transform: translate(102px, 68px); } }
      @keyframes pkt4 { 0% { opacity: 0; transform: translate(0, 0); } 15% { opacity: 1; } 85% { opacity: 1; } 100% { opacity: 0; transform: translate(0px, 68px); } }
      .p1 { animation: pkt1 2.4s linear infinite; }
      .p2 { animation: pkt2 2.4s linear .45s infinite; }
      .p3 { animation: pkt3 2.4s linear .9s infinite; }
      .p4 { animation: pkt4 2.4s linear 1.35s infinite; }
    """
    star_pts = starburst_points(0, 0, points=16, outer_r=46, inner_r=38)

    # Subtle graph paper micro-grid on Paper canvas
    grid_lines = ""
    for gx in range(40, 1180, 48):
        grid_lines += f'<line x1="{gx}" y1="54" x2="{gx}" y2="528" stroke="{VOID}" stroke-opacity=".035" stroke-width="1"/>'
    for gy in range(96, 528, 48):
        grid_lines += f'<line x1="2" y1="{gy}" x2="1190" y2="{gy}" stroke="{VOID}" stroke-opacity=".035" stroke-width="1"/>'

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Nirbhay Shegale — AI and ML Engineer: Multi-Agent Systems, Production RAG, FastAPI and LLMOps">
  <style>{BASE_CSS} {extra_css}</style>
  <defs>
    {hazard_pattern("hzHero", 9)}
    <clipPath id="heroClip"><rect x="2" y="2" width="1186" height="526"/></clipPath>
  </defs>

  <!-- Hard Neo-Brutalist Electric Cobalt Offset Shadow -->
  <rect x="10" y="10" width="1188" height="528" fill="{COBALT}"/>
  <!-- Primary Paper Canvas -->
  <rect x="2" y="2" width="1186" height="526" fill="{PAPER}" stroke="{VOID}" stroke-width="3"/>

  <g clip-path="url(#heroClip)">
    {grid_lines}

    <!-- TOP NAV MASTHEAD BAR (Vidra Pitch Black #000000) -->
    <rect x="2" y="2" width="1186" height="52" fill="{VOID}"/>
    <rect x="2" y="54" width="1186" height="2" fill="{VOID}"/>
    <rect x="24" y="16" width="8" height="24" fill="{VOLT}"/>
    <text class="wide" x="42" y="34" font-size="18" letter-spacing="1.5" fill="{WHITE}">NIRBHAY <tspan fill="{VOLT}">/</tspan> SHEGALE</text>
    <text class="mono" x="550" y="33" text-anchor="middle" font-size="12" font-weight="700" letter-spacing="2" fill="{DARK_MUTED}">B.E. AI &amp; ML &apos;27  ·  MUMBAI, INDIA</text>
    <!-- Right Volt CTA Pill -->
    <rect x="946" y="12" width="222" height="32" fill="{VOLT}"/>
    <circle class="pulse" cx="964" cy="28" r="4.5" fill="{VOID}"/>
    <text class="mono" x="978" y="33" font-size="12" font-weight="800" letter-spacing="1.2" fill="{VOID}">OPEN TO AI/ML ROLES ↗</text>

    <!-- MIDGROUND SIGNATURE VIDRA GRAPHICS (Cobalt Lightning Shard + Acid Brush X) -->
    <g transform="translate(612, 54)">
      <polygon points="168,0 326,0 218,224 316,224 114,474 4,474 142,270 40,270" fill="{COBALT}"/>
      <!-- Distressed print speckles -->
      <rect x="196" y="32" width="7" height="7" fill="{PAPER}" opacity=".25"/>
      <rect x="248" y="92" width="5" height="5" fill="{PAPER}" opacity=".3"/>
      <rect x="172" y="192" width="9" height="4" fill="{PAPER}" opacity=".24"/>
      <rect x="236" y="258" width="6" height="6" fill="{PAPER}" opacity=".28"/>
      <rect x="114" y="366" width="8" height="5" fill="{PAPER}" opacity=".24"/>
      <rect x="52" y="428" width="6" height="6" fill="{PAPER}" opacity=".28"/>
    </g>

    <!-- Acid Volt Dry-Brush X intersecting behind agent card -->
    <g transform="translate(888, 250)">
      <path d="M18 28 L44 10 L186 164 L160 188 L12 38 Z" fill="{VOLT}"/>
      <path d="M164 14 L190 36 L40 188 L14 166 Z" fill="{VOLT}"/>
      <polygon points="30,20 40,14 54,28 44,36" fill="{PAPER}" opacity=".35"/>
      <polygon points="154,154 176,174 166,182 146,162" fill="{PAPER}" opacity=".3"/>
    </g>

    <!-- LEFT TYPOGRAPHIC MONOLITH -->
    <g class="up">
      {pixel_x(38, 76, cell=6, color=VOID)}
      <text class="mono" x="68" y="91" font-size="12.5" font-weight="700" letter-spacing="2.2" fill="{INK_MUTED}">// AI ENGINEER · MULTI-AGENT &amp; RAG SYSTEMS</text>

      <!-- 4-Line Monumental Stacked Display (Vidra Law) -->
      <text class="wide" x="36" y="164" font-size="60" letter-spacing="-2.5" fill="{VOID}">I ARCHITECT.</text>
      <text class="wide" x="36" y="220" font-size="60" letter-spacing="-2.5" fill="{VOID}">I ORCHESTRATE.</text>
      <text class="wide" x="36" y="276" font-size="60" letter-spacing="-2.5" fill="{COBALT}">I SHIP AI</text>
      <text class="wide" x="36" y="332" font-size="60" letter-spacing="-2.5" fill="{VOID}">SYSTEMS.</text>

      <!-- Kinetic Role Ticker Bar (Void Surface + Volt Text + Hard Volt Shadow) -->
      <rect x="42" y="362" width="528" height="44" fill="{VOLT}"/>
      <rect x="38" y="356" width="528" height="44" fill="{VOID}"/>
      <text class="mono" x="54" y="384" font-size="14" font-weight="700" fill="{DARK_SUBTLE}">&gt;_</text>
      <g clip-path="url(#heroClip)">
        <text class="mono role" style="animation-delay:0s" x="84" y="384" font-size="16" font-weight="800" letter-spacing="1.4" fill="{VOLT}">MULTI-AGENT LANGGRAPH ARCHITECT<tspan class="blink"> █</tspan></text>
        <text class="mono role" style="animation-delay:3s" x="84" y="384" font-size="16" font-weight="800" letter-spacing="1.4" fill="{VOLT}">FAIL-CLOSED ENTERPRISE RAG<tspan class="blink"> █</tspan></text>
        <text class="mono role" style="animation-delay:6s" x="84" y="384" font-size="16" font-weight="800" letter-spacing="1.4" fill="{VOLT}">FASTAPI · DOCKER · LANGSMITH OPS<tspan class="blink"> █</tspan></text>
      </g>

      <!-- Swiss Lead Copy -->
      <text x="38" y="438" font-size="16.5" font-weight="600" fill="{INK_BODY}">I build production AI systems beyond notebooks — concurrent</text>
      <text x="38" y="462" font-size="16.5" font-weight="600" fill="{INK_BODY}">LangGraph agents, hybrid RBAC RAG &amp; observable FastAPI backends.</text>

      <!-- Bottom-left quick spec pills -->
      <rect x="38" y="482" width="142" height="26" fill="{VOID}"/>
      <text class="mono" x="109" y="499" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1.2" fill="{VOLT}">LANGGRAPH + RAG</text>
      <rect x="190" y="482" width="134" height="26" fill="{COBALT}"/>
      <text class="mono" x="257" y="499" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1.2" fill="{WHITE}">FASTAPI + DOCKER</text>
      <rect x="334" y="482" width="154" height="26" fill="{WHITE}" stroke="{VOID}" stroke-width="1.8"/>
      <text class="mono" x="411" y="499" text-anchor="middle" font-size="11" font-weight="700" letter-spacing="1.2" fill="{VOID}">AWS CLOUD CERTIFIED</text>
    </g>

    <!-- FOREGROUND BRUTALIST AGENT TOPOLOGY CARD (Center-Right) -->
    <g transform="translate(636, 112)">
      <!-- Hard offset black shadow -->
      <rect x="8" y="8" width="376" height="366" fill="{VOID}"/>
      <!-- Main Void container -->
      <rect x="0" y="0" width="376" height="366" fill="{DARK_SURFACE}" stroke="{VOID}" stroke-width="3"/>
      <!-- Card Header -->
      <rect x="0" y="0" width="376" height="38" fill="{VOID}"/>
      <line x1="0" y1="38" x2="376" y2="38" stroke="{BORDER_DARK}" stroke-width="1.5"/>
      <rect x="14" y="13" width="10" height="10" fill="{VOLT}"/>
      <text class="mono" x="32" y="23" font-size="11.5" font-weight="700" letter-spacing="1.5" fill="{WHITE}">AGENT_GRAPH.PY</text>
      <text class="mono" x="322" y="23" text-anchor="end" font-size="10.5" font-weight="700" letter-spacing="1" fill="{VOLT}">● 5 NODES</text>

      <!-- DAG Connector Edges (crisp 90-degree Swiss circuit lines) -->
      <g fill="none" stroke="{BORDER_DARK}" stroke-width="2">
        <path d="M188 100 L188 128 L86 128 L86 164"/>
        <path d="M188 100 L188 164"/>
        <path d="M188 100 L188 128 L290 128 L290 164"/>
        <path d="M86 218 L86 244 L188 244 L188 264"/>
        <path d="M188 218 L188 264"/>
        <path d="M290 218 L290 244 L188 244 L188 264"/>
      </g>
      <!-- Active highlight traces -->
      <g fill="none" stroke="{VOLT}" stroke-width="1.5" stroke-dasharray="4 6" opacity=".65">
        <path d="M188 100 L188 128 L86 128 L86 164"/>
        <path d="M188 100 L188 164"/>
        <path d="M188 100 L188 128 L290 128 L290 164"/>
      </g>

      <!-- Animated Telemetry Signal Packets -->
      <rect class="p1" x="184" y="96" width="8" height="8" fill="{VOLT}"/>
      <rect class="p2" x="184" y="96" width="8" height="8" fill="{COBALT_BRIGHT}"/>
      <rect class="p3" x="184" y="96" width="8" height="8" fill="{VOLT}"/>
      <rect class="p4" x="184" y="210" width="8" height="8" fill="{VOLT}"/>

      <!-- Node 01: PLANNER (Electric Cobalt) -->
      <rect x="96" y="56" width="184" height="44" fill="{COBALT}" stroke="{WHITE}" stroke-width="1.5"/>
      <text class="mono" x="188" y="74" text-anchor="middle" font-size="10" font-weight="700" letter-spacing="1.5" fill="{VOLT}">01 // SUPERVISOR</text>
      <text class="cond" x="188" y="92" text-anchor="middle" font-size="15" letter-spacing="1" fill="{WHITE}">TASK PLANNER</text>

      <!-- Async fan-out label -->
      <rect x="128" y="118" width="120" height="20" fill="{VOID}" stroke="{VOLT}" stroke-width="1.2"/>
      <text class="mono" x="188" y="132" text-anchor="middle" font-size="9.5" font-weight="700" fill="{VOLT}">asyncio.gather()</text>

      <!-- Parallel Worker Nodes 02, 03, 04 -->
      <rect x="34" y="164" width="104" height="54" fill="{VOID}" stroke="{VOLT}" stroke-width="1.6"/>
      <text class="mono" x="86" y="184" text-anchor="middle" font-size="9.5" font-weight="700" fill="{VOLT}">02</text>
      <text class="cond" x="86" y="204" text-anchor="middle" font-size="13" fill="{WHITE}">HYBRID RAG</text>

      <rect x="144" y="164" width="88" height="54" fill="{VOID}" stroke="{COBALT_BRIGHT}" stroke-width="1.6"/>
      <text class="mono" x="188" y="184" text-anchor="middle" font-size="9.5" font-weight="700" fill="{DARK_MUTED}">03</text>
      <text class="cond" x="188" y="204" text-anchor="middle" font-size="13" fill="{WHITE}">ANALYST</text>

      <rect x="238" y="164" width="104" height="54" fill="{VOID}" stroke="{VOLT}" stroke-width="1.6"/>
      <text class="mono" x="290" y="184" text-anchor="middle" font-size="9.5" font-weight="700" fill="{VOLT}">04</text>
      <text class="cond" x="290" y="204" text-anchor="middle" font-size="13" fill="{WHITE}">CRITIC EVAL</text>

      <!-- Node 05: SYNTHESIS OUTPUT (Acid Volt Solid) -->
      <rect x="64" y="264" width="248" height="44" fill="{VOLT}"/>
      <text class="mono" x="188" y="281" text-anchor="middle" font-size="10" font-weight="800" letter-spacing="1.4" fill="{VOID}">05 // PYDANTIC VERIFIED</text>
      <text class="cond" x="188" y="299" text-anchor="middle" font-size="15" letter-spacing=".8" fill="{VOID}">PRODUCTION OUTPUT ↗</text>

      <!-- Bottom Telemetry Bar -->
      <line x1="0" y1="322" x2="376" y2="322" stroke="{BORDER_DARK}" stroke-width="1.5"/>
      <text class="mono" x="16" y="341" font-size="10" font-weight="700" fill="{DARK_MUTED}">TRACE: <tspan fill="{VOLT}">LANGSMITH</tspan></text>
      <text class="mono" x="188" y="341" text-anchor="middle" font-size="10" font-weight="700" fill="{DARK_MUTED}">API: <tspan fill="{WHITE}">FASTAPI</tspan></text>
      <text class="mono" x="360" y="341" text-anchor="end" font-size="10" font-weight="700" fill="{DARK_MUTED}">CTR: <tspan fill="{VOLT}">DOCKER</tspan></text>

      <!-- Industrial Hazard Stripe Footer -->
      <rect x="0" y="352" width="376" height="14" fill="url(#hzHero)"/>
    </g>

    <!-- 16-POINT BLACK STARBURST SEAL BADGE (rotating gently!) -->
    <g transform="translate(1018, 102)">
      <g class="spin-slow"><polygon points="{starburst_points(0, 0, points=16, outer_r=41, inner_r=34)}" fill="{VOID}" stroke="{VOLT}" stroke-width="1.5"/></g>
      <text class="mono" x="0" y="-7" text-anchor="middle" font-size="9" font-weight="800" letter-spacing=".8" fill="{WHITE}">AI / ML</text>
      <text class="cond" x="0" y="8" text-anchor="middle" font-size="12.5" fill="{VOLT}">ENG &apos;27</text>
      <text class="mono" x="0" y="21" text-anchor="middle" font-size="11.5" font-weight="800" fill="{VOLT}">↗</text>
    </g>

    <!-- FAR-RIGHT TECHNICAL METADATA RAIL (Verbatim Vidra Style.md) -->
    <line x1="1064" y1="54" x2="1064" y2="528" stroke="{VOID}" stroke-opacity=".14" stroke-width="1.2"/>
    {crosshair(1134, 78, size=32, color=VOID)}
    <g text-anchor="end">
      <text class="mono" x="1166" y="156" font-size="10.5" font-weight="800" letter-spacing="1.4" fill="{INK_STRONG}">AGENTIC</text>
      <text class="mono" x="1166" y="172" font-size="10.5" font-weight="800" letter-spacing="1.4" fill="{COBALT}">HYBRID RAG</text>
      <text class="mono" x="1166" y="188" font-size="10.5" font-weight="800" letter-spacing="1.4" fill="{INK_STRONG}">LLMOps</text>
    </g>
    {slash_ticks(1082, 224, count=7, color=VOID, step=11, h=14)}
    {dot_matrix(1142, 272, cols=2, rows=5, color=VOID, size=5, gap=13)}
    <rect x="1152" y="370" width="36" height="54" fill="{COBALT}"/>
    <rect x="1168" y="424" width="20" height="20" fill="{VOLT}"/>
    {wireframe_globe(1134, 474, size=32, color=VOID)}
  </g>
</svg>
"""
    write_svg("hero.svg", svg)


# =============================================================================
# 2. NEO-BRUTALIST ACTION BUTTONS (0px corners, 4px hard shadow, ↗ arrow)
# =============================================================================
def build_buttons() -> None:
    specs = [
        ("btn-portfolio.svg", "PORTFOLIO", VOLT, VOID, VOID, COBALT, VOID),
        ("btn-linkedin.svg", "LINKEDIN", COBALT, WHITE, VOID, VOLT, VOLT),
        ("btn-email.svg", "EMAIL ME", VOID, WHITE, VOLT, VOLT, VOLT),
        ("btn-github.svg", "ALL REPOS", PAPER, VOID, VOID, COBALT, COBALT),
    ]
    for fname, label, bg, fg, border, shadow, arrow_c in specs:
        svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="194" height="48" viewBox="0 0 194 48" role="img" aria-label="{esc(label)}">
  <style>text {{ font-family: {F_MONO}; }}</style>
  <rect x="5" y="5" width="187" height="41" fill="{shadow}"/>
  <rect x="1.5" y="1.5" width="187" height="41" fill="{bg}" stroke="{border}" stroke-width="2.2"/>
  <rect x="11" y="12" width="5.5" height="20" fill="{arrow_c}"/>
  <text x="27" y="27" font-size="13" font-weight="800" letter-spacing="1.6" fill="{fg}">{esc(label)}</text>
  <text x="174" y="28" text-anchor="end" font-size="16.5" font-weight="900" fill="{arrow_c}">↗</text>
</svg>
"""
        write_svg(fname, svg)


# =============================================================================
# 3. EDUCATION & IDENTITY STRIP (1200 x 84)
# =============================================================================
def build_edu_strip() -> None:
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="84" viewBox="0 0 1200 84" role="img" aria-label="B.E. in Artificial Intelligence and Machine Learning, Universal College of Engineering, Mumbai University (2023 to 2027)">
  <style>{BASE_CSS}</style>
  <defs>{hazard_pattern("hzEdu", 8)}</defs>
  <rect x="6" y="6" width="1190" height="74" fill="{COBALT}"/>
  <rect x="1.5" y="1.5" width="1190" height="74" fill="{VOID}" stroke="{BORDER_DARK}" stroke-width="2"/>
  <rect x="1.5" y="1.5" width="150" height="74" fill="{VOLT}"/>
  <text class="mono" x="76.5" y="36" text-anchor="middle" font-size="13" font-weight="900" letter-spacing="1.8" fill="{VOID}">EDUCATION</text>
  <text class="mono" x="76.5" y="57" text-anchor="middle" font-size="11.5" font-weight="800" letter-spacing="1.2" fill="{COBALT}">B.E. AI &amp; ML</text>
  <text class="wide" x="174" y="36" font-size="19.5" letter-spacing=".5" fill="{WHITE}">B.E. ARTIFICIAL INTELLIGENCE &amp; MACHINE LEARNING</text>
  <text class="mono" x="174" y="59" font-size="12.5" font-weight="700" letter-spacing="1" fill="{DARK_MUTED}">UNIVERSAL COLLEGE OF ENGINEERING  ·  MUMBAI UNIVERSITY  ·  BORIVALI, MUMBAI</text>
  <rect x="1028" y="20" width="116" height="36" fill="{DARK_SURFACE}" stroke="{VOLT}" stroke-width="1.8"/>
  <text class="mono" x="1086" y="43" text-anchor="middle" font-size="13" font-weight="800" letter-spacing="1" fill="{VOLT}">2023–2027</text>
  <rect x="1158" y="1.5" width="33.5" height="74" fill="url(#hzEdu)"/>
</svg>
"""
    write_svg("edu-strip.svg", svg)


# =============================================================================
# 4. SECTION HEADERS (1200 x 92) — Alternating Vidra Polarity
# =============================================================================
def build_section_headers() -> None:
    headers = [
        ("h-projects.svg", "01", "FEATURED AI SYSTEMS", "06 SHIPPED REPOS ↗", "dark"),
        ("h-builds.svg", "02", "PRODUCTION PLATFORMS", "FULL-STACK AI ↗", "light"),
        ("h-pillars.svg", "03", "ENGINEERING ARCHITECTURE", "SYSTEMS FIRST", "dark"),
        ("h-stack.svg", "04", "TOOLS & AI STACK", "END-TO-END", "light"),
        ("h-milestones.svg", "05", "ROADMAP & CREDENTIALS", "AWS CERTIFIED", "dark"),
        ("h-activity.svg", "06", "LIVE GITHUB TELEMETRY", "AUTO-SYNC 6H", "light"),
    ]
    for fname, num, title, badge, mode in headers:
        if mode == "dark":
            bg, fg, idx_bg, idx_fg = VOID, WHITE, VOLT, VOID
            line_c, pulse_c, shadow_c, border_c = VOLT, VOLT, COBALT, BORDER_DARK
            badge_bg, badge_fg, badge_b = DARK_SURFACE, VOLT, VOLT
        else:
            bg, fg, idx_bg, idx_fg = PAPER, VOID, COBALT, WHITE
            line_c, pulse_c, shadow_c, border_c = COBALT, COBALT, COBALT, VOID
            badge_bg, badge_fg, badge_b = VOID, VOLT, VOID

        title_end = 104 + len(title) * 19.5
        track_x = max(560, int(title_end) + 28)
        track_w = max(140, 968 - track_x)
        run_css = f"@keyframes scan {{ 0% {{ transform: translateX(0); }} 100% {{ transform: translateX({track_w - 14}px); }} }} .scan {{ animation: scan 3.4s cubic-bezier(.22,1,.36,1) infinite alternate; }}"

        svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="92" viewBox="0 0 1200 92" role="img" aria-label="{esc(num + ' ' + title)}">
  <style>{BASE_CSS} {run_css}</style>
  <rect x="6" y="14" width="1190" height="68" fill="{shadow_c}"/>
  <rect x="1.5" y="10" width="1190" height="68" fill="{bg}" stroke="{border_c}" stroke-width="2.5"/>
  <!-- Sharp Index Block -->
  <rect x="1.5" y="10" width="76" height="68" fill="{idx_bg}" stroke="{border_c}" stroke-width="2"/>
  <text class="wide" x="39.5" y="55" text-anchor="middle" font-size="28" fill="{idx_fg}">{num}</text>
  <!-- Monumental Section Heading -->
  <text class="wide" x="98" y="54" font-size="28" letter-spacing=".8" fill="{fg}">{esc(title)}</text>
  <!-- Kinetic Scanner Track -->
  <rect x="{track_x}" y="43" width="{track_w}" height="3" fill="{line_c}" opacity=".32"/>
  <rect class="scan" x="{track_x}" y="38" width="14" height="13" fill="{pulse_c}"/>
  <!-- Right Metadata Tag -->
  <rect x="986" y="25" width="188" height="38" fill="{badge_bg}" stroke="{badge_b}" stroke-width="1.8"/>
  <text class="mono" x="1080" y="49" text-anchor="middle" font-size="12" font-weight="800" letter-spacing="1.4" fill="{badge_fg}">{esc(badge)}</text>
</svg>
"""
        write_svg(fname, svg)


# =============================================================================
# 5. SIX FEATURED AI PROJECT CARDS (600 x 420 each, 2-up at width="49%")
# =============================================================================
def project_glyph(kind: str, stroke: str, accent: str) -> str:
    if kind == "agents":
        # 5-node parallel fan-out graph
        return (
            f'<g stroke="{stroke}" stroke-width="2.2" fill="none">'
            f'<line x1="26" y1="12" x2="10" y2="28"/><line x1="26" y1="12" x2="26" y2="28"/><line x1="26" y1="12" x2="42" y2="28"/>'
            f'<line x1="10" y1="28" x2="26" y2="44"/><line x1="26" y1="28" x2="26" y2="44"/><line x1="42" y1="28" x2="26" y2="44"/>'
            f'<rect x="21" y="6" width="10" height="10" fill="{accent}" stroke="{stroke}"/>'
            f'<rect x="5" y="23" width="10" height="10" fill="{stroke}"/><rect x="21" y="23" width="10" height="10" fill="{stroke}"/><rect x="37" y="23" width="10" height="10" fill="{stroke}"/>'
            f'<rect x="21" y="39" width="10" height="10" fill="{accent}" stroke="{stroke}"/>'
            f"</g>"
        )
    if kind == "hive":
        # Supervisor-Critic feedback loop
        return (
            f'<g stroke="{stroke}" stroke-width="2.2" fill="none">'
            f'<polygon points="26,6 44,16 44,36 26,46 8,36 8,16"/>'
            f'<polygon points="26,15 36,21 36,31 26,37 16,31 16,21" fill="{accent}"/>'
            f'<line x1="26" y1="6" x2="26" y2="15"/><line x1="44" y1="36" x2="36" y2="31"/><line x1="8" y1="36" x2="16" y2="31"/>'
            f"</g>"
        )
    if kind == "shield":
        # Fail-closed RBAC shield + vector gate
        return (
            f'<g stroke="{stroke}" stroke-width="2.2" fill="none">'
            f'<polygon points="26,5 44,12 44,28 26,47 8,28 8,12"/>'
            f'<rect x="19" y="22" width="14" height="12" fill="{accent}"/>'
            f'<path d="M22 22 V17 A4 4 0 0 1 30 17 V22"/>'
            f"</g>"
        )
    if kind == "video":
        # Video frame + hybrid search lens
        return (
            f'<g stroke="{stroke}" stroke-width="2.2" fill="none">'
            f'<rect x="6" y="10" width="40" height="28"/>'
            f'<polygon points="22,17 34,24 22,31" fill="{accent}"/>'
            f'<line x1="6" y1="44" x2="46" y2="44"/><rect x="14" y="41" width="14" height="6" fill="{stroke}"/>'
            f"</g>"
        )
    if kind == "sql":
        # Stacked relational database cylinder/blocks + query arrow
        return (
            f'<g stroke="{stroke}" stroke-width="2.2" fill="none">'
            f'<rect x="8" y="8" width="36" height="9" fill="{accent}"/>'
            f'<rect x="8" y="21" width="36" height="9"/>'
            f'<rect x="8" y="34" width="24" height="9"/>'
            f'<path d="M36 35 L44 39 L36 43" fill="{accent}"/>'
            f"</g>"
        )
    # churn / SHAP attribution bars
    return (
        f'<g stroke="{stroke}" stroke-width="2" fill="none">'
        f'<line x1="26" y1="7" x2="26" y2="45"/>'
        f'<rect x="26" y="10" width="18" height="7" fill="{accent}"/>'
        f'<rect x="10" y="22" width="16" height="7" fill="{stroke}"/>'
        f'<rect x="26" y="34" width="13" height="7" fill="{accent}"/>'
        f"</g>"
    )


def build_projects() -> None:
    projects = [
        {
            "file": "proj-alphalens.svg",
            "num": "01",
            "category": "MULTI-AGENT EQUITY RESEARCH",
            "title": "ALPHALENS",
            "kpi": "5 PARALLEL AGENTS  //  LANGSMITH TRACED",
            "lines": [
                "Concurrent 5-agent LangGraph research desk via",
                "asyncio.gather with strict per-agent error isolation,",
                "Pydantic-validated memos & token cost observability.",
            ],
            "tags": ["LangGraph", "LangSmith", "FastAPI", "Pydantic", "Docker"],
            "status": "END-TO-END SYSTEM",
            "cta": "VIEW REPO ↗",
            "glyph": "agents",
            "theme": "void_cobalt",
        },
        {
            "file": "proj-hiveresearch.svg",
            "num": "02",
            "category": "AUTONOMOUS RESEARCH ENGINE",
            "title": "HIVERESEARCH",
            "kpi": "PLANNER → CRITIC LOOP  //  PG CHECKPOINT",
            "lines": [
                "5-agent async LangGraph pipeline decomposing complex",
                "questions into parallel web research tasks with",
                "iterative Critic self-evaluation & FastAPI backend.",
            ],
            "tags": ["LangGraph", "Groq", "Tavily", "FastAPI", "PostgreSQL"],
            "status": "LIVE ON STREAMLIT",
            "cta": "VIEW LIVE DEMO ↗",
            "glyph": "hive",
            "theme": "cobalt_volt",
        },
        {
            "file": "proj-rbac-rag.svg",
            "num": "03",
            "category": "FAIL-CLOSED SECURITY RAG",
            "title": "ENTERPRISE RBAC RAG",
            "kpi": "PRE-RETRIEVAL ACL  //  COHERE RERANK v3.5",
            "lines": [
                "Multi-source RAG (Slack, Gmail, Jira, Confluence) with",
                "mandatory fail-closed RBAC pre-filtering across Qdrant",
                "dense vectors, BM25 sparse search & isolated memory.",
            ],
            "tags": ["Qdrant", "BM25", "Cohere", "LangGraph", "FastAPI"],
            "status": "ZERO-LEAKAGE ACL",
            "cta": "VIEW REPO ↗",
            "glyph": "shield",
            "theme": "paper_cobalt",
        },
        {
            "file": "proj-yt-rag.svg",
            "num": "04",
            "category": "HYBRID TRANSCRIPT QA",
            "title": "YOUTUBE VIDEO RAG",
            "kpi": "CHROMA + BM25 + MULTI-QUERY RETRIEVER",
            "lines": [
                "Grounded transcript Q&A blending Chroma dense search,",
                "BM25 lexical matching, Cohere reranking & multi-turn",
                "LangGraph chat history deployed via Docker on Render.",
            ],
            "tags": ["ChromaDB", "BM25", "Cohere", "LangGraph", "Render"],
            "status": "LIVE ON STREAMLIT",
            "cta": "VIEW LIVE DEMO ↗",
            "glyph": "video",
            "theme": "volt_void",
        },
        {
            "file": "proj-sql-agent.svg",
            "num": "05",
            "category": "SCHEMA-AWARE NL2SQL",
            "title": "TEXT-TO-SQL AGENT",
            "kpi": "CLARIFICATION ENGINE  //  STATEFUL GRAPH",
            "lines": [
                "Stateful LangGraph agent translating natural language",
                "into executable SQL with schema-aware routing and",
                "ambiguity clarification over PostgreSQL & Supabase.",
            ],
            "tags": ["LangGraph", "LangChain", "PostgreSQL", "Supabase", "FastAPI"],
            "status": "REST API READY",
            "cta": "VIEW REPO ↗",
            "glyph": "sql",
            "theme": "void_volt",
        },
        {
            "file": "proj-churn.svg",
            "num": "06",
            "category": "EXPLAINABLE ML + LLM",
            "title": "CHURN AI & RETENTION",
            "kpi": "81% ACCURACY (VS 73%)  //  SHAP + LLAMA 3.1",
            "lines": [
                "Gradient Boosting telco churn classifier paired with",
                "SHAP TreeExplainer attribution & Llama 3.1 8B chain",
                "synthesizing structured retention playbooks via API.",
            ],
            "tags": ["scikit-learn", "SHAP", "Llama 3.1", "FastAPI", "Supabase"],
            "status": "LIVE ON STREAMLIT",
            "cta": "VIEW LIVE DEMO ↗",
            "glyph": "churn",
            "theme": "paper_volt",
        },
    ]

    themes = {
        "void_cobalt": dict(
            bg=VOID, border=BORDER_DARK, shadow=COBALT,
            idx_bg=COBALT, idx_fg=WHITE,
            cat_fg=VOLT, title_fg=WHITE, body_fg=DARK_MUTED,
            kpi_bg=DARK_SURFACE, kpi_border=COBALT_BRIGHT, kpi_fg=VOLT,
            tag_bg=DARK_SURFACE, tag_border=BORDER_DARK, tag_fg=WHITE,
            foot_bg=VOLT, foot_fg=VOID, foot_dot=VOID, foot_cta=VOID,
            glyph_bg=DARK_SURFACE, glyph_border=COBALT_BRIGHT, glyph_stroke=WHITE, glyph_accent=VOLT,
            shard=COBALT, chamfer=False,
        ),
        "cobalt_volt": dict(
            bg=COBALT, border=VOID, shadow=VOLT,
            idx_bg=VOLT, idx_fg=VOID,
            cat_fg=VOLT, title_fg=WHITE, body_fg="#E5E9FF",
            kpi_bg=VOID, kpi_border=VOLT, kpi_fg=VOLT,
            tag_bg=COBALT_DEEP, tag_border=WHITE, tag_fg=WHITE,
            foot_bg=VOID, foot_fg=WHITE, foot_dot=VOLT, foot_cta=VOLT,
            glyph_bg=VOID, glyph_border=VOLT, glyph_stroke=WHITE, glyph_accent=VOLT,
            shard=COBALT_DEEP, chamfer=True,
        ),
        "paper_cobalt": dict(
            bg=PAPER, border=VOID, shadow=COBALT,
            idx_bg=VOID, idx_fg=VOLT,
            cat_fg=COBALT, title_fg=VOID, body_fg=INK_BODY,
            kpi_bg=WHITE, kpi_border=VOID, kpi_fg=COBALT,
            tag_bg=WHITE, tag_border=VOID, tag_fg=INK_STRONG,
            foot_bg=VOID, foot_fg=WHITE, foot_dot=VOLT, foot_cta=VOLT,
            glyph_bg=WHITE, glyph_border=VOID, glyph_stroke=VOID, glyph_accent=COBALT,
            shard=PAPER_MUTED, chamfer=False,
        ),
        "volt_void": dict(
            bg=VOLT, border=VOID, shadow=COBALT,
            idx_bg=VOID, idx_fg=VOLT,
            cat_fg=VOID, title_fg=VOID, body_fg=INK_STRONG,
            kpi_bg=VOID, kpi_border=VOID, kpi_fg=VOLT,
            tag_bg=PAPER, tag_border=VOID, tag_fg=VOID,
            foot_bg=VOID, foot_fg=WHITE, foot_dot=VOLT, foot_cta=VOLT,
            glyph_bg=VOID, glyph_border=VOID, glyph_stroke=WHITE, glyph_accent=VOLT,
            shard="#A6DC00", chamfer=False,
        ),
        "void_volt": dict(
            bg=VOID, border=BORDER_DARK, shadow=VOLT,
            idx_bg=VOLT, idx_fg=VOID,
            cat_fg=VOLT, title_fg=WHITE, body_fg=DARK_MUTED,
            kpi_bg=COBALT, kpi_border=COBALT, kpi_fg=WHITE,
            tag_bg=DARK_SURFACE, tag_border=BORDER_DARK, tag_fg=WHITE,
            foot_bg=COBALT, foot_fg=WHITE, foot_dot=VOLT, foot_cta=VOLT,
            glyph_bg=DARK_SURFACE, glyph_border=VOLT, glyph_stroke=WHITE, glyph_accent=VOLT,
            shard=DARK_SURFACE, chamfer=True,
        ),
        "paper_volt": dict(
            bg=PAPER, border=VOID, shadow=COBALT,
            idx_bg=COBALT, idx_fg=WHITE,
            cat_fg=COBALT, title_fg=VOID, body_fg=INK_BODY,
            kpi_bg=COBALT, kpi_border=VOID, kpi_fg=WHITE,
            tag_bg=WHITE, tag_border=VOID, tag_fg=INK_STRONG,
            foot_bg=VOLT, foot_fg=VOID, foot_dot=VOID, foot_cta=VOID,
            glyph_bg=VOID, glyph_border=VOID, glyph_stroke=WHITE, glyph_accent=VOLT,
            shard=PAPER_MUTED, chamfer=False,
        ),
    }

    for idx, p in enumerate(projects):
        t = themes[p["theme"]]
        w, h = 600, 424
        cw, ch = 588, 412

        if t["chamfer"]:
            shadow_shape = f'<polygon points="{chamfer_tl_points(9, 9, cw, ch, 26)}" fill="{t["shadow"]}"/>'
            border_shape = f'<polygon points="{chamfer_tl_points(2, 2, cw, ch, 26)}" fill="none" stroke="{t["border"]}" stroke-width="2.5"/>'
            clip_shape = f'<polygon points="{chamfer_tl_points(2, 2, cw, ch, 26)}"/>'
        else:
            shadow_shape = f'<rect x="9" y="9" width="{cw}" height="{ch}" fill="{t["shadow"]}"/>'
            border_shape = f'<rect x="2" y="2" width="{cw}" height="{ch}" fill="none" stroke="{t["border"]}" stroke-width="2.5"/>'
            clip_shape = f'<rect x="2" y="2" width="{cw}" height="{ch}"/>'

        # Diagonal structural background accent shard
        bg_shard = (
            f'<polygon points="440,2 590,2 590,210 380,2" fill="{t["shard"]}" opacity=".45"/>'
            f'<line x1="2" y1="352" x2="590" y2="352" stroke="{t["border"]}" stroke-width="2"/>'
        )

        # Tags row (auto-measured cleanly)
        tags_svg = ""
        tx = 28
        for tag in p["tags"]:
            tw = max(72, len(tag) * 9 + 22)
            if tx + tw > 564:
                break
            tags_svg += (
                f'<rect x="{tx}" y="302" width="{tw}" height="30" fill="{t["tag_bg"]}" stroke="{t["tag_border"]}" stroke-width="1.5"/>'
                f'<text class="mono" x="{tx + tw/2:.1f}" y="321" text-anchor="middle" font-size="12" font-weight="700" fill="{t["tag_fg"]}">{esc(tag)}</text>'
            )
            tx += tw + 9

        lines_svg = "".join(
            f'<text x="28" y="{212 + i*26}" font-size="17.5" font-weight="500" fill="{t["body_fg"]}">{esc(line)}</text>'
            for i, line in enumerate(p["lines"])
        )

        idx_x = 34 if t["chamfer"] else 28
        cat_x = idx_x + 62
        title_size = 28 if len(p["title"]) <= 14 else 24

        svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(p['title'])}: {esc(' '.join(p['lines']))}">
  <style>{BASE_CSS}</style>
  <defs><clipPath id="pc{idx}">{clip_shape}</clipPath></defs>

  {shadow_shape}
  <g clip-path="url(#pc{idx})">
    <rect x="2" y="2" width="{cw}" height="{ch}" fill="{t['bg']}"/>
    {bg_shard}

    <!-- Top Header Row -->
    <g class="up" style="animation-delay:{idx * 0.06:.2f}s">
      <rect x="{idx_x}" y="26" width="48" height="48" fill="{t['idx_bg']}" stroke="{VOID}" stroke-width="1.5"/>
      <text class="wide" x="{idx_x + 24}" y="58" text-anchor="middle" font-size="22" fill="{t['idx_fg']}">{p['num']}</text>

      <text class="mono" x="{cat_x}" y="44" font-size="11.5" font-weight="800" letter-spacing="1.8" fill="{t['cat_fg']}">{esc(p['category'])}</text>
      <text class="wide" x="{cat_x}" y="76" font-size="{title_size}" letter-spacing="-.3" fill="{t['title_fg']}">{esc(p['title'])}</text>

      <!-- Architectural Geometric Glyph Badge -->
      <g transform="translate(506, 26)">
        <rect x="0" y="0" width="54" height="54" fill="{t['glyph_bg']}" stroke="{t['glyph_border']}" stroke-width="1.8"/>
        <g transform="translate(1, 1)">{project_glyph(p['glyph'], t['glyph_stroke'], t['glyph_accent'])}</g>
      </g>

      <!-- KPI Strip -->
      <rect x="28" y="132" width="532" height="36" fill="{t['kpi_bg']}" stroke="{t['kpi_border']}" stroke-width="1.6"/>
      <rect x="28" y="132" width="7" height="36" fill="{VOLT if t['kpi_bg'] != VOLT else COBALT}"/>
      <text class="mono" x="48" y="155" font-size="12.5" font-weight="800" letter-spacing="1.3" fill="{t['kpi_fg']}">{esc(p['kpi'])}</text>

      <!-- Engineering Description -->
      {lines_svg}

      <!-- Tech Stack 0px Chips -->
      {tags_svg}
    </g>

    <!-- Bottom Metadata Footer Bar (Vidra Signature) -->
    <rect x="2" y="352" width="{cw}" height="62" fill="{t['foot_bg']}"/>
    <circle class="pulse" cx="34" cy="383" r="5" fill="{t['foot_dot']}"/>
    <text class="mono" x="49" y="388" font-size="12.5" font-weight="800" letter-spacing="1.4" fill="{t['foot_fg']}">{esc(p['status'])}</text>
    <text class="mono" x="562" y="389" text-anchor="end" font-size="14" font-weight="900" letter-spacing="1.2" fill="{t['foot_cta']}">{esc(p['cta'])}</text>
  </g>
  {border_shape}
</svg>
"""
        write_svg(p["file"], svg)


# =============================================================================
# 6. PRODUCTION PLATFORM SPOTLIGHTS (VIDRA & NOVA — 1200 x 288)
#    Modeled directly on Vidra's Asymmetric Case Study 30/70 Chamfer Split!
# =============================================================================
def build_platforms() -> None:
    # 01: VIDRA
    vidra = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="292" viewBox="0 0 1200 292" role="img" aria-label="Vidra — Creator Studio and Virality Intelligence Platform built with Next.js 16, FastAPI, Supabase, and Google Gemini">
  <style>{BASE_CSS}</style>
  <defs>{hazard_pattern("hzVidra", 9)}</defs>

  <!-- Hard Offset Shadow -->
  <rect x="8" y="8" width="1188" height="278" fill="{VOLT}"/>
  <!-- Outer Paper Base -->
  <rect x="2" y="2" width="1188" height="278" fill="{PAPER}" stroke="{VOID}" stroke-width="2.8"/>

  <!-- Left 30% Index Column (#F4F4F4 Paper) -->
  <g class="up">
    {pixel_x(28, 24, cell=5, color=VOID)}
    <text class="mono" x="54" y="36" font-size="11.5" font-weight="800" letter-spacing="1.8" fill="{COBALT}">PRODUCTION COLLAB</text>
    <text class="wide" x="28" y="108" font-size="56" fill="{COBALT}">01</text>
    <text class="wide" x="28" y="150" font-size="28" letter-spacing=".4" fill="{VOID}">VIDRA STUDIO</text>
    <text class="mono" x="28" y="176" font-size="12" font-weight="700" fill="{INK_MUTED}">NEXT.JS 16 · FASTAPI · GEMINI</text>
    <text class="mono" x="28" y="196" font-size="12" font-weight="700" fill="{INK_MUTED}">SUPABASE · YOUTUBE OAUTH2</text>

    <!-- Bottom Badge -->
    <rect x="28" y="224" width="268" height="34" fill="{VOID}"/>
    <text class="mono" x="162" y="246" text-anchor="middle" font-size="11.5" font-weight="800" letter-spacing="1.2" fill="{VOLT}">THIS PROFILE&apos;S DESIGN DNA ↗</text>
  </g>

  <!-- Right 70% Showcase Panel (#0020EC Electric Cobalt with signature 45° Top-Left Chamfer!) -->
  <polygon points="{chamfer_tl_points(348, 2, 842, 278, 42)}" fill="{COBALT}"/>
  <line x1="348" y1="44" x2="390" y2="2" stroke="{VOID}" stroke-width="2.5"/>

  <g class="up" style="animation-delay:.1s">
    <text class="mono" x="404" y="42" font-size="12" font-weight="800" letter-spacing="2" fill="{VOLT}">CREATOR STUDIO &amp; VIRALITY INTELLIGENCE PLATFORM</text>
    <text x="404" y="78" font-size="18.5" font-weight="600" fill="{WHITE}">Full-stack YouTube creator AI workspace for virality concept scoring,</text>
    <text x="404" y="104" font-size="18.5" font-weight="600" fill="{WHITE}">creator-voice scripting, competitor 3x+ outlier detection &amp; retention sync.</text>
    <text x="404" y="130" font-size="16" fill="#DCE2FF">Engineered persistent channel AI memory (~600 tokens) + hash-based 24h cache for $0 repeat calls.</text>

    <!-- 3-Column Inline KPI Strip -->
    <line x1="404" y1="154" x2="1156" y2="154" stroke="{WHITE}" stroke-opacity=".28" stroke-width="1.5"/>

    <text class="wide" x="404" y="202" font-size="34" fill="{VOLT}">~600</text>
    <text class="mono" x="404" y="224" font-size="11" font-weight="700" letter-spacing="1.2" fill="{WHITE}">TOKEN AI MEMORY</text>

    <text class="wide" x="616" y="202" font-size="34" fill="{WHITE}">$0</text>
    <text class="mono" x="616" y="224" font-size="11" font-weight="700" letter-spacing="1.2" fill="{VOLT}">24H HASHED CACHE</text>

    <text class="wide" x="814" y="202" font-size="34" fill="{WHITE}">11</text>
    <text class="mono" x="814" y="224" font-size="11" font-weight="700" letter-spacing="1.2" fill="{VOLT}">REALTIME PG TABLES</text>

    <!-- Right Architectural Accent Block -->
    <rect x="1008" y="170" width="148" height="60" fill="{VOID}" stroke="{VOLT}" stroke-width="1.8"/>
    <text class="mono" x="1082" y="196" text-anchor="middle" font-size="11" font-weight="800" letter-spacing="1" fill="{VOLT}">NEO-BRUTALIST</text>
    <text class="mono" x="1082" y="216" text-anchor="middle" font-size="11" font-weight="700" fill="{WHITE}">SWISS KINETIC</text>
  </g>

  <!-- Bottom Industrial Hazard Bar inside right panel -->
  <rect x="348" y="264" width="842" height="16" fill="url(#hzVidra)"/>
  <rect x="2" y="2" width="1188" height="278" fill="none" stroke="{VOID}" stroke-width="2.8"/>
</svg>
"""
    write_svg("build-vidra.svg", vidra)

    # 02: NOVA PERSONAL AI
    nova = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="292" viewBox="0 0 1200 292" role="img" aria-label="Nova — Hybrid Personal AI Assistant and Productivity Platform on a zero-dollar cloud stack">
  <style>{BASE_CSS}</style>
  <defs>{hazard_pattern("hzNova", 9)}</defs>

  <!-- Hard Offset Shadow -->
  <rect x="8" y="8" width="1188" height="278" fill="{COBALT}"/>
  <!-- Outer Void Base -->
  <rect x="2" y="2" width="1188" height="278" fill="{VOID}" stroke="{BORDER_DARK}" stroke-width="2.4"/>

  <!-- Left 30% Index Column (#000000 Void) -->
  <g class="up">
    {pixel_x(28, 24, cell=5, color=VOLT)}
    <text class="mono" x="54" y="36" font-size="11.5" font-weight="800" letter-spacing="1.8" fill="{VOLT}">SOLO ARCHITECTURE</text>
    <text class="wide" x="28" y="108" font-size="56" fill="{VOLT}">02</text>
    <text class="wide" x="28" y="150" font-size="28" letter-spacing=".4" fill="{WHITE}">NOVA AI</text>
    <text class="mono" x="28" y="176" font-size="12" font-weight="700" fill="{DARK_MUTED}">FASTAPI · VERCEL · SUPABASE</text>
    <text class="mono" x="28" y="196" font-size="12" font-weight="700" fill="{DARK_MUTED}">PG_CRON · ANDROID FCM v1</text>

    <!-- Bottom Badge -->
    <rect x="28" y="224" width="268" height="34" fill="{COBALT}"/>
    <text class="mono" x="162" y="246" text-anchor="middle" font-size="11.5" font-weight="800" letter-spacing="1.2" fill="{WHITE}">ANDROID + WEB HYBRID ↗</text>
  </g>

  <!-- Right 70% Showcase Panel (#F4F4F4 Paper with signature 45° Top-Left Chamfer!) -->
  <polygon points="{chamfer_tl_points(348, 2, 842, 278, 42)}" fill="{PAPER}"/>
  <line x1="348" y1="44" x2="390" y2="2" stroke="{VOID}" stroke-width="2.5"/>

  <g class="up" style="animation-delay:.1s">
    <text class="mono" x="404" y="42" font-size="12" font-weight="800" letter-spacing="2" fill="{COBALT}">HYBRID PERSONAL AI ASSISTANT &amp; PRODUCTIVITY ENGINE</text>
    <text x="404" y="78" font-size="18.5" font-weight="700" fill="{VOID}">Private invite-only AI chat + visual workspace for Tasks, Habits &amp; Goals</text>
    <text x="404" y="104" font-size="18.5" font-weight="600" fill="{INK_BODY}">running 24/7 while the laptop is off via Supabase pg_cron + Vercel FastAPI.</text>
    <text x="404" y="130" font-size="16" fill="{INK_MUTED}">Deterministic REST &amp; template fallbacks keep reminders &amp; UI 100% live even if LLMs rate-limit.</text>

    <!-- 3-Column Inline KPI Strip -->
    <line x1="404" y1="154" x2="1156" y2="154" stroke="{VOID}" stroke-opacity=".18" stroke-width="1.5"/>

    <text class="wide" x="404" y="202" font-size="34" fill="{COBALT}">$0/MO</text>
    <text class="mono" x="404" y="224" font-size="11" font-weight="800" letter-spacing="1.2" fill="{INK_STRONG}">SERVERLESS CLOUD</text>

    <text class="wide" x="616" y="202" font-size="34" fill="{VOID}">100%</text>
    <text class="mono" x="616" y="224" font-size="11" font-weight="800" letter-spacing="1.2" fill="{COBALT}">DETERMINISTIC FALLBACK</text>

    <text class="wide" x="854" y="202" font-size="34" fill="{VOID}">FCM v1</text>
    <text class="mono" x="854" y="224" font-size="11" font-weight="800" letter-spacing="1.2" fill="{INK_MUTED}">HIGH-PRIO PUSH</text>

    <!-- Right Accent Block -->
    <rect x="1026" y="170" width="130" height="60" fill="{VOLT}" stroke="{VOID}" stroke-width="2"/>
    <text class="mono" x="1091" y="196" text-anchor="middle" font-size="11" font-weight="900" letter-spacing="1" fill="{VOID}">ALWAYS-ON</text>
    <text class="mono" x="1091" y="216" text-anchor="middle" font-size="11" font-weight="800" fill="{VOID}">PG_CRON WAKE</text>
  </g>

  <!-- Bottom Industrial Hazard Bar inside right panel -->
  <rect x="348" y="264" width="842" height="16" fill="url(#hzNova)"/>
  <rect x="2" y="2" width="1188" height="278" fill="none" stroke="{VOID}" stroke-width="2.8"/>
</svg>
"""
    write_svg("build-nova.svg", nova)


# =============================================================================
# 7. ENGINEERING ARCHITECTURE TRIAD + NOTCHED VOLT MONOLITH (1200 x 326)
#    Directly echoes Vidra's Tri-Color Cards (#0020EC, #ECECEC, #000000) +
#    Acid Volt Upward-Notch Monolith with Hazard Stripes!
# =============================================================================
def build_pillars() -> None:
    # 3 equal cards (288w each) + 1 monolith (282w) with tight 16px gaps = 1194w
    cards = [
        {
            "x": 2, "bg": COBALT, "fg": WHITE, "sub": "#DCE2FF", "num_fg": VOLT,
            "border": VOID, "shadow": VOLT, "bar": VOLT,
            "num": "01", "title": "AGENTIC SYSTEMS",
            "lines": [
                "Concurrent LangGraph fan-out",
                "via asyncio.gather, strict",
                "per-agent error isolation,",
                "Critic self-eval feedback",
                "loops & PG checkpointing.",
            ],
            "foot": "LANGGRAPH · PYDANTIC · ASYNCIO",
        },
        {
            "x": 304, "bg": PAPER_MUTED, "fg": INK_STRONG, "sub": INK_BODY, "num_fg": COBALT,
            "border": VOID, "shadow": COBALT, "bar": COBALT,
            "num": "02", "title": "HYBRID & RBAC RAG",
            "lines": [
                "Dense vector (Qdrant/Chroma)",
                "+ sparse BM25 ensembles,",
                "Multi-Query expansion,",
                "Cohere rerank-v3.5 & strict",
                "fail-closed ACL pre-filters.",
            ],
            "foot": "QDRANT · BM25 · COHERE RERANK",
        },
        {
            "x": 606, "bg": VOID, "fg": WHITE, "sub": DARK_MUTED, "num_fg": VOLT,
            "border": BORDER_DARK, "shadow": VOLT, "bar": VOLT,
            "num": "03", "title": "PRODUCTION LLMOps",
            "lines": [
                "LangSmith per-agent token",
                "& cost tracing, flat Pydantic",
                "wire schemas, Dockerized",
                "FastAPI services, 24h hash",
                "caches & zero-downtime fallbacks.",
            ],
            "foot": "LANGSMITH · FASTAPI · DOCKER",
        },
    ]

    cards_svg = ""
    for i, c in enumerate(cards):
        body = "".join(
            f'<text x="{c["x"] + 24}" y="{146 + j*24}" font-size="15.5" font-weight="500" fill="{c["sub"]}">{esc(ln)}</text>'
            for j, ln in enumerate(c["lines"])
        )
        cards_svg += f"""
  <g class="up" style="animation-delay:{i * 0.08:.2f}s">
    <rect x="{c['x'] + 6}" y="38" width="286" height="280" fill="{c['shadow']}"/>
    <rect x="{c['x']}" y="32" width="286" height="280" fill="{c['bg']}" stroke="{c['border']}" stroke-width="2.5"/>
    <rect x="{c['x']}" y="32" width="286" height="8" fill="{c['bar']}"/>
    <text class="wide" x="{c['x'] + 24}" y="82" font-size="34" fill="{c['num_fg']}">{c['num']}</text>
    <text class="wide" x="{c['x'] + 24}" y="114" font-size="19" letter-spacing=".4" fill="{c['fg']}">{esc(c['title'])}</text>
    {body}
    <line x1="{c['x'] + 24}" y1="276" x2="{c['x'] + 262}" y2="276" stroke="{c['num_fg']}" stroke-opacity=".45" stroke-width="1.5"/>
    <text class="mono" x="{c['x'] + 24}" y="298" font-size="10.5" font-weight="800" letter-spacing=".8" fill="{c['num_fg']}">{esc(c['foot'])}</text>
  </g>
"""

    # Right Monolith with signature Vidra Upward Geometric Roof Peak (.clip-monolith-peak)!
    mx, mw = 908, 282
    peak_pts = f"{mx},32 {mx+158},32 {mx+218},2 {mx+mw},24 {mx+mw},312 {mx},312"
    peak_shadow = f"{mx+7},38 {mx+165},38 {mx+225},8 {mx+mw+7},30 {mx+mw+7},318 {mx+7},318"

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="326" viewBox="0 0 1200 326" role="img" aria-label="AI Engineering Architecture: Agentic Systems, Hybrid and RBAC RAG, Production LLMOps, 16 plus Public Repositories">
  <style>{BASE_CSS}</style>
  <defs>
    {hazard_pattern("hzMonolith", 9)}
    <clipPath id="monoClip"><polygon points="{peak_pts}"/></clipPath>
  </defs>

  {cards_svg}

  <!-- RIGHT NOTCHED ACID VOLT MONOLITH STAT BLOCK (Vidra Signature) -->
  <g class="up" style="animation-delay:.24s">
    <polygon points="{peak_shadow}" fill="{COBALT}"/>
    <g clip-path="url(#monoClip)">
      <polygon points="{peak_pts}" fill="{VOLT}"/>
      <text class="mono" x="{mx + 24}" y="66" font-size="11" font-weight="900" letter-spacing="1.6" fill="{VOID}">SHIPPED CODEBASE</text>
      <text class="wide" x="{mx + 22}" y="150" font-size="82" letter-spacing="-3" fill="{VOID}">16+</text>
      <text class="wide" x="{mx + 24}" y="186" font-size="17" letter-spacing=".4" fill="{VOID}">PUBLIC AI &amp; ML</text>
      <text class="wide" x="{mx + 24}" y="208" font-size="17" letter-spacing=".4" fill="{VOID}">REPOSITORIES</text>
      <text class="mono" x="{mx + 24}" y="238" font-size="12" font-weight="700" fill="{INK_STRONG}">PRODUCTION SYSTEMS</text>
      <text class="mono" x="{mx + 24}" y="256" font-size="12" font-weight="700" fill="{INK_STRONG}">BEYOND NOTEBOOKS</text>
      <text class="mono" x="{mx + 24}" y="282" font-size="11.5" font-weight="900" fill="{COBALT}">B.E. AI &amp; ML &apos;27 ↗</text>
      <rect x="{mx}" y="294" width="{mw}" height="18" fill="url(#hzMonolith)"/>
    </g>
    <polygon points="{peak_pts}" fill="none" stroke="{VOID}" stroke-width="2.5"/>
  </g>
</svg>
"""
    write_svg("pillars.svg", svg)


# =============================================================================
# 8. TOOLS & AI STACK MATRIX (1200 x 566)
#    Vidra Paper #F4F4F4 Swiss Architectural Grid + Right-Edge Volt/Cobalt Bleed!
# =============================================================================
def build_stack() -> None:
    # 4 disciplined Swiss architectural rows on #F4F4F4 Paper with crisp 0px bordered cells
    rows = [
        (
            "01 // LLMS & AGENT ORCHESTRATION",
            COBALT,
            WHITE,
            [
                ("LANGGRAPH", "AGENTS", VOID, VOLT),
                ("LANGCHAIN", "CHAINS", WHITE, VOID),
                ("LANGSMITH", "TRACING", WHITE, COBALT),
                ("OPENAI", "GPT API", WHITE, VOID),
                ("CLAUDE", "ANTHROPIC", WHITE, VOID),
                ("GROQ", "FAST LLM", WHITE, COBALT),
                ("GEMINI", "MULTIMODAL", WHITE, COBALT),
                ("HUGGING FACE", "MODELS", WHITE, VOID),
                ("PYDANTIC", "SCHEMAS", WHITE, COBALT),
            ],
        ),
        (
            "02 // ML, DEEP LEARNING & EXPLAINABILITY",
            VOID,
            VOLT,
            [
                ("PYTHON", "CORE", VOLT, VOID),
                ("PYTORCH", "DEEP ML", WHITE, VOID),
                ("TENSORFLOW", "NEURAL", WHITE, COBALT),
                ("SCIKIT-LEARN", "CLASSICAL", WHITE, VOID),
                ("SHAP", "EXPLAIN AI", WHITE, COBALT),
                ("PANDAS", "DATA", WHITE, VOID),
                ("NUMPY", "TENSORS", WHITE, VOID),
                ("OPENCV", "VISION", WHITE, COBALT),
                ("MATPLOTLIB", "PLOTS", WHITE, VOID),
            ],
        ),
        (
            "03 // VECTOR, HYBRID RETRIEVAL & DATABASES",
            COBALT,
            WHITE,
            [
                ("QDRANT", "VECTOR DB", VOID, VOLT),
                ("CHROMADB", "EMBEDDINGS", WHITE, COBALT),
                ("BM25", "SPARSE", WHITE, VOID),
                ("COHERE", "RERANK v3.5", WHITE, COBALT),
                ("POSTGRESQL", "SQL + STATE", WHITE, VOID),
                ("SUPABASE", "PG + CRON", WHITE, COBALT),
                ("RBAC ACL", "FAIL-CLOSED", VOLT, VOID),
                ("FASTEMBED", "LOCAL VEC", WHITE, VOID),
                ("TAVILY", "WEB SEARCH", WHITE, COBALT),
            ],
        ),
        (
            "04 // BACKEND, FRONTEND, CLOUD & DEPLOYMENT",
            VOID,
            VOLT,
            [
                ("FASTAPI", "ASYNC API", COBALT, WHITE),
                ("DOCKER", "CONTAINERS", WHITE, COBALT),
                ("UV", "PKG MGR", WHITE, VOID),
                ("NEXT.JS", "APP ROUTER", WHITE, VOID),
                ("REACT.JS", "UI", WHITE, COBALT),
                ("TYPESCRIPT", "TYPED WEB", WHITE, COBALT),
                ("STREAMLIT", "AI APPS", WHITE, VOID),
                ("AWS CLOUD", "CERTIFIED", VOLT, VOID),
                ("RENDER / VERCEL", "DEPLOY", WHITE, VOID),
            ],
        ),
    ]

    body = ""
    y = 22
    for r_idx, (heading, h_bg, h_fg, tiles) in enumerate(rows):
        # Row header strip
        body += (
            f'<g class="up" style="animation-delay:{r_idx * 0.08:.2f}s">'
            f'<rect x="24" y="{y}" width="1142" height="30" fill="{h_bg}" stroke="{VOID}" stroke-width="1.8"/>'
            f'<text class="mono" x="38" y="{y + 20}" font-size="12" font-weight="800" letter-spacing="1.8" fill="{h_fg}">{esc(heading)}</text>'
            f'<text class="mono" x="1152" y="{y + 20}" text-anchor="end" font-size="11" font-weight="700" fill="{h_fg}" opacity=".85">{len(tiles):02d} MODULES</text>'
        )
        ty = y + 36
        tile_w = 120
        gap = 7.75
        for t_idx, (name, sub, t_bg, t_acc) in enumerate(tiles):
            tx = 24 + t_idx * (tile_w + gap)
            is_dark = t_bg in (VOID, COBALT)
            name_fg = WHITE if is_dark else VOID
            sub_fg = t_acc if is_dark else INK_MUTED
            top_bar = t_acc
            fsize = 11.5 if len(name) <= 11 else 9.8
            body += (
                f'<rect x="{tx:.1f}" y="{ty}" width="{tile_w}" height="74" fill="{t_bg}" stroke="{VOID}" stroke-width="1.8"/>'
                f'<rect x="{tx:.1f}" y="{ty}" width="{tile_w}" height="6" fill="{top_bar}"/>'
                f'<text class="cond" x="{tx + tile_w/2:.1f}" y="{ty + 39}" text-anchor="middle" font-size="{fsize}" letter-spacing=".4" fill="{name_fg}">{esc(name)}</text>'
                f'<text class="mono" x="{tx + tile_w/2:.1f}" y="{ty + 59}" text-anchor="middle" font-size="9.5" font-weight="700" letter-spacing=".9" fill="{sub_fg}">{esc(sub)}</text>'
            )
        body += "</g>"
        y += 126

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="568" viewBox="0 0 1200 568" role="img" aria-label="Tools and AI Stack: LangGraph, LangChain, LangSmith, OpenAI, Claude, Groq, Gemini, Hugging Face, Pydantic, Python, PyTorch, TensorFlow, scikit-learn, SHAP, Qdrant, ChromaDB, BM25, Cohere, PostgreSQL, Supabase, FastAPI, Docker, Next.js, Streamlit, AWS">
  <style>{BASE_CSS}</style>

  <!-- Hard Offset Brutal Shadow -->
  <rect x="8" y="8" width="1188" height="552" fill="{COBALT}"/>
  <!-- Primary Paper Canvas -->
  <rect x="2" y="2" width="1188" height="552" fill="{PAPER}" stroke="{VOID}" stroke-width="2.8"/>

  {body}

  <!-- Bottom Meta Bar + Signature Vidra Cross-Section Volt & Cobalt Edge Bleed Chips! -->
  <line x1="24" y1="528" x2="1166" y2="528" stroke="{VOID}" stroke-opacity=".18" stroke-width="1.2"/>
  <text class="mono" x="24" y="546" font-size="11" font-weight="800" letter-spacing="1.4" fill="{INK_MUTED}">GIT · GITHUB ACTIONS · POWER BI · REST APIS · PYDANTIC VALIDATION</text>
  <rect x="1136" y="514" width="54" height="40" fill="{VOLT}" stroke="{VOID}" stroke-width="2"/>
  <polygon points="1136,554 1110,554 1136,528" fill="{COBALT}"/>
</svg>
"""
    write_svg("stack.svg", svg)


# =============================================================================
# 9. ROADMAP & CREDENTIALS TIMELINE (1200 x 320)
#    Directly modeled on Vidra Section 5: Void #000000 Band with Horizontal
#    #B8F400 Timeline Rail + Hollow Ring Nodes (76%) + Notched Volt AWS Monolith (24%)!
# =============================================================================
def build_milestones() -> None:
    nodes = [
        ("2023", "B.E. AI & ML START", [
            "Universal College of Engg.",
            "(Mumbai University).",
            "Foundations in Python,",
            "DSA & linear algebra.",
        ]),
        ("2025", "DEEP LEARNING & CV", [
            "Real-time Face Recognition",
            "embeddings, Hand Sign",
            "Digit CNN & deployed",
            "Streamlit vision apps.",
        ]),
        ("2026", "AGENTS, RAG & CLOUD", [
            "AWS Cloud Architecting.",
            "Shipped AlphaLens,",
            "HiveResearch, RBAC RAG,",
            "SQL Agent, Vidra & Nova.",
        ]),
        ("2027", "AI / ML ENGINEER", [
            "Graduating B.E. AI & ML —",
            "ready to build reliable",
            "agentic & production",
            "LLM systems at scale.",
        ]),
    ]

    rail_y = 88
    timeline_svg = (
        f'<line x1="46" y1="{rail_y}" x2="854" y2="{rail_y}" stroke="{VOLT}" stroke-width="2.8"/>'
        f'<polygon points="860,{rail_y} 850,{rail_y-6} 850,{rail_y+6}" fill="{VOLT}"/>'
    )

    for i, (yr, role, lines) in enumerate(nodes):
        nx = 48 + i * 206
        desc = "".join(
            f'<text x="{nx}" y="{176 + j*20}" font-size="12.6" fill="{DARK_MUTED}">{esc(ln)}</text>'
            for j, ln in enumerate(lines)
        )
        timeline_svg += (
            f'<g class="up" style="animation-delay:{i * 0.1:.2f}s">'
            f'<circle cx="{nx + 8}" cy="{rail_y}" r="8" fill="{VOID}" stroke="{VOLT}" stroke-width="3"/>'
            f'<text class="wide" x="{nx}" y="132" font-size="26" fill="{WHITE}">{yr}</text>'
            f'<text class="mono" x="{nx}" y="154" font-size="11" font-weight="800" letter-spacing=".8" fill="{VOLT}">{esc(role)}</text>'
            f"{desc}"
            f"</g>"
        )

    # Right Acid Volt Monolith for Verified AWS Certification
    mx, mw = 890, 298
    peak_pts = f"{mx},36 {mx+170},36 {mx+230},2 {mx+mw},26 {mx+mw},308 {mx},308"

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="320" viewBox="0 0 1200 320" role="img" aria-label="AI Engineering Timeline 2023 to 2027 and AWS Academy Graduate Cloud Architecting Certification">
  <style>{BASE_CSS}</style>
  <defs>
    {hazard_pattern("hzTime", 9)}
    <clipPath id="awsClip"><polygon points="{peak_pts}"/></clipPath>
  </defs>

  <!-- Hard Cobalt Offset Shadow -->
  <rect x="8" y="28" width="1188" height="288" fill="{COBALT}"/>
  <!-- Main Pitch Black Band -->
  <rect x="2" y="22" width="1188" height="288" fill="{VOID}" stroke="{BORDER_DARK}" stroke-width="2.2"/>
  <!-- Left Acid Volt Structural Rail -->
  <rect x="18" y="44" width="3" height="236" fill="{VOLT}"/>
  <text class="mono" x="15" y="294" font-size="14" font-weight="900" fill="{WHITE}">→</text>

  <!-- Section Mini Label -->
  <text class="mono" x="48" y="56" font-size="12" font-weight="800" letter-spacing="2" fill="{VOLT}">ENGINEERING PROGRESSION // 2023 – 2027</text>

  {timeline_svg}

  <!-- Bottom note inside left panel -->
  <line x1="48" y1="264" x2="852" y2="264" stroke="{BORDER_DARK}" stroke-width="1.5"/>
  <text class="mono" x="48" y="288" font-size="11.5" font-weight="700" letter-spacing="1.2" fill="{DARK_SUBTLE}">LOCATION: BORIVALI, MUMBAI  ·  FOCUS: MULTI-AGENT ORCHESTRATION, RAG &amp; DEPLOYED AI BACKENDS</text>

  <!-- RIGHT NOTCHED ACID VOLT AWS CREDENTIAL MONOLITH -->
  <g class="up" style="animation-delay:.25s">
    <g clip-path="url(#awsClip)">
      <polygon points="{peak_pts}" fill="{VOLT}"/>
      <rect x="{mx + 22}" y="54" width="130" height="24" fill="{VOID}"/>
      <text class="mono" x="{mx + 87}" y="70" text-anchor="middle" font-size="10.5" font-weight="800" letter-spacing="1.3" fill="{VOLT}">CERTIFICATION</text>
      <text class="wide" x="{mx + 22}" y="144" font-size="64" letter-spacing="-2" fill="{VOID}">AWS</text>
      <text class="wide" x="{mx + 22}" y="176" font-size="18.5" letter-spacing=".4" fill="{VOID}">ACADEMY GRADUATE</text>
      <text class="cond" x="{mx + 22}" y="200" font-size="16" fill="{COBALT}">CLOUD ARCHITECTING</text>
      <line x1="{mx + 22}" y1="218" x2="{mx + mw - 22}" y2="218" stroke="{VOID}" stroke-width="2"/>
      <text class="mono" x="{mx + 22}" y="242" font-size="12" font-weight="800" fill="{VOID}">ISSUED: 04 / 07 / 2026</text>
      <text class="mono" x="{mx + 22}" y="262" font-size="11.5" font-weight="700" fill="{INK_STRONG}">INFRA · VPC · IAM · CLOUD</text>
      <rect x="{mx}" y="290" width="{mw}" height="18" fill="url(#hzTime)"/>
    </g>
    <polygon points="{peak_pts}" fill="none" stroke="{VOID}" stroke-width="2.5"/>
  </g>
</svg>
"""
    write_svg("milestones.svg", svg)


# =============================================================================
# 10. CONTACT CTA SPLIT & BRUTALIST FOOTER (1200 x 290)
#     Directly modeled on Vidra Section 6B + BrutalistTowerCutout + Section 7 Footer!
# =============================================================================
def build_footer() -> None:
    # Brutalist architectural tower ribs (adapted directly from Vidra BrutalistPrimitives.tsx)
    tower_ribs = ""
    for idx, ry in enumerate(range(72, 224, 22)):
        fill_c = VOID if idx % 2 == 0 else "#262626"
        tower_ribs += (
            f'<rect x="1032" y="{ry}" width="52" height="12" fill="{fill_c}"/>'
            f'<rect x="1036" y="{ry+3}" width="14" height="6" fill="{PAPER_MUTED}" opacity=".32"/>'
            f'<rect x="1056" y="{ry+3}" width="14" height="6" fill="{PAPER_MUTED}" opacity=".32"/>'
            f'<rect x="1098" y="{ry+4}" width="46" height="8" fill="#2A2A2A"/>'
        )

    channels = [
        ("EMAIL", "nirbhayshegale@gmail.com"),
        ("LINKEDIN", "linkedin.com/in/nirbhayshegale"),
        ("PORTFOLIO", "nirbhayportfolio-gilt.vercel.app"),
        ("LOCATION", "Borivali, Mumbai · India"),
    ]
    ch_svg = ""
    for i, (k, v) in enumerate(channels):
        cy = 24 + i * 50
        if i > 0:
            ch_svg += f'<line x1="538" y1="{cy - 8}" x2="962" y2="{cy - 8}" stroke="{BORDER_LIGHT}" stroke-width="1.5"/>'
        ch_svg += (
            f'<rect x="538" y="{cy + 4}" width="88" height="26" fill="{VOID}"/>'
            f'<text class="mono" x="582" y="{cy + 21}" text-anchor="middle" font-size="10.5" font-weight="800" letter-spacing="1.2" fill="{VOLT}">{k}</text>'
            f'<text class="mono" x="642" y="{cy + 22}" font-size="14" font-weight="700" fill="{INK_STRONG}">{esc(v)}</text>'
        )

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="296" viewBox="0 0 1200 296" role="img" aria-label="Contact Nirbhay Shegale: nirbhayshegale@gmail.com, linkedin.com/in/nirbhayshegale, nirbhayportfolio-gilt.vercel.app">
  <style>{BASE_CSS}</style>
  <defs>{hazard_pattern("hzFoot", 9)}</defs>

  <!-- Hard Offset Brutal Shadow -->
  <rect x="8" y="8" width="1188" height="282" fill="{VOLT}"/>
  <!-- Outer Paper Base -->
  <rect x="2" y="2" width="1188" height="282" fill="{PAPER}" stroke="{VOID}" stroke-width="2.8"/>

  <!-- Left Electric Cobalt CTA Panel (45° Top-Left Chamfer) -->
  <polygon points="{chamfer_tl_points(2, 2, 506, 224, 34)}" fill="{COBALT}"/>
  <line x1="2" y1="36" x2="36" y2="2" stroke="{VOID}" stroke-width="2.5"/>
  <g class="up">
    <text class="wide" x="34" y="72" font-size="38" letter-spacing="-.8" fill="{WHITE}">LET&apos;S BUILD</text>
    <text class="wide" x="34" y="114" font-size="38" letter-spacing="-.8" fill="{WHITE}">RELIABLE AI</text>
    <text class="wide" x="34" y="156" font-size="38" letter-spacing="-.8" fill="{VOLT}">TOGETHER.</text>
    <rect x="34" y="176" width="388" height="32" fill="{VOID}"/>
    <text class="mono" x="50" y="197" font-size="12" font-weight="800" letter-spacing="1.4" fill="{VOLT}">AVAILABLE FOR AI/ML INTERNSHIPS &amp; ROLES →</text>
  </g>

  <!-- Middle Direct Channels List (#F4F4F4 Paper) -->
  {ch_svg}

  <!-- Right Brutalist Architectural Tower Cutout Column (Vidra Signature) -->
  <line x1="984" y1="2" x2="984" y2="226" stroke="{VOID}" stroke-width="2"/>
  {dot_matrix(1152, 16, cols=2, rows=4, color=VOID, size=5, gap=12)}
  <rect x="1166" y="102" width="24" height="44" fill="{COBALT}"/>
  <!-- Anchor Volt Blocks -->
  <rect x="994" y="162" width="38" height="64" fill="{VOLT}"/>
  <!-- Stark B&W Brutalist Tower Silhouette -->
  <polygon points="1020,226 1020,66 1090,26 1156,58 1156,226" fill="{INK_STRONG}"/>
  <polygon points="1020,226 1020,66 1090,26 1090,226" fill="#D4D4D4"/>
  {tower_ribs}
  <line x1="1090" y1="26" x2="1090" y2="226" stroke="{VOID}" stroke-width="2.5"/>
  <line x1="1020" y1="66" x2="1020" y2="226" stroke="{VOID}" stroke-width="2.5"/>
  <line x1="1090" y1="26" x2="1090" y2="8" stroke="{VOID}" stroke-width="2.5"/>
  <rect x="1084" y="13" width="12" height="4" fill="{COBALT}"/>
  <rect x="1162" y="192" width="28" height="34" fill="{VOLT}"/>

  <!-- SLIM PITCH BLACK FOOTER BAR (Vidra Section 7) -->
  <rect x="2" y="226" width="1188" height="58" fill="{VOID}"/>
  <rect x="24" y="242" width="8" height="24" fill="{VOLT}"/>
  <text class="wide" x="42" y="261" font-size="17" letter-spacing="1.4" fill="{WHITE}">NIRBHAY <tspan fill="{VOLT}">/</tspan> SHEGALE</text>
  <text class="mono" x="596" y="260" text-anchor="middle" font-size="11.5" font-weight="700" letter-spacing="1.6" fill="{DARK_SUBTLE}">AI &amp; ML ENGINEER  ·  NEO-BRUTALIST SWISS KINETIC</text>
  <rect x="1044" y="226" width="146" height="58" fill="url(#hzFoot)"/>

  <rect x="2" y="2" width="1188" height="282" fill="none" stroke="{VOID}" stroke-width="2.8"/>
</svg>
"""
    write_svg("footer.svg", svg)


def main() -> None:
    build_hero()
    build_buttons()
    build_edu_strip()
    build_section_headers()
    build_projects()
    build_platforms()
    build_pillars()
    build_stack()
    build_milestones()
    build_footer()
    count = len(list(ASSETS.glob("*.svg")))
    print(f"Generated {count} Neo-Brutalist Swiss Kinetic SVGs in {ASSETS}")


if __name__ == "__main__":
    main()
