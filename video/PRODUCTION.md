# Digital Transformation in Land Data Collection — production notes

BTM532 Assignment 2 · TNB Land Management (LMU-PSD) · MoWA + SmartView · HINGE · 20:00 · 1920×1080 · 30 fps

> **Revision 2 (current):** UiTM mockup intro at 0:00, LWM → LMU, two presenters (Arif Firdaus bin Moslim 2025537477; Hazrin Ashwad bin Hawari 2025521867), New Model Generation rewritten as **LMU-MoWA 2.0** (existing capabilities vs 3 proposed enhancements) and Gap Analysis aligned to it. See `deliverables/REVISION_REPORT.md` for the audit, scripts and quality check. Sections 4–6 below describe the first cut and are kept for history.
Built with [HyperFrames](https://hyperframes.heygen.com) (HTML + GSAP rendered to MP4).

**Status: PREVIEW. The final render has not been done yet.** Approve the preview first, then render the final file (see the end of this document).

---

## 1. What the transcription found

Both source videos in the Drive folder were transcribed (faster-whisper `medium`) and checked with a speech detector (Silero VAD):

| File | Length | Speech | What it is |
| --- | --- | --- | --- |
| `1. Final MoWA Launching.mp4` | 1:54.6 | **none** (music + on-screen text) | Launch promo: satellite intro → web app (dashboard, work package, assign, users, reports) → mobile app (GIS map, navigation, digital checklist, audit trail) → logo outro |
| `2. LMU Digital Workflow..mp4` | 1:07.2 | **none** (music + on-screen text) | Live-action workflow: work assign → route planning → mobile data capturing → checklist update → quality assurance → live dashboard |

Whisper's only "words" were hallucinations over music ("Thanks for watching…", "You"), so they were discarded. There is no narration to cut, so the video is driven by a **new narration script** (4 presenters). The source videos are used as real footage of the system, cut by the list below.

## 2. Cut list — what was kept and what was removed

Kept clips (`tools/cutlist.tsv`, 23 clips, ~1:50 of footage in total):

| Clip | Source | In–Out | Used in |
| --- | --- | --- | --- |
| hook_earth, hook_sat | v1 | 0:00–0:14.6 | Cold-open hook (under "4.9 hours → under one hour") |
| gis_scan | v1 | 0:16.6–0:21.9 | Horizon Scanning, GIS force |
| web_intro, web_dash, web_pkg, web_assign, web_users, web_reports | v1 | 0:40–1:10 | Existing systems · Web app |
| mob_map, mob_zoom, mob_nav, mob_check, mob_audit | v1 | 1:17–1:42 | Existing systems · Mobile app |
| wf_overview … wf_dash (8 clips) | v2 | 0:06.8–0:56 | Internal Audit · stage-by-stage |

Removed (repetitive, dead air or awkward):

- **Repeated logo reveals:** v1 0:33–0:40 (search bar → logo), 0:44–0:48, 1:10–1:17 (logo again + tablet home screen), v2 0:00–0:06.8 (logo + title).
- **Dead air / black frames:** v1 0:14.6–0:16.6 and 0:22–0:32 (black + "PSD/Discover…" text cards duplicating our own titles); v1 1:52–1:54.6 (2.6 s silent tail).
- **Repeated shot:** v2 0:25–0:29.8 (second, identical route-planning angle + vest close-up).
- **Overlong holds:** v2 0:49.9–0:52 and 0:56–1:07 (meeting shot repeated + glitch logo outro); v1 1:42–1:52 (glitch outro).

Pauses in the narration were also tightened: each voice beat is trimmed to 60 ms of silence, sentences inside one topic are 0.3 s apart, and only a change of visual gets ~1.3 s to land.

## 3. The hook

The strongest fact in the team's material is the time saving, so the film opens on it instead of a title:

> "Four point nine hours. That is how long one land health assessment used to take at TNB… Today, the same assessment takes less than one hour. So what changed? And what should change next?"

A counter rolls 0.0 → 4.9 HOURS over the satellite footage, rolls down to **0.84** in green, a −83% badge lands with the only riser→impact in the film, and the two questions set up the whole HINGE structure. Then the title card arrives at 0:16.

## 4. Timeline (20:00)

| Time | Scene | Presenter | Content |
| --- | --- | --- | --- |
| 00:00 | 1 Introduction | P1 | Hook · title · course · TNB land · what LHA is · data → decisions · MoWA & SmartView · HINGE |
| 01:55 | 2 Horizon Scanning | P1 | 5 external forces → operational efficiency · previous manual method · 5 pain points · **Quiz 1 @ 04:20** |
| 04:42 | 3 Internal Audit — current workflow | P2 | 6 stages, each with real footage · roles · strengths / where to look next |
| 07:14 | 4 Existing digital systems | P2 | MoWA architecture · web app · mobile app · offline sync · SmartView (conceptual) · reported results · **Quiz 2 @ 09:58** |
| 10:20 | 5 New Model Generation | P3 | "PROPOSED DIGITAL IMPROVEMENTS": 6 proposals with conceptual illustrations · why these six |
| 12:19 | 6 Proposed future workflow | P3 | 8-node animated flow (with the validation reject loop) · 5 expected benefits (targets) · 3 KPIs · phased rollout |
| 14:38 | 7 Gap Analysis | P4 | Data / People / Skills · current state · gap matrix · effectiveness & beneficiaries · **Quiz 3 @ 17:13** |
| 17:33 | 8 Benefits & challenges | P4 | 4 benefits · 5 challenges, each with a proposed mitigation |
| 18:38 | 9 Conclusion | P4 | HINGE recap · 3 recommendations · "Better data, smarter decisions, more efficient land management." · 4 presenters · thank you · APA references |

Scene boundaries are within ~20 s of the master-prompt timeline; Scene 4 runs longer because it carries the real system footage and the reported results.

## 5. Sound

- **Voice:** 95 beats, 4 distinct synthetic guide voices (Kokoro, on-device): P1 `af_heart`, P2 `am_michael`, P3 `bf_emma`, P4 `bm_george`. These are placeholders. Each presenter can record their own lines (same beat ids, see `deliverables/narration_script.md`), drop the files into `assets/voice/<beat>.mp3`, and run `python3 tools/make_voice.py` / `tools/build.py` to re-time everything.
- **Music:** the original LMU-MoWA launch music under the hook. The bed under the narration is a **placeholder** built from the music of the two TNB videos, sitting at 0.09 under voice and lifting to 0.26 for the title, the quiz countdowns and the references. Swap `assets/music/bed.m4a` for a licensed track (CapCut/Canva library, or a HeyGen catalog track) before submission if you need to.
- **Effects (203 cues, bundled Pixabay-licensed library):** whoosh on scene cuts and footage changes, pop when a chip, card or number lands, soft click for list items, key ticks for the 7-second quiz countdown, chime on the revealed answer, one riser→impact at the hook payoff, impacts on the big reveals (goal, 83 %, three pillars, final line). Every cue is placed on the word or animation that causes it.

## 6. Academic accuracy — what is labelled how

- **TNB figures** (83 %, 4.9 h → 0.84 h, 212,025 pages, RM143,862, 975 kg CO₂e, 2,500 → 7,000 parcels/year, 21,755 parcels) come from the team's LMU-MoWA briefing deck. They are shown with "Source: LMU-PSD … as reported" and are spoken as "the organisation's own figures". **Confirm them with the system owner before submission.**
- **SmartView** is shown only as its box in the deck's architecture diagram plus a window stamped "CONCEPTUAL ILLUSTRATION — not an actual SmartView screenshot". No features are claimed beyond that role.
- **Existing vs proposed:** scenes 5–6 carry a permanent "PROPOSED DIGITAL IMPROVEMENTS / PROPOSED FUTURE WORKFLOW" banner. Offline sync, digital checklist, geo-tagging, auto-reporting, QAQC and dashboards are described as **existing** (they are in the deck/videos); the proposals are only things the deck does not show (point-of-capture validation rules, scheduled Esri⇄Smallworld integration, GPS accuracy capture, photo-to-checklist linking, governed central data, KPIs, phased rollout).
- **Benefits and KPIs** are labelled "targets, not results" and "target set after baseline". No invented numbers.
- The 6 stage names follow the master prompt; each shows the TNB term from the deck (Desktop Study, Plan & Navigation, Site Data Collection, Quality Control, Reporting, Dashboarding).
- **References (APA 7):** Vial (2019), Verhoef et al. (2021), Matt et al. (2015), Westerman et al. (2014), Longley et al. (2015), plus the LMU-PSD briefing deck and the two videos. Check them against your library database before submission, and add the official assignment guideline if your lecturer wants it cited.

## 7. Preview, check and render

```bash
cd video
bash tools/fetch_footage.sh            # footage + music are not stored in git (TNB material)
npx hyperframes preview                # Studio preview in the browser
npx hyperframes check                  # lint + runtime + layout
npx hyperframes render --quality delivery -o renders/final.mp4   # FINAL, only after approval
```

Change presenter names in `PRESENTERS` at the top of `tools/build.py`, then run `python3 tools/build.py`.

Files: `index.html` (root: scenes, voice, music, SFX) · `compositions/s1…s9.html` (scenes) · `compositions/captions.html` (burned-in English subtitles) · `deliverables/subtitles_en.srt` (same subtitles as a sidecar for CapCut/YouTube) · `deliverables/narration_script.md` (timed script per presenter) · `tools/` (script, TTS, builder, cut list).
