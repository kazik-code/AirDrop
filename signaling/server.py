# Biblioteka do async/await: pętla zdarzeń, asyncio.run()
import asyncio
# Biblioteka do JSON: zamienia tekst na słownik i odwrotnie
import json
# serve uruchamia serwer, ServerConnection to typ połączenia z klientem
from websockets.asyncio.server import ServerConnection, serve
# Błąd zgłaszany, gdy połączenie jest już zamknięte
from websockets.exceptions import ConnectionClosed

# Adres: localhost = połączysz się tylko z tego samego komputera
HOST = "localhost"
# Port, na którym serwer czeka na klientów
PORT = 8765
# Wspólny zbiór wszystkich połączeń
clients: set[ServerConnection] = set()


# Uruchamia się osobno dla każdego klienta; websocket to połączenie z nim
async def handler(websocket: ServerConnection) -> None:
    # Wykona się raz, zaraz po połączeniu klienta
    print("Klient połączony")
    # Dopisuje klienta do wspólnego zbioru
    clients.add(websocket)
    # Pokazuje, ilu jest klientów
    print(f"Obecnie {len(clients)} klientów")
    # Kod, który może się przerwać, np. gdy klient straci Wi-Fi
    try:
        # Czeka na kolejne wiadomości; kończy się, gdy klient się rozłączy
        async for message in websocket:
            # Wypisuje wiadomość w terminalu serwera
            print(f"Otrzymalem: {message}")
            # Sprawdza, czy wiadomość to poprawny JSON
            try:
                # Rozpakowuje: tekst → słownik
                data = json.loads(message)
                # Wypisuje rozpakowaną wiadomość
                print(data)
            # Wiadomość nie jest JSON-em
            except json.JSONDecodeError:
                # Informuje o tym w terminalu serwera
                print("Niepoprawny JSON")
                # Pomija wysyłanie i czeka na następną wiadomość
                continue

            # Idzie po kopii zbioru, bo oryginał może się zmienić w trakcie
            for client in list(clients):
                # Pomija nadawcę: websocket to ten, kto napisał
                if client != websocket:
                    try:
                        # Wysyła wiadomość odbiorcy i czeka na koniec wysyłania
                        await client.send(message)
                    # Odbiorca zniknął: wypisuje to i idzie do następnego
                    except ConnectionClosed:
                        print("Odbiorca się rozłączył")
    # Wykona się zawsze, gdy klient odejdzie: normalnie albo przez błąd
    finally:
        # Usuwa klienta ze zbioru, żeby nikt już do niego nie wysyłał
        clients.discard(websocket)
        # Pokazuje, ilu klientów zostało
        print(f"Klient się rozłączył, zostało {len(clients)} klientów.")


# Główna funkcja: uruchamia serwer
async def main() -> None:
    # Startuje serwer; async with zamknie go przy wyjściu z bloku
    async with serve(handler, HOST, PORT) as server:
        print(f"Serwer działa na porcie {PORT}")
        # Trzyma serwer włączony, dopóki go nie zatrzymasz (Ctrl+C)
        await server.serve_forever()


# Uruchamia pętlę zdarzeń, a w niej main()
asyncio.run(main())