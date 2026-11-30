import serial
import serial.tools.list_ports
import csv
import time
import threading
import os
from datetime import datetime

# =========================
# SETTINGS
# =========================
BAUD_RATE = 115200
CSV_FILE = "glove_dataset.csv"
NUM_SENSORS = 10

# =========================
# FIND SERIAL PORT
# =========================
ports = list(serial.tools.list_ports.comports())

print("\nAvailable ports:")
for p in ports:
    print(f"{p.device} - {p.description}")

PORT = input("\nEnter Pico port (example COM3): ").strip()

# =========================
# CONNECT TO PICO
# =========================
ser = serial.Serial(PORT, BAUD_RATE, timeout=0.2)
time.sleep(2)
ser.reset_input_buffer()

print(f"\nConnected to {PORT}")

# =========================
# CSV FILE
# =========================
file_exists = os.path.exists(CSV_FILE)

csv_file = open(CSV_FILE, "a", newline="", encoding="utf-8")
writer = csv.writer(csv_file)

if not file_exists or os.path.getsize(CSV_FILE) == 0:
    writer.writerow([
        "Word",
        "Trial",
        "Sample",
        "Timestamp",
        "Elapsed_s",
        "C0", "C1", "C2", "C3", "C4",
        "C5", "C6", "C7", "C8", "C9"
    ])
    csv_file.flush()

# =========================
# SHARED VARIABLES
# =========================
recording = False
current_word = ""
current_trial = 0
sample_count = 0
trial_start_time = 0.0

lock = threading.Lock()
stop_reader = False

# =========================
# READ DATA IN BACKGROUND
# =========================
def serial_reader():
    global sample_count

    while not stop_reader:
        try:
            line = ser.readline().decode("utf-8", errors="ignore").strip()

            if not line:
                continue

            values = line.split(",")

            if len(values) != NUM_SENSORS:
                continue

            try:
                readings = [int(v) for v in values]
            except ValueError:
                continue

            with lock:
                if recording:
                    sample_count += 1
                    elapsed = time.time() - trial_start_time

                    writer.writerow([
                        current_word,
                        current_trial,
                        sample_count,
                        datetime.now().isoformat(timespec="milliseconds"),
                        round(elapsed, 4),
                        *readings
                    ])
                    csv_file.flush()

        except Exception as e:
            print("Read error:", e)
            time.sleep(0.1)

# Start the reader thread
reader_thread = threading.Thread(target=serial_reader, daemon=True)
reader_thread.start()

# =========================
# TRIAL CONTROL
# =========================
print("\n=== GLOVE DATA COLLECTION ===")
print("Type EXIT to close the program.")

try:
    while True:
        word = input("\nSign / Word name: ").strip()

        if word.upper() == "EXIT":
            break

        if not word:
            continue

        trial_text = input("Trial number: ").strip()

        if not trial_text.isdigit() or int(trial_text) < 1:
            print("Trial number must be a positive number.")
            continue

        trial_number = int(trial_text)

        input("Prepare your hand. Press ENTER to START...")

        with lock:
            current_word = word
            current_trial = trial_number
            sample_count = 0
            trial_start_time = time.time()
            recording = True

        print(f"\n*** RECORDING {word} - TRIAL {trial_number} ***")
        print("Perform the sign now!")
        input("Press ENTER to STOP...")

        with lock:
            recording = False
            total_samples = sample_count

        print(f"Trial finished! Samples saved: {total_samples}")

except KeyboardInterrupt:
    print("\nProgram interrupted.")

finally:
    with lock:
        recording = False
        stop_reader = True

    reader_thread.join(timeout=1)

    csv_file.close()
    ser.close()

    print("\nSerial connection closed.")
    print("Dataset saved to:", CSV_FILE)