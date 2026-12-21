
import os
import time
import csv
import psutil
from datetime import datetime


def get_system_metrics():
    # Automatically select the disk containing the current working directory
    disk_path = os.path.abspath(os.sep)
    disk = psutil.disk_usage(disk_path)

    # Get system memory information
    mem = psutil.virtual_memory()

    return {
        "timestamp": datetime.now().isoformat(),
        "disk_total_gb": round(disk.total / (1024**3), 2),
        "disk_used_gb": round(disk.used / (1024**3), 2),
        "disk_free_gb": round(disk.free / (1024**3), 2),
        "disk_percent": disk.percent,
        "mem_total_gb": round(mem.total / (1024**3), 2),
        "mem_available_gb": round(mem.available / (1024**3), 2),
        "mem_used_gb": round(mem.used / (1024**3), 2),
        "mem_percent": mem.percent
    }


def main():
    # Save generated files in the user's home directory
    output_dir = os.path.join(os.path.expanduser("~"), "hermes-playground")
    os.makedirs(output_dir, exist_ok=True)

    csv_path = os.path.join(output_dir, "sys_metrics.csv")
    report_path = os.path.join(output_dir, "sys_report.txt")

    print("Running system checks 3 times...")

    metrics_list = []

    for i in range(3):
        metrics = get_system_metrics()
        metrics_list.append(metrics)

        print(
            f"Check {i + 1}: Disk Used: {metrics['disk_percent']}%, "
            f"Memory Used: {metrics['mem_percent']}%"
        )

        if i < 2:
            time.sleep(1)

    # Save measurements to CSV
    fieldnames = list(metrics_list[0].keys())

    with open(csv_path, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(metrics_list)

    print(f"Metrics saved to {csv_path}")

    # Calculate averages
    avg_disk_percent = sum(
        m["disk_percent"] for m in metrics_list
    ) / len(metrics_list)

    avg_disk_used = sum(
        m["disk_used_gb"] for m in metrics_list
    ) / len(metrics_list)

    avg_mem_percent = sum(
        m["mem_percent"] for m in metrics_list
    ) / len(metrics_list)

    avg_mem_used = sum(
        m["mem_used_gb"] for m in metrics_list
    ) / len(metrics_list)

    avg_mem_available = sum(
        m["mem_available_gb"] for m in metrics_list
    ) / len(metrics_list)

    # Use the latest measurement for current free disk space
    latest = metrics_list[-1]

    # Generate summary report
    report_content = f"""SYSTEM METRICS SUMMARY REPORT
Generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
Checks performed: {len(metrics_list)}

DISK USAGE:
- Total Space: {latest['disk_total_gb']} GB
- Average Used Space: {avg_disk_used:.2f} GB ({avg_disk_percent:.2f}%)
- Latest Free Space: {latest['disk_free_gb']} GB

SYSTEM MEMORY:
- Total Memory: {latest['mem_total_gb']} GB
- Average Used Memory: {avg_mem_used:.2f} GB ({avg_mem_percent:.2f}%)
- Average Available Memory: {avg_mem_available:.2f} GB

INDIVIDUAL CHECK LOGS:
"""

    for idx, measurement in enumerate(metrics_list, 1):
        report_content += (
            f"Check {idx} [{measurement['timestamp']}]: "
            f"Disk = {measurement['disk_percent']}% used, "
            f"Memory = {measurement['mem_percent']}% used\n"
        )

    with open(report_path, mode="w", encoding="utf-8") as file:
        file.write(report_content)

    print(f"Text report generated at {report_path}")

    # Verify both output files
    if os.path.exists(csv_path) and os.path.exists(report_path):
        print("Verification successful: Both output files exist.")
    else:
        print("Verification failed: One or more output files are missing.")


if __name__ == "__main__":
    main()
