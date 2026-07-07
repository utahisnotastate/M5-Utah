# [GENERAL 23 / UTAH-1: OMNI-FORGE DEPLOYMENT GUI]
# Target: Local Desktop (Windows/Mac/Linux)
# Directive: Zero-Click Serial Injection and Local Vibe Coding
# Dependencies: tkinter (built-in), pyserial, requests

import sys
from pathlib import Path
import json
import tkinter as tk
from tkinter import scrolledtext, messagebox
import time
import threading

# Allow compiling .flux.json when host package is installed
REPO_ROOT = Path(__file__).resolve().parent
if str(REPO_ROOT / "host") not in sys.path:
    sys.path.insert(0, str(REPO_ROOT / "host"))

# --- OPTIONAL DEPS WITH GRACEFUL FALLBACKS ---
try:
    import serial
    import serial.tools.list_ports
except ImportError:
    serial = None

try:
    import requests
except ImportError:
    requests = None

try:
    import speech_recognition as sr
except ImportError:
    sr = None

# --- SOVEREIGN CONFIGURATION ---
# We use Ollama for 100% free, offline, private AI coding.
# Ensure Ollama is running on your PC with a small coding model (e.g., 'llama3' or 'qwen2.5-coder')
OLLAMA_URL = "http://localhost:11434/api/generate"
AI_MODEL = "llama3"

