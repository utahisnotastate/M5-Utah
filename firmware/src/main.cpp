#include <Arduino.h>
#include <M5Unified.h>

// ---------------------------------------------------------------------------
// CoreS3 + Port B DC motor pulse device.
//
// What this actually does: toggles the Port B driver pin on/off at 7.83 Hz,
// 50% duty (7.83 Hz is the commonly cited fundamental Schumann resonance
// frequency of the Earth-ionosphere cavity). Physically that makes the
// motor buzz/vibrate at that rate and produces some incidental electrical
// noise from the switching edges.
//
// What this does NOT do: "broadcast" or recreate the actual Schumann
// resonance (a planetary-scale ionospheric phenomenon), or have any
// demonstrated biological/health effect. There is no mainstream scientific
// evidence for that. Treat this as a rhythmic haptic/audible pacing
// novelty, not a medical or "field" device.
// ---------------------------------------------------------------------------

static const int MOTOR_PIN = 8;             // Port B pin 1 (G8) on CoreS3
static const int MOTOR_PIN2 = 9;            // Port B pin 2 (G9) - held low; wire here too if your driver needs a DIR/second input
static const double PULSE_HZ = 7.83;
static const uint32_t HALF_PERIOD_US =
    (uint32_t)((1000000.0 / PULSE_HZ) / 2.0);  // ~63857 us

bool motorOn = false;
bool running = true;
uint32_t lastToggle = 0;
uint32_t pulseCount = 0;
uint32_t lastTelemetry = 0;

void applyMotorState(bool on) {
    motorOn = on;
    digitalWrite(MOTOR_PIN, on ? HIGH : LOW);
}

void drawStatus() {
    M5.Lcd.fillScreen(TFT_BLACK);
    M5.Lcd.setCursor(0, 0);
    M5.Lcd.setTextSize(2);
    M5.Lcd.println(running ? "MOTOR PULSE: ON" : "MOTOR PULSE: OFF");
    M5.Lcd.printf("%.2f Hz square wave\n", PULSE_HZ);
    M5.Lcd.println("Driving Port B (G8)");
    M5.Lcd.println();
    M5.Lcd.setTextSize(1);
    M5.Lcd.println("Tap screen, or send");
    M5.Lcd.println("START / STOP over USB");
    M5.Lcd.println("serial, to toggle.");
    M5.Lcd.println();
    M5.Lcd.println("Rhythmic pulse device.");
    M5.Lcd.println("No health/field claims.");
}

void setup() {
    auto cfg = M5.config();
    M5.begin(cfg);

    pinMode(MOTOR_PIN, OUTPUT);
    pinMode(MOTOR_PIN2, OUTPUT);
    digitalWrite(MOTOR_PIN, LOW);
    digitalWrite(MOTOR_PIN2, LOW);

    Serial.begin(115200);
    drawStatus();

    lastToggle = micros();
    lastTelemetry = millis();
    Serial.println("{\"status\":\"BOOT\",\"pin\":8,\"freq_hz\":7.83}");
}

void loop() {
    M5.update();

    // --- Serial control: type START or STOP + Enter in the PlatformIO monitor ---
    if (Serial.available() > 0) {
        String cmd = Serial.readStringUntil('\n');
        cmd.trim();
        cmd.toUpperCase();
        if (cmd == "STOP") {
            running = false;
            applyMotorState(false);
            drawStatus();
        } else if (cmd == "START") {
            running = true;
            lastToggle = micros();
            drawStatus();
        }
    }

    // --- Touch screen to toggle ---
    if (M5.Touch.getCount()) {
        auto t = M5.Touch.getDetail(0);
        if (t.wasPressed()) {
            running = !running;
            if (!running) {
                applyMotorState(false);
            } else {
                lastToggle = micros();
            }
            drawStatus();
        }
    }

    // --- Non-blocking 7.83 Hz square wave ---
    if (running) {
        uint32_t now = micros();
        if (now - lastToggle >= HALF_PERIOD_US) {
            lastToggle = now;
            applyMotorState(!motorOn);
            if (motorOn) pulseCount++;
        }
    }

    // --- 1 Hz JSON telemetry over USB serial ---
    uint32_t nowMs = millis();
    if (nowMs - lastTelemetry >= 1000) {
        lastTelemetry = nowMs;
        Serial.printf(
            "{\"status\":\"%s\",\"freq_hz\":7.83,\"pulses\":%lu,\"uptime_s\":%lu}\n",
            running ? "PULSING" : "STOPPED", (unsigned long)pulseCount,
            (unsigned long)(nowMs / 1000));
    }
}
