# REVIEW — MA-INDAR (explainer, darija, 16:9)

## What was built
92 s at 1920 × 1080, 30 fps: ten scenes that follow the brief's script and windows (each scene lands within
about 2 s of its planned slot), then 5 s of empty ivory for the person's own end card (Faïçal Zoubir /
فيصل زوبير + Fz), which they import themselves. The brief's palette (ivory / ink / clay, red only for alerts)
replaces the repo's default brand for this film, as the person asked.

## Creative calls
- Voice: HADRA (`Jip7e/habibi-tts-doda-darija`, F5-TTS fine-tuned on Moroccan Darija), male speaker M2
  ("deep & narrative", median pitch ≈ 125 Hz), one steady pace (speed 1.05; two short lines slower, 0.90–0.98,
  to stay clear). Each phrase is the best of up to five takes, chosen by a Darija ASR
  (`boumehdi/wav2vec2-large-xlsr-moroccan-darija`): character error rate 0–15 %, mostly spelling variants
  of the ASR itself (تليفون/تيليفون, فجا/فجأة); "SMS" and "أعلن" are the least certain words.
- Map: one national shape (union of the 12 regions, Sahara included, no internal separation line), region
  and province limits from geoBoundaries (OpenStreetMap), commune of Sidi Aayad from OSM relation 2827130.
  Scene 2 shows the outline only; region and province lines appear during the dive of scene 5.
- Relief of the Atlas: AWS terrain tiles shaded into multiply maps, four levels of detail; the map plane
  tilts to 28° in perspective as the camera dives (the "light 3D").
- Scene 5 shows ONE test point (Sidi Aayad): the other test zones are not known from the brief, so none were
  placed (no invented locations). The alert zone of scene 6 is the commune boundary itself.
- Scene 2's red zone is a neutral circle, unlabelled, so it does not suggest a real event.
- Every alert notification on screen carries «مثال» (scenes 1, 3, 4, 6, 9).
- Phone UI text is in French where the brief gave it (Pas de service, Paramètres réseau, Itinérance,
  Opérateur A / B). The phone in scene 8 shows «Itinérance R» once roaming connects, tying it to scene 10.

## Measured, looked at, not checked
- `hyperframes check`: no errors. Snapshots of every scene, the review sheets and the phone sheet were looked at.
- Sound was measured, not heard: final mix normalized to −14 LUFS / −1 dBTP; voice ≈ −24 LUFS per clip before
  the mix gain; music bed ducked −7 dB under the voice. The alert tone (emergency-broadcast style, 853 + 960 Hz)
  and the vibration play only in scenes 1 and 4.
- The facts of the narration come from the brief. The national-roaming announcement by minister Ahmed Rahhou
  matches press coverage of mid-November 2026; MA-INDAR itself and the Sidi Aayad test (24 November) could not
  be confirmed by a web search and are used as given.

## Weakest shots / with more time
- Scene 7 opens on the bare village for about 1 s before the phone arrives.
- Scene 9's village alert holds about 1.7 s; it reads, but a longer hold would help.
- The music is generated in code (no music catalogue was available without a HeyGen sign-in): a soft
  D-minor bed, never heard by a person before delivery.

## Warnings kept
- `timeline_track_too_dense` on the captions file (48 caption groups in one file, by design: one captions track).
- Phone UI details (status bars, the «R» badge) are under the 28 px type floor on purpose; the readable text
  (titles, «مثال», notification titles) is at or above it.
