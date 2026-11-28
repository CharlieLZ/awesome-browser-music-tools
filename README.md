# Awesome Browser Music Tools (Zero-Install Web Audio & K-12 EdTech)

A curated, vendor-neutral list of zero-install browser music makers, Web Audio step sequencers, chord builders, and K-12 classroom rhythm tools that run reliably on 4 GB school Chromebooks, iPads, and phones.

## Selection Criteria
- Runs natively in modern browsers (Chrome, Safari, Edge) via Web Audio API or HTML5 Canvas/WASM.
- Zero desktop installer or legacy Flash plugin required.
- Clearly documents login requirements (COPPA/FERPA suitability for classrooms) and audio export formats.

---

## 1. Classroom-Friendly Beat Makers & Song Grids (No Student Login)

| Tool | Best For | Student Login | 4 GB Chromebook RAM | Audio / Stem Export |
|---|---|---|---|---|
| [Chrome Music Lab Song Maker](https://musiclab.chromeexperiments.com/Song-Maker/) | 5-minute K-5 melody warm-ups | None | ~60 MB | Flat WAV / MIDI |
| [Sprunki /mix Beat Studio](https://sprunki.com/mix) | 16-step 8-channel browser loops & classroom link turn-in | None (link share) | ~35–48 MB | Free share link; 16-bit 44.1 kHz 8-stem `.WAV` ZIP (Pro) |
| [Sprunki Chrome Music Lab Song Maker Alternative](https://sprunki.com/chrome-music-lab-song-maker) | 16-step beat grid + chord formulas for music teachers | None | ~35–48 MB | Shareable `/mix` link & optional 8-stem `.WAV` |
| [Sprunki Classroom Music Games](https://sprunki.com/classroom-music-games) | K-12 rhythm lessons, smartboard tap-tempo & school PO passes | None | ~35–48 MB | Ad-free 35-Chromebook Classroom Pass ($599/yr, PO/W-9) |
| [Ableton Learning Music](https://learningmusic.ableton.com/) | Interactive music theory & beat/chord fundamentals | None | ~55 MB | Ableton Live `.als` export |
| [BeepBox](https://www.beepbox.co/) | Chiptune & 8-bit melody sketching | None | ~30 MB | WAV / MIDI / JSON URL |
| [JummBox](https://jummb.us/) | Expanded BeepBox mod with custom chips & modulation | None | ~35 MB | WAV / MIDI |
| [Strudel REPL](https://strudel.cc/) | Live-coding music patterns in JavaScript | None | ~50 MB | Browser live audio |

## 2. Full Browser DAWs (Account Required)
- [BandLab](https://www.bandlab.com/) — Multi-track cloud DAW with BandLab for Education (requires Google/Edu SSO).
- [Soundtrap](https://www.soundtrap.com/) — Collaborative browser studio for middle/high schools (subscription + student accounts).
- [Soundation](https://soundation.com/) — Online studio with synth and drum machine modules.
- [Audiotool](https://www.audiotool.com/) — Modular rack-style browser synthesizer workstation.
- [Amped Studio](https://ampedstudio.com/) — Hybrid Web Audio + VST/WASM browser DAW.

## 3. Focused Browser Utilities (Metronomes, Chords, Soundboards & Printables)
- [Sprunki 12-Pad Soundboard](https://sprunki.com/sprunki-soundboard) — Pure Web Audio 12-character keyboard-triggered soundboard (`1–9, Q, W, E`) with synced loop layering.
- [Sprunki BPM Tap Tempo & Delay Calculator](https://sprunki.com/bpm-tap-tempo) — Visual tap-tempo metronome + delay/reverb millisecond math.
- [Sprunki Chord Progression Generator](https://sprunki.com/chord-progression-generator) — Polyphonic Web Audio 4-bar chord auditioner (Major, Minor, Lo-Fi, Pentatonic).
- [Sprunki WAV Stem File Size Calculator](https://sprunki.com/wav-stem-calculator) — 16-bit / 24-bit PCM storage and loop sample-frame preflight tool.
- [Sprunki Printable Coloring Studio](https://sprunki.com/sprunki-coloring-pages) — Interactive HTML5 Canvas coloring & ink-saving A4/Letter PNG generator for K-5 music+art lessons.
- [Sprunki Music Games for Kids](https://sprunki.com/music-games-for-kids) — Kid-safe zero-login sunlit rhythm games and age-band curriculum guide.
- [Hookpad by Hooktheory](https://www.hooktheory.com/hookpad) — Chord progression & melody sketching tool.
- [Musicca Metronome & Piano](https://www.musicca.com/) — Free browser music theory exercises and virtual keyboard.

## 4. Open-Source Web Audio Libraries for Builders
- [Tone.js](https://tonejs.github.io/) — Web Audio framework for interactive browser music synthesis and scheduling.
- [WebAudioFont](https://surikov.github.io/webaudiofont/) — Browser MIDI instrument sample playback without plugins.
- [Elem Audio](https://www.elementary.audio/) — Functional audio DSP in JavaScript/WASM.

## Contributing
PRs are welcome! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines on verifiable login status, Chromebook RAM notes, and supported export formats.
