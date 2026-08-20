
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pathlib import Path
import random, shutil
from app import generate

class GUI:
    def __init__(self, root):
        self.root=root; root.title("West Coast Beat Assistant V3"); root.geometry("690x720"); root.resizable(False,False)
        self.last_dir=None
        tk.Label(root,text="WEST COAST BEAT ASSISTANT",font=("Segoe UI",22,"bold")).pack(pady=(20,2))
        tk.Label(root,text="V3 · MIDI idea generator for Ableton Live",font=("Segoe UI",10)).pack(pady=(0,15))
        main=ttk.Frame(root,padding=18); main.pack(fill="x")
        self.vars={
            "bpm":tk.IntVar(value=92),"key":tk.StringVar(value="A"),"scale":tk.StringVar(value="Natural Minor"),
            "bars":tk.IntVar(value=8),"swing":tk.IntVar(value=56),"drum_style":tk.StringVar(value="Classic"),
            "bass_style":tk.StringVar(value="Round"),"lead_style":tk.StringVar(value="G-Funk"),
            "seed":tk.IntVar(value=random.randint(100000,999999)),
            "output":tk.StringVar(value=str(Path.cwd()/"generated_v3"))
        }
        rows=[
            ("BPM","bpm",[str(x) for x in range(80,106)]),
            ("Key","key",["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"]),
            ("Scale","scale",["Natural Minor","Minor Pentatonic","Dorian","Major"]),
            ("Bars","bars",[4,8,16]),
            ("Swing %","swing",[50,52,54,56,58,60,62]),
            ("Drum groove","drum_style",["Classic","Laid Back","Funky"]),
            ("Bass style","bass_style",["Round","Bouncy","Sparse"]),
            ("Lead style","lead_style",["Smooth","Dark","G-Funk"])
        ]
        for i,(label,key,vals) in enumerate(rows):
            ttk.Label(main,text=label).grid(row=i,column=0,sticky="w",pady=6)
            ttk.Combobox(main,textvariable=self.vars[key],values=vals,state="readonly",width=24).grid(row=i,column=1,sticky="e",pady=6)
        ttk.Label(main,text="Seed").grid(row=8,column=0,sticky="w",pady=6)
        seedrow=ttk.Frame(main); seedrow.grid(row=8,column=1,sticky="e")
        ttk.Entry(seedrow,textvariable=self.vars["seed"],width=16).pack(side="left")
        ttk.Button(seedrow,text="🎲",width=4,command=self.new_seed).pack(side="left",padx=5)
        main.columnconfigure(1,weight=1)

        lockbox=ttk.LabelFrame(root,text=" Lock parts ",padding=10); lockbox.pack(fill="x",padx=18,pady=8)
        self.locks={}
        for p in ["Drums","Bass","Chords","Lead"]:
            self.locks[p.lower()]=tk.BooleanVar(value=False)
            ttk.Checkbutton(lockbox,text=p,variable=self.locks[p.lower()]).pack(side="left",expand=True)

        out=ttk.Frame(root,padding=(18,8)); out.pack(fill="x")
        ttk.Label(out,text="Output folder").pack(anchor="w")
        rr=ttk.Frame(out); rr.pack(fill="x",pady=5)
        ttk.Entry(rr,textvariable=self.vars["output"]).pack(side="left",fill="x",expand=True)
        ttk.Button(rr,text="Browse",command=self.browse).pack(side="left",padx=7)

        buttons=ttk.Frame(root); buttons.pack(pady=18)
        ttk.Button(buttons,text="GENERATE BEAT",command=self.go).pack(side="left",ipadx=22,ipady=8,padx=5)
        ttk.Button(buttons,text="GENERATE AGAIN",command=self.again).pack(side="left",ipadx=15,ipady=8,padx=5)

        self.status=tk.Label(root,text="Ready · Try 92 BPM / A / Natural Minor / G-Funk",font=("Segoe UI",10))
        self.status.pack(pady=8)
        tk.Label(root,text="Tip: Lock a part you like, then Generate Again.\nUnlocked parts get a fresh variation.",justify="center").pack(pady=5)

    def browse(self):
        d=filedialog.askdirectory()
        if d:self.vars["output"].set(d)

    def new_seed(self):
        self.vars["seed"].set(random.randint(100000,999999))

    def settings(self):
        return {k:v.get() for k,v in self.vars.items()}

    def go(self):
        self.render(False)

    def again(self):
        self.new_seed()
        self.render(True)

    def render(self, preserve):
        try:
            target=Path(self.vars["output"].get())
            temp=None
            if preserve and target.exists():
                temp=target.parent/(target.name+"_previous")
                if temp.exists(): shutil.rmtree(temp)
                shutil.copytree(target,temp)
            generate(self.settings(), {k:v.get() for k,v in self.locks.items()}, temp)
            if temp and temp.exists(): shutil.rmtree(temp)
            self.last_dir=str(target)
            self.status.config(text=f"Done · Seed {self.vars['seed'].get()}")
            messagebox.showinfo("Beat generated","Drums, Bass, Chords and Lead are ready for Ableton.")
        except Exception as e:
            messagebox.showerror("Error",str(e))

if __name__=="__main__":
    root=tk.Tk(); GUI(root); root.mainloop()
