# Hotelbuchungssystem

Semesterprojekt Grundlagen Programmierung, FHNW
Feven Abraha und Tricha Kailasapillai

## 1. Motivation

Fast jede Person hat schon einmal ein Hotel gebucht. Die Abläufe sind deshalb
gut verständlich und lassen sich klar in User Stories beschreiben.

Das Thema passt gut zum Kurs: Daten in Listen und Dictionaries verwalten,
Daten vergleichen, Preise berechnen, Eingaben prüfen und in Dateien speichern.
Ausserdem verbindet es Programmierung mit Wirtschaft (Auslastung, MWST,
Buchungswert), was zu unserem Studium der Wirtschaftsinformatik passt.

Das Programm läuft in der Konsole und wird von der Rezeption und der
Hotelleitung benutzt.

**Projektziele**

- Buchungen digital erfassen, ändern und wiederfinden
- Doppelbuchungen und Rechenfehler beim Preis verhindern
- Falsche Eingaben abfangen, ohne dass das Programm abstürzt
- Daten dauerhaft speichern
- Der Hotelleitung Zahlen zur Auslastung liefern
- Die Python-Grundlagen aus dem Kurs praktisch anwenden

## 2. User Stories

- **US-01 Buchung erfassen:** Gast, Personen, Daten, Zimmer und Zahlungsart
  erfassen und speichern.
- **US-02 Zimmerverfügbarkeit:** freie Zimmer für einen Zeitraum anzeigen,
  Doppelbuchungen verhindern.
- **US-03 Gesamtpreis:** Zimmer und Zusatzleistungen mit MWST berechnen
  (3.8 % Übernachtung, 8.1 % Zusatzleistungen).
- **US-04 Ändern und Stornieren:** Zeitraum, Zimmer, Personenzahl und
  Zusatzleistungen ändern, Buchung stornieren.
- **US-05 Zusatzleistungen:** Verpflegung (keine, Halb-, Vollpension),
  Parkplatz und Haustier wählen, Kosten anzeigen.
- **US-06 Hotelstatistiken:** Zimmerstatus an einem Datum, Anzahl Buchungen
  und Buchungswert, meistgebuchte Zimmerart.
- **US-07 Check-in / Check-out:** Check-in ab 15:00 Uhr am Anreisetag,
  Check-out bis 11:00 Uhr, Status wird gespeichert.
- **US-08 Buchungen suchen:** nach Buchungsnummer oder Gastname.
- **US-09 Eingaben validieren:** falsche Eingaben werden abgefangen, ohne
  dass das Programm abstürzt.
- **US-10 Speichern und Laden:** Buchungen bleiben nach einem Neustart
  erhalten.

## 3. Funktionen

Hauptmenü:

1. Buchung erfassen
2. Zimmerverfügbarkeit prüfen
3. Gesamtpreis berechnen
4. Buchung ändern oder stornieren
5. Zusatzleistungen auswählen
6. Hotelstatistiken anzeigen
7. Check-in / Check-out
8. Buchungen suchen
0. Programm beenden

Zimmer: Einzelzimmer 100–115 (CHF 100), Doppelzimmer 200–210 und 300–310
(CHF 150), Familienzimmer 400–410 (CHF 220) pro Nacht.

So funktionieren die wichtigsten Teile:

- **Buchung:** Vor der Zimmerauswahl wird geprüft, ob genug Schlafplätze frei
  sind. Reicht ein Zimmer nicht, können mehrere gebucht werden. Jede Buchung
  bekommt eine Nummer (z. B. B0001).
- **Verfügbarkeit:** Ein Zimmer ist besetzt, wenn sich eine aktive Buchung
  zeitlich überschneidet. Stornierte Buchungen zählen nicht.
- **Zusatzleistungen:** Halbpension CHF 35, Vollpension CHF 60 pro Person und
  Nacht, Parkplatz CHF 15 pro Nacht, ein Haustier pro Zimmer CHF 20 pro
  Nacht. Auf alle Zusatzleistungen kommen 8.1 % MWST. Die Kosten werden vor
  der Bestätigung angezeigt.
- **Statistiken:** zählen Buchungen nach Check-in-Datum, ohne stornierte. Bei
  Gleichstand werden alle Zimmerarten angezeigt. Ohne Buchungen erscheint
  0 und CHF 0.00.
- **Check-in / Check-out:** Das Programm nimmt das aktuelle Datum und die
  aktuelle Uhrzeit und prüft die Regeln (15:00 und 11:00 Uhr).
- **Validierung:** falsche Daten wie 31.02.2026, Text statt Zahl oder ein
  ungültiger Menüpunkt geben eine Meldung statt eines Absturzes.

Statusablauf einer Buchung:

```
reserviert -> eingecheckt -> abgeschlossen
reserviert -> storniert
```

## 4. Projektmanagement

**Aufgabenverteilung**

- Feven: US-01, US-02, US-03, US-04, US-08, US-09, US-10
- Tricha: US-05, US-06, US-07 und Ergänzung von US-04
  (Personenzahl und Zusatzleistungen ändern)

**Zusammenarbeit:** Jede von uns arbeitete in einem eigenen Branch auf GitHub.
Fertige Teile kamen über Pull Requests in `main`.

**Highlights**

- Alle zehn User Stories laufen zusammen über ein Hauptmenü.
- Eine Buchung kann mehrere Zimmer haben.
- Die Buchungen bleiben nach einem Neustart erhalten.
- Für mehrere Programmteile gibt es eigene Testdateien.

**Herausforderungen und Lösungen**

- Aufgaben haben sich überschnitten, einzelne User Stories wurden doppelt
  begonnen. Lösung: neu verteilt und besser abgesprochen, wer welche Datei
  bearbeitet.
- Unsere Teile hatten unterschiedliche Datenformate (z. B. ein Zimmer statt
  einer Liste von Zimmern). Lösung: gemeinsames Buchungsformat festgelegt
  und alles angepasst.
- Die Buchungsdatei wurde aus Versehen auf GitHub hochgeladen. Lösung: in
  `.gitignore` aufgenommen.
- Beim Gesamttest fehlten im Hauptmenü noch Verbindungen. Lösung:
  eingebunden und nochmals getestet.

## 5. Demo

1. Buchung erfassen und suchen
2. Zusatzleistungen wählen
3. Hotelstatistiken anzeigen
4. Check-in und Check-out
5. Buchung ändern und stornieren

## 6. Technisches

**Programmstruktur**

- `main.py`: Hauptmenü
- `booking.py`: Buchung erfassen, Preis, Ändern, Stornieren, Suche
- `zimmer.py`: Zimmerdaten und Verfügbarkeit
- `speicherung.py`: Buchungen laden und speichern (JSON)
- `zusatzleistungen.py`: Verpflegung, Parkplatz und Haustier
- `buchung_aendern.py`: Personenzahl und Zusatzleistungen ändern
- `statistiken.py`: Hotelstatistiken
- `checkin.py`: Check-in und Check-out
- `test_*.py`: Testdateien

**Starten**

```
python -m pip install -r requirements.txt
python main.py
```

Auf dem Mac `python3` statt `python` verwenden.

**Tests:** Neben manuellen Tests gibt es Testdateien mit eigenen
Testbuchungen, z. B. `python test_statistiken.py`.

## 7. Hilfsmittel

KI (Claude) wurde als Lernhilfe für Erklärungen, Fehlersuche und einzelne
Code-Vorlagen genutzt. Den Code haben wir selbst eingefügt, getestet und
können ihn erklären.
