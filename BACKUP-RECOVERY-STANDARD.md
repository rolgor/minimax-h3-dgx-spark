# DGX Spark · Verbindlicher Backup- und Recovery-Standard

Gültig ab 29. November 2026 für alle Sicherungen und Recovery-Dokumentationen der DGX Spark. Maßgebliche lokale Fassung ist `~/BACKUP-RECOVERY-STANDARD.md`.

## Modelle

- Identisch wiederbeschaffbare Gewichte werden ausschließlich im Modellmanifest dokumentiert. Ein belastbarer Nachweis bindet die lokale SHA-256-Prüfsumme und Bytezahl an das konkrete externe Objekt. Für jeden Download Modellname, Version beziehungsweise unveränderliche Revision, Bezugsquelle, exakte URL, Dateiname, Größe, SHA-256, Zielpfad, Kopplung an Konfiguration und Cache-Links, Lizenz, Zugangsanforderung und vollständigen Downloadbefehl erfassen. Downloads zunächst temporär speichern und nach Hash- und Größenprüfung atomar einsetzen.
- Eigene oder veränderte Gewichte physisch sichern, wenn sie nicht bytegleich wiederbeschaffbar sind. Dazu zählen selbst trainierte, nachtrainierte, quantisierte, konvertierte und lokal gepatchte Modelle, LoRAs, Checkpoints, Stimmen, Embeddings, Figuren- und Bewegungsmodelle. Trainings- und Referenzdaten, Code, Parameter, Konfiguration und Anpassungen einschließen. Alle Dateien mit unklarer Wiederbeschaffbarkeit physisch sichern.
- Jede Sicherung erhält ein maschinenlesbares Modellmanifest mit dem Status je Datei, etwa physisch gespeichert, physisch in geprüfter Referenzsicherung, Download oder Symlink zu einem solchen Eintrag. Der Recovery-Bericht nennt den erforderlichen Netzwerkzugriff für manifestierte Downloads und externe Dienste ausdrücklich.

## Sicherung und Wiederherstellung

- Aktiven Betriebszustand, Git-Arbeitsbäume und Metadaten, Arbeitsdaten, Worker, Warteschlangen, Datenbanken, Image-IDs, Compose-Versionen, Netzwerke, Bind-Mounts, Volumes, Dienste, Pakete und externe Schnittstellen inventarisieren. Privates Material einschließlich Schlüsseldateien und aufgelöster Konfigurationen in einem zugriffsgeschützten lokalen Bereich aufbewahren.
- Externen Mount und Kapazität prüfen. Aufträge abschließen lassen. Geteilte Dienste koordinieren und entweder kontrolliert pausieren oder mit geeignetem konsistentem Snapshotverfahren erfassen. Nach Sicherung oder Fehler die ursprünglich aktiven Dienste wieder starten und prüfen.
- Inhalte mit Prüfsummen und Wiederherstellungsanleitung freigeben. Vorhandene Sicherungen dürfen bei nachgewiesener Identität und frisch geprüfter Integrität referenziert werden. Pfad, Prüfsumme, erwartete Version und Kopier- oder Ladebefehl dokumentieren. Frühere Stände unverändert erhalten.
- Prüfsummen, Datenbankintegrität, Image-Archive, Berechtigungen und Abhängigkeiten prüfen. Eine isolierte Wiederherstellung und Funktionstests durchführen. Ausstehende Tests und Wiederherstellungslücken mit konkretem Befund festhalten. Projekt- und Betriebsdokumentation auf diesen Standard verweisen und eine Fassung ohne private Inhalte in den zugehörigen Git-Repositories hinterlegen.
