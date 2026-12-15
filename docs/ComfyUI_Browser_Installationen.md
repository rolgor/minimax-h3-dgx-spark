# Erweiterungen vom PC aus installieren

Die H3-ComfyUI auf Spark erhält den offiziellen ComfyUI-Manager 4.5 aus
`manager_requirements.txt` der installierten ComfyUI-Version. Kein eigener
Installations-Webdienst und kein Docker-Socket im Browserdienst.

Im Browser `http://192.168.1.224:8188/` öffnen und **Extensions** wählen.
Dieser Knopf öffnet **ComfyUI Manager V4.5**:

* **Fehlende Knoten installieren**: Pakete des geöffneten Workflows suchen.
* **Knotenverwaltung**: bekannte Erweiterungen suchen und installieren.
* **Über Git-URL installieren**: eine konkrete Repository-URL für nicht registrierte Pakete.
* **PIP-Pakete installieren**: Python-Abhängigkeiten in derselben Umgebung installieren.
* Nach einer erfolgreichen Installation **Neustart** und die Browserseite neu laden.

Ein unbekannter Node-Name allein enthält keine installierbare Paketquelle. Bei
eingebauten Nodes kann ein passender ComfyUI-Stand erforderlich sein. In H3 ist
`SoniloMusic15` bereits registriert; dieser API-Node verwendet einen externen Dienst.
Die Installation ersetzt weder dessen Konto noch dessen Abrechnung.
ComfyUI selbst stammt aus dem Docker-Image, nicht aus einem Git-Checkout. Ein
Core-Update erfolgt weiterhin über das Image, nicht über die Git-Updateknöpfe.

## Persistenz und Betrieb

`docker-compose.manager.yml` ergänzt ausschließlich den Service `comfyui`.
Die lokale `.env` nimmt diese Datei zusätzlich in `COMPOSE_FILE` auf.

* `../data/manager/custom_nodes`: einmalig aus dem laufenden H3-Container übernommene
  Nodes und künftig vom Manager installierte Erweiterungen.
* `../data/manager/python-env`: Python-3.12-venv mit `--system-site-packages`, im
  Container immer `/opt/comfy-env`. Manager und pip verwenden diesen Interpreter.
* Der vorhandene Benutzerordner bleibt eingebunden; Manager-Konfiguration liegt
  darunter. Registry-, Git-URL- und pip-Installationen benutzen native Manager-Routen.
* `maintenance/manager-constraints.txt` schützt NVIDIA-PyTorch, torchvision,
  torchaudio und NumPy. Unvereinbare Anforderungen werden als Fehler gemeldet.
* Vorhandene LAN-, Origin- und Proxy-Zugriffsregeln bleiben aktiv. Manager bleibt
  auf `security_level = normal`; Git/pip werden explizit für diese private Instanz
  freigegeben (`network_mode = personal_cloud`).
* Kein Modell-Download und keine automatische Paketinstallation beim Start.

Wiederholbares Starten:

```bash
docker compose -f docker-compose.yml -f docker-compose.manager.yml \
  up -d --no-deps --no-build --pull never comfyui
```

Bei einem Image-/Python-Wechsel die persistente Umgebung auf Kompatibilität prüfen.
Die alte Basis bleibt unverändert. Rückkehr: Manager-Datei aus `COMPOSE_FILE`
entfernen und nur `comfyui` mit der ursprünglichen Compose-Datei neu erstellen.
Die Manager-Daten bleiben dabei erhalten.

## Erstinstallation auf einer neuen Spark

Bei gestoppten/ungenutzten Render-Aufträgen:

1. Datenordner als Container-Benutzer 1000 anlegen; bestehende `custom_nodes`
   vor dem ersten Einbinden dorthin kopieren. Vorhandene Daten nicht überschreiben.
2. Im bestehenden H3-Image ohne GPU und mit Bind-Mount nach `/opt/comfy-env`:
   `python -m venv --without-pip --system-site-packages /opt/comfy-env`, anschließend
   `/opt/comfy-env/bin/python -m pip install -c /tmp/vendor-constraints.txt comfyui-manager==4.5`.
3. In `user/__manager/config.ini` bestehende Einstellungen erhalten und unter
   `[default]` `use_uv = false`, `network_mode = personal_cloud`,
   `allow_git_url_install = true`, `allow_pip_install = true` ergänzen.
4. Die Manager-Compose-Datei aktivieren und ausschließlich `comfyui` neu erstellen.
5. Queue, Systemstatus, Manager-Routen und Oberfläche im Browser prüfen.

## Prüfung am 15.12.2026

* Compose-Konfiguration und Shell-Syntax geprüft; nur H3-ComfyUI bei leerer Queue
  neu erstellt. Alle neun zuvor geladenen Erweiterungen blieben verfügbar.
* Im Browser **Extensions** geöffnet: Manager V4.5 und die drei Installationswege
  sichtbar. Über **PIP-Pakete installieren** `toml==0.10.2` übergeben (bereits
  vorhanden, kein zusätzliches Node-Paket zu Testzwecken installiert).
* Nach einem weiteren H3-Neustart protokolliert Manager den tatsächlichen Aufruf
  `/opt/comfy-env/bin/python -m pip install -U toml==0.10.2` und seinen Abschluss.
* Systemstatus, leere Queue und `SoniloMusic15`-Registrierung mit HTTP 200 geprüft.
  Interpreter und Manager bleiben in der persistenten venv; NVIDIA-PyTorch bleibt
  `2.10.0a0+b558c986e8.nv25.11`.
* Keine neue Musik-/Bildgenerierung, keine neue fremde Git-Erweiterung getestet.
