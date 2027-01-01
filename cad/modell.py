"""Steckstütze und Passprobe in Drucklage, alle Maße in Millimetern.

X verläuft quer zum Brett, Y ist die Höhe im montierten Zustand und
Z die Einschubrichtung. Die flache Außenseite liegt auf dem Druckbett.
"""

import argparse
from pathlib import Path

import cadquery as cq

BREITE = 302.0
STAERKE = 18.0
HOEHE = 120.0
AUFLAGE = HOEHE - STAERKE
INNEN = 302.5
HALB = INNEN / 2 + 4.0
TIEFE = 33.0
ANSCHLAG = 8.0
LIPPE = 20.0
STEG_UNTEN = AUFLAGE - 10.0


def block(x0, y0, z0, x1, y1, z1):
    return cq.Solid.makeBox(x1 - x0, y1 - y0, z1 - z0, cq.Vector(x0, y0, z0))


def profil(punkte, z, tiefe):
    ebene = cq.Workplane("XY", origin=(0, 0, z))
    return ebene.polyline(punkte).close().extrude(tiefe).val()


def nahe(a, b):
    return abs(a - b) < 1e-5


def koerper(form):
    teile = form.Solids()
    if len(teile) != 1 or not form.isValid():
        raise ValueError("Kein zusammenhängender, gültiger Volumenkörper")
    return teile[0]


def kanten(form, auswahl, mass, fase=False):
    treffer = [
        e for e in form.Edges() if auswahl(e, e.Center(), e.BoundingBox())
    ]
    if not treffer:
        raise ValueError("Keine passenden Kanten gefunden")
    if fase:
        return koerper(form.chamfer(mass, None, treffer))
    return koerper(form.fillet(mass, treffer))


def runden(form, punkte, radius):
    def senkrecht(e, m, b):
        return (
            e.geomType() == "LINE" and b.zlen > 1
            and b.ylen < 1e-5 and b.xlen < 1e-5
            and any(nahe(m.x, x) and nahe(m.y, y) for x, y in punkte)
        )
    return kanten(form, senkrecht, radius)


def rahmen():
    x, y = HALB, STEG_UNTEN
    f = x - 47.0
    e = f - 51.0
    kontur = [
        (-x, 0), (-f, 0), (-f, 8), (-e, y), (e, y),
        (f, 8), (f, 0), (x, 0), (x, AUFLAGE), (-x, AUFLAGE),
    ]
    teil = profil(kontur, 0, TIEFE)
    teil = runden(teil, [(-x, 0), (x, 0), (-f, 0), (f, 0)], 3.5)
    teil = runden(teil, [(-f, 8), (f, 8)], 12)
    teil = runden(teil, [(-e, y), (e, y)], 15)
    for k in (-1, 1):
        punkte = [
            ((f + 10)*k, 8), ((x - 9)*k, 8),
            ((x - 9)*k, y), ((e + 10)*k, y),
        ]
        fenster = profil(punkte, -1, TIEFE + 2)
        fenster = runden(fenster, punkte[:3], 6)
        fenster = runden(fenster, punkte[3:], 9)
        teil = koerper(teil.cut(fenster).clean())
    return teil


def stuetze(spiel):
    oben = AUFLAGE + STAERKE + spiel
    kappe = 125.0
    ende = ANSCHLAG + LIPPE
    x = INNEN / 2
    leiste = block(-HALB, AUFLAGE, 0, HALB, kappe, ende)
    leiste = runden(leiste, [(-HALB, kappe), (HALB, kappe)], 3.5)
    nut = block(-x, AUFLAGE, ANSCHLAG, x, oben, ende + 1)
    teil = koerper(rahmen().fuse(leiste.cut(nut)).clean())

    def einlauf(e, m, b):
        return nahe(m.z, ende) and (
            (nahe(m.y, oben) and b.xlen > 200)
            or (nahe(abs(m.x), x) and b.ylen > 10)
        )

    teil = kanten(teil, lambda e, m, b: nahe(m.z, ende)
                  and nahe(m.y, kappe) and b.xlen > 200, 1.45)
    teil = kanten(teil, einlauf, 1.15, fase=True)
    teil = kanten(teil, lambda e, m, b: b.zmax < 1e-6, 0.5, fase=True)
    teil = kanten(teil, lambda e, m, b: b.zmin > TIEFE - 1e-6
                  and m.y < AUFLAGE - 0.1, 1.6)
    return kanten(teil, lambda e, m, b: b.zmin > TIEFE - 1e-6
                  and nahe(m.y, AUFLAGE) and b.xlen > 200, 1.2, fase=True)


