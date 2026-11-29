## 1. Projektbeschreibung

### 1.1 Ausgangslage und Problemstellung

Die Verwaltung eines Hotels umfasst zahlreiche organisatorische
und administrative Aufgaben. Dazu gehören die Koordination von
Zimmerreservierungen, die Verwaltung von Gästedaten sowie
die Planung und Kontrolle betrieblicher Abläufe.

Eine manuelle Verwaltung dieser Informationen kann zu
Doppelbuchungen, fehlerhaften Preisberechnungen, unvollständigen
Gästedaten und erhöhtem administrativem Aufwand führen.

Im Rahmen des Moduls Programming Foundations an der
Fachhochschule Nordwestschweiz (FHNW) wird deshalb ein
digitales Hotelbuchungssystem mit Python entwickelt,
welches diese Geschäftsprozesse zentral miteinander verbindet.

### 1.2 Zielgruppe und Anwendungsbereich

Das Hotelbuchungssystem richtet sich hauptsächlich an
Rezeptionsmitarbeitende sowie an die Hotelleitung.

Die Rezeptionsmitarbeitenden nutzen das System zur täglichen
Buchungs- und Gästeverwaltung. Die statistischen Auswertungen
dienen der Hotelleitung als Informationsgrundlage für
betriebliche Entscheidungen.

Das Programm wird als konsolenbasierte Anwendung umgesetzt.
Die Bedienung erfolgt über ein interaktives Hauptmenü,
über welches die verschiedenen Funktionen ausgewählt werden.

### 1.3 Funktionsumfang des Hotelbuchungssystems

Das Hotelbuchungssystem verbindet verschiedene Aufgabenbereiche
der Hotellerie innerhalb einer zentralen Anwendung.

Zum Funktionsumfang des Semesterprojekts gehören:

- Buchungs- und Zimmerverwaltung
- Prüfung der Zimmerverfügbarkeit
- Automatische Preisberechnung inklusive Mehrwertsteuer
- Verwaltung von Zusatzleistungen und Verpflegung
- Bearbeitung und Stornierung bestehender Buchungen
- Check-in und Check-out
- Hotelstatistiken und betriebswirtschaftliche Auswertungen
- Validierung und dauerhafte Speicherung der Buchungsdaten

Die einzelnen Funktionen werden in Kapitel 3 ausführlich
beschrieben. Die dazugehörigen Anforderungen und
Akzeptanzkriterien sind in Kapitel 4 dokumentiert.

### 1.4 Bezug zur Wirtschaftsinformatik

Das Projekt verbindet betriebswirtschaftliche
Anforderungen mit deren informationstechnischer Umsetzung.

Die Geschäftsprozesse eines Hotels werden analysiert,
strukturiert und mithilfe einer softwarebasierten
Lösung abgebildet.

Dabei werden technische Aspekte wie Programmierung,
Datenverarbeitung und Datenspeicherung mit wirtschaftlichen
Aspekten wie Preisberechnung, Ressourcenplanung,
betriebswirtschaftlicher Analyse und Prozessoptimierung
verbunden.

Das Projekt stellt somit eine praxisorientierte Anwendung
der im Studium der Wirtschaftsinformatik vermittelten
Grundlagen dar.




---


## 2. Projektziele und Funktionen

### 2.1 Übergeordnetes Projektziel

Das übergeordnete Ziel des Projekts ist die Entwicklung
eines funktionalen, zuverlässigen und benutzerfreundlichen
Hotelbuchungssystems, welches zentrale Geschäftsprozesse
eines Hotelbetriebs digital unterstützt.

Dabei werden betriebswirtschaftliche Anforderungen mit den
im Unterricht erlernten Programmierkenntnissen
verbunden.

### 2.2 Allgemeine Projektziele

- Digitalisierung und Vereinfachung der Hotelverwaltung
- Reduktion des administrativen Aufwands
- Vermeidung von Doppelbuchungen und Berechnungsfehlern
- Sicherstellung einer zuverlässigen Datenverarbeitung und Datenspeicherung
- Verbesserung der Übersicht über Buchungen und Zimmerkapazitäten
- Unterstützung betriebswirtschaftlicher Entscheidungen
- Praktische Anwendung der erlernten Python-Grundlagen
- Entwicklung einer modularen, verständlichen und wartbaren Programmstruktur
- Strukturierte Zusammenarbeit mittels Git und GitHub

### 2.3 Zentrale Funktionen

Zur Erreichung der definierten Projektziele umfasst das
Hotelbuchungssystem folgende zentrale Funktionen:

