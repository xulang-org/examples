#!/usr/bin/env python3
"""
Agent <-> ESP32 Phone Control Bridge (USB Serial & BLE HID)
Host-side Agent controller for physical phone automation.
Supports direct Wi-Fi AP control, BLE HID actions, and live telemetry HUD.
"""

import sys
import time
import argparse

try:
    import serial
except ImportError:
    sys.exit("Please install pyserial: pip install pyserial")

class Esp32AgentBridge:
    def __init__(self, port="/dev/cu.usbserial-2110", baudrate=115200, timeout=1.0):
        self.port = port
        self.baudrate = baudrate
        self.ser = serial.Serial()
        self.ser.port = port
        self.ser.baudrate = baudrate
        self.ser.dtr = False
        self.ser.rts = False
        self.ser.timeout = timeout
        self.ser.open()
        time.sleep(0.1)
        self.ser.dtr = False
        self.ser.rts = False

    def wait_ready(self, timeout_s: float = 10.0):
        """Wait for ESP32 initial render and event loop to start."""
        start = time.time()
        while time.time() - start < timeout_s:
            line = self.ser.readline().decode("utf-8", errors="replace").strip()
            if line:
                print(f"[ESP32] {line}")
                if "Event Loop running" in line or "Ready" in line:
                    return True
        return False

    def send_cmd(self, cmd: str, wait_s: float = 0.5):
        """Send single-character command and print responses."""
        self.ser.write(cmd.encode())
        time.sleep(wait_s)
        responses = []
        while self.ser.in_waiting:
            line = self.ser.readline().decode("utf-8", errors="replace").strip()
            if line:
                responses.append(line)
                print(f"[ESP32] {line}")
        return responses

    def scan_wifi(self):
        """Trigger 2.4GHz RF spectrum scan."""
        print(">>> [Agent] Scanning 2.4GHz Wi-Fi spectrum...")
        return self.send_cmd("s", wait_s=0.6)

    def connect_wifi(self, index: int):
        """Directly connect to AP index (0..3)."""
        if index < 0 or index > 3:
            print(f"[Error] AP index must be 0..3, got {index}")
            return []
        print(f">>> [Agent] Connecting ESP32 to Wi-Fi AP #{index}...")
        return self.send_cmd(str(index), wait_s=0.6)

    def tap(self, x: int = 180, y: int = 420):
        """Simulate mouse click at coordinate (x, y)."""
        print(f">>> [Agent] Tap at ({x}, {y})")
        return self.send_cmd("t", wait_s=0.3)

    def swipe(self, direction: str = "up"):
        """Simulate swipe up or down."""
        cmd = "u" if direction.lower() == "up" else "d"
        print(f">>> [Agent] Swipe {direction.upper()}")
        return self.send_cmd(cmd, wait_s=0.3)

    def press_home(self):
        """Trigger Home button shortcut (Cmd+H / AssistiveTouch)."""
        print(">>> [Agent] Press HOME button (Cmd+H)")
        return self.send_cmd("h", wait_s=0.3)

    def type_text(self, text: str = "Hello"):
        """Send keystrokes to active input field."""
        print(f">>> [Agent] Type text: '{text}'")
        return self.send_cmd("k", wait_s=0.3)

    def toggle_ble_pair(self):
        """Toggle BLE pairing mode."""
        print(">>> [Agent] Toggle BLE Pairing status")
        return self.send_cmd("p", wait_s=0.4)

    def get_status(self):
        """Query live hardware status."""
        print(">>> [Agent] Query Status")
        return self.send_cmd("q", wait_s=0.3)

    def interactive_shell(self):
        """Interactive control console for Agent commands."""
        print("\n" + "=" * 60)
        print(" XU WIRELESS AGENT CONTROLLER · INTERACTIVE CONSOLE")
        print(" Commands:")
        print("   s       : Scan 2.4GHz Wi-Fi APs")
        print("   0..3    : Direct connect to AP 0..3")
        print("   t       : Tap screen (180, 420)")
        print("   u / d   : Swipe UP / DOWN")
        print("   h       : Home Button (Cmd+H)")
        print("   k       : Type Text via BLE HID")
        print("   p       : Toggle BLE Pairing")
        print("   q       : Query live Status")
        print("   exit    : Quit console")
        print("=" * 60 + "\n")

        try:
            while True:
                user_in = input("agent> ").strip()
                if not user_in:
                    continue
                if user_in.lower() in ("exit", "quit"):
                    break
                elif user_in == "s":
                    self.scan_wifi()
                elif user_in in ("0", "1", "2", "3"):
                    self.connect_wifi(int(user_in))
                elif user_in == "t":
                    self.tap()
                elif user_in == "u":
                    self.swipe("up")
                elif user_in == "d":
                    self.swipe("down")
                elif user_in == "h":
                    self.press_home()
                elif user_in == "k":
                    self.type_text()
                elif user_in == "p":
                    self.toggle_ble_pair()
                elif user_in in ("q", "?"):
                    self.get_status()
                else:
                    print(f"Unknown command: {user_in}")
        except (KeyboardInterrupt, EOFError):
            print("\nExiting interactive console.")

    def close(self):
        self.ser.close()

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="ESP32 Wireless Agent Phone Control Bridge")
    parser.add_argument("--port", default="/dev/cu.usbserial-2110", help="Serial port")
    parser.add_argument("--scan", action="store_true", help="Scan nearby Wi-Fi APs")
    parser.add_argument("--connect", type=int, choices=[0, 1, 2, 3], help="Connect to AP index (0..3)")
    parser.add_argument("--tap", action="store_true", help="Simulate phone screen tap")
    parser.add_argument("--swipe", choices=["up", "down"], help="Simulate swipe")
    parser.add_argument("--home", action="store_true", help="Trigger phone HOME button")
    parser.add_argument("--type", help="Type text via BLE HID")
    parser.add_argument("--pair", action="store_true", help="Toggle BLE pairing state")
    parser.add_argument("--status", action="store_true", help="Query live status")
    parser.add_argument("--shell", action="store_true", help="Launch interactive Agent shell")
    args = parser.parse_args()

    bridge = Esp32AgentBridge(port=args.port)
    bridge.wait_ready(timeout_s=9.0)

    if args.scan:
        bridge.scan_wifi()
    elif args.connect is not None:
        bridge.connect_wifi(args.connect)
    elif args.tap:
        bridge.tap()
    elif args.swipe:
        bridge.swipe(args.swipe)
    elif args.home:
        bridge.press_home()
    elif args.type:
        bridge.type_text(args.type)
    elif args.pair:
        bridge.toggle_ble_pair()
    elif args.status:
        bridge.get_status()
    elif args.shell:
        bridge.interactive_shell()
    else:
        # Default: print status and launch shell
        bridge.get_status()
        bridge.interactive_shell()

    bridge.close()
