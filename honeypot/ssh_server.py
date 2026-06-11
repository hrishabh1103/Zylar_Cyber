import socket
import paramiko
import threading
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from logs.logger import receive_event
from config.settings import HONEYPOT_PORT

# Generate once when starting
print("Generating RSA key for Honeypot (this may take a moment)...")
host_key = paramiko.RSAKey.generate(2048)

class SSHServer(paramiko.ServerInterface):
    def __init__(self, client_ip):
        self.client_ip = client_ip
        self.event = threading.Event()

    def get_allowed_auths(self, username):
        return "password"

    def check_auth_password(self, username, password):
        # If it's the correct password, log a success and tell Hydra it worked!
        if username == "admin" and password == "zylar2026":
            receive_event("ssh_auth_success", {
                "ip": self.client_ip,
                "username": username,
                "password": password
            })
            return paramiko.AUTH_SUCCESSFUL
            
        # Otherwise, always fail login and capture credentials
        receive_event("ssh_auth_attempt", {
            "ip": self.client_ip,
            "username": username,
            "password": password
        })
        return paramiko.AUTH_FAILED
        
    def check_channel_request(self, kind, chanid):
        return paramiko.OPEN_FAILED_ADMINISTRATIVELY_PROHIBITED

def handle_client(client_socket, addr):
    client_ip = addr[0]
    print(f"[Honeypot] Connection from {client_ip}")
    try:
        t = paramiko.Transport(client_socket)
        
        # Fix for Hydra compatibility: Paramiko crashes on diffie-hellman-group-exchange
        options = t.get_security_options()
        options.kex = tuple(k for k in options.kex if 'group-exchange' not in k)
        
        t.add_server_key(host_key)
        
        server = SSHServer(client_ip)
        try:
            t.start_server(server=server)
        except paramiko.SSHException:
            return

        # Wait for auth attempt
        chan = t.accept(10)
    except Exception as e:
        # Ignore normal disconnect errors
        pass
    finally:
        try:
            if 't' in locals():
                t.close()
        except:
            pass

def start_honeypot():
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        sock.bind(('0.0.0.0', HONEYPOT_PORT))
        sock.listen(100)
        print(f"KAUTILYAM SSH Honeypot listening on port {HONEYPOT_PORT}...")
        
        while True:
            client, addr = sock.accept()
            threading.Thread(target=handle_client, args=(client, addr), daemon=True).start()
    except Exception as e:
        print(f"Honeypot error: {e}")

if __name__ == "__main__":
    start_honeypot()
