import socket

backlog = 5
data_payload = 2048

class Server():
    def __init__(self, host: str, port: int) -> None:
        self.host = host
        self.port = port
        self.socket = None

    def start_server(self):
        print(f"Starting...")
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Socket options to resuse addres
        self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        # Binding
        server_addres = (self.host, self.port)
        self.socket.bind(server_addres)
        self.socket.listen(backlog)
        print(f"Server Started at: {self.host}:{self.port}")
        while True:
            print("Waiting to receive message from client")
            client, address = self.socket.accept()
            data = client.recv(data_payload)
            if data:
                print("Data: %s", data)
                client.send(data)
                print("Sent %s bytes back to %s" %(data, address))
            client.close()
