# BRIEF: «واش ترجع الصويرة موكادور؟» (v2)

- **What:** a faceless explainer reel about Essaouira's names (Mogador → Essaouira), modelled on the
  user's reference reel (a Darija "understand it with me" history short about El Jadida): flat vector
  illustrated scenes, the Darija text appearing word by word, one amber key word or pill per line,
  a chapter progress bar at the top, a source tag per scene, a closing question asking viewers to comment.
- **v2 structure (user, 2026-12-09):** open on the news (André Azoulay recently called for bringing back the
  city's old name) and the question «شنو هي هاد المدينة؟» with the city unnamed (map + pin «؟»); reveal
  Essaouira / Mogador; tell where both names come from (unchanged body); then the 2026 debate (both sides,
  no decision yet) and the closing question: if the administrative name became Mogador, do you agree or not?
  The «مرسى تمبكتو» teaser was dropped so it does not compete with that question.
- **Wording kept accurate:** a call/proposal at a forum, not a decision; Azoulay himself said it is not about
  changing the name in official documents; Essaouira remains the official name. No portrait of him: text only.
- **v3 (user: «بغيت الفيديو أقصر»):** 89.6 s, close to the reference's 85 s. Cut the Portuguese fort scene
  (1506, Castelo Real: a side story that explains neither name) and one secondary line in the dye, sultan,
  Cornut, name, port, independence (UNESCO 2001) and debate scenes; CTA hold 2.5 s. Nothing about the
  origin of the two names was cut.
- **Format:** 1080 × 1920, 30 fps, about 90 s (v2: 111 s, v1: 93 s). Instagram Reels / TikTok / Shorts.
- **Language:** Moroccan Darija in Arabic script (RTL). The user proofreads the wording.
- **Sound (v4, user 2026-12-10):** no music: the user adds the music and their own voice in their edit. The
  film carries sound effects only, redone to sound professional rather than "kids' TV" (the v1–v3 bubbly
  pop on the pills is gone): soft air whooshes on scene changes (3 variants), a short dry tick on pills, a
  riser into a low hit on the Essaouira reveal, a low hit on «ونتا؟», a soft thud for the map pin, a
  mechanical clack for the name sign. Synthesized by tools/sfx.py, peaks -7 to -17 dBFS so voice and
  music sit on top. `livrables/script-lecture.md` gives the timed lines for recording the voice; the
  timings come from reading time (tools/assemble.py).
- **Look:** brand/BRAND.md for all text and chrome (text #E8EEEC, amber #F4A62A highlights and pills with
  #0D1316 text, dark #0D1316 top of every sky, brand grid on the map/blueprint/name/end cards). The
  illustrated scenes keep real colours (blue boats, white-and-blue medina, ochre ramparts): the user
  approved this split.
- **Channel name:** placeholder «حكاية مدينة» (script.json `channel`) until the user gives theirs. The
  reference account's name and logo are not reused.

## Facts and sources (checked 2026-12-09; Wikipedia itself was unreachable from the build container)

| Claim | Source |
| --- | --- |
| Phoenician site on Mogador island, 7th–6th c. BC (≈ 2,600 years) | Mogador island archaeology summaries |
| Juba II set up purple-dye production there (Pliny); the islands are the Îles Purpuraires | Pliny, *Natural History*; UNESCO synthesis |
| "Mogador": Phoenician *migdol* (small fortress) / Berber *Amegdul* / saint Sidi Mogdoul buried there | UNESCO synthesis; Britannica; Wikipedia mirrors |
| Castelo Real built 1506 (Diogo de Azambuja), abandoned by 1510, garrison moved to Safi (v1–v2 only) | Castelo Real articles |
| Sultan Sidi Mohammed ben Abdallah started the new city in 1760 (city by 1764) | encyclopedias; Schroeter |
| He closed the southern coast to European traders; consuls of Safi, Agadir, Rabat moved to Mogador | UNESCO nomination file |
| Layout by French engineer Théodore Cornut, European military architecture (Vauban influence) | UNESCO WHC 753 |
| "Essaouira" = diminutive of *ṣūr* (wall): "the little rampart"; "well-designed / picture" is a folk reading (shown as «رواية أخرى») | Wikipedia etymology (via search); HandWiki |
| Ten years after its foundation, Morocco's principal port; linked the Sahara with Europe | Schroeter; UNESCO |
| Official name Essaouira after independence (1956; some sources 1957) | several, see search notes |
| Medina inscribed on the World Heritage List in 2001 (v1–v2 only) | UNESCO WHC 753 |
| Known as "the port of Timbuktu" (v1 teaser only, dropped in v2) | UNESCO nomination file |
| 19 Nov 2026, opening of the first «Mogador Essaouira Conversations»: royal adviser André Azoulay (born in Essaouira, 1941; founding president of the Essaouira-Mogador Association, 1992) calls for "recovering" the name Mogador | Hespress; Le Matin (lematin.ma/nation/…/376751); Alyaoum24 FR (66735); Zanqa20 (rue20.com/1046791) |
| He says it is not simple and not about changing the name in official documents but about restoring a history; cites 12th–13th-century maps; calls the name Moroccan, not colonial | Akhbarona (436192); Zanqa20; Alyaoum24 FR |
| Pushback: PJD warns against touching the city's identity; Driss El Ganbouri questions his mandate; Al-Quds op-ed against replacing the name | Nichane (377597); Moroccomail (22/11/2026); Al-Quds Al-Arabi |
| No official decision; Essaouira remains the official name (checked 2026-12-09) | Alyaoum24 FR; Communes Maroc (11/2026) |
