# SPEC: «جوج نهائيات، جوج خرجات، نتيجة معاكسة» (Radès 2019 vs Rabat 2026)

GOAL: the viewer understands why CAS ruled opposite ways: a forfeit is decided by the referee on the pitch,
not by a committee months later. Then they answer the closing question in the comments.

OUTPUT: HyperFrames, 1080 × 1920, 30 fps, 98 s, Moroccan Darija (Arabic script, RTL), captions burned in.

TIME: the brief's scene windows plus s2b (added 27 Nov at the user's request): s1 0–7 · s2 7–19 · s2b 19–26 ·
s3 26–38 · s4 38–53 · s5 53–66 · s6 66–79 · s7 79–90 · s8 90–98. Inside each window every beat is tied to a spoken word (script.json `anchors` →
cues.js). Until the user's recording exists, word times are ESTIMATED (tools/build.py).

LOOK (the user's brief, which overrides brand/BRAND.md for this film):
- ground: vertical gradient #121B30 → #0D1426 → #090E1C. Photo scenes: the same photo blurred (radius 38)
  and darkened to 42 %, baked by tools/images.py, under a navy veil (50 % top → 95 % bottom).
- ink #FFFFFF, secondary #E3E8F1, muted #8E99AE / #9AA6BC, sources #8893A8.
- accent gold #ECB840: progress bar, key words, final verdicts (last timeline dot, CAS line, question).
- code: 2019 = red #E24848 (labels, dots, stamp, «والفار معطل»); 2026 = green #26B070.
- type: Tajawal (bundled woff2, 500/700/900). Lower-half lines 46–74 px, hero words 88–128 px, labels 32 px,
  timeline text 44–46 px + dates 32 px, sources 28 px, captions 62 px / 900.
- photos: rounded cards (radius 28 px, 900 × 540 or 900 × 420 at x 90, y 340), slow Ken Burns 1.02 → 1.10.
  s1 is a full-bleed split screen (img1 top, img3 bottom) with a red and a green rule.
- layout: nothing important above 250 px or below 1520 px (the brief). Labels 262–322 px; cards 340–880 px;
  lower-half graphics 920–1330 px; captions bottom edge at 1496 px. Timeline text ends at x 866 px
  (clear of the right-hand action rail).
- progress bar: 7 px gold at y 0, fills right → left over 91 s. Fade to black over the last 0.5 s.

OBJECTS: only the user's photos (8 + photo 9 added for s2b) (placeholders until they arrive); no logos, no generated or stock images.

MOTION:
- arrivals `expo.out` 0.5–0.7 s with a 26–40 px rise (the brief's fade + slide up); hero numbers blur-in;
  stamps slam (scale 1.75 → 1, `power4.in`, 0.22 s, tilted −6/−7°) with a 4-frame card shake;
  timelines draw dot by dot (segment `power2.inOut` 0.4 s, dot `expo.out` 0.4 s);
  table rows slide in from the right (RTL), values blur-in 0.25 s apart; gold underline draws right → left.
- exits: blur-out 8 px + fade, 0.2–0.24 s; photo swaps: blur 12 → 0 in 0.28 s.

SHOTS:
1. s1 hook: frame 0 = both photos + labels + «جوج نهائيات.»; second line on «خرج»; gold «ونتيجة معاكسة» on «معاكسة».
2. s2 Radès: card img1; 4 lines on «31», «فالدقيقة», «والفار», «الوداد»; counter 00:00:00 → 01:25:00 on «ساعة»;
   red stamp «الحكم صفّر النهاية» on «الحكم».
2b. s2b statement (photo 9, IMG_7449): label «رادس · من بعد الماتش»; «رئيس الوداد:» then «حنا مانسحبناش،»
   on «حنا» and «الحكم لي قرر يصفر نهاية المباراة» («الحكم» in red) on «الحكم». Narration = the user's sentence.
3. s3 2019 path: card img2; 4-point red timeline on «الكاف», «الطاس», «لجنة», «وفـ2020» (last gold); sources.
4. s4 Rabat: card img3 → 4 («ربع») → 5 («ماني») → 6 («دياز»), text beats per photo; green stamp on «والسنغال».
5. s5 2026 path: card img7; 3-point green timeline; img8 + gold stamp «السنغال بطلة» on «رجعات» (≈ 0:55).
6. s6 table: title, headers, rows on «واش», «والحكم», «السنغال», «والحكم» (2nd); row 1 gold border.
7. s7 key line: 4 lines on the voice, gold underline; dark box (CAS did not approve the walk-off; Thiaw's sanction).
8. s8 outro: blurred img7; gold pill; appeal line; gold question on «وانتوما»; CTA; fade to black.

SOUND: the user's own recorded voice (no AI voice). No music in this draft (the brief allows none);
a very low neutral bed can be added under the voice on request. No sound effects (serious news tone).

BANNED: any fact, number, date or name not in the brief; logos (CAF, CAS, clubs, federations); AI or stock
imagery; emojis; text in the top 250 px or bottom 400 px; titles moving after they land; pulsing loops;
the narration rewritten or translated (captions = the user's script word for word).

QA frames: 0 (thumbnail reads), 6.3 (gold hook), 12.2 (four Radès lines), 18.2 (counter + stamp),
30.6 (full 2019 timeline), 37.5 / 40.4 / 41.9 / 45.2 (four Rabat beats), 54.5 + 57.8 (2026 timeline,
stamp), 71.2 (table), 82.2 (key line + box), 90 (question + fade).