- Erfassung, Suche, Änderung und Stornierung von Buchungen
- Prüfung der Zimmerverfügbarkeit und Zimmerkapazität
- Automatische Preisberechnung inklusive Mehrwertsteuer
- Verwaltung von Zusatzleistungen und Verpflegung
- Durchführung von Check-in und Check-out
- Bereitstellung statistischer Hotelauswertungen
- Validierung von Benutzereingaben
- Dauerhafte Speicherung und Laden der Buchungsdaten


## 3. Funktionen des Hotelbuchungssystems

Das Hotelbuchungssystem verfügt über ein interaktives Hauptmenü,
welches den Benutzenden den Zugriff auf die verschiedenen
Funktionen des Programms ermöglicht.

Die einzelnen Funktionen orientieren sich an den definierten
User Stories und bilden zentrale Geschäftsprozesse eines
Hotelbetriebs ab.

### 3.1 Hauptmenü

Nach dem Start des Programms wird das Hauptmenü angezeigt.

| Menüpunkt | Funktion |
| --- | --- |
| 1 | Buchung erfassen |
| 2 | Zimmerverfügbarkeit prüfen |
| 3 | Gesamtpreis berechnen |
| 4 | Buchung ändern oder stornieren |
| 5 | Zusatzleistungen auswählen |
| 6 | Hotelstatistiken anzeigen |
| 7 | Check-in / Check-out |
| 8 | Buchungen suchen |
| 0 | Programm beenden |

Die gewünschte Funktion wird durch die Eingabe der
entsprechenden Menünummer ausgewählt.

### 3.2 Buchung erfassen

Die Buchungserfassung stellt eine zentrale Funktion des
Hotelbuchungssystems dar.

Bei einer neuen Buchung werden folgende Informationen
erfasst und verarbeitet:

- Vorname und Nachname des Gastes
- Anzahl der Erwachsenen
- Anzahl der Kinder
- Gesamtanzahl der Personen
- Check-in-Datum
- Check-out-Datum
- Anzahl der Übernachtungen
- Gewünschte Zimmerkategorie
- Gewünschte Bettenart
- Individuelle Zimmernummern
- Verpflegung und Zusatzleistungen
- Zahlungsmethode
- Gesamtpreis
- Buchungsstatus

Das Programm überprüft die eingegebenen Informationen
und berücksichtigt die maximale Personenkapazität der Zimmer.

Falls die Anzahl der Gäste die Kapazität eines einzelnen
Zimmers überschreitet, können mehrere Zimmer innerhalb
derselben Buchung ausgewählt werden.

Nach erfolgreicher Buchung wird automatisch eine eindeutige
Buchungsnummer vergeben, beispielsweise B0001 oder B0002.

Die Buchungsinformationen werden anschliessend dauerhaft
gespeichert. Eine neu erfasste Buchung erhält den Status
"reserviert".

### 3.3 Zimmerverfügbarkeit prüfen

Die Zimmerverfügbarkeit wird anhand des gewünschten
Aufenthaltszeitraums und der bereits gespeicherten
Buchungen überprüft.

Dabei werden folgende Informationen berücksichtigt:

- Check-in- und Check-out-Datum
- Zimmerkategorie
- Individuelle Zimmernummer
- Bestehende Reservierungen
- Zeitliche Überschneidungen
- Buchungsstatus

Das gleiche Zimmer darf innerhalb eines bereits reservierten
Zeitraums nicht erneut vergeben werden.

Stornierte Buchungen werden bei der Überprüfung der
Zimmerverfügbarkeit nicht berücksichtigt, da die
entsprechenden Zimmer wieder zur Verfügung stehen.

Eine erneute Buchung desselben Zimmers ist möglich,
wenn sich die Aufenthaltszeiträume nicht überschneiden.

Dadurch wird das Risiko von Doppelbuchungen reduziert
und eine zuverlässige Zimmerverwaltung unterstützt.

### 3.4 Gesamtpreis berechnen

Das Hotelbuchungssystem berechnet die Kosten einer Buchung
automatisch anhand der ausgewählten Zimmer, der Anzahl
der Übernachtungen und der gewählten Zusatzleistungen.

Die Berechnung berücksichtigt:

- Übernachtungspreis pro Zimmer
- Anzahl der gebuchten Zimmer
- Anzahl der Übernachtungen
- Kosten für Verpflegung
- Kosten für kostenpflichtige Zusatzleistungen
- Anwendbare Mehrwertsteuersätze

Im Programm werden folgende Mehrwertsteuersätze verwendet:

| Leistung | Mehrwertsteuersatz |
| --- | ---: |
| Übernachtungen | 3.8 % |
| Kostenpflichtige Zusatzleistungen | 8.1 % |

Die Preisübersicht zeigt die Zimmerkosten, Zusatzkosten,
Mehrwertsteuerbeträge und den Gesamtpreis in Schweizer
Franken (CHF) an.

Für die Zahlung stehen folgende Zahlungsmethoden zur Auswahl:

