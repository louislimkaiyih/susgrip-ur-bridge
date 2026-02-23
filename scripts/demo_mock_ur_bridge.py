# scripts/demo_mock_ur_bridge.py

import sys
import os

# Allow importing from src/
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "src"))

from susgrip.mock import MockSusGrip
from ur_bridge.server import URSocketServer

def main():
    gripper = MockSusGrip()
    gripper.connect()
    gripper.activate()

    server = URSocketServer(host="0.0.0.0", port=5000, gripper=gripper)
    server.start()

if __name__ == "__main__":
    main()