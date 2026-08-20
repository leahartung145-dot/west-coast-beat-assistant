# 🎵 West Coast Beat Assistant

**A MIDI idea generator for Ableton Live — built for fast West Coast & G-Funk inspiration.**

Generate drums, basslines, chords and synth leads, keep the parts you like, and regenerate the rest.

![West Coast Beat Assistant V3](screenshot-v3.png)

---

## ✨ Features

* 🥁 **3 Drum Grooves** — Classic, Laid Back & Funky
* 🎸 **3 Bass Styles** — Round, Bouncy & Sparse
* 🎹 **Chord Generator**
* 〰️ **G-Funk Lead Mode**
* 🎼 **Multiple Scales**
* 🎚️ **Swing Control**
* 🎲 **Seed-Based Generation**
* 🔁 **Generate Again**
* 🔒 **Lock Individual Parts**
* 📏 **4 / 8 / 16 Bar Generation**
* 💾 **MIDI Export for Ableton Live**

## 🔒 Lock & Regenerate

Found a chord progression you like?

Lock **Chords** and click **Generate Again**.

The chords stay the same while the assistant creates fresh:

* Drums
* Bass
* Lead

You can lock any combination of **Drums, Bass, Chords and Lead**.

---

## 🚀 Quick Start

### 1. Requirements

* Windows
* Python 3
* Ableton Live or another DAW that supports MIDI

### 2. Install

Download or clone the repository.

Open a terminal inside the project folder and run:

```bash
python -m pip install -r requirements.txt
```

### 3. Start

```bash
python gui.py
```

The West Coast Beat Assistant will open in a new window.

---

## 🎧 Recommended First Beat

Try these settings:

| Setting     | Value         |
| ----------- | ------------- |
| BPM         | 92            |
| Key         | A             |
| Scale       | Natural Minor |
| Bars        | 8             |
| Swing       | 56%           |
| Drum Groove | Classic       |
| Bass Style  | Round         |
| Lead Style  | G-Funk        |

Click **GENERATE BEAT**.

The assistant creates:

```text
01_drums.mid
02_bass.mid
03_chords.mid
04_lead.mid
```

Drag the MIDI files into Ableton Live and assign your own instruments and samples.

---

## 🎛️ Suggested Sounds

For a classic West Coast-inspired sound:

**Drums:** dry 90s hip-hop drums
**Bass:** warm mono synth or electric bass
**Chords:** Rhodes, electric piano or warm pad
**Lead:** mono synth with glide / portamento

The assistant generates MIDI only, so you stay in control of the actual sound design.

---

## 🗺️ Roadmap — V4

Planned ideas:

* 🎹 Piano Roll Preview
* 🎼 More Chord Progressions
* 🎲 Regenerate Individual Instruments
* 🎚️ Humanize Controls
* 📊 Note Density
* 🎹 Octave Controls
* 🥁 More Drum Grooves
* 🎸 Improved Bass Generation
* 〰️ More Advanced G-Funk Leads
* 💾 Preset System
* 🎵 Improved Musical Generation

---

## ⚠️ Project Status

West Coast Beat Assistant is currently an experimental project.

The goal is to create a simple creative companion for generating MIDI ideas — **not finished songs**.

Use the generated material as a starting point, change it, add your own sounds and make it yours.

---

## 🐍 Built With

* Python
* Tkinter
* Mido

---

## Version

**V3 — Early Development**

More features coming soon.
