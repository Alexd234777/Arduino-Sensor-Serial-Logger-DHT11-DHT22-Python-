import argparse
import csv
import os
import sys
import time


def parse_args():
    p = argparse.ArgumentParser(
        description="Log Arduino-style CSV sensor data to a CSV file (Serial mode or file mode)."
    )
    src = p.add_mutually_exclusive_group(required=True)
    src.add_argument(
        "--port",
        help="Serial port (e.g., COM3 on Windows; /dev/tty.usbmodem* on macOS; /dev/ttyACM0 on Linux)",
    )
    src.add_argument(
        "--input-file",
        help="Read lines from a text file (useful for simulation/sample data without hardware).",
    )
    p.add_argument("--baud", type=int, default=9600, help="Serial baud rate (default: 9600)")
    p.add_argument("--out", default="logs/sensor_log.csv", help="Output CSV path (default: logs/sensor_log.csv)")
    p.add_argument("--timeout", type=float, default=2.0, help="Serial read timeout seconds (default: 2.0)")
    return p.parse_args()


def iter_lines_from_file(path: str):
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                yield line


def iter_lines_from_serial(port: str, baud: int, timeout: float):
    try:
        import serial  # pyserial
    except ImportError:
        print("Missing dependency: pyserial\nInstall with: pip install pyserial")
        sys.exit(1)

    with serial.Serial(port, baud, timeout=timeout) as ser:
        # Opening the port often resets Arduino; give it time to reboot.
        time.sleep(2)
        while True:
            line = ser.readline().decode("utf-8", errors="replace").strip()
            if line:
                yield line


def normalize_parts(line: str):
    parts = [p.strip() for p in line.split(",")]
    if len(parts) != 3:
        return None
    return parts


def main():
    args = parse_args()

    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)

    if args.input_file:
        lines = iter_lines_from_file(args.input_file)
    else:
        lines = iter_lines_from_serial(args.port, args.baud, args.timeout)

    file_exists = os.path.exists(args.out)
    header_written = file_exists

    with open(args.out, "a", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)

        for line in lines:
            parts = normalize_parts(line)
            if not parts:
                # Ignore unexpected/noisy lines
                continue

            # Header detection
            if parts[0] == "timestamp_ms":
                if not header_written:
                    writer.writerow(parts)
                    header_written = True
                    f.flush()
                continue

            # If header never arrived, write a default one
            if not header_written:
                writer.writerow(["timestamp_ms", "temperature_c", "humidity_pct"])
                header_written = True

            writer.writerow(parts)
            f.flush()
            print("Logged:", parts)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped.")
