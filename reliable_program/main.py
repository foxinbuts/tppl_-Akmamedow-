import socket
import struct
from datetime import datetime
from threading import Thread
import time

class Request:
 
    def __init__(self, host, port):
        self.sock = socket.create_connection((host, port))

    def __call__(self):
        self.sock.sendall(b"isu_pt")
        print(self.sock.recv(1024))
        self.sock.sendall(b"get")
        packet = self.sock.recv(15)

        data = struct.unpack(">Qfh", packet[:-1])
        chksum = packet[-1]
        assert sum(packet[:-1]) % 256 == chksum, "Check sum invalid!"

        dt, temp, press = data
        dt = datetime.fromtimestamp(dt / 1000000)
        time.sleep(5)
        print(dt, temp, press)
        self.q.put()
        
host, port = "84.237.21.36", 5123

t = Thread(target=Request(host, port))
t.start()
t.join()

print("Done")



