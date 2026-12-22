# AirDrop-WebRTC

Prosty klon AirDrop do przesyłania plików między urządzeniami w sieci lokalnej (oraz opcjonalnie przez NAT z użyciem STUN) z wykorzystaniem WebRTC i minimalnej liczby zależności.

## Założenia

- Wykrywanie urządzeń w LAN przez UDP broadcast (Python `socket`).
- Zestawianie sesji przez lekki serwer signalingu WebSocket (Python `websockets`).
- Bezpośredni transfer plików peer-to-peer przez WebRTC `DataChannel` (C++ + `libdatachannel`).
- Przesyłanie w chunkach z kontrolą przepływu, potwierdzeniem odbiorcy (*Accept / Reject*) i weryfikacją SHA-256.

## Struktura projektu

- `signaling/` — serwer signalingu WebSocket (Python).
- `engine/` — silnik WebRTC i transfer plików (C++ / CMake).
- `cli/` — UDP discovery, CLI i mostek IPC do silnika C++ (Python).
- `tests/` — testy end-to-end.

## Status

Projekt w trakcie realizacji (szkielet repozytorium). Instrukcje budowania i uruchamiania zostaną uzupełnione po spięciu podstawowej wersji.
