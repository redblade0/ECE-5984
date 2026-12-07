import serial
import argparse

def main():
    parser = argparse.ArgumentParser(description="Serial Port Logger")
    parser.add_argument("points", type=int, help="Input points (e.g. 100)")
    parser.add_argument("port", help="Serial port (e.g. COM3)")
    parser.add_argument("outfile", help="Output file")
    parser.add_argument("--baud", type=int, default=115200,
                        help="Baud rate (default: 115200)")
    args = parser.parse_args()

    try:
        ser = serial.Serial(
            port=args.port,
            baudrate=args.baud,
            timeout=1
        )

        print(f"Connected to {args.port} at {args.baud} baud")
        print(f"Logging to {args.outfile}")
        print(f"Collecting {args.points} data points")

        line_count = 0
        max_lines = args.points

        with open(args.outfile, "a", encoding="utf-8") as f:

            log_line = f"X,Y,Z"
            print(log_line)
            f.write(log_line + "\n")
            f.flush()            

            while line_count < max_lines:
                line = ser.readline()

                if line:
                    text = line.decode("utf-8", errors="replace").rstrip()

                    log_line = f"{text}"

                    print(log_line)
                    f.write(log_line + "\n")
                    f.flush()

                    line_count += 1

        ser.close()
        print(f"\nCompleted. Logged {line_count} lines.")

    except KeyboardInterrupt:
        print("\nStopped by user.")

    except serial.SerialException as e:
        print(f"Serial error: {e}")

if __name__ == "__main__":
    main()