- Barzahlung
- Kartenzahlung
- TWINT

Die ausgewählte Zahlungsmethode wird zusammen mit den
übrigen Buchungsinformationen gespeichert.

Das Programm erfasst die Zahlungsmethode, führt jedoch
keine tatsächliche Zahlungstransaktion durch.

### 3.5 Buchungen ändern und stornieren

Bereits gespeicherte Buchungen können anhand ihrer
eindeutigen Buchungsnummer identifiziert und bearbeitet
werden.

Bei einer Änderung des Aufenthaltszeitraums muss die
Zimmerverfügbarkeit erneut überprüft werden.

Dabei darf die ursprüngliche Buchung nicht als
konkurrierende Reservierung behandelt werden.

Bei einer Stornierung wird der Buchungsstatus auf
"storniert" gesetzt.

Die Buchungsinformationen bleiben weiterhin gespeichert,
sodass die ursprüngliche Buchung nachvollziehbar bleibt.

Die zuvor reservierten Zimmer stehen anschliessend wieder
für andere Buchungen zur Verfügung.

### 3.6 Zusatzleistungen und Verpflegung

Neben der reinen Zimmerbuchung berücksichtigt das
Hotelbuchungssystem weitere Dienstleistungen eines
Hotelbetriebs.

Zum vorgesehenen Leistungsumfang gehören:

- Verpflegungsangebote
- Parkplatz
- WLAN

Die ausgewählten Zusatzleistungen werden den jeweiligen
Buchungen zugeordnet.

Kostenpflichtige Leistungen werden bei der Berechnung
des Gesamtpreises berücksichtigt.

Dadurch können individuelle Gästewünsche erfasst und
die Leistungen des Hotels übersichtlich verwaltet werden.

### 3.7 Hotelstatistiken

Die Statistikfunktionen dienen der Auswertung der
gespeicherten Buchungsinformationen und unterstützen
die Hotelleitung bei organisatorischen und
betriebswirtschaftlichen Entscheidungen.

Folgende Auswertungen sind vorgesehen:

#### Zimmerübersicht

Darstellung der verfügbaren, reservierten und belegten
Hotelzimmer.

#### Buchungsstatistik

Ermittlung der Anzahl der Buchungen innerhalb eines
ausgewählten Zeitraums.

#### Umsatzstatistik

Berechnung des Umsatzes anhand der relevanten
Buchungsdaten innerhalb eines ausgewählten Zeitraums.

#### Beliebteste Zimmerkategorie

Ermittlung der Zimmerkategorie, welche am häufigsten
gebucht wurde.

#### Behandlung fehlender Buchungsdaten

Auch bei fehlenden Buchungen oder leeren
Auswertungszeiträumen soll das Programm eine
verständliche Ausgabe liefern.

Die statistischen Auswertungen ermöglichen eine
verbesserte Übersicht über die Nachfrage, die
Zimmerbelegung und die wirtschaftliche Entwicklung
des Hotelbetriebs.

### 3.8 Check-in und Check-out

Die Check-in- und Check-out-Funktion ist für die
Verwaltung der Ankunft und Abreise der Hotelgäste.

Beim Check-in wird eine bestehende Reservierung
erkennt und der Aufenthalt des Gastes im
System erfasst.

Beim Check-out wird der Aufenthalt abgeschlossen
und der entsprechende Buchungsstatus aktualisiert.

Die Funktion unterstützt damit die Verwaltung
des gesamten Aufenthalts eines Hotelgastes.

### 3.9 Buchungen suchen

Die Suchfunktion ermöglicht das schnelle Auffinden
bereits gespeicherter Buchungen.

Die Suche kann anhand folgender Informationen
durchgeführt werden:

- Buchungsnummer
- Vorname
- Nachname
- Vollständiger Gastname
- Teil eines Gastnamens

Die Suche berücksichtigt keine Unterschiede zwischen
Gross- und Kleinschreibung.

Bei einer erfolgreichen Suche werden die relevanten
Buchungsinformationen angezeigt, darunter:

- Buchungsnummer
- Gastname
- Anzahl der Personen
- Zimmernummern
- Aufenthaltszeitraum
- Anzahl der Übernachtungen
- Zahlungsmethode
- Gesamtpreis
- Buchungsstatus

Falls keine passende Buchung gefunden wird, erhält
der Benutzer eine entsprechende Meldung.

### 3.10 Programm beenden

Über den Menüpunkt 0 kann das Hotelbuchungssystem
ordnungsgemäss beendet werden.

Bereits gespeicherte Buchungen bleiben auch nach
dem Beenden des Programms erhalten und können
bei einem erneuten Programmstart wieder geladen werden.


---

## 4. User Stories und Akzeptanzkriterien

### 4.1 Anforderungsanalyse

