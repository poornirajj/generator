import time

def real_time_log_monitor(log_file_path, keywords=("ERROR", "WARNING")):
    with open(log_file_path, "r") as file:
        # Go to the end of the file
        file.seek(0, 2)
        try:
            while True:
                line = file.readline()
                if not line:
                    time.sleep(1)  # wait for new lines
                    continue
                if any(keyword in line for keyword in keywords):
                    yield line.strip()
        except KeyboardInterrupt:
            print("\nMonitoring stopped by user.")
