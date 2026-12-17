#!/usr/bin/env python3
"""Probna provera: izmena mora da doda nov fajl u folder dnevnik/."""
import subprocess, sys
osnova, glava = sys.argv[1], sys.argv[2]
baza = subprocess.check_output(["git", "merge-base", osnova, glava], text=True).strip()
izlaz = subprocess.check_output(["git", "diff", "--name-status", baza, glava], text=True)
novi = [r.split("\t")[1] for r in izlaz.splitlines() if r.startswith("A\t") and r.split("\t")[1].startswith("dnevnik/")]
if not novi:
    print("ŠTA NE VALJA: izmena nema nov zapis u folderu dnevnik/.")
    print("DA LI JE OPASNO: Ne, ali se ne zna šta je rađeno i zašto.")
    print("ŠTA DA URADIŠ: napiši u sesiju: Dodaj zapis u dnevnik za ovu izmenu.")
    print("PROVERA: PALA. Ne klikći Merge.")
    sys.exit(1)
print("PROVERA: PROŠLA (zapis: %s)" % ", ".join(novi))
