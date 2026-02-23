# SusGrip ↔ UR Bridge (Dev)

## Project Folder
cd susgrip_project

## Run server
python scripts/demo_mock_ur_bridge.py

## Send commands (examples)
python -c "import socket; s=socket.socket(); s.connect(('127.0.0.1',5000)); s.sendall(b'STATUS\n'); print(s.recv(1024).decode()); s.close()"
python -c "import socket; s=socket.socket(); s.connect(('127.0.0.1',5000)); s.sendall(b'OPEN\n'); print(s.recv(1024).decode()); s.close()"
python -c "import socket; s=socket.socket(); s.connect(('127.0.0.1',5000)); s.sendall(b'CLOSE\n'); print(s.recv(1024).decode()); s.close()"