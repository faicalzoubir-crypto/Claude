"""Shared drawing pieces for the scenes (SVG / HTML strings).

Every id is prefixed with the scene id (p) so ids stay unique once the
scenes are mounted in one page.
"""

FONTS = """
    @font-face { font-family: "Caveat"; src: url("assets/fonts/Caveat-Bold.woff2") format("woff2"); font-weight: 700; }
    @font-face { font-family: "DejaVu Sans"; src: url("assets/fonts/DejaVuSans.ttf") format("truetype"); font-weight: 400; }
    @font-face { font-family: "DejaVu Sans"; src: url("assets/fonts/DejaVuSans-Bold.ttf") format("truetype"); font-weight: 700; }
    @font-face { font-family: "Inter"; src: url("assets/fonts/Inter-Medium.woff2") format("woff2"); font-weight: 500; }
"""

RNG = """
    function rng(seed) { return function () { seed |= 0; seed = (seed + 0x6D2B79F5) | 0; let t = Math.imul(seed ^ (seed >>> 15), 1 | seed); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
"""

# ---------------------------------------------------------------- palette
NAVY = "#1F3F67"
NAVY_D = "#132947"
YELLOW = "#F2B506"
GRAPHITE = "#3A3C44"


def defs(p, tablet_light=False):
    """Gradients shared by the character."""
    return f"""
      <linearGradient id="{p}-skin" gradientUnits="userSpaceOnUse" x1="70" y1="0" x2="198" y2="0">
        <stop offset="0" stop-color="#5A3324"/><stop offset="0.45" stop-color="#94593F"/>
        <stop offset="0.8" stop-color="#C4835F"/><stop offset="1" stop-color="#DFA27B"/>
      </linearGradient>
      <linearGradient id="{p}-neck" gradientUnits="userSpaceOnUse" x1="90" y1="0" x2="168" y2="0">
        <stop offset="0" stop-color="#3E2219"/><stop offset="1" stop-color="#7A4935"/>
      </linearGradient>
      <radialGradient id="{p}-hair" gradientUnits="userSpaceOnUse" cx="140" cy="60" r="140">
        <stop offset="0" stop-color="#4B3327"/><stop offset="0.55" stop-color="#21150F"/><stop offset="1" stop-color="#120B08"/>
      </radialGradient>
      <linearGradient id="{p}-sweater" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1" y2="0" gradientTransform="scale(1)">
        <stop offset="0" stop-color="#3C4049"/><stop offset="1" stop-color="#858A93"/>
      </linearGradient>
      <radialGradient id="{p}-tabglow" gradientUnits="userSpaceOnUse" cx="230" cy="260" r="150">
        <stop offset="0" stop-color="#DDEBFF" stop-opacity="{0.55 if tablet_light else 0}"/>
        <stop offset="1" stop-color="#DDEBFF" stop-opacity="0"/>
      </radialGradient>
"""


