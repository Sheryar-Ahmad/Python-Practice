import os

def create_sample_log(filename):
    logs = [
        "INFO: User logged in",
        "ERROR: Database connection failed",
        "WARNING: Low memory",
        "INFO: File uploaded",
        "ERROR: Timeout occurred",
        "INFO: User logged out",
        "WARNING: CPU usage high"
    ]
    with open(filename, "w") as file:
        for line in logs:
            file.write(line + "\n")

def read_logs(filename):
    if not os.path.exists(filename):
        return []
    with open(filename, "r") as file:
        return [line.strip() for line in file]

def filter_by_level(logs, level):
    results = []
    for log in logs:
        if log.startswith(level):
            results.append(log)
    return results

def count_levels(logs):
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    for log in logs:
        for level in counts:
            if log.startswith(level):
                counts[level] += 1
    return counts

def write_summary(filename, counts):
    with open(filename, "w") as file:
        for level, count in counts.items():
            file.write(f"{level}: {count}\n")


if __name__ == "__main__":
    log_file = "sample.log"
    summary_file = "summary.txt"

    create_sample_log(log_file)
    all_logs = read_logs(log_file)

    print("All Logs:")
    for log in all_logs:
        print(" ", log)

    print("\nErrors Only:")
    errors = filter_by_level(all_logs, "ERROR")
    for err in errors:
        print(" ", err)

    counts = count_levels(all_logs)
    print("\nSummary Counts:", counts)

    write_summary(summary_file, counts)
    print(f"Summary written to {summary_file}")
