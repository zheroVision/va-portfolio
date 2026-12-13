#!/usr/bin/env python3
"""Generate the portrait placeholder and practice-project artwork as SVGs."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "img")
os.makedirs(os.path.join(OUT, "portfolio"), exist_ok=True)
PORTFOLIO = os.path.join(OUT, "portfolio")

CHARCOAL = "#2b2a27"
DEEP = "#211f1b"
TEAL = "#8a7a5e"
LIGHT = "#cdbfa6"
OFF = "#f3f0ea"
MUTED = "#6e6a62"
SAND = "#e8e3d9"
WHITE = "#faf8f3"


def text(x, y, s, size=14, weight=400, fill=MUTED, anchor="start", ls=0, family="Manrope, Arial, sans-serif"):
    return (f'<text x="{x}" y="{y}" font-family="{family}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" letter-spacing="{ls}">{s}</text>')


def wrap(content, bg="#e8e3d9", accent=TEAL):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500" width="800" height="500" '
        f'role="img" aria-label="Practice project preview">'
        f'<rect width="800" height="500" fill="{bg}"/>'
        f'<g opacity="0.35" stroke="{CHARCOAL}" stroke-width="1">'
        f'<path d="M0 100h800M0 200h800M0 300h800M0 400h800M100 0v500M200 0v500M300 0v500M400 0v500M500 0v500M600 0v500M700 0v500"/>'
        f'</g>{content}</svg>'
    )


def save(name, content):
    with open(os.path.join(PORTFOLIO, name), "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------- portrait
def portrait():
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 720" width="600" height="720">
  <rect width="600" height="720" fill="{OFF}"/>
  <circle cx="300" cy="300" r="235" fill="{TEAL}" opacity="0.13"/>
  <path d="M120 720V400c0-110 82-190 180-190s180 80 180 190v320z" fill="#e8e3d9"/>
  <path d="M150 720V420c0-88 65-152 150-152s150 64 150 152v300z" fill="{WHITE}" opacity="0.55"/>
  <circle cx="300" cy="318" r="92" fill="none" stroke="{LIGHT}" stroke-width="3"/>
  <circle cx="300" cy="300" r="62" fill="{CHARCOAL}"/>
  <path d="M150 720c4-140 66-232 150-232s146 92 150 232z" fill="{CHARCOAL}"/>
  <path d="M232 300c0-34 27-62 60-62s60 28 60 62" fill="none" stroke="{LIGHT}" stroke-width="4" stroke-linecap="round" opacity="0.9"/>
  <rect x="120" y="650" width="360" height="4" rx="2" fill="{CHARCOAL}" opacity="0.12"/>
  <rect x="120" y="672" width="120" height="8" rx="4" fill="{TEAL}"/>
</svg>'''


# ---------------------------------------------------------------- thumbnails
def budget():
    c = f'''
  <rect x="60" y="70" width="680" height="370" rx="18" fill="{WHITE}" stroke="{SAND}"/>
  <rect x="60" y="70" width="680" height="62" rx="18" fill="{CHARCOAL}"/>
  <rect x="60" y="102" width="680" height="30" fill="{CHARCOAL}"/>
  { text(92, 110, "MONTHLY OVERVIEW", 15, 700, WHITE) }
    { text(690, 110, "Practice sample", 11, 600, LIGHT, anchor="end") }
    <rect x="92" y="170" width="130" height="34" rx="8" fill="{SAND}"/>
    { text(104, 192, "Category", 11, 700, MUTED) }
    <rect x="232" y="170" width="110" height="34" rx="8" fill="{SAND}"/>
    { text(244, 192, "Planned", 11, 700, MUTED) }
    <rect x="352" y="170" width="110" height="34" rx="8" fill="{SAND}"/>
    { text(364, 192, "Actual", 11, 700, MUTED) }
    <rect x="472" y="170" width="90" height="34" rx="8" fill="{SAND}"/>
    { text(484, 192, "Variance", 11, 700, MUTED) }
    <g font-size="13" fill="{MUTED}">
      <text x="104" y="242">Housing</text><text x="244" y="242">$2,100</text><text x="364" y="242">$2,150</text><text x="484" y="242">-$50</text>
      <text x="104" y="284">Food</text><text x="244" y="284">$620</text><text x="364" y="284">$690</text><text x="484" y="284">-$70</text>
      <text x="104" y="326">Transport</text><text x="244" y="326">$180</text><text x="364" y="326">$180</text><text x="484" y="326">$0</text>
      <text x="104" y="368">Savings</text><text x="244" y="368">$700</text><text x="364" y="368">$540</text><text x="484" y="368">-$160</text>
    </g>
    <rect x="92" y="390" width="470" height="1" fill="{SAND}"/>
    <text x="104" y="428" font-family="Manrope, Arial" font-size="12" font-weight="700" fill="{CHARCOAL}">TOTAL</text>
    <text x="244" y="428" font-family="Manrope, Arial" font-size="12" font-weight="700" fill="{CHARCOAL}">$3,600</text>
    <text x="364" y="428" font-family="Manrope, Arial" font-size="12" font-weight="700" fill="{CHARCOAL}">$3,560</text>
    <text x="484" y="428" font-family="Manrope, Arial" font-size="12" font-weight="700" fill="{TEAL}">-$40</text>
    <rect x="580" y="170" width="130" height="250" rx="10" fill="#f1ece2"/>
    { text(596, 200, "TREND", 10, 700, MUTED, ls=1) }
    <line x1="592" y1="390" x2="694" y2="390" stroke="{SAND}"/>
    <rect x="592" y="320" width="18" height="70" rx="4" fill="{CHARCOAL}" opacity="0.85"/>
    <rect x="620" y="278" width="18" height="112" rx="4" fill="{TEAL}"/>
    <rect x="648" y="230" width="18" height="160" rx="4" fill="{TEAL}" opacity="0.65"/>
    <rect x="676" y="296" width="18" height="94" rx="4" fill="{CHARCOAL}" opacity="0.4"/>
    { text(601, 410, "JAN", 8, 600, MUTED, anchor="middle") }
    { text(629, 410, "FEB", 8, 600, MUTED, anchor="middle") }
    { text(657, 410, "MAR", 8, 600, MUTED, anchor="middle") }
    { text(685, 410, "APR", 8, 600, MUTED, anchor="middle") }
'''
    return wrap(c)


def meeting_notes():
    c = f'''
  <rect x="110" y="70" width="310" height="400" rx="14" fill="{WHITE}" stroke="{SAND}"/>
  <rect x="110" y="70" width="310" height="78" rx="14" fill="{CHARCOAL}"/>
  <rect x="110" y="118" width="310" height="30" fill="{CHARCOAL}"/>
  {text(136, 118, "MEETING NOTES", 15, 700, WHITE)}
  {text(136, 160, "Weekly operations review", 11, 500, "#d8cfbf")}
  <g font-size="12" fill="{MUTED}">
    <text x="136" y="205">Attendees</text><text x="136" y="228">R. Flamengco · J. Lee</text>
    <text x="136" y="270">Decisions</text>
    <text x="136" y="300">• Consolidated the weekly file index</text>
    <text x="136" y="322">• Moved review to 10:00</text>
    <text x="136" y="360">Actions</text>
  </g>
  <rect x="136" y="378" width="258" height="1" fill="{SAND}"/>
  <rect x="136" y="396" width="118" height="26" rx="6" fill="{SAND}"/>
  <text x="195" y="413" font-size="10" fill="{MUTED}" text-anchor="middle">Owner: R.F.</text>
  <rect x="470" y="100" width="220" height="250" rx="14" fill="{WHITE}" stroke="{SAND}"/>
  <text x="496" y="136" font-size="13" font-weight="700" fill="{CHARCOAL}">ACTION LOG</text>
  <g font-size="11" fill="{MUTED}">
    <text x="496" y="176">Task</text><text x="650" y="176">Due</text>
    <line x1="496" y1="188" x2="670" y2="188" stroke="{SAND}"/>
    <text x="496" y="218">Index review</text><text x="644" y="218">12 Mar</text>
    <line x1="496" y1="230" x2="670" y2="230" stroke="{SAND}"/>
    <text x="496" y="260">Send update</text><text x="644" y="260">18 Mar</text>
    <line x1="496" y1="272" x2="670" y2="272" stroke="{SAND}"/>
    <text x="496" y="302">Book follow-up</text><text x="644" y="302">25 Mar</text>
  </g>
  <rect x="496" y="316" width="22" height="22" rx="5" fill="none" stroke="{TEAL}" stroke-width="2"/>
  <text x="496" y="332" font-size="14" fill="{TEAL}" text-anchor="middle">✓</text>
  <text x="530" y="332" font-size="11" fill="{MUTED}">Done this week</text>
  <rect x="470" y="376" width="220" height="80" rx="12" fill="#f1ece2"/>
  {text(496, 404, "NEXT REVIEW", 10, 700, MUTED, ls=1)}
  {text(496, 432, "Thursday 10:00", 14, 700, CHARCOAL)}
  {text(496, 454, "Bring updated index", 11, 400, MUTED)}
'''
    return wrap(c)


def responsive_landing():
    c = f'''
  <rect x="70" y="90" width="430" height="300" rx="14" fill="{WHITE}" stroke="{SAND}"/>
  <rect x="70" y="90" width="430" height="38" rx="14" fill="{CHARCOAL}"/>
  <rect x="70" y="110" width="430" height="18" fill="{CHARCOAL}"/>
  <circle cx="92" cy="109" r="4" fill="#8a7a5e"/><circle cx="108" cy="109" r="4" fill="#b9a98c"/><circle cx="124" cy="109" r="4" fill="{TEAL}"/>
  {text(300, 115, "practice-page / home", 10, 500, "#b8ae9d", anchor="middle")}
  <rect x="96" y="150" width="120" height="10" rx="5" fill="{SAND}"/>
  <rect x="96" y="170" width="210" height="24" rx="6" fill="{CHARCOAL}"/>
  <rect x="96" y="206" width="180" height="8" rx="4" fill="{SAND}"/>
  <rect x="96" y="222" width="150" height="8" rx="4" fill="{SAND}"/>
  <rect x="96" y="252" width="90" height="26" rx="13" fill="{TEAL}"/>
  <rect x="330" y="150" width="140" height="180" rx="10" fill="#f1ece2"/>
  <rect x="346" y="168" width="108" height="12" rx="4" fill="{SAND}"/>
  <rect x="346" y="192" width="88" height="8" rx="4" fill="{SAND}"/>
  <rect x="346" y="212" width="104" height="8" rx="4" fill="{SAND}"/>
  <rect x="346" y="250" width="70" height="22" rx="11" fill="{LIGHT}" opacity="0.8"/>

  <g transform="translate(548 120)">
    <rect x="0" y="0" width="170" height="310" rx="20" fill="{WHITE}" stroke="{SAND}"/>
    <rect x="14" y="14" width="142" height="24" rx="8" fill="{SAND}"/>
    <rect x="14" y="52" width="142" height="46" rx="8" fill="{CHARCOAL}"/>
    <rect x="14" y="110" width="142" height="8" rx="4" fill="{SAND}"/>
    <rect x="14" y="128" width="118" height="8" rx="4" fill="{SAND}"/>
    <rect x="14" y="176" width="66" height="44" rx="8" fill="{TEAL}" opacity="0.25"/>
    <rect x="90" y="176" width="66" height="44" rx="8" fill="{LIGHT}" opacity="0.7"/>
    <rect x="14" y="236" width="142" height="1" fill="{SAND}"/>
    <rect x="14" y="252" width="70" height="8" rx="4" fill="{SAND}"/>
  </g>
  {text(70, 440, "Grid + Flexbox · 320px to 1440px", 12, 600, MUTED)}
'''
    return wrap(c)


def business_site():
    c = f'''
  <g>
    <rect x="110" y="100" width="300" height="210" rx="12" fill="{WHITE}" stroke="{SAND}" transform="rotate(-6 110 100)"/>
    <rect x="110" y="100" width="300" height="34" rx="12" fill="{CHARCOAL}"/>
    <rect x="110" y="118" width="300" height="16" fill="{CHARCOAL}"/>
    <rect x="130" y="112" width="40" height="8" rx="4" fill="{LIGHT}"/>
    <rect x="340" y="112" width="40" height="8" rx="4" fill="#6e6a62"/>
    <rect x="134" y="160" width="150" height="14" rx="4" fill="{SAND}"/>
    <rect x="134" y="184" width="120" height="8" rx="4" fill="{SAND}"/>
    <rect x="134" y="202" width="96" height="8" rx="4" fill="{SAND}"/>
    <rect x="134" y="234" width="70" height="22" rx="11" fill="{TEAL}"/>
    <rect x="250" y="152" width="130" height="110" rx="8" fill="#f1ece2"/>
    <rect x="264" y="168" width="102" height="8" rx="4" fill="{SAND}"/>
    <rect x="264" y="186" width="82" height="8" rx="4" fill="{SAND}"/>
  </g>
  <g transform="translate(330 150)">
    <rect x="0" y="0" width="300" height="210" rx="12" fill="{WHITE}" stroke="{SAND}"/>
    <rect x="0" y="0" width="300" height="34" rx="12" fill="{TEAL}"/>
    <rect x="0" y="20" width="300" height="14" fill="{TEAL}"/>
    <rect x="20" y="12" width="44" height="10" rx="4" fill="{WHITE}" opacity="0.9"/>
    <rect x="236" y="12" width="44" height="10" rx="4" fill="{WHITE}" opacity="0.6"/>
    <rect x="20" y="66" width="160" height="16" rx="4" fill="{CHARCOAL}"/>
    <rect x="20" y="94" width="200" height="8" rx="4" fill="{SAND}"/>
    <rect x="20" y="112" width="170" height="8" rx="4" fill="{SAND}"/>
    <rect x="20" y="140" width="120" height="8" rx="4" fill="{SAND}"/>
    <rect x="20" y="176" width="80" height="24" rx="12" fill="{CHARCOAL}"/>
    <rect x="190" y="150" width="76" height="38" rx="8" fill="{SAND}"/>
    <rect x="190" y="194" width="76" height="8" rx="4" fill="{SAND}"/>
  </g>
  <g transform="translate(170 280)">
    <rect x="0" y="0" width="300" height="150" rx="12" fill="{WHITE}" stroke="{SAND}" transform="rotate(3 150 75)"/>
    <rect x="0" y="0" width="300" height="30" rx="12" fill="{CHARCOAL}"/>
    <rect x="0" y="18" width="300" height="12" fill="{CHARCOAL}"/>
    <rect x="20" y="52" width="100" height="12" rx="4" fill="{SAND}"/>
    <rect x="20" y="76" width="160" height="8" rx="4" fill="{SAND}"/>
    <rect x="190" y="46" width="74" height="40" rx="8" fill="{LIGHT}" opacity="0.55"/>
  </g>
  {text(110, 468, "Three pages · shared navigation · consistent layout", 12, 600, MUTED)}
'''
    return wrap(c)


def report_template():
    c = f'''
  <rect x="120" y="55" width="330" height="420" rx="14" fill="{WHITE}" stroke="{SAND}"/>
  <rect x="120" y="55" width="330" height="90" rx="14" fill="{CHARCOAL}"/>
  <rect x="120" y="112" width="330" height="33" fill="{CHARCOAL}"/>
  {text(148, 92, "OPERATIONS BRIEF", 10, 700, LIGHT, ls=1.5)}
  {text(148, 140, "Monthly review", 24, 500, WHITE)}
  {text(148, 168, "Q3 · practice example", 11, 400, "#d8cfbf")}
  {text(148, 200, "1  Overview", 12, 700, CHARCOAL)}
  <rect x="148" y="212" width="240" height="7" rx="3" fill="{SAND}"/>
  <rect x="148" y="226" width="200" height="7" rx="3" fill="{SAND}"/>
  <rect x="148" y="246" width="120" height="7" rx="3" fill="{SAND}"/>
  <text x="148" y="286">2  Key figures</text>
  <rect x="148" y="300" width="70" height="48" rx="6" fill="#f1ece2"/>
  <rect x="148" y="310" width="42" height="10" rx="3" fill="{SAND}"/>
  <rect x="148" y="328" width="28" height="14" rx="3" fill="{TEAL}"/>
  <rect x="232" y="300" width="70" height="48" rx="6" fill="#f1ece2"/>
  <rect x="232" y="310" width="42" height="10" rx="3" fill="{SAND}"/>
  <rect x="232" y="328" width="20" height="14" rx="3" fill="{LIGHT}"/>
  <text x="148" y="386">3  Actions</text>
  <rect x="148" y="398" width="240" height="1" fill="{SAND}"/>
  <rect x="148" y="410" width="200" height="7" rx="3" fill="{SAND}"/>
  <rect x="148" y="424" width="160" height="7" rx="3" fill="{SAND}"/>

  <g transform="translate(500 140)">
    <rect x="0" y="0" width="190" height="260" rx="12" fill="{WHITE}" stroke="{SAND}"/>
    {text(20, 28, "NOTES", 10, 700, MUTED, ls=1)}
    <rect x="20" y="46" width="150" height="8" rx="4" fill="{SAND}"/>
    <rect x="20" y="64" width="120" height="8" rx="4" fill="{SAND}"/>
    <line x1="20" y1="92" x2="170" y2="92" stroke="{SAND}"/>
    <text x="20" y="118" font-size="11" font-weight="700" fill="{CHARCOAL}">To confirm</text>
    <circle cx="24" cy="138" r="7" fill="none" stroke="{TEAL}" stroke-width="1.6"/>
    <rect x="40" y="134" width="110" height="8" rx="4" fill="{SAND}"/>
    <circle cx="24" cy="166" r="7" fill="none" stroke="{SAND}" stroke-width="1.6"/>
    <rect x="40" y="162" width="90" height="8" rx="4" fill="{SAND}"/>
    <circle cx="24" cy="194" r="7" fill="none" stroke="{SAND}" stroke-width="1.6"/>
    <rect x="40" y="190" width="130" height="8" rx="4" fill="{SAND}"/>
    <rect x="20" y="218" width="150" height="1" fill="{SAND}"/>
    <rect x="20" y="236" width="150" height="8" rx="4" fill="{LIGHT}" opacity="0.7"/>
  </g>
  {text(120, 490, "Styles · page layout · a simple chart", 12, 600, MUTED)}
'''
    return wrap(c)


def onboarding_pack():
    c = f'''
  <g transform="translate(95 90) rotate(-8)">
    <rect x="0" y="0" width="250" height="320" rx="14" fill="{WHITE}" stroke="{SAND}"/>
    <rect x="0" y="0" width="250" height="58" rx="14" fill="{TEAL}"/>
    <rect x="0" y="42" width="250" height="16" fill="{TEAL}"/>
    {text(24, 38, "WELCOME", 15, 700, WHITE, ls=1)}
    <rect x="24" y="88" width="180" height="9" rx="4" fill="{SAND}"/>
    <rect x="24" y="108" width="200" height="7" rx="3" fill="{SAND}"/>
    <rect x="24" y="124" width="160" height="7" rx="3" fill="{SAND}"/>
    <rect x="24" y="158" width="100" height="26" rx="8" fill="{SAND}"/>
    <rect x="24" y="214" width="200" height="1" fill="{SAND}"/>
    <rect x="24" y="232" width="120" height="8" rx="4" fill="{SAND}"/>
  </g>
  <g transform="translate(420 80) rotate(5)">
    <rect x="0" y="0" width="250" height="320" rx="14" fill="{WHITE}" stroke="{SAND}"/>
    <rect x="0" y="0" width="250" height="58" rx="14" fill="{CHARCOAL}"/>
    <rect x="0" y="42" width="250" height="16" fill="{CHARCOAL}"/>
    {text(24, 38, "INTAKE", 15, 700, LIGHT, ls=1)}
    <rect x="24" y="88" width="200" height="26" rx="6" fill="{SAND}"/>
    <rect x="24" y="126" width="200" height="26" rx="6" fill="{SAND}"/>
    <rect x="24" y="164" width="200" height="26" rx="6" fill="{SAND}"/>
    <rect x="24" y="202" width="200" height="26" rx="6" fill="{SAND}"/>
    <rect x="24" y="240" width="80" height="26" rx="8" fill="{TEAL}"/>
  </g>
  <g transform="translate(250 270) rotate(3)">
    <rect x="0" y="0" width="250" height="190" rx="14" fill="{WHITE}" stroke="{SAND}"/>
    <rect x="0" y="0" width="250" height="44" rx="14" fill="{SAND}"/>
    <rect x="0" y="30" width="250" height="14" fill="{SAND}"/>
    {text(22, 30, "CHECKLIST", 12, 700, CHARCOAL, ls=0.5)}
    <circle cx="24" cy="90" r="9" fill="none" stroke="{TEAL}" stroke-width="2"/>
    <text x="46" y="94" font-size="12" fill="{MUTED}">Signed intake form</text>
    <circle cx="24" cy="116" r="9" fill="none" stroke="{TEAL}" stroke-width="2"/>
    <text x="46" y="120" font-size="12" fill="{MUTED}">Access details</text>
    <circle cx="24" cy="142" r="9" fill="none" stroke="{SAND}" stroke-width="2"/>
    <text x="46" y="146" font-size="12" fill="{MUTED}">First meeting notes</text>
    <rect x="22" y="162" width="120" height="1" fill="{SAND}"/>
  </g>
  {text(95, 510, "Welcome letter · intake form · checklist", 12, 600, MUTED)}
'''
    return wrap(c)


def training_deck():
    c = f'''
  <g transform="translate(90 120) rotate(-4)">
    <rect x="0" y="0" width="260" height="170" rx="12" fill="{WHITE}" stroke="{SAND}"/>
    <rect x="0" y="0" width="260" height="12" rx="6" fill="{SAND}"/>
    {text(22, 44, "01 / BASICS", 9, 700, MUTED, ls=1)}
    <rect x="22" y="58" width="180" height="14" rx="4" fill="{CHARCOAL}"/>
    <rect x="22" y="86" width="200" height="8" rx="4" fill="{SAND}"/>
    <rect x="22" y="104" width="160" height="8" rx="4" fill="{SAND}"/>
    <rect x="22" y="132" width="80" height="22" rx="11" fill="{LIGHT}" opacity="0.8"/>
  </g>
  <g transform="translate(360 90) rotate(2)">
    <rect x="0" y="0" width="260" height="170" rx="12" fill="{WHITE}" stroke="{SAND}"/>
    <rect x="0" y="0" width="260" height="12" rx="6" fill="{TEAL}"/>
    {text(22, 44, "02 / FORMULAS", 9, 700, MUTED, ls=1)}
    <rect x="22" y="58" width="200" height="26" rx="6" fill="#f1ece2"/>
    {text(34, 77, "=SUM(B2:B10)", 11, 600, CHARCOAL)}
    <rect x="22" y="104" width="180" height="8" rx="4" fill="{SAND}"/>
    <rect x="22" y="122" width="140" height="8" rx="4" fill="{SAND}"/>
    <rect x="22" y="140" width="100" height="8" rx="4" fill="{SAND}"/>
  </g>
  <g transform="translate(150 285) rotate(-2)">
    <rect x="0" y="0" width="300" height="180" rx="12" fill="{CHARCOAL}"/>
    {text(24, 48, "03 / PRACTICE", 10, 700, LIGHT, ls=1)}
    <rect x="24" y="64" width="220" height="14" rx="4" fill="{WHITE}"/>
    <rect x="24" y="90" width="180" height="8" rx="4" fill="#b8ae9d"/>
    <rect x="24" y="112" width="120" height="8" rx="4" fill="#b8ae9d"/>
    <circle cx="212" cy="118" r="26" fill="none" stroke="{TEAL}" stroke-width="3"/>
    <polyline points="204 118 210 124 221 112" fill="none" stroke="{TEAL}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>
  </g>
  {text(90, 510, "12 slides · one idea per slide · plain language", 12, 600, MUTED)}
'''
    return wrap(c)


def content_calendar():
    c = f'''
  <rect x="70" y="70" width="660" height="370" rx="18" fill="{WHITE}" stroke="{SAND}"/>
  <rect x="70" y="70" width="660" height="72" rx="18" fill="{CHARCOAL}"/>
  <rect x="70" y="112" width="660" height="30" fill="{CHARCOAL}"/>
  {text(98, 114, "CONTENT CALENDAR", 15, 700, WHITE, ls=1)}
  {text(682, 114, "30 days", 11, 600, LIGHT, anchor="end")}
  <g font-size="10" font-weight="700" fill="{MUTED}" text-anchor="middle">
    <text x="120" y="180">MON</text><text x="196" y="180">TUE</text><text x="272" y="180">WED</text><text x="348" y="180">THU</text><text x="424" y="180">FRI</text><text x="500" y="180">SAT</text><text x="576" y="180">SUN</text>
  </g>
  <g fill="{SAND}">
    <rect x="98" y="196" width="60" height="78" rx="8"/><rect x="174" y="196" width="60" height="78" rx="8"/><rect x="250" y="196" width="60" height="78" rx="8"/><rect x="326" y="196" width="60" height="78" rx="8"/><rect x="402" y="196" width="60" height="78" rx="8"/><rect x="478" y="196" width="60" height="78" rx="8"/><rect x="554" y="196" width="60" height="78" rx="8"/>
    <rect x="98" y="286" width="60" height="78" rx="8"/><rect x="174" y="286" width="60" height="78" rx="8"/><rect x="250" y="286" width="60" height="78" rx="8"/><rect x="326" y="286" width="60" height="78" rx="8"/><rect x="402" y="286" width="60" height="78" rx="8"/><rect x="478" y="286" width="60" height="78" rx="8"/><rect x="554" y="286" width="60" height="78" rx="8"/>
  </g>
  <g>
    <rect x="104" y="210" width="48" height="10" rx="4" fill="{TEAL}" opacity="0.55"/>
    <rect x="104" y="232" width="36" height="7" rx="3" fill="{SAND}"/>
    <rect x="180" y="210" width="44" height="10" rx="4" fill="{SAND}"/>
    <rect x="180" y="232" width="30" height="7" rx="3" fill="{SAND}"/>
    <rect x="256" y="210" width="48" height="10" rx="4" fill="{LIGHT}" opacity="0.9"/>
    <rect x="256" y="232" width="40" height="7" rx="3" fill="{SAND}"/>
    <rect x="332" y="210" width="44" height="10" rx="4" fill="{SAND}"/>
    <rect x="332" y="232" width="28" height="7" rx="3" fill="{SAND}"/>
    <rect x="408" y="210" width="48" height="10" rx="4" fill="{SAND}"/>
    <rect x="408" y="232" width="42" height="7" rx="3" fill="{SAND}"/>
    <rect x="484" y="210" width="44" height="10" rx="4" fill="{SAND}"/>
    <rect x="484" y="232" width="34" height="7" rx="3" fill="{SAND}"/>
    <rect x="560" y="210" width="48" height="10" rx="4" fill="{SAND}"/>
    <rect x="560" y="232" width="40" height="7" rx="3" fill="{SAND}"/>
  </g>
  <g>
    <circle cx="120" cy="352" r="8" fill="{TEAL}"/><circle cx="196" cy="352" r="8" fill="{SAND}"/><circle cx="272" cy="352" r="8" fill="{LIGHT}"/>
    <circle cx="348" cy="352" r="8" fill="{SAND}"/><circle cx="424" cy="352" r="8" fill="{SAND}"/><circle cx="500" cy="352" r="8" fill="{SAND}"/><circle cx="576" cy="352" r="8" fill="{SAND}"/>
  </g>
  {text(98, 410, "Theme key", 11, 700, CHARCOAL)}
  <circle cx="190" cy="405" r="7" fill="{TEAL}"/><text x="206" y="409" font-size="10" fill="{MUTED}">Education</text>
  <circle cx="300" cy="405" r="7" fill="{LIGHT}"/><text x="316" y="409" font-size="10" fill="{MUTED}">Update</text>
  <circle cx="410" cy="405" r="7" fill="{SAND}"/><text x="426" y="409" font-size="10" fill="{MUTED}">Prompt</text>
  {text(98, 448, "Planning sample · no live accounts or results", 11, 400, MUTED)}
'''
    return wrap(c)


def file_organisation():
    c = f'''
  <g>
    <rect x="90" y="250" width="260" height="170" rx="12" fill="{WHITE}" stroke="{SAND}"/>
    <rect x="90" y="250" width="260" height="48" rx="12" fill="{CHARCOAL}"/>
    <rect x="90" y="284" width="260" height="14" fill="{CHARCOAL}"/>
    {text(116, 282, "INDEX", 12, 700, LIGHT, ls=1)}
    <rect x="116" y="318" width="80" height="9" rx="4" fill="{SAND}"/>
    <rect x="214" y="318" width="100" height="9" rx="4" fill="{SAND}"/>
    <rect x="116" y="348" width="140" height="9" rx="4" fill="{SAND}"/>
    <rect x="116" y="378" width="60" height="9" rx="4" fill="{LIGHT}" opacity="0.8"/>
    <rect x="214" y="378" width="80" height="9" rx="4" fill="{SAND}"/>
  </g>
  <g>
    <path d="M450 260h190l34 38v112H450z" fill="{TEAL}" opacity="0.95"/>
    <path d="M450 260h60l20 26H450z" fill="{LIGHT}"/>
    <rect x="470" y="300" width="120" height="12" rx="4" fill="{WHITE}" opacity="0.8"/>
    <rect x="470" y="322" width="160" height="8" rx="4" fill="{WHITE}" opacity="0.55"/>
    <rect x="470" y="340" width="140" height="8" rx="4" fill="{WHITE}" opacity="0.55"/>
    <rect x="470" y="366" width="90" height="10" rx="5" fill="{CHARCOAL}" opacity="0.25"/>
  </g>
  <g transform="translate(560 210)">
    <rect x="0" y="0" width="150" height="190" rx="10" fill="{WHITE}" stroke="{SAND}"/>
    <rect x="0" y="0" width="150" height="38" rx="10" fill="{SAND}"/>
    <rect x="0" y="28" width="150" height="10" fill="{SAND}"/>
    {text(16, 25, "GUIDE", 10, 700, CHARCOAL, ls=0.5)}
    <rect x="16" y="62" width="118" height="8" rx="4" fill="{SAND}"/>
    <rect x="16" y="82" width="96" height="8" rx="4" fill="{SAND}"/>
    <rect x="16" y="102" width="108" height="8" rx="4" fill="{SAND}"/>
    <rect x="16" y="132" width="118" height="8" rx="4" fill="{SAND}"/>
    <rect x="16" y="152" width="84" height="8" rx="4" fill="{SAND}"/>
  </g>
  {text(90, 470, "Folder structure · naming convention · index", 12, 600, MUTED)}
'''
    return wrap(c)


def email_workflow():
    c = f'''
  <rect x="60" y="140" width="190" height="76" rx="14" fill="{WHITE}" stroke="{SAND}"/>
  <rect x="78" y="162" width="110" height="12" rx="4" fill="{CHARCOAL}"/>
  <rect x="78" y="186" width="140" height="8" rx="4" fill="{SAND}"/>
  {text(60, 250, "CAPTURE", 10, 700, MUTED, ls=1)}

  <line x1="270" y1="178" x2="310" y2="178" stroke="{TEAL}" stroke-width="2"/>
  <polyline points="302 170 314 178 302 186" fill="none" stroke="{TEAL}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>

  <rect x="310" y="140" width="190" height="76" rx="14" fill="{WHITE}" stroke="{SAND}"/>
  <rect x="328" y="162" width="110" height="12" rx="4" fill="{CHARCOAL}"/>
  <rect x="328" y="186" width="140" height="8" rx="4" fill="{SAND}"/>
  {text(310, 250, "TRIAGE", 10, 700, MUTED, ls=1)}

  <line x1="520" y1="178" x2="560" y2="178" stroke="{TEAL}" stroke-width="2"/>
  <polyline points="552 170 564 178 552 186" fill="none" stroke="{TEAL}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>

  <rect x="560" y="140" width="190" height="76" rx="14" fill="{WHITE}" stroke="{SAND}"/>
  <rect x="578" y="162" width="110" height="12" rx="4" fill="{CHARCOAL}"/>
  <rect x="578" y="186" width="140" height="8" rx="4" fill="{SAND}"/>
  {text(560, 250, "ACT", 10, 700, MUTED, ls=1)}

  <line x1="655" y1="216" x2="655" y2="245" stroke="{TEAL}" stroke-width="2"/>
  <polyline points="647 237 655 249 663 237" fill="none" stroke="{TEAL}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>

  <rect x="560" y="260" width="190" height="76" rx="14" fill="{CHARCOAL}"/>
  <text x="585" y="290" font-size="11" font-weight="700" fill="{LIGHT}">FILE</text>
  <rect x="585" y="302" width="130" height="8" rx="4" fill="#6e6a62"/>

  <rect x="140" y="390" width="520" height="80" rx="14" fill="{WHITE}" stroke="{SAND}"/>
  <text x="166" y="420" font-size="11" font-weight="700" fill="{MUTED}">REVIEW CADENCE</text>
  <rect x="166" y="436" width="468" height="10" rx="5" fill="{SAND}"/>
  <rect x="166" y="456" width="320" height="10" rx="5" fill="{LIGHT}" opacity="0.8"/>
  {text(140, 490, "Capture · triage · act · file · review", 12, 600, MUTED)}
'''
    return wrap(c)


THUMBS = {
    "budget-tracker.svg": budget,
    "meeting-notes.svg": meeting_notes,
    "responsive-landing.svg": responsive_landing,
    "business-site.svg": business_site,
    "report-template.svg": report_template,
    "onboarding-pack.svg": onboarding_pack,
    "training-deck.svg": training_deck,
    "content-calendar.svg": content_calendar,
    "file-organisation.svg": file_organisation,
    "email-workflow.svg": email_workflow,
}


def main():
    with open(os.path.join(OUT, "profile-placeholder.svg"), "w", encoding="utf-8") as f:
        f.write(portrait())

    for name, fn in THUMBS.items():
        save(name, fn())

    favicon = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="16" fill="{CHARCOAL}"/>
  <text x="32" y="43" font-family="Georgia, serif" font-size="26" font-weight="600" fill="{LIGHT}" text-anchor="middle">RF</text>
</svg>'''
    with open(os.path.join(OUT, "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(favicon)

    print("Assets written to", OUT)


if __name__ == "__main__":
    main()
