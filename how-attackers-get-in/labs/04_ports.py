"""Lab 4: a TCP connect scan of your own machine. Only scan hosts you own."""
import socket, sys

def state(host, port):
    s = socket.socket()
    s.settimeout(0.5)
    try:
        s.connect((host, port))
        return "open"            # SYN, SYN-ACK, ACK: something is listening
    except ConnectionRefusedError:
        return "closed"          # RST: host is up, nothing is listening
    except (TimeoutError, OSError):
        return "filtered"        # silence: a firewall probably dropped it
    finally:
        s.close()

def main():
    # Start two demo services: one private, one exposed to the network.
    private, exposed = socket.socket(), socket.socket()
    private.bind(("127.0.0.1", 0)); private.listen()
    exposed.bind(("0.0.0.0", 0));   exposed.listen()
    lan = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    lan.connect(("192.0.2.1", 9))           # sends nothing, just picks a route
    me = lan.getsockname()[0]
    print(f"{'service':<24}{'via 127.0.0.1':<16}via LAN address")
    for name, s in (("bound to 127.0.0.1", private), ("bound to 0.0.0.0", exposed)):
        port = s.getsockname()[1]
        print(f"{name:<24}{state('127.0.0.1', port):<16}{state(me, port)}")

main()
