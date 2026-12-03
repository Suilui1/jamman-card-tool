#!/usr/bin/env python3
"""Listet alle Knöpfe des Hauptfensters — für den Vergleich zwischen Systemen."""
import importlib.util, os, sys, time, tkinter as tk

HIER = os.path.dirname(os.path.abspath(__file__))
QUELLE = os.path.join(os.path.dirname(HIER), ".jamman", "jamman.py")
spec = importlib.util.spec_from_file_location("jamman", QUELLE)
j = importlib.util.module_from_spec(spec); sys.modules["jamman"] = j
spec.loader.exec_module(j)

namen = []
def sammeln(w):
    for k in w.winfo_children():
        t = getattr(k, "_text", None) or ""
        if not t:
            try:
                if "text" in k.keys():
                    t = str(k.cget("text"))
            except Exception:
                t = ""
        if t:
            namen.append(t.replace("\n", " "))
        sammeln(k)

def pruefen():
    f = j.PRUEF_ZUSTAND["fenster"]
    sammeln(f)
echt = tk.Tk.mainloop
def fake(self, *a, **k):
    self.update(); time.sleep(0.2); pruefen()
tk.Tk.mainloop = fake; tk.Misc.mainloop = fake
try:
    j.gui(sys.argv[1] if len(sys.argv) > 1 else None)
except Exception as f:
    print("gui:", f, file=sys.stderr)
finally:
    tk.Tk.mainloop = echt
    try: j.PRUEF_ZUSTAND["fenster"].destroy()
    except Exception: pass
for n in sorted(set(namen)):
    print(n)
print("ANZAHL:", len(set(namen)))
