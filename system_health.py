import shutil
import sys
total, used, free = shutil.disk_usage("/")
used_gb = used // (1024 ** 3)
free_gb = free // (1024 ** 3)
print("---system health report ---")
print(f"disk free: {free_gb} gb")
sys.exit(0)
