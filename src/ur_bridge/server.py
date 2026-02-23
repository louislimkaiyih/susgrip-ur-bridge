# src/ur_bridge/server.py

import socket


class URSocketServer:
    """
    A simple TCP server that receives commands like:
    OPEN
    CLOSE
    POS 35
    STATUS

    This matches what URScript can send over socket.
    """

    def __init__(self, host: str, port: int, gripper):
        self.host = host
        self.port = port
        self.gripper = gripper

    def start(self):
        print(f"Starting UR socket server on {self.host}:{self.port} ...")

        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.bind((self.host, self.port))
            s.listen(1)

            while True:
                print("Waiting for UR robot (or any client) to connect...")
                conn, addr = s.accept()

                with conn:
                    print("Connected by:", addr)

                    while True:
                        data = conn.recv(1024)
                        if not data:
                            print("Client disconnected.")
                            break

                        msg = data.decode("utf-8", errors="ignore").strip()
                        print("Received:", msg)

                        reply = self.handle_command(msg)
                        conn.sendall((reply + "\n").encode("utf-8"))

    def handle_command(self, msg: str) -> str:
        try:
            parts = msg.split()
            if len(parts) == 0:
                return "ERR empty command"

            cmd = parts[0].upper()

            if cmd == "OPEN":
                self.gripper.open()
                return "OK opened"

            if cmd == "CLOSE":
                self.gripper.close()
                return "OK closed"

            if cmd == "POS":
                if len(parts) != 2:
                    return "ERR usage: POS <mm>"

                mm = int(parts[1])

                # safety: clamp mm into a safe range
                MIN_MM = 0
                MAX_MM = 100  # temporary safe max; update when in office

                if mm < MIN_MM:
                    mm = MIN_MM
                if mm > MAX_MM:
                    mm = MAX_MM

                self.gripper.set_position_mm(mm)
                return f"OK moved to {mm}mm"

            if cmd == "STATUS":
                st = self.gripper.read_status()
                return f"OK {st}"

            return f"ERR unknown command: {cmd}"

        except Exception as e:
            return f"ERR {type(e).__name__}: {e}"
