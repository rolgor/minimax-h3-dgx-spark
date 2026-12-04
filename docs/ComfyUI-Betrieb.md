# ComfyUI auf dem DGX Spark

Der zentrale Renderdienst verwendet ComfyUI 0.47.0 auf ARM64. Der Build übernimmt
den NVIDIA-PyTorch-Unterbau des vorherigen Renderimages mit CUDA 13.0 und den
bereits installierten Custom Nodes. Die Startprüfung erwartet eine NVIDIA GB10.

## Bauen und prüfen

`maintenance/build.sh render` prüft die ID des Basisimages und baut den
Renderdienst aus dem im Dockerfile festgelegten ComfyUI-Commit. Das Skript benötigt
das bisherige Basisimage lokal. `maintenance/build.sh music` baut das getrennte
Audioimage aus dessen eigenem bisherigen Basisimage. Beide Basisimages sind
Bestandteil der Offline-Sicherung. Der Build benötigt Zugriff auf GitHub und
PyPI. Gewichte und Benutzerdaten werden zur Laufzeit eingebunden.

Das Renderimage bündelt die ComfyUI-Oberfläche, Workflow-Vorlagen und
Dokumentation in den von der Version vorgegebenen Paketständen. PyAV und
Comfy-Angle sind für ARM64 festgelegt. Ein einzelnes OpenCV-Headless-Paket stellt
`cv2` bereit. rgthree registriert sein JavaScript über die native
ComfyUI-Schnittstelle. Der Musikbuild kompiliert TorchAudio für die exakte
NVIDIA-PyTorch-Version und prüft die System- und Seed-VC-Laufzeit getrennt. Der
Seed-VC-Build fixiert den kompatiblen Audiotools-Quellstand und protobuf 4.25.9.

Die produktive Compose-Datei referenziert das resultierende Image. Nach einer
Änderung reproduzieren `maintenance/build.sh render` und
`docker compose config --quiet` den Build und die Konfigurationsprüfung.
Die ältere v0.30.0-Anleitung im Projekt beschreibt die ursprüngliche Installation.

## Schnittstellen

Browser verwenden den vorhandenen HTTPS-Zugang über Caddy. Serverseitige
Integrationen verwenden die bisherige LAN-API auf Port 8188. Der Renderdienst
wertet `COMFY_ALLOWED_NETS` für Quellnetze aus und prüft die Browser-Origin
gegen den angefragten Host. `COMFY_TRUSTED_PROXY` benennt den lokalen Proxy,
dessen weitergereichte Client-Adresse ausgewertet wird. Für zusätzliche Clients
die zulässigen Netze in der lokalen Compose-Konfiguration abstimmen. Der direkte
HTTP-Zugang setzt das autorisierte LAN voraus.

Mit `GET /system_stats`, `GET /queue` und `GET /object_info` lassen sich
GPU, Warteschlange und Node-Schema ohne Renderauftrag prüfen. Individuelle
Workflow-Bibliotheken, Eingaben, Ausgaben und Modellverzeichnisse bleiben
persistente Volumes. Der Renderdienst verwendet ein eigenes temporäres
Unterverzeichnis, das ComfyUI beim Start bereinigen kann.

## Abnahme und Rückkehr

Vor einem Imagewechsel die Queue leeren und den Offline-Rückkehrstand prüfen.
FLUX.2, H3 und Audio lassen sich mit synthetischen Testdaten in einem separaten
Container ohne Netzwerk prüfen. Der Live-Zustand von Publishern bleibt dabei
pausiert. Für die Rückkehr dienen die bisherigen Image-Tags und die dokumentierte
Compose-Konfiguration der Offline-Sicherung. Produktionsdaten von einer
neueren Datenbankversion vor einer Rückkehr separat prüfen.

Offizielle Quellen. [ComfyUI 0.47.0](https://github.com/Comfy-Org/ComfyUI/releases/tag/v0.47.0),
[NVIDIA PyTorch 25.11](https://docs.nvidia.com/deeplearning/frameworks/pytorch-release-notes/rel-25-11.html),
[DGX Spark](https://docs.nvidia.com/dgx/dgx-spark/known-issues.html).
