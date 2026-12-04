import socket
import threading

# Server configuration
HOST = "127.0.0.1"
PORT = 5000

# Connected clients
clients = {}
clients_lock = threading.Lock()


def broadcast(message):
    """Send a message to every connected client."""
    with clients_lock:
        connected_clients = list(clients.keys())

    for client in connected_clients:
        try:
            client.sendall(message.encode("utf-8"))
        except OSError:
            remove_client(client)


def remove_client(client):
    """Remove a disconnected client."""
    with clients_lock:
        username = clients.pop(client, None)

    try:
        client.close()
    except OSError:
        pass

    if username:
        print(f"[DISCONNECTED] {username}")
        broadcast(f"[SERVER] {username} has left the chat.\n")


def handle_client(client, address):
    """Handle communication with an individual client."""
    username = None

    try:
        # Receive the username
        data = b""

        while b"\n" not in data:
            chunk = client.recv(1024)

            if not chunk:
                return

            data += chunk

        username_data, remaining = data.split(b"\n", 1)
        username = username_data.decode("utf-8").strip()

        if not username:
            return

        with clients_lock:
            clients[client] = username

        print(f"[CONNECTED] {username} from {address}")

        client.sendall(b"[SERVER] Welcome to the chat!\n")
        broadcast(f"[SERVER] {username} has joined the chat.\n")

        # Receive messages continuously
        buffer = remaining

        while True:
            while b"\n" in buffer:
                message_data, buffer = buffer.split(b"\n", 1)
                message = message_data.decode("utf-8").strip()

                if message:
                    formatted_message = f"{username}: {message}\n"
                    print(formatted_message, end="")
                    broadcast(formatted_message)

            chunk = client.recv(1024)

            if not chunk:
                break

            buffer += chunk

    except (ConnectionError, OSError, UnicodeDecodeError):
        pass

    finally:
        remove_client(client)


def start_server():
    """Start the TCP chat server."""
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server.bind((HOST, PORT))
    server.listen()

    print("=" * 40)
    print("       PYTHON CHAT SERVER")
    print("=" * 40)
    print(f"Server listening on {HOST}:{PORT}")
    print("Waiting for clients...")
    print("Press CTRL+C to stop the server.\n")

    try:
        while True:
            client, address = server.accept()

            thread = threading.Thread(
                target=handle_client,
                args=(client, address),
                daemon=True
            )

            thread.start()

    except KeyboardInterrupt:
        print("\nShutting down server...")

    finally:
        server.close()


if __name__ == "__main__":
    start_server()
