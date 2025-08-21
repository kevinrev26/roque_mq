from .network.server import Server
from .utils.config import settings

web_socket_server = Server(settings['host'], int(settings['port']))

def main():
    print("Hello from broker")
    web_socket_server.start_server()

if __name__ == "__main__":
    main()