User Stories beschreiben die Anforderungen an eine
Software aus der Perspektive ihrer zukünftigen
Benutzenden. Sie verdeutlichen, welche Funktion
benötigt wird und welchen konkreten Nutzen diese
für die jeweilige Benutzerrolle bietet.

Zu jeder User Story wurden Akzeptanzkriterien
festgelegt. Diese dienen als Grundlage für die
Implementierung und die anschliessende Überprüfung
der einzelnen Programmfunktionen.

### 4.2 Benutzerrollen

Für das Hotelbuchungssystem wurden drei unterschiedliche
Benutzerrollen definiert.

| Benutzerrolle | Aufgaben und Verantwortlichkeiten |
| --- | --- |
| Rezeptionistin / Rezeptionist | Buchungen erfassen, suchen, ändern und stornieren, Zimmerverfügbarkeit prüfen, Preise berechnen sowie An- und Abreisen verwalten |
| Hotelmanagerin / Hotelmanager | Zimmerbelegung, Buchungszahlen, Buchungswerte und beliebteste Zimmerkategorien auswerten |
| Kundin / Kunde | Aufenthaltswünsche und persönliche Angaben mitteilen |

Die Kundschaft stellt eine indirekte Benutzerrolle dar,
da sie das Programm nicht selbst bedient.

Die direkte Bedienung erfolgt durch die Mitarbeitenden
der Rezeption beziehungsweise durch die Hotelleitung.

### 4.3 US-01 – Buchung erfassen

**User Story**

Als Rezeptionistin/Rezeptionist möchte ich Buchungen
mit Kunden-, Zimmer- und Aufenthaltsdaten erfassen
und speichern, damit ich die Reservierung später
zuverlässig wiederfinden und bearbeiten kann.

**Akzeptanzkriterien**

- Vorname und Nachname des Gastes können erfasst werden.
- Die Anzahl der Erwachsenen und Kinder wird erfasst.
- Check-in- und Check-out-Datum werden eingegeben.
- Verfügbare Zimmer mit geeigneter Kapazität können
  ausgewählt werden.
- Zusatzleistungen und Zahlungsmethode werden erfasst.
- Jede Buchung erhält eine eindeutige Buchungsnummer.
- Die Buchung wird dauerhaft gespeichert.
- Ungültige oder unvollständige Buchungen werden
  nicht gespeichert.


### 4.4 US-02 – Zimmerverfügbarkeit prüfen

**User Story**

Als Rezeptionistin/Rezeptionist möchte ich für einen
gewünschten Zeitraum freie Zimmer mit Bettenart und
Kapazität anzeigen, damit ich der Kundschaft passende
Zimmer anbieten und Doppelbuchungen verhindern kann.

**Akzeptanzkriterien**

- Der gewünschte Aufenthaltszeitraum kann eingegeben werden.
- Bestehende aktive Buchungen werden berücksichtigt.
- Zeitliche Überschneidungen werden erkannt.
- Zimmernummer, Zimmerart, Bettenart, Kapazität und
  Übernachtungspreis werden angezeigt.
- Stornierte Buchungen blockieren keine Zimmer.
- Ein Zimmer kann ab dem bisherigen Check-out-Datum
  erneut gebucht werden.
- Ungültige Aufenthaltszeiträume werden zurückgewiesen.
- Falls keine passenden Zimmer verfügbar sind,
  erscheint eine entsprechende Meldung.


### 4.5 US-03 – Gesamtpreis und MWST berechnen

**User Story**

Als Rezeptionistin/Rezeptionist möchte ich den
Gesamtpreis inklusive Übernachtungen, Zusatzleistungen
und Mehrwertsteuer berechnen lassen, damit ich vor
dem Speichern einen nachvollziehbaren Endpreis
nennen kann.

**Akzeptanzkriterien**

- Die Zimmerkosten werden anhand des Übernachtungspreises
  und der Anzahl der Nächte berechnet.
- Mehrere gebuchte Zimmer werden berücksichtigt.
- Kostenpflichtige Zusatzleistungen werden einbezogen.
- Kostenloses WLAN verursacht keine zusätzlichen Kosten.
- Die Mehrwertsteuer für Übernachtungen beträgt im
  Projektmodell 3.8 %.
- Separat berechnete kostenpflichtige Zusatzleistungen
  werden im Projektmodell mit 8.1 % besteuert.
- Die Mehrwertsteuerbeträge werden getrennt ausgewiesen.
- Geldbeträge werden in CHF mit zwei Dezimalstellen
  dargestellt.
- Negative Aufenthaltsdauern und negative Kosten
  sind nicht zulässig.



### 4.6 US-04 – Buchung ändern und stornieren

**User Story**

Als Rezeptionistin/Rezeptionist möchte ich bestehende
Buchungen suchen, ändern oder stornieren, damit ich
auf Änderungs- und Stornierungswünsche reagieren kann.