def head(p, look="ahead"):
    """Profile head facing right, local box about 0..200 x 0..310.
    Pivot for nods: svgOrigin 120 215."""
    return f"""
        <path d="M 90 186 C 94 228 90 262 82 312 L 180 312 C 163 272 156 240 157 212 Z" fill="url(#{p}-neck)"/>
        <path id="{p}-face" d="M 118 36 C 150 38 170 60 172 92 C 173 101 170 106 171 112 C 176 124 186 138 196 150
                 C 199 154 196 159 189 159 C 184 160 181 161 182 166 C 183 170 187 172 186 176
                 C 184 179 180 179 181 182 C 184 185 184 190 178 193 C 174 195 172 198 175 203
                 C 178 210 175 222 162 226 C 145 230 118 222 100 206 C 90 196 84 170 84 150 C 80 110 86 60 118 36 Z"
              fill="url(#{p}-skin)"/>
        <path d="M 182 166 C 183 170 187 172 186 176 C 184 179 180 179 181 182 C 184 185 184 190 178 193 C 175 189 174 183 176 178 C 176 173 179 170 182 166 Z"
              fill="#9C4F43" opacity="0.6"/>
        <ellipse id="{p}-cheek" cx="150" cy="164" rx="17" ry="10" fill="#C0584A" opacity="0.2"/>
        <path d="M 160 58 C 168 70 172 84 172 94" stroke="#FFD9AE" stroke-width="2.4" opacity="0.45" fill="none" stroke-linecap="round"/>
        <path d="M 175 120 C 182 131 189 141 195 149" stroke="#FFD9AE" stroke-width="2.4" opacity="0.5" fill="none" stroke-linecap="round"/>
        <path d="M 176 204 C 177 212 174 220 164 225" stroke="#FFD9AE" stroke-width="2" opacity="0.35" fill="none" stroke-linecap="round"/>
        <path d="M 181 152.5 Q 185 156.5 190 155" stroke="#6A3A2A" stroke-width="1.6" fill="none" stroke-linecap="round"/>
        <path d="M 152 50 C 140 62 128 80 122 100 C 118 112 116 124 114 134 C 106 126 96 124 90 132 C 84 150 82 170 86 190
                 C 70 186 58 168 54 150 C 40 110 48 60 80 38 C 100 24 132 22 152 50 Z" fill="url(#{p}-hair)"/>
        <circle cx="44" cy="106" r="27" fill="url(#{p}-hair)"/>
        <path d="M 60 88 Q 72 104 63 124" stroke="#6E2A2A" stroke-width="7" fill="none" stroke-linecap="round"/>
        <path d="M 84 46 C 104 34 130 32 148 50" stroke="#8C6449" stroke-width="5" fill="none" opacity="0.5" stroke-linecap="round"/>
        <path d="M 100 128 C 112 128 116 142 113 156 C 111 166 104 170 98 166 C 94 156 94 138 100 128 Z" fill="#8A523C"/>
        <path d="M 103 136 C 110 140 110 152 106 160" stroke="#5A3122" stroke-width="2" fill="none" stroke-linecap="round"/>
        <circle cx="104" cy="168" r="2.4" fill="{YELLOW}"/>
        <g id="{p}-eye">
          <path d="M 155 122 Q 163 116 171 121 Q 165 127 156 125 Z" fill="#E6D5C9"/>
          <ellipse id="{p}-iris" cx="{166.8 if look == 'down' else 166.2}" cy="{124.0 if look == 'down' else 122.4}" rx="3" ry="3.6" fill="#22150F"/>
          <path id="{p}-lid" d="{LID['down'] if look == 'down' else LID['ahead']}" stroke="#1B110C" stroke-width="2.6" fill="none" stroke-linecap="round"/>
          <path d="M 171.5 120.5 L 175.2 117.4" stroke="#1B110C" stroke-width="1.8" stroke-linecap="round"/>
          <path id="{p}-lowlid" d="M 157 125.5 Q 164 127.5 170 123" stroke="#6B3E2C" stroke-width="1.2" fill="none"/>
        </g>
        <path id="{p}-shut" d="M 154 123 Q 162 127.5 172.5 122" stroke="#1B110C" stroke-width="2.6" fill="none" stroke-linecap="round" opacity="0"/>
        <path id="{p}-brow" d="M 149 106 Q 160 99 172 103.5" stroke="#1F1410" stroke-width="4.2" fill="none" stroke-linecap="round"/>
        <path id="{p}-mouth" d="M 181.5 180.5 Q 177 181.5 172.5 181" stroke="#5A2B22" stroke-width="2" fill="none" stroke-linecap="round"/>
        <rect x="60" y="20" width="160" height="300" fill="url(#{p}-tabglow)" style="mix-blend-mode:screen"/>
"""


LID = {
    "ahead": "M 153 121.5 Q 162 114.5 171.5 120.5",
    "down": "M 153 122.8 Q 162 118.6 171.5 122.6",
    "wide": "M 153 120.5 Q 162 112.5 171.5 119.5",
    "squint": "M 153 123.2 Q 162 119.8 171.5 123.0",
}

BROW = {
    "neutral": "M 149 106 Q 160 99 172 103.5",
    "frown": "M 149 104.5 Q 160 101 171 109",
    "lift": "M 149 102 Q 160 93 172 98",
}
MOUTH = {
    "neutral": "M 181.5 180.5 Q 177 181.5 172.5 181",
    "frown": "M 181.5 180.5 Q 177 182.5 171.5 185",
    "smile": "M 182 180 Q 177.5 181.5 171 175.5",
}


