# Python Multi-Client TCP Chat Application

## Project Overview

This project is a multi-client chat application developed using Python. It uses TCP sockets to allow multiple users to communicate through a centralized server.

## Features

- TCP client-server communication.
- Multiple clients can connect simultaneously.
- Users can join with a username.
- Messages are broadcast to all connected clients.
- Users can leave the chat by typing `/quit`.
- Multithreading allows the server to handle multiple clients concurrently.

## Technologies Used

- Python 3
- Socket programming
- TCP protocol
- Threading
- Visual Studio Code
- Git and GitHub

## Network Configuration

| Component | Configuration |
|---|---|
| Protocol | TCP |
| IP Address | 127.0.0.1 |
| Port | 5000 |
| Server | Python server |
| Clients | Multiple Python clients |
| Architecture | Client-server |

## How to Run

### 1. Start the server

```bash
py server.py
```

### 2. Start a client

Open another terminal and run:

```bash
py client.py
```

### 3. Connect additional clients

Open additional terminals and run `py client.py` again. Enter a different username for each client.

### 4. Leave the chat

Type `/quit` to disconnect a client.

## Testing

The application was tested with two simultaneous clients:

- Alan
- Maria

Both clients successfully connected to the server and exchanged messages.

## Project Purpose

The purpose of this project is to demonstrate TCP communication, socket programming, client-server architecture, and concurrent connections using Python.