**Akzeptanzkriterien**

- Buchungen können anhand ihrer Buchungsnummer
  identifiziert werden.
- Aufenthaltsdaten, Personenzahl, Zimmer und
  Zusatzleistungen können angepasst werden.
- Bei relevanten Änderungen werden Zimmerverfügbarkeit
  und Kapazität erneut überprüft.
- Der Gesamtpreis wird nach einer erfolgreichen
  Änderung neu berechnet.
- Änderungen werden dauerhaft gespeichert.
- Stornierte Buchungen erhalten den Status "storniert".
- Die betroffenen Zimmer werden für andere
  Buchungen freigegeben.
- Unbekannte Buchungsnummern werden behandelt.
- Bereits stornierte Buchungen können nicht
  erneut storniert werden.



### 4.7 US-05 – Zusatzleistungen und Verpflegung

**User Story**

Als Rezeptionistin/Rezeptionist möchte ich Parkplatz,
WLAN und Verpflegung zur Buchung auswählen, damit
ich die Buchung auf die Wünsche der Kundschaft
abstimmen kann.

**Akzeptanzkriterien**

- Als Verpflegung kann zwischen keiner Verpflegung,
  Halbpension und Vollpension gewählt werden.
- Parkplatz und WLAN können unabhängig voneinander
  ausgewählt werden.
- Die Kosten der ausgewählten Zusatzleistungen
  werden berechnet und angezeigt.
- Kostenloses WLAN verursacht keine Zusatzkosten.
- Zusatzleistungen werden bei der Gesamtpreisberechnung
  berücksichtigt.
- Die ausgewählten Leistungen werden zusammen mit
  der Buchung gespeichert.
- Ungültige Auswahlmöglichkeiten werden zurückgewiesen.



### 4.8 US-06 – Hotelübersicht und Statistiken

**User Story**

Als Hotelmanagerin/Hotelmanager möchte ich
Zimmerbelegung und Buchungsstatistiken für einen
Zeitraum abrufen, damit ich die Auslastung und
die wirtschaftliche Entwicklung beurteilen kann.

**Akzeptanzkriterien**

- Für ein ausgewähltes Datum werden freie,
  reservierte und belegte Zimmer angezeigt.
- Die Anzahl aktiver Buchungen innerhalb eines
  ausgewählten Zeitraums wird ermittelt.
- Der Gesamtwert der relevanten Buchungen
  wird berechnet.
- Die am häufigsten gebuchte Zimmerkategorie
  wird angezeigt.
- Bei einem Gleichstand werden alle betroffenen
  Zimmerkategorien berücksichtigt.
- Stornierte Buchungen werden bei der Berechnung
  der Buchungsanzahl und des Buchungswerts ausgeschlossen.
- Bei fehlenden Buchungen werden 0 Buchungen
  und CHF 0.00 angezeigt.
- Ungültige Datumsbereiche werden zurückgewiesen.

Der berechnete Buchungswert entspricht nicht
zwingend dem tatsächlich vereinnahmten Umsatz,
da das Programm keine realen Zahlungstransaktionen
verarbeitet.



### 4.9 US-07 – Check-in und Check-out durchführen

**User Story**

Als Rezeptionistin/Rezeptionist möchte ich die
Anreise und Abreise einer reservierten Buchung
erfassen, damit ich den tatsächlichen Zimmerstatus
nachvollziehen kann.

**Akzeptanzkriterien**

- Eine aktive Reservierung kann am Anreisetag
  auf den Status "eingecheckt" gesetzt werden.
- Der reguläre Check-in beginnt um 15:00 Uhr.
- Bei einem Check-in vor 15:00 Uhr erscheint
  ein entsprechender Hinweis.
- Der reguläre Check-out ist bis 11:00 Uhr vorgesehen.
- Beim Check-out wird der Buchungsstatus auf
  "abgeschlossen" gesetzt.
- Abgeschlossene Aufenthalte können nicht
  erneut ausgecheckt werden.
- Das Zimmer ist ab dem Check-out-Datum
  für neue Aufenthalte buchbar.
- Statusänderungen werden dauerhaft gespeichert.


### 4.10 US-08 – Buchungen suchen und anzeigen

**User Story**

Als Rezeptionistin/Rezeptionist möchte ich
Buchungen anhand von Buchungsnummer oder
Kundennamen suchen, damit ich telefonische
Rückfragen schnell beantworten kann.

**Akzeptanzkriterien**

- Buchungen können anhand ihrer Buchungsnummer
  gesucht werden.
- Buchungen können anhand des Gastnamens
  gesucht werden.
- Mehrere passende Suchergebnisse werden angezeigt.
- Die relevanten Buchungsinformationen werden
  aus der gespeicherten Datei geladen.
