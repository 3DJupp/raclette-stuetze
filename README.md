# Raclette-Stütze

Zwei identische Steckstützen halten ein 302 mm breites und 18 mm starkes Brett mit der Oberkante 12 cm über dem Tisch. Schiebe sie von den beiden kurzen Seiten auf das Holz. Die Montage kommt ohne Bohren, Schrauben und Kleber aus.

![Raclette-Podest mit zwei grünen Steckstützen am Holzbrett](vorschau.jpg)

**[Projektseite mit 3D-Ansicht und Downloads](https://3djupp.github.io/raclette-stuetze/)**

## Dateien

| Datei | Inhalt |
|---|---|
| [Raclette-H2D-Paar-302-5-Bambu.3mf](Raclette-H2D-Paar-302-5-Bambu.3mf) | Bambu-Studio-Projekt für den H2D mit zwei Stützen und PETG-Einstellungen |
| [Raclette-Stuetze.stl](Raclette-Stuetze.stl) | Einzelne Stütze für den Slicer, zweimal drucken |
| [Raclette-Stuetze.step](Raclette-Stuetze.step) | Volumenkörper für die Bearbeitung im CAD |
| [Raclette-Masse-und-Druck.pdf](Raclette-Masse-und-Druck.pdf) | Maßzeichnung, Druck und Montage |

## Druckplatte in Bambu Studio

| Perspektive | Draufsicht |
|:---:|:---:|
| ![Beide grünen Stützen mit den Nuten nach oben](bilder/bambu-perspektive.png) | ![Zwei parallel platzierte Stützen auf einer Druckplatte](bilder/bambu-draufsicht.png) |

Öffne die 3MF in Bambu Studio **als Projekt**, damit die Druckeinstellungen erhalten bleiben. Die beiden Stützen belegen zusammen 310,5 × 264 mm und sind in Drucklage 33 mm hoch. Die große flache Außenseite liegt auf der Platte, die Nuten zeigen nach oben.

| Einstellung im Projekt | Wert |
|---|---|
| Drucker und Düse | Bambu Lab H2D, 0,4 mm |
| Filament und Platte | Generic PETG, Textured PEI |
| Schichthöhe | 0,20 mm |
| Wände | 3 je Objekt |
| Boden- und Deckschichten | 3 unten, 5 oben |
| Füllung | 15 % Gitter |
| Stützmaterial | Aus |

Die drei Wände sind für jede Stütze einzeln hinterlegt. Im globalen Profil stehen zwei Wände. Prüfe bei 100 % Skalierung den Platz für Rand und Spüllinie. **Slice die Platte vor dem Druck neu.** Die Projektdatei enthält keinen G-Code.

## Maße

Das abgebildete Brett ist ca. 765 mm lang. Wähle die Länge so, dass alle Gerätefüße auf dem Holz stehen und die Halteleisten frei bleiben.

| Maß | Wert |
|---|---|
| Brettbreite × Brettstärke | 302 × 18 mm |
| Innenbreite zwischen den Führungen | 302,5 mm |
| Nuthöhe | 18,1 mm |
| Rechnerisches Spiel bei mittigem Brett | 0,25 mm je Seite und 0,1 mm in der Höhe |
| Außenmaß je Stütze in Drucklage | 310,5 × 125 × 33 mm |
| Auflage über dem Tisch | 102 mm |
| Oberkante des Bretts | 120 mm |
| Oberkante der Halteleiste | 125 mm |
| Auflage unter dem Brett / Übergriff oben | 25 mm / 20 mm |

![Querschnitt mit 302,5 mm Innenbreite und Längsschnitt mit 18,1 mm Nuthöhe](querschnitt.png)

## Montage

1. Miss Breite und Stärke an beiden Brettenden. Prüfe die Innenmaße der gedruckten Stützen hinter der Einführschräge.
2. Schiebe beide Stützen ohne Kraft bis zum Anschlag auf die kurzen Brettseiten. Die Nuten öffnen sich zur Brettmitte. Die Stützen sind nicht verriegelt.
3. Prüfe mit dem kalten, voll bestückten Gerät, ob alle Füße auf dem Holz stehen und nichts rutscht, kippt oder sich durchbiegt.

## Hitze und Last

**Die Stützen sind nicht last- oder wärmegeprüft.** Verwende das Podest nur zur Kaltprobe, bis die Tragfähigkeit und Wärmebeständigkeit unter Dauerlast belegt sind und die Geräteanleitung diesen Aufbau zulässt. Führe das Kabel zugfrei und fern von heißen Teilen. Nutzung auf eigene Gefahr.

## Maße im CAD anpassen

Das [CadQuery-Modell](cad/modell.py) exportiert die Stütze als STL und STEP im Ordner `build/`. Installiere die [Abhängigkeiten](cad/requirements.txt) in einer virtuellen Python-Umgebung.

```sh
python -m pip install -r cad/requirements.txt
python cad/modell.py --brett 302 --innen 302.5 --nut 18.1
```

`--brett` gibt die gemessene Holzbreite an, `--innen` den Abstand der Seitenführungen und `--nut` die Nuthöhe. Alle Werte sind in Millimetern angegeben.

## Fotos

![Raclette auf dem Brett](foto-brett-mit-raclette.jpg)

![Raclette](foto-raclette.jpg)

## Lizenz

[CC BY-NC-SA 4.0](LICENSE) © 3DJupp
