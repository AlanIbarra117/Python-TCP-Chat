import socket
import threading
from datetime import datetime

# Server configuration
HOST = "127.0.0.1"
PORT = 5000


def receive_messages(client):
    """Receive messages from the server."""
    while True:
        try:
            message = client.recv(4096)

            if not message:
                print("\nDisconnected from server.")
                break

            timestamp = datetime.now().strftime("%I:%M:%S %p")
            print(f"\n[{timestamp}] {message.decode('utf-8').rstrip()}")
            print("You: ", end="", flush=True)

        except OSError:
            break


def start_client():
    """Connect to the chat server and send messages."""
    username = input("Enter your username: ").strip()

    if not username or "\n" in username:
        print("Please enter a valid username.")
        return

    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect((HOST, PORT))
        client.sendall((username + "\n").encode("utf-8"))

        print(f"\nConnected to chat server at {HOST}:{PORT}")
        print("Type your messages below.")
        print("Type /quit to leave the chat.\n")

        receive_thread = threading.Thread(
            target=receive_messages,
            args=(client,),
            daemon=True
        )
        receive_thread.start()

        while True:
            message = input("You: ")

            if message.lower() == "/quit":
                break

            if message.strip():
                client.sendall((message + "\n").encode("utf-8"))

    except ConnectionRefusedError:
        print("Could not connect. Make sure the server is running.")

    except OSError as error:
        print(f"Network error: {error}")

    finally:
        client.close()
        print("Chat client closed.")


if __name__ == "__main__":
    start_client()