- Bei einer erfolglosen Suche erscheint eine
  verständliche Meldung.
- Eine erfolglose Suche führt nicht zum
  Programmabsturz.


### 4.11 US-09 – Eingaben validieren

**User Story**

Als Rezeptionistin/Rezeptionist möchte ich bei
ungültigen Eingaben klare Fehlermeldungen erhalten
und die Eingabe wiederholen, damit ich keine
fehlerhaften Buchungen erfasse.

**Akzeptanzkriterien**

- Ungültige Datumsformate werden erkannt.
- Nicht existierende Kalenderdaten werden zurückgewiesen.
- Das Check-out-Datum muss nach dem Check-in-Datum liegen.
- Ungültige Gesamtpersonenzahlen werden zurückgewiesen.
- Texteingaben anstelle erforderlicher Zahlen
  werden behandelt.
- Ungültige Zimmernummern und Zahlungsmethoden
  werden zurückgewiesen.
- Benutzende erhalten verständliche Fehlermeldungen.
- Fehlerhafte Eingaben führen nicht zum
  Programmabsturz.
- Unvollständige Buchungen werden nicht gespeichert.


### 4.12 US-10 – Buchungsdatei laden und erhalten

**User Story**

Als Hotelmanagerin/Hotelmanager möchte ich, dass
das System Buchungsdaten aus einer Datei lädt
und Änderungen speichert, damit Buchungen nach
einem Programmneustart erhalten bleiben.

**Akzeptanzkriterien**

- Bestehende Buchungsdaten werden aus einer
  lokalen Datei geladen.
- Eine fehlende Buchungsdatei wird behandelt,
  ohne dass das Programm abstürzt.
- Bei einer fehlenden Buchungsdatei wird
  eine leere Datei angelegt.
- Ungültige Datensätze werden mit einer
  entsprechenden Warnung behandelt.
- Gültige Buchungsdaten sollen erhalten bleiben.
- Neue Buchungen werden dauerhaft gespeichert.
- Änderungen und Stornierungen werden gespeichert.
- Buchungen sind nach einem Neustart anhand
  derselben Buchungsnummer wieder auffindbar.


## 5. Technische Umsetzung und Programmstruktur

### 5.1 Entwicklungsumgebung

Für die Entwicklung des Hotelbuchungssystems wurden folgende
Technologien und Werkzeuge eingesetzt:

| Technologie | Verwendungszweck |
| --- | --- |
| Python 3 | Entwicklung der Programmlogik |
| Visual Studio Code | Entwicklungsumgebung |
| Git | Versionsverwaltung |
| GitHub | Zusammenarbeit und Verwaltung des Quellcodes |
| JSON | Strukturierte Speicherung der Buchungsdaten |
| TXT | Lesbare Darstellung der Buchungsinformationen |

### 5.2 Projektstruktur

Das Hotelbuchungssystem ist modular aufgebaut. Die Aufteilung
in verschiedene Python-Dateien ermöglicht eine übersichtliche
Organisation des Quellcodes und erleichtert dessen Wartung
und Erweiterung.

| Datei | Verantwortungsbereich |
| --- | --- |
| `main.py` | Hauptmenü und Steuerung des Programmablaufs |
| `booking.py` | Buchungserfassung, Preisberechnung und Buchungsverwaltung |
| `zimmer.py` | Zimmerdaten und Verfügbarkeitsprüfung |
| `speicherung.py` | Laden und Speichern der Buchungsdaten |
| `statistiken.py` | Hotelübersicht und statistische Auswertungen |
| `checkin.py` | Verwaltung von Check-in und Check-out |
| `zusatzleistungen.py` | Verwaltung zusätzlicher Hotelleistungen |
| `validierung.py` | Vorgesehene Unterstützung der Eingabevalidierung |
| `buchungen.json` | Strukturierte Buchungsdaten |
| `buchungen.txt` | Lesbare Buchungsübersicht |
| `README.md` | Projektdokumentation |
| `.gitignore` | Ausschluss ausgewählter Dateien von der Versionsverwaltung |

### 5.3 Anwendung der Python-Grundlagen

Beim Programmieren wurden die Grundlagen des Programmier Untterichts genutzt.

