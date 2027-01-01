# Raclette-Stütze

Zwei identische Steckstützen heben die Oberkante eines 18 mm starken Bretts auf 12 cm. Schiebe je eine Stütze von der kurzen Seite auf das Brett. Die Montage kommt ohne Bohren, Schrauben und Kleber aus.

**Die Aufnahme ist 302,5 mm breit und 18,1 mm hoch.** Die Passprobe passt auf das hier verwendete Brett mit 302 mm Breite und 18 mm Stärke. Jede Stütze ist 33 mm tief.

![Podest mit zwei aufgesteckten Raclette-Stützen](vorschau.jpg)

**[Projektseite mit 3D-Ansicht und Downloads](https://3djupp.github.io/raclette-stuetze/)**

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

## Dateien

| Datei | Inhalt |
|---|---|
| [Passprobe-18mm.stl](Passprobe-18mm.stl) | Kurzer Ausschnitt mit 18,1 mm hoher Nut für die Brettstärke |
| [Breitenprobe-302-5.stl](Breitenprobe-302-5.stl) | Schiene mit 302,5 mm Innenbreite und 18,1 mm Nuthöhe für beide Brettenden |
| [Raclette-Stuetze.stl](Raclette-Stuetze.stl) | Eine Stütze, zweimal drucken |
| [Raclette-H2D-Paar-302-5.3mf](Raclette-H2D-Paar-302-5.3mf) | Zwei Stützen auf 310,5 × 264 mm für den H2D, ohne Druckprofil und G-Code |
| [Raclette-Leicht-H2D.json](Raclette-Leicht-H2D.json) | Optionale Prozesseinstellungen für Bambu Studio als Ausgangspunkt |
| [Raclette-Stuetze.step](Raclette-Stuetze.step) | Volumenkörper für die Bearbeitung im CAD |
| [Raclette-Masse-und-Druck.pdf](Raclette-Masse-und-Druck.pdf) | Maßzeichnung, Druck und Montage |

**Ältere Bambu-Dateien**

`Raclette-H2D-Paar.3mf` und `Raclette-Stuetze-H2D-PETG.gcode.3mf` bleiben im ursprünglichen Stand erhalten. Sie enthalten die frühere Geometrie. Verwende für die aktuelle Passung die Dateien aus der Tabelle und slice sie neu.

## Druck und Montage

1. Miss Breite und Stärke an beiden Brettenden. Prüfe die kurze Passprobe an mehreren Stellen, danach die Breitenprobe an beiden Enden. Beide sollen sich ohne Kraft bis zum Anschlag aufschieben lassen. Miss die Öffnung hinter der Einführschräge.
2. Drucke zuerst eine Stütze. Die große flache Außenseite liegt auf dem Druckbett und die Nut zeigt nach oben. Prüfe vor dem Slicen den Platz für Rand und Spüllinie.
3. Prüfe den Sitz am Brett und drucke dann die zweite Stütze. Schiebe beide bis zum Anschlag auf, mit den offenen Nuten zur Brettmitte. Die Stützen sind nicht verriegelt.
4. Prüfe mit dem kalten, voll bestückten Gerät, ob alle Füße auf dem Holz stehen und nichts rutscht, kippt oder sich durchbiegt.

**Startwerte für PETG auf dem Bambu Lab H2D**

0,4-mm-Einzeldüse, 0,20 mm Schichthöhe, 3 Wände, je 4 Boden- und Deckschichten, 15 % Gyroid, kein Stützmaterial, 100 % Skalierung. Prüfe die Werte in Bambu Studio vor dem Druck.

## Hitze und Last

Die Passprobe bestätigt nur die Passung. **Die Stützen sind nicht last- oder wärmegeprüft.** Verwende das Podest nur zur Kaltprobe, bis die Tragfähigkeit und Wärmebeständigkeit unter Dauerlast belegt sind und die Geräteanleitung diesen Aufbau zulässt. Führe das Kabel zugfrei und fern von heißen Teilen. Nutzung auf eigene Gefahr.

## Maße im CAD anpassen

Das [CadQuery-Modell](cad/modell.py) erzeugt Stütze und beide Proben als STL und STEP im Ordner `build/`. Installiere die [Abhängigkeiten](cad/requirements.txt) in einer virtuellen Python-Umgebung. Für die Gravur der Breitenprobe wird die Schrift DejaVu Sans benötigt.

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
