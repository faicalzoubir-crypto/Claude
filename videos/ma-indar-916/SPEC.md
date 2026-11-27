# SPEC: MA-INDAR, le système national d'alerte — version 9:16 sans voix

(Vertical recomposition of `videos/ma-indar`: 1080 × 1920, no narration, no captions, loanwords written in
their own language; see REVIEW.md. The 16:9 spec below still describes the beats.)

GOAL: the viewer knows what MA-INDAR is (an alert pushed to every phone in a threatened zone, by cell
broadcast and SMS, free, no sign-up, no app), that it was tested in Sidi Aayad (Midelt) on 24 November
and launches in December 2026, and why national roaming (announced 16 November) completes it, and they
switch roaming on.

OUTPUT: HyperFrames, 1920 × 1080, 30 fps. Darija voice (male, calm, dynamic pace), Arabic captions.
About 1:30, the last 5 s left empty (ivory) for the person's own end card.

TIME: set by the voice (tools/voice.py → tools/assemble.py); the brief's scene windows are the target
(each scene lands within about 2 s of its window).

LOOK (the brief, not brand/BRAND.md):
- ground ivory #FAF9F5, ink #141413, accent clay #D97757 (type in clay: #BD5D3C for contrast);
  alert red #C8372D only on alert moments (notifications, alert rings, the alert zone of scene 2,
  phones receiving an alert); success green #3E8E5E only on the checks.
- flat motion graphics: no shadows, no gradients except the severity gauge, 1.5 px #E1DDD2 hairlines,
  14–22 px radii. Phones drawn flat (ink body, ivory screen). No real faces, no official logos;
  operators are « Opérateur A / B ».
- every alert notification on screen carries « مثال » (clay pill, ≥ 28 px on screen).
- type: IBM Plex Sans Arabic 600/700 (titles 50–96 px, labels 30–34 px), Inter for Latin.
  Captions: 44 px Plex Arabic on an ivory chip at y 946, inside the title-safe box.
- map: the whole national territory as ONE shape (union of the 12 regions, Sahara included), no line
  between north and south; region and province limits from geoBoundaries (OSM) — 12 regions,
  75 provinces, checked to tile each region within 0.04 %; commune of Sidi Aayad = OSM relation
  2827130 (100 % inside Midelt province). Relief: AWS terrain tiles, multiply-shaded, 2.2× exaggeration.

MOTION: arrivals expo.out 0.45–0.6 s; words blur 6 px → 0 in 0.14 s, 0.08–0.1 s apart; exits blur-out
0.18–0.2 s; camera moves power3.inOut. Map dive (scene 5): log-linear zoom ×1.06 → ×44 in about 2.7 s,
Morocco → Drâa-Tafilalet → Midelt → Sidi Aayad, tilt 0° → 28° (perspective 1700 px). Vibration:
±5–7 px alternating every 36 ms.

SOUND: soft, serious bed (70 BPM, D minor: Dm(add9) – B♭maj7 – Gm7 – A), ducked −7 dB under the voice;
alert tone + vibration only in scenes 1 and 4; pops/clicks only on chips, checks and the roaming toggle;
chime on the test's success; mix −14 LUFS, peaks ≤ −1 dBTP.

BANNED: invented numbers or dates (only 24 November, 16 November, December 2026 appear); invented test
locations (only Sidi Aayad is shown); real faces, ministry or operator logos; a red that is not an
alert; the alert sound outside scenes 1 and 4; any line separating the Sahara.

SHOTS (cue = narration word):
1. s1 phone dark, silent toast on «فالسيلانس»; on «فجأة» the screen wakes, notification + «مثال», rings, buzz,
   alert; «MA-INDAR» lands beside the phone.
2. s2 whole map; system name; red zone + its phones light on «رسالة/تيليفون»; flood and fire tiles on their words.
3. s3 split: mast → waves reach five phones at the same instant on «اللحظة»; SMS from MA-INDAR.
4. s4 close-up: notification with «مثال», sound + vibration; «حتى فالسيلانس»; four tiles, each lighting its line;
   three checks.
5. s5 map with the Sidi Aayad point pulsing; dive; «سيدي عياد – إقليم ميدلت | 24 نونبر».
6. s6 the commune traced in clay; three phones inside show «Test, Test, Test» (+ «مثال»), four outside stay dark;
   green check on «نجحات»; «دجنبر 2026: الانطلاقة».
7. s7 generic village; Opérateur A phone «Pas de service»; Opérateur B mast; «؟».
8. s8 «الرومينغ الوطني»; dashed clay link A → B mast; «16 نونبر», «أوتوماتيكي»; same number, same plan, no extra.
9. s9 two puzzle pieces lock on «كيكمّلو»; the village phone receives the alert (no sound).
10. s10 «Paramètres réseau», «Itinérance» switched on at «فعّل»; share; 5 s empty ivory end card.