| Programmierkonzept | Anwendung im Projekt |
| --- | --- |
| Variablen | Speicherung und Verarbeitung von Benutzereingaben |
| Strings (`str`) | Gastnamen, Buchungsnummern und Buchungsstatus |
| Integer (`int`) | Personenzahlen, Zimmernummern und Übernachtungen |
| Float (`float`) | Preise, Zusatzkosten und Mehrwertsteuer |
| Boolean (`bool`) | Prüfung von Bedingungen und Verfügbarkeit |
| Listen (`list`) | Verwaltung mehrerer Zimmer und Buchungen |
| Dictionaries (`dict`) | Strukturierte Darstellung von Zimmer- und Buchungsdaten |
| `if`, `elif`, `else` | Menüauswahl und bedingte Entscheidungen |
| `for`-Schleifen | Durchlaufen von Zimmern und Buchungsdaten |
| `while`-Schleifen | Wiederholung von Eingaben und Steuerung des Hauptmenüs |
| Funktionen (`def`) | Unterteilung der Programmlogik in einzelne Aufgaben |
| `return` | Rückgabe berechneter oder ermittelter Ergebnisse |
| `try`, `except` | Behandlung fehlerhafter Benutzereingaben |
| `import` | Einbindung von Modulen und Funktionen |
| `datetime` | Verarbeitung von Datumsangaben und Aufenthaltszeiträumen |
| `open()` | Lesen und Schreiben von Dateien |

### 5.4 Datenspeicherung

Die Buchungsinformationen werden mithilfe von Dictionaries
strukturiert und in einer JSON-Datei gespeichert.

Die JSON-Datei dient der maschinellen Verarbeitung der
Buchungsdaten, während die TXT-Datei eine übersichtliche und verständliche Darstellung der Buchungsdaten ermöglicht.

Dadurch wird eine dauerhafte Datenspeicherung unabhängig
von der aktuellen Programmausführung ermöglicht.

### 5.5 Modularität und Wartbarkeit

Durch die Verwendung einzelner Funktionen und Module werden
unterschiedliche Verantwortungsbereiche voneinander getrennt.

Wiederverwendbare Funktionen reduzieren unnötige
Codewiederholungen und erleichtern die Fehlerbehebung.
Die modulare Struktur bildet zudem die Grundlage für
zukünftige Erweiterungen des Hotelbuchungssystems.

---



## 6. Installation und Programmausführung

Für die Ausführung des Programms wird Python 3 benötigt.

1. GitHub-Repository herunterladen oder klonen.
2. Projektordner in Visual Studio Code öffnen.
3. Terminal innerhalb des Projektordners öffnen.
4. Programm mit folgendem Befehl starten:

```bash
python3 main.py
```

Unter Windows kann alternativ `python main.py` verwendet werden.

Nach dem Programmstart erscheint das Hauptmenü, über welches
die einzelnen Funktionen ausgewählt werden können.

---

## 7. Qualitätssicherung und Testfälle

### 7.1 Teststrategie

Zur Sicherstellung der Funktionalität und Zuverlässigkeit
werden die einzelnen Programmfunktionen anhand unterschiedlicher
Eingaben und Anwendungsszenarien überprüft.

Neben regulären Buchungsvorgängen werden bewusst fehlerhafte
Eingaben und Sonderfälle berücksichtigt.

Die Akzeptanzkriterien aus Kapitel 4 bilden die Grundlage
für die abschliessende Funktionsprüfung.

### 7.2 Testfälle

| ID | Testszenario | Erwartetes Ergebnis |
| --- | --- | --- |
| T-01 | Buchung mit gültigen Angaben erfassen | Buchung wird gespeichert und erhält eine Buchungsnummer |
| T-02 | Ungültiges Datumsformat eingeben | Fehlermeldung und erneute Eingabe |
| T-03 | Check-out vor Check-in eingeben | Buchungszeitraum wird abgelehnt |
| T-04 | Negative Personenzahl eingeben | Eingabe wird abgelehnt |
| T-05 | Zimmer mit unzureichender Kapazität auswählen | Weitere oder geeignete Zimmer müssen ausgewählt werden |
| T-06 | Bereits reserviertes Zimmer erneut buchen | Doppelbuchung wird verhindert |
| T-07 | Zimmer ohne zeitliche Überschneidung buchen | Buchung wird zugelassen |
| T-08 | Mehrere Zimmer und Übernachtungen buchen | Gesamtpreis wird korrekt berechnet |
| T-09 | Bestehende Buchung ändern | Daten und Preis werden entsprechend aktualisiert |
| T-10 | Reservierung stornieren | Status wird geändert und Zimmer werden freigegeben |
| T-11 | Nach einem Gastnamen suchen | Passende Buchungen werden angezeigt |
| T-12 | Unbekannte Buchungsnummer suchen | Verständliche Meldung erscheint |
| T-13 | Programm beenden und erneut starten | Gespeicherte Buchungen bleiben erhalten |
| T-14 | Zusatzleistungen auswählen | Leistungen werden gespeichert und korrekt verrechnet |
| T-15 | Hotelstatistiken abrufen | Relevante Kennzahlen werden korrekt ausgegeben |
| T-16 | Statistik ohne Buchungsdaten abrufen | Nullwerte oder verständliche Hinweise werden angezeigt |
| T-17 | Check-in und Check-out durchführen | Buchungsstatus wird korrekt aktualisiert |
| T-18 | Ungültigen Menüpunkt eingeben | Fehlermeldung ohne Programmabsturz |