def pencil(p, length=520):
    """Yellow HB pencil, tip at (0,0), body along +x (rotate the group)."""
    return f"""
        <g id="{p}-pencil">
          <path d="M 0 0 L 14 -4 L 14 4 Z" fill="#2B2B30"/>
          <path d="M 14 -4 L 52 -13 L 52 13 L 14 4 Z" fill="#E7C49A"/>
          <rect x="52" y="-13" width="{length - 110}" height="26" fill="{YELLOW}"/>
          <rect x="52" y="-13" width="{length - 110}" height="8" fill="#FFD54A" opacity="0.8"/>
          <rect x="52" y="5" width="{length - 110}" height="8" fill="#B88500" opacity="0.7"/>
          <rect x="{length - 58}" y="-14" width="30" height="28" fill="#B9BEC6"/>
          <rect x="{length - 58}" y="-14" width="30" height="7" fill="#E4E7EC"/>
          <rect x="{length - 28}" y="-13" width="28" height="26" rx="6" fill="#D97A80"/>
        </g>
"""


def writing_hand(p):
    """Right hand gripping the pencil, seen from above. Pencil tip at (0,0),
    pencil along -38 degrees; the arm comes in from the lower right."""
    return f"""
        <ellipse cx="190" cy="120" rx="150" ry="80" fill="#000" opacity="0.32" filter="url(#{p}-soft)"/>
        <path d="M 318 150 L 206 222 L 292 372 L 430 290 Z" fill="#5C6069"/>
        <path d="M 318 150 L 206 222 L 222 248 L 334 176 Z" fill="#7C818A"/>
        <path d="M 226 252 L 336 180 M 238 274 L 348 202" stroke="#4A4E56" stroke-width="3" opacity="0.7"/>
        <path d="M 118 -104 C 176 -138 250 -112 282 -62 C 318 -4 336 74 326 156 L 214 226 C 166 178 128 112 110 54 C 94 2 90 -66 118 -104 Z" fill="url(#{p}-handskin)"/>
        <path d="M 150 -96 C 160 -86 168 -70 166 -54 M 206 -92 C 214 -80 216 -64 212 -50 M 250 -70 C 256 -58 256 -44 250 -32" stroke="#8A543E" stroke-width="3" fill="none" opacity="0.5" stroke-linecap="round"/>
        <path d="M 64 -2 Q 112 22 164 22" stroke="#A86A4E" stroke-width="30" fill="none" stroke-linecap="round"/>
        <g transform="rotate(-38)">{pencil(p)}</g>
        <path d="M 72 -20 Q 108 12 156 36" stroke="url(#{p}-handskin)" stroke-width="38" fill="none" stroke-linecap="round"/>
        <ellipse cx="74" cy="-20" rx="11" ry="8" transform="rotate(40 74 -20)" fill="#E2B08E" opacity="0.8"/>
        <path d="M 44 -36 L 132 -106 Q 170 -128 206 -96" stroke="url(#{p}-handskin)" stroke-width="34" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
        <path d="M 52 -48 L 128 -110" stroke="#E7B793" stroke-width="6" fill="none" opacity="0.55" stroke-linecap="round"/>
        <ellipse cx="50" cy="-40" rx="12" ry="9" transform="rotate(-38 50 -40)" fill="#EBC1A2"/>
        <path d="M 128 -96 C 134 -102 142 -104 148 -100" stroke="#8A543E" stroke-width="2.5" fill="none" opacity="0.6" stroke-linecap="round"/>
"""


def hand_defs(p):
    return f"""
      <linearGradient id="{p}-handskin" gradientUnits="userSpaceOnUse" x1="40" y1="-120" x2="320" y2="220">
        <stop offset="0" stop-color="#D69A74"/><stop offset="0.6" stop-color="#B07052"/><stop offset="1" stop-color="#7E4A36"/>
      </linearGradient>
      <filter id="{p}-soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
"""
