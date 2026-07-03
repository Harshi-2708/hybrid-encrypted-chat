import socket
import threading

HOST = 'localhost'
PORT = 5555

clients = []

def handle_client(conn, addr):
    print(f"[+] New connection: {addr}")
    while True:
        try:
            data = conn.recv(4096)
            if not data:
                break
            # Broadcast encrypted message to all other clients
            broadcast(data, conn)
        except:
            break
    conn.close()
    clients.remove(conn)
    print(f"[-] Connection closed: {addr}")

def broadcast(message, sender_conn):
    for client in clients:
        if client != sender_conn:
            try:
                client.send(message)
            except:
                client.close()
                clients.remove(client)

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()
    print(f"[+] Server running on {HOST}:{PORT}")
    while True:
        conn, addr = server.accept()
        clients.append(conn)
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    start_server()
