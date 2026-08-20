import shutil

from pathlib import Path
import random
import mido
from mido import MidiFile, MidiTrack, Message, MetaMessage, bpm2tempo

TPB = 480
BAR = TPB * 4
NOTE_NAMES = {"C":0,"C#":1,"D":2,"D#":3,"E":4,"F":5,"F#":6,"G":7,"G#":8,"A":9,"A#":10,"B":11}
SCALES = {
    "Natural Minor":[0,2,3,5,7,8,10],
    "Minor Pentatonic":[0,3,5,7,10],
    "Dorian":[0,2,3,5,7,9,10],
    "Major":[0,2,4,5,7,9,11]
}

def midi_note(root, octave):
    return 12 * (octave + 1) + NOTE_NAMES[root]

def add_note(events, note, start, length, velocity=90, channel=0):
    note = max(0, min(127, int(note)))
    events += [
        (int(start), Message("note_on", note=note, velocity=int(velocity), channel=channel, time=0)),
        (int(start+length), Message("note_off", note=note, velocity=0, channel=channel, time=0))
    ]

def save_midi(path, bpm, events, channel=0):
    mid = MidiFile(ticks_per_beat=TPB)
    tr = MidiTrack(); mid.tracks.append(tr)
    tr.append(MetaMessage("set_tempo", tempo=bpm2tempo(bpm), time=0))
    tr.append(MetaMessage("time_signature", numerator=4, denominator=4, time=0))
    events.sort(key=lambda x:(x[0], 0 if x[1].type=="note_off" else 1))
    last=0
    for tick,msg in events:
        msg.time=max(0,tick-last); tr.append(msg); last=tick
    mid.save(path)

def drums(bars, swing, rng, style):
    e=[]; step=TPB//4
    shift=int(step * max(0, min(.20, (swing-50)/100)))
    patterns={
        "Classic":[[0,6,10],[0,7,10,15]],
        "Laid Back":[[0,7,11],[0,6,12,15]],
        "Funky":[[0,5,10,14],[0,6,9,15]]
    }
    patt=patterns[style]
    for bar in range(bars):
        b=bar*BAR
        for beat in (1,3):
            add_note(e,38,b+beat*TPB,75,rng.randint(103,116),9)
        for s in patt[bar%len(patt)]:
            t=b+s*step+(shift if s%2 else 0)
            add_note(e,36,t,65,rng.randint(96,119),9)
        for s in range(16):
            t=b+s*step+(shift if s%2 else 0)
            vel=rng.randint(45,67)+(10 if s%4==0 else 0)
            add_note(e,42,t,40,vel,9)
        if bar%2:
            add_note(e,46,b+14*step,120,72,9)
    return e

def bass(root, scale, bars, rng, style):
    e=[]; r=midi_note(root,1); sc=SCALES[scale]
    templates={
        "Round":[(0,0,1.4),(1.75,4,.45),(2.5,0,.35),(3,0,.8)],
        "Bouncy":[(0,0,.8),(1.25,2,.4),(2,0,.55),(2.75,4,.4),(3.5,0,.4)],
        "Sparse":[(0,0,1.7),(2.5,4,.45),(3.25,0,.55)]
    }
    for bar in range(bars):
        for pos,idx,leng in templates[style]:
            n=r+sc[idx%len(sc)]
            if rng.random()<.18: n+=12
            add_note(e,n,bar*BAR+int(pos*TPB),int(leng*TPB),rng.randint(84,106))
    return e

def chords(root, scale, bars, rng):
    e=[]; r=midi_note(root,3); sc=SCALES[scale]
    prog=[0, min(3,len(sc)-1), min(4,len(sc)-1), min(2,len(sc)-1)]
    for bar in range(bars):
        base=r+sc[prog[bar%4]]
        minorish=scale!="Major"
        intervals=[0,3 if minorish else 4,7,10 if minorish else 11]
        # occasional 9th for color
        if rng.random()<.45: intervals.append(14)
        for i,x in enumerate(intervals):
            add_note(e,base+x,bar*BAR,int(BAR*.86),max(48,72-i*4))
    return e

def lead(root, scale, bars, rng, style):
    e=[]; r=midi_note(root,4); sc=SCALES[scale]
    density={"Smooth":5,"Dark":4,"G-Funk":4}[style]
    for bar in range(bars):
        positions=sorted(rng.sample(range(8), density))
        last=0
        for i,p in enumerate(positions):
            if style=="G-Funk" and i:
                choices=[max(0,last-1),last,min(len(sc)-1,last+1)]
                idx=rng.choice(choices)
            else:
                idx=rng.randrange(len(sc))
            last=idx
            n=r+sc[idx]+(12 if style=="G-Funk" and rng.random()<.25 else 0)
            length = rng.choice([.75,1.25,1.75]) if style=="G-Funk" else rng.choice([.35,.6,.9])
            add_note(e,n,bar*BAR+p*(TPB//2),int(length*TPB),rng.randint(70,91))
    return e

def generate(settings, locks=None, previous_dir=None):
    locks=locks or {}
    out=Path(settings["output"]); out.mkdir(parents=True, exist_ok=True)
    rng=random.Random(int(settings["seed"]))
    makers={
        "drums": lambda: drums(settings["bars"],settings["swing"],rng,settings["drum_style"]),
        "bass": lambda: bass(settings["key"],settings["scale"],settings["bars"],rng,settings["bass_style"]),
        "chords": lambda: chords(settings["key"],settings["scale"],settings["bars"],rng),
        "lead": lambda: lead(settings["key"],settings["scale"],settings["bars"],rng,settings["lead_style"])
    }
    names={"drums":"01_drums.mid","bass":"02_bass.mid","chords":"03_chords.mid","lead":"04_lead.mid"}
    prev=Path(previous_dir) if previous_dir else None
    for part in ["drums","bass","chords","lead"]:
        target=out/names[part]
        if locks.get(part) and prev and (prev/names[part]).exists():
            shutil.copy2(prev/names[part],target)
        else:
            save_midi(target,settings["bpm"],makers[part](),9 if part=="drums" else 0)
    return out
