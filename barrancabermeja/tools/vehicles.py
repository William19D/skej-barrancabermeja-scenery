"""Own ramp vehicles of El Eden (SKAR) with the look of SKEJ -> objects/xplane/EJA_*.  Run once:  python3 barrancabermeja/tools/vehicles.py SKAR_OBJECTS QUIBDO_OBJECTS
Fire truck 124 (Oshkosh Striker) and the red Avianca equipment come from the finished models of SKAR; the blue equipment of Inversa was repainted for SKUI."""
import os
import shutil
import subprocess
import sys

SKAR, UIB = sys.argv[1:3]
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "objects", "xplane")
FONT = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"


def copy(folder, src, dst, picture=True):
    with open(os.path.join(folder, src + ".obj")) as f:
        t = f.read()
    a, b = src.replace("_vidrio", ""), dst.replace("_vidrio", "")
    pre = src.split("_")[0]
    t = t.replace(f"{pre}_vidrio", "EJA_vidrio")
    for e in ("_NML.png", "_LIT.png", ".png"):
        t = t.replace(a + e, b + e)
    with open(os.path.join(OUT, dst + ".obj"), "w") as f:
        f.write(t)
    if picture and "_vidrio" not in src:
        for e in ("_NML.png", ".png"):
            shutil.copyfile(os.path.join(folder, a + e), os.path.join(OUT, b + e))


for name in ("Escalera_Avianca", "Banda_Avianca", "Planta_Avianca", "Bomberos_Striker"):
    copy(SKAR, "SKAR_" + name, "EJA_" + name.replace("Striker", "124"))
copy(SKAR, "SKAR_Bomberos_Striker_vidrio", "EJA_Bomberos_124_vidrio")
for name in ("Tractor_Inversa", "Tractor_Inversa_vidrio", "Carro_Inversa", "Barra_Remolque"):
    copy(UIB, "UIB_" + name, "EJA_" + name)
for e in ("", "_NML"):
    shutil.copyfile(os.path.join(SKAR, f"SKAR_vidrio{e}.png"), os.path.join(OUT, f"EJA_vidrio{e}.png"))
# truck: number 124 behind the cab, without the compartment numbers of the other unit
png = os.path.join(OUT, "EJA_Bomberos_124.png")
w = int(subprocess.run(["magick", "identify", "-format", "%w", png], capture_output=True, text=True).stdout)
k = w / 1600
paint = subprocess.run(["magick", png, "-format", "%%[pixel:p{%d,%d}]" % (560 * k, 100 * k), "info:"], capture_output=True, text=True).stdout.strip()
ops = []
for x0, y0, x1, y1 in ((361, 148, 384, 164), (549, 204, 573, 221), (790, 233, 801, 248), (779, 222, 803, 229), (1171, 554, 1192, 571), (981, 610, 1005, 627), (760, 640, 771, 655), (749, 629, 773, 635)):
    ops += ["-fill", paint, "-stroke", "none", "-draw", "rectangle %d,%d %d,%d" % tuple(k * v for v in (x0, y0, x1, y1))]
for x0, x1, y in ((776, 806, 230.7), (746, 776, 637)):
    ops += ["-fill", "rgb(60,66,24)", "-draw", "rectangle %d,%d %d,%d" % (k * x0, k * y, k * x1, k * y + 1)]
for x, y in ((531, 78), (964, 484)):
    ops += ["(", "-background", "none", "-fill", "rgb(196,32,42)", "-font", FONT, "-pointsize", "120", "label:124", "-trim", "+repage", "-resize", "%dx%d!" % (58 * k, 32 * k), ")", "-geometry", "+%d+%d" % (x * k, y * k), "-composite"]
subprocess.run(["magick", png, *ops, "-depth", "8", png], check=True)
print(sorted(os.listdir(OUT)), w)