def passprobe(teil):
    """30 mm breiter Ausschnitt aus der Mitte der fertigen Aufnahme."""
    unten = AUFLAGE - 6
    ausschnitt = block(-15, unten, -1, 15, 126, TIEFE + 1)
    probe = koerper(teil.intersect(ausschnitt).clean())
    return probe.translate((0, -unten, 0))


def breitenprobe(spiel):
    """Leichte U-Schiene mit gleichem lichten Maß in X und Y wie die Aufnahme."""
    x = INNEN / 2
    y = STAERKE + spiel
    h = y + 5.2
    z = 12.0
    korpus = block(-HALB, 0, 0, HALB, h, z)
    innen = block(-x, 2.6, 2.6, x, h-2.6, z+1)
    probe = koerper(korpus.cut(innen))
    probe = kanten(probe, lambda e, m, b: nahe(m.z, z) and
                   (nahe(abs(m.x), x) or nahe(m.y, 2.6) or nahe(m.y, h-2.6)),
                   0.85, fase=True)
    # Das Maß steht vertieft im Nutgrund, außerhalb des Holzes.
    schrift = (cq.Workplane("XY", origin=(0, h/2, 2.0))
               .text(f"{INNEN:g}", 12.0, 1.0, font="DejaVu Sans", kind="bold",
                     combine=False, halign="center", valign="center"))
    for buchstabe in schrift.solids().vals():
        probe = koerper(probe.cut(buchstabe))
    return probe


def pruefen(teil, spiel, probe=False):
    """Kontrolle der Einschubrichtung und der Anschläge im CAD."""
    b = 2.6 if probe else ANSCHLAG
    y = 2.6 if probe else AUFLAGE
    brett = block(-BREITE/2, y, b, BREITE/2, y + STAERKE, TIEFE + 100)
    seite = (INNEN - BREITE) / 2
    for x in (-seite, 0, seite):
        for z in (0, 3, 10, 20, 25):
            if teil.intersect(brett.translate((x, 0, z))).Volume() > 1e-5:
                raise ValueError("Brett kollidiert beim Einschieben")
    for weg in [(0, -0.2, 0), (seite+0.1, 0, 0), (0, 0, -0.2), (0, spiel+0.1, 0)]:
        if teil.intersect(brett.translate(weg)).Volume() < 1:
            raise ValueError("Ein Anschlag fehlt")


def export(form, ziel):
    b = form.BoundingBox()
    form.exportStl(str(ziel.with_suffix(".stl")), tolerance=0.022 if ziel.name == "Breitenprobe" else 0.040,
                   angularTolerance=0.15 if ziel.name == "Breitenprobe" else 0.18, relative=False)
    datei = str(ziel.with_suffix(".step"))
    cq.exporters.export(form, datei)
    kontrolle = koerper(cq.importers.importStep(datei).val())
    if abs(form.Volume() - kontrolle.Volume()) > 0.1:
        raise ValueError("Volumenabweichung beim STEP-Export")
    print(f"{ziel.name}   {b.xlen:.2f} × {b.ylen:.2f} × {b.zlen:.2f} mm")


def main():
    global BREITE, INNEN, HALB
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brett", type=float, default=BREITE,
                        help="Größte gemessene Brettbreite in mm")
    parser.add_argument("--innen", type=float, default=INNEN,
                        help="Konstruiertes Innenmaß zwischen den Seitenführungen in mm")
    parser.add_argument("--nut", type=float, default=18.1,
                        help="Höhe der Öffnung in mm")
    args = parser.parse_args()
    if not 0 < args.brett <= args.innen < float("inf"):
        parser.error("Die lichte Breite muss mindestens der Brettbreite entsprechen.")
    if not STAERKE <= args.nut < 125.0 - AUFLAGE - 2.6:
        parser.error("Nut für 18-mm-Brett und obere Kantenradien ungeeignet.")
    BREITE, INNEN = args.brett, args.innen
    HALB = INNEN / 2 + 4.0
    spiel = args.nut - STAERKE
    ziel = Path(__file__).resolve().parents[1] / "build"
    ziel.mkdir(exist_ok=True)
    probe = breitenprobe(spiel)
    pruefen(probe, spiel, True)
    export(probe, ziel / "Breitenprobe")
    teil = stuetze(spiel)
    pruefen(teil, spiel)
    export(teil, ziel / "Raclette-Leicht")
    export(passprobe(teil), ziel / "Passprobe")
    print(f"Volumen der Stütze {teil.Volume()/1000:.2f} cm³")


if __name__ == "__main__":
    main()