### 7.3 Fehlerbehandlung

Fehlerhafte Benutzereingaben werden durch Validierungen,
Bedingungen und Ausnahmebehandlungen abgefangen.

Dadurch sollen Programmabbrüche, inkonsistente Buchungsdaten
und fehlerhafte Berechnungen möglichst verhindert werden.

Die abschliessenden Integrationstests überprüfen zusätzlich
das Zusammenspiel sämtlicher Programmkomponenten.

---

## 8. Projektmanagement und Zusammenarbeit

### 8.1 Aufgabenverteilung

Die Entwicklung des Hotelbuchungssystems erfolgt auf Grundlage
der zehn definierten User Stories.

| Projektmitglied | Umgesetzte User Stories |
| --- | --- |
| Feven Abraha | US-01, US-02, US-03, US-04, US-08, US-09 und US-10 |
| Tricha Kailasapillai | US-04 (Ergänzung), US-05, US-06 und US-07 | US-08

US-04 wurde gemeinsam umgesetzt. Feven entwickelte die Änderung
von Gastnamen, Aufenthaltszeiträumen, Zimmern und Zahlungsmethoden
sowie die Stornierung bestehender Buchungen. Tricha ergänzte
die Änderung der Personenzahl und der Zusatzleistungen.

Für US-08 entwickelte Tricha zunächst eine eigene Suchfunktion.
Nach gemeinsamer Abstimmung wurde Fevens Implementierung
`search_booking()` für die finale Programmversion ausgewählt. Da es sonst ein Doppelcode währe. 



### 8.2 Versionsverwaltung

Für die Zusammenarbeit und Nachvollziehbarkeit der Entwicklung
wird GitHub als zentrale Plattform verwendet.

Die Entwicklung erfolgt mithilfe separater Branches.
Änderungen werden durch Commits dokumentiert und über
Pull Requests in den Hauptbranch integriert.

Dadurch können Entwicklungsfortschritte nachvollzogen,
Änderungen überprüft und unterschiedliche Programmteile
kontrolliert zusammengeführt werden.

### 8.3 Projektphasen

| Phase | Inhalt |
| --- | --- |
| Anforderungsanalyse | Definition der Projektidee und User Stories |
| Planung | Aufgabenverteilung und Festlegung der Programmstruktur |
| Entwicklung | Implementierung der einzelnen Funktionen |
| Qualitätssicherung | Durchführung von Funktionstests und Fehlerbehebung |
| Integration | Zusammenführung der Programmkomponenten |
| Dokumentation | Erstellung und Überarbeitung der Projektdokumentation |
| Projektabschluss | Abschliessende Überprüfung, Abgabe und Präsentation |

---

## 9. Fazit und Erweiterungsmöglichkeiten

### 9.1 Fazit

Das Projekt verbindet die theoretischen Grundlagen
der Programmierung mit einer praxisorientierten Anwendung
aus dem Bereich der Hotelverwaltung.

Besondere Herausforderungen bestehen in der Verarbeitung
zusammenhängender Buchungsdaten, der Vermeidung zeitlicher
Überschneidungen, der zuverlässigen Datenspeicherung sowie
der Abstimmung unterschiedlicher Programmkomponenten.

Durch die Entwicklung des Hotelbuchungssystems werden
technische Kenntnisse in Python mit betriebswirtschaftlichen
Anforderungen und organisatorischen Geschäftsprozessen
verbunden.

### 9.2 Grenzen des Systems

Das Hotelbuchungssystem stellt einen Prototyp dar, welcher
im Rahmen des Moduls Programming Foundations entwickelt wird.

Das Programm verfügt über eine konsolenbasierte Benutzeroberfläche
und verwendet eine lokale dateibasierte Datenspeicherung.
Es ist nicht für den produktiven Mehrbenutzerbetrieb ausgelegt.

### 9.3 Zukünftige Erweiterungsmöglichkeiten

Das System könnte zukünftig durch folgende Funktionen
erweitert werden:

- Grafische Benutzeroberfläche (GUI)
- Integration einer relationalen Datenbank
- Online-Buchungsplattform für Hotelgäste
- Benutzerkonten und rollenbasierte Zugriffsrechte
- Automatische Rechnungsstellung und Buchungsbestätigungen
- Anbindung an externe Zahlungssysteme
- Grafische Darstellung betriebswirtschaftlicher Kennzahlen
- Dynamische Zimmerpreise anhand der Nachfrage

Diese Erweiterungen sind nicht Bestandteil des aktuellen
Projektes, stellen jedoch mögliche Weiterentwicklungen dar.

---