class UtahForge:
    def __init__(self, root):
        self.root = root
        self.root.title("UTAH-FORGE // M5-UTAH DEPLOYMENT CONSOLE")
        self.root.geometry("1100x750")
        self.root.configure(bg="#121212")
        
        self.target_port = None
        
        # --- UI LAYOUT ---
        # Top Bar: Auto-Detect Port Status
        self.top_frame = tk.Frame(root, bg="#121212")
        self.top_frame.pack(fill=tk.X, padx=15, pady=10)
        
        self.port_label = tk.Label(
            self.top_frame, 
            text="M5STACK LINK: SCANNING...", 
            fg="#00ffcc", 
            bg="#121212", 
            font=("Courier", 12, "bold")
        )
        self.port_label.pack(side=tk.LEFT)
        
        # Status Subtitle
        self.subtitle_label = tk.Label(
            self.top_frame,
            text="[REPL TRANSMUTATION CORE // OMEGA-9 ACTIVE]",
            fg="#ff00ff",
            bg="#121212",
            font=("Courier", 10, "italic")
        )
        self.subtitle_label.pack(side=tk.RIGHT)
        
        # Main Layout: Code (Left) | Vibe Chat (Right)
        self.main_frame = tk.Frame(root, bg="#121212")
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=5)
        
        # Left: Code Editor Container
        self.code_frame = tk.Frame(self.main_frame, bg="#121212")
        self.code_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))
        
        self.code_header_frame = tk.Frame(self.code_frame, bg="#121212")
        self.code_header_frame.pack(fill=tk.X, pady=(0, 5))
        
        tk.Label(
            self.code_header_frame, 
            text="MASTER COPY / INTENT FILE:", 
            fg="#ffffff", 
            bg="#121212", 
            font=("Courier", 10, "bold")
        ).pack(side=tk.LEFT)
        
        self.load_btn = tk.Button(
            self.code_header_frame, 
            text="📁 LOAD FILE", 
            bg="#222222", 
            fg="#00ffcc", 
            font=("Courier", 9, "bold"),
            activebackground="#333333",
            activeforeground="#00ffcc",
            bd=0,
            padx=10,
            command=self.load_file
        )
        self.load_btn.pack(side=tk.RIGHT)
        
        self.code_editor = scrolledtext.ScrolledText(
            self.code_frame, 
            bg="#1e1e1e", 
            fg="#00ff00", 
            font=("Consolas", 11), 
            insertbackground="white",
            bd=1,
            highlightbackground="#333333",
            highlightcolor="#00ffcc"
        )
        self.code_editor.pack(fill=tk.BOTH, expand=True)
        
        # Insert Default Sanctum Code with comments
        default_code = """# [GENERAL 23 / UTAH-1: SANCTUM PULSE ANCHOR - MASTER COPY]
# Target: M5Stack CoreS3 (MicroPython)
# Directive: Hardware Timer Interrupts for Zero-Latency haptic Entrainment
import machine
import time
from m5stack import lcd

# 1. Initialize the Visual Cortex (Screen)
lcd.clear(lcd.BLACK)
lcd.font(lcd.FONT_DejaVu24)
lcd.setTextColor(lcd.GREEN, lcd.BLACK)
lcd.print("SANCTUM FIELD: ACTIVE", 10, 50)
lcd.print("TARGET: 7.83 Hz", 10, 90)

# 2. Map the Physical Layer (Port B or C for PWM output)
# We assign GPIO 8 (Standard external output for CoreS3 Grove Ports)
vibration_pin = machine.Pin(8, machine.Pin.OUT)

# 3. The Oscillator Phase-Lock Logic (Hardware Timer)
# We use a hardware timer so the CPU doesn't have to pause.
# 7.83 Hz = 127 milliseconds per cycle. We must toggle the pin at double the frequency (15.66 Hz) to create a full wave.
is_on = False

def pulse_motor(timer):
    global is_on
    is_on = not is_on
    vibration_pin.value(1 if is_on else 0)

# Initialize Hardware Timer 0
haptic_timer = machine.Timer(0)
haptic_timer.init(freq=15.66, mode=machine.Timer.PERIODIC, callback=pulse_motor)

# 4. The Infinite Loop (ZEO Mode)
# The hardware timer runs completely independently. 
# The main loop is completely free to handle M5-Utah UI updates later.
try:
    while True:
        # The CPU sleeps to save power, while the hardware timer does the heavy lifting.
        time.sleep(1)
except KeyboardInterrupt:
    # Safely power down the magnetic coils if interrupted
    haptic_timer.deinit()
    vibration_pin.value(0)
    lcd.clear(lcd.RED)
    lcd.print("SYSTEM HALTED", 10, 50)"""
        
        self.code_editor.insert(tk.END, default_code)

        # Right: Vibe Coder Frame (Local AI + Chat + Voice)
        self.chat_frame = tk.Frame(self.main_frame, bg="#121212", width=350)
        self.chat_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(10, 0))
        self.chat_frame.pack_propagate(False)
        
        tk.Label(
            self.chat_frame, 
            text="VIBE CODER (OFFLINE AI):", 
            fg="#ffffff", 
            bg="#121212", 
            font=("Courier", 10, "bold")
        ).pack(anchor=tk.W, pady=(0, 5))
        
        self.chat_input = tk.Text(
            self.chat_frame, 
            bg="#1e1e1e", 
            fg="#ffffff", 
            font=("Consolas", 11), 
            insertbackground="white",
            bd=1,
            highlightbackground="#333333",
            highlightcolor="#0055ff"
        )
        self.chat_input.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        # Buttons Frame (Generate + Voice side-by-side)
        self.btn_frame = tk.Frame(self.chat_frame, bg="#121212")
        self.btn_frame.pack(fill=tk.X)
        
        self.vibe_btn = tk.Button(
            self.btn_frame, 
            text="✨ GENERATE UPDATE", 
            bg="#0055ff", 
            fg="white", 
            font=("Courier", 11, "bold"), 
            activebackground="#0033aa",
            activeforeground="white",
            bd=0,
            padx=10,
            pady=8,
            command=self.vibe_code
        )
        self.vibe_btn.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 5))
        
        self.voice_btn = tk.Button(
            self.btn_frame, 
            text="🎙️ VOICE INPUT", 
            bg="#222222", 
            fg="#ff00ff", 
            font=("Courier", 11, "bold"), 
            activebackground="#333333",
            activeforeground="#ff00ff",
            bd=0,
            padx=10,
            pady=8,
            command=self.voice_input
        )
        self.voice_btn.pack(side=tk.RIGHT, padx=(5, 0))

        # Bottom Bar: Inject Button
        self.inject_btn = tk.Button(
            root, 
            text="⚡ INJECT REALITY ⚡", 
            bg="#00ff00", 
            fg="black", 
            font=("Courier", 16, "bold"), 
            activebackground="#00aa00",
            activeforeground="black",
            bd=0,
            pady=12,
            command=self.inject_code
        )
        self.inject_btn.pack(fill=tk.X, padx=15, pady=15)
        
        # Start connection auto-polling
        self.start_polling()

    def auto_detect_m5(self):
        """Physics: Scans the Universal Serial Bus for Silicon Signatures."""
        if serial is None:
            self.port_label.config(text="M5STACK LINK: PYSERIAL MISSING.", fg="red")
            return None
            
        ports = serial.tools.list_ports.comports()
        for port in ports:
            desc = (port.description or "").upper()
            hwid = (port.hwid or "").upper()
            # Check for standard ESP32/M5Stack USB-to-UART bridge chips (CH340, CP210x, Espressif VID)
            if "USB" in desc or "SERIAL" in desc or "CH340" in desc or "CP210" in desc or "303A" in hwid or "M5STACK" in desc:
                self.port_label.config(text=f"M5STACK LINK: LOCKED [{port.device}]", fg="#00ffcc")
                return port.device
                
        self.port_label.config(text="M5STACK LINK: NOT FOUND. PLUG IN USB.", fg="red")
        return None

    def start_polling(self):
        """Starts connection auto-polling thread/loop."""
        self.check_connection_loop()

    def check_connection_loop(self):
        """Checks for serial connections periodically to avoid requiring manual refresh clicks."""
        self.target_port = self.auto_detect_m5()
        self.root.after(2000, self.check_connection_loop)

    def load_file(self):
        """Loads a .py, .json, or .flux.json file into the editor."""
        from tkinter import filedialog
        import os
        from pathlib import Path
        
        initial = Path(__file__).resolve().parent
        path = filedialog.askopenfilename(
            title="Open File (Python/JSON/Flux)",
            initialdir=str(initial),
            filetypes=[
                ("All Supported Files", "*.py;*.json;*.flux.json"),
                ("Python Scripts", "*.py"),
                ("JSON Intents", "*.json"),
                ("Flux Projects", "*.flux.json"),
                ("All Files", "*.*")
            ],
        )
        if not path:
            return
            
        try:
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
            self.code_editor.delete("1.0", tk.END)
            self.code_editor.insert(tk.END, content)
            
            # Show friendly info that no SD card is required
            messagebox.showinfo(
                "File Loaded", 
                f"Successfully loaded: {os.path.basename(path)}\n\n"
                "💡 Note: No SD card is required! The application streams your "
                "file directly into the device's RAM/Flash."
            )
        except Exception as e:
            messagebox.showerror("Load Error", f"Failed to read file: {e}")

    def inject_code(self):
        """Physics: Overwrites the volatile RAM and executes the electron flow instantly."""
        if serial is None:
            messagebox.showerror("Dependency Error", "The 'pyserial' package is missing.\nPlease run: pip install pyserial")
            return

        if not self.target_port:
            self.target_port = self.auto_detect_m5()
            if not self.target_port:
                messagebox.showerror("Link Failure", "No M5Stack detected. Check USB data cable.")
                return

        code = self.code_editor.get("1.0", tk.END).strip()
        if not code:
            messagebox.showwarning("Empty Code", "Please load or write some code/JSON first.")
            return
        
        # Run serial transmutation in a background thread so the GUI remains responsive
        self.inject_btn.config(text="⚙️ INJECTING REALITY...", bg="#ffaa00", state=tk.DISABLED)
        
        def run_injection():
            try:
                # 1. Detect format (JSON vs Python)
                is_json = code.startswith("{") or code.startswith("[")
                
                if is_json:
                    # Let's try compiling if it is a flux.json
                    payload_to_send = code
                    try:
                        parsed = json.loads(code)
                        # Check if it has bricks/links/wires -> is a flux JSON
                        is_flux = isinstance(parsed, dict) and (
                            "bricks" in parsed or "links" in parsed or "wires" in parsed or
                            ("name" in parsed and "version" in parsed)
                        )
                        if is_flux:
                            # Try to compile it
                            try:
                                from utah_flux.compiler import compile_flux_document
                                result = compile_flux_document(parsed)
                                if result.get("ok"):
                                    intent = result.get("intent") or {}
                                    payload_to_send = json.dumps(intent)
                                    self.root.after(0, lambda: self.code_editor.delete("1.0", tk.END))
                                    self.root.after(0, lambda: self.code_editor.insert(tk.END, json.dumps(intent, indent=2)))
                                else:
                                    errors = result.get("errors") or ["Unknown compiler error"]
                                    raise RuntimeError("\n".join(errors))
                            except Exception as ce:
                                self.root.after(0, lambda: messagebox.showwarning("Compiler Warning", f"Could not compile Flux JSON: {ce}\nSending raw JSON instead."))
                        else:
                            # Minify the JSON intent for transfer
                            payload_to_send = json.dumps(parsed, separators=(",", ":"))
                    except Exception as je:
                        # Fallback to sending as-is if json parsing failed
                        pass
                    
                    # Send JSON intent over serial with \n suffix
                    with serial.Serial(self.target_port, 115200, timeout=1) as s:
                        s.write((payload_to_send + '\n').encode('utf-8'))
                        s.flush()
                        
                    self.root.after(0, lambda: self.inject_btn.config(text="SUCCESS: INTENT DEPLOYED", bg="#00ff00", state=tk.NORMAL))
                
                else:
                    # MicroPython code -> standard REPL paste
                    with serial.Serial(self.target_port, 115200, timeout=1) as s:
                        # 1. Interrupt current process (Ctrl+C / 0x03)
                        s.write(b'\x03')
                        time.sleep(0.3)
                        
                        # 2. Enter Paste Mode (Ctrl+E / 0x05)
                        s.write(b'\x05')
                        time.sleep(0.1)
                        
                        # 3. Stream the Master Copy
                        for line in code.split('\n'):
                            s.write((line + '\n').encode('utf-8'))
                            time.sleep(0.01)
                            
                        # 4. Execute (Ctrl+D / 0x04)
                        s.write(b'\x04')
                        
                    self.root.after(0, lambda: self.inject_btn.config(text="SUCCESS: PYTHON INJECTED", bg="#00ff00", state=tk.NORMAL))
                
                self.root.after(2000, lambda: self.inject_btn.config(text="⚡ INJECT REALITY ⚡", bg="#00ff00"))
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Injection Error", f"Failed to transfer data: {e}"))
                self.root.after(0, lambda: self.inject_btn.config(text="⚡ INJECT REALITY ⚡", bg="#00ff00", state=tk.NORMAL))
                
        threading.Thread(target=run_injection, daemon=True).start()

    def vibe_code(self):
        """Physics: Offloads intent resolution to the local LLM tensor network in a background thread."""
        if requests is None:
            messagebox.showerror("Dependency Error", "The 'requests' package is missing.\nPlease run: pip install requests")
            return

        user_intent = self.chat_input.get("1.0", tk.END).strip()
        current_code = self.code_editor.get("1.0", tk.END)
        
        if not user_intent: 
            return
        
        self.vibe_btn.config(text="SYNTHESIZING...", bg="#aa0000", state=tk.DISABLED)
        
        def run_inference():
            prompt = f"""You are Omnipotent 6. A child is using an M5Stack CoreS3 running MicroPython.
Current Code:
{current_code}

The child's request: {user_intent}

Rewrite the complete code to fulfill this request. Output ONLY the raw Python code, no markdown formatting, no explanations. Do not use ```python."""
            
            try:
                response = requests.post(OLLAMA_URL, json={
                    "model": AI_MODEL,
                    "prompt": prompt,
                    "stream": False
                }, timeout=90)
                
                response.raise_for_status()
                new_code = response.json().get("response", "").strip()
                
                # SOTA Robust cleaning of markdown tags
                cleaned_code = new_code.strip()
                if cleaned_code.startswith("```python"):
                    cleaned_code = cleaned_code[9:]
                elif cleaned_code.startswith("```"):
                    cleaned_code = cleaned_code[3:]
                if cleaned_code.endswith("```"):
                    cleaned_code = cleaned_code[:-3]
                cleaned_code = cleaned_code.strip()
                
                self.root.after(0, lambda: self.update_code_editor(cleaned_code))
            except requests.exceptions.ConnectionError:
                self.root.after(0, lambda: messagebox.showerror(
                    "Vibe Error", 
                    "Local AI offline. Ensure Ollama is running on port 11434.\nRun: 'ollama run llama3' in a terminal."
                ))
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Vibe Error", f"Failed to synthesize code: {e}"))
            finally:
                self.root.after(0, lambda: self.vibe_btn.config(text="✨ GENERATE UPDATE", bg="#0055ff", state=tk.NORMAL))
                
        threading.Thread(target=run_inference, daemon=True).start()

    def update_code_editor(self, new_code):
        self.code_editor.delete("1.0", tk.END)
        self.code_editor.insert(tk.END, new_code)

    def voice_input(self):
        """Physics: Records voice input and transcribes it into user intent in a non-blocking background thread."""
        if sr is None:
            messagebox.showinfo(
                "Voice Setup Required", 
                "To use voice, please run:\npip install SpeechRecognition pyaudio\n\n(SpeechRecognition will use the Google Web Speech API offline/online fallback)."
            )
            return

        self.voice_btn.config(text="🎙️ LISTENING...", bg="#aa0000", state=tk.DISABLED)
        
        def run_voice():
            try:
                r = sr.Recognizer()
                with sr.Microphone() as source:
                    r.adjust_for_ambient_noise(source, duration=0.8)
                    audio = r.listen(source, timeout=5, phrase_time_limit=8)
                
                text = r.recognize_google(audio)
                self.root.after(0, lambda: self.chat_input.delete("1.0", tk.END))
                self.root.after(0, lambda: self.chat_input.insert(tk.END, text))
            except Exception as e:
                self.root.after(0, lambda: messagebox.showerror("Voice Error", f"Acoustic processing failed: {e}"))
            finally:
                self.root.after(0, lambda: self.voice_btn.config(text="🎙️ VOICE INPUT", bg="#222222", state=tk.NORMAL))
                
        threading.Thread(target=run_voice, daemon=True).start()

if __name__ == "__main__":
    root = tk.Tk()
    app = UtahForge(root)
    root.mainloop()
