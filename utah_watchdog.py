import os
import time
import json
import serial
import serial.tools.list_ports
import logging
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# --- CONFIGURATION (UTAH-1 NAMESPACE) ---
PROJECT_DIR = "./projects"
BAUD_RATE = 115200

# Try to import Utah-specific enhancements if available
try:
    from host.utah_flux.compiler import compile_flux_document
except ImportError:
    compile_flux_document = None

class HardwareGateway:
    """Manages the physical serial connection to the M5Stack."""
    def __init__(self):
        self.serial_link = None
        self.auto_connect()

    def auto_connect(self):
        """Scans all USB ports and auto-connects to the M5Stack."""
        print("\n[UTAH-WATCHDOG] Scanning physical layer for M5Stack devices...")
        ports = serial.tools.list_ports.comports()

        # Look for M5Stack or generic ESP32/USB Serial devices
        available_ports = [p.device for p in ports if any(marker in p.description for marker in ["USB", "Serial", "M5Stack", "ESP32"])]

        if not available_ports:
            print("[!] CRITICAL FLUX: No devices found. Please plug in the M5Stack.")
            return False

        # Auto-populate and connect to the first available device
        target_port = available_ports[0]
        print(f"[UTAH-WATCHDOG] Device identified on {target_port}. Establishing link...")

        try:
            self.serial_link = serial.Serial(target_port, BAUD_RATE, timeout=1)
            time.sleep(1.5) # Allow ESP32 to clear its bootloader state
            print(f"[UTAH-WATCHDOG] Link established. Awaiting Intents.")
            return True
        except Exception as e:
            print(f"[!] Link failed: {e}")
            return False

    def transmit_intent(self, filepath):
        """Reads a .flux JSON file and streams it to the hardware."""
        if not self.serial_link or not self.serial_link.is_open:
            if not self.auto_connect():
                return

        try:
            with open(filepath, 'r', encoding='utf-8') as file:
                # Read the file and ensure it's valid JSON
                intent_data = json.load(file)

                # Apply Utah Compiler if it's a flux document that needs resolution
                if compile_flux_document and (filepath.endswith('.flux') or "bricks" in intent_data):
                    result = compile_flux_document(intent_data)
                    if result.get("ok"):
                        intent_data = result.get("intent")
                    else:
                        print(f"[!] Topology Error: {result.get('errors')}")
                        return

                # Convert back to a compact string
                payload = json.dumps(intent_data)

                # Transmit over the wire
                self.serial_link.write(payload.encode('utf-8'))
                self.serial_link.flush()
                print(f"[UTAH-WATCHDOG] Streamed {os.path.basename(filepath)} to hardware.")

                # Wait for hardware handshake
                response = self.serial_link.readline().decode('utf-8').strip()
                if "resolved" in response:
                    print("[UTAH-WATCHDOG] Hardware confirmed: Intent Resolved.")
                elif "ack" in response:
                    print("[UTAH-WATCHDOG] Hardware confirmed: Substrate Acknowledged.")

        except json.JSONDecodeError:
            print(f"[!] Syntax Fracture: {os.path.basename(filepath)} contains invalid JSON.")
        except Exception as e:
            print(f"[!] Transmission Error: {e}")

class FluxObserver(FileSystemEventHandler):
    """Watches the directory for new or modified .flux files."""
    def __init__(self, gateway):
        self.gateway = gateway
        self.last_triggered = 0

    def on_modified(self, event):
        self._trigger(event)

    def on_created(self, event):
        self._trigger(event)

    def _trigger(self, event):
        # Debounce the file-save events (prevent double-firing)
        current_time = time.time()
        if not event.is_directory and (event.src_path.endswith('.flux') or event.src_path.endswith('.json')):
            if current_time - self.last_triggered > 0.5:
                self.last_triggered = current_time
                print(f"\n[UTAH-WATCHDOG] Change detected in {os.path.basename(event.src_path)}.")
                self.gateway.transmit_intent(event.src_path)

if __name__ == "__main__":
    print("===================================================")
    print("   UTAH-OS: SOVEREIGN AGENTIC AUTO-DEPLOYER v1.0   ")
    print("===================================================")

    # Create projects folder if it doesn't exist
    if not os.path.exists(PROJECT_DIR):
        os.makedirs(PROJECT_DIR)
        print(f"[UTAH-WATCHDOG] Created monitoring directory: {PROJECT_DIR}")

    gateway = HardwareGateway()
    event_handler = FluxObserver(gateway)

    observer = Observer()
    observer.schedule(event_handler, PROJECT_DIR, recursive=False)
    observer.start()

    print(f"[UTAH-WATCHDOG] Monitoring '{PROJECT_DIR}' for .flux file changes...")

    try:
        while True:
            time.sleep(1) # Keep the main thread alive without burning CPU
    except KeyboardInterrupt:
        print("\n[UTAH-WATCHDOG] Terminating monitor.")
        observer.stop()
    observer.join()

    if gateway.serial_link:
        gateway.serial_link.close()
