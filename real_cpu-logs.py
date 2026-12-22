import psutil

# print("CPU Usage:", psutil.cpu_percent(interval=1))

# print("Memory Usage:", psutil.virtual_memory().percent)
# print("Boot Time:", psutil.boot_time().as_integer_ratio)

# print("Memory Usage:", psutil.swap_memory().percent)
print("Memory Usage:", psutil.disk_usage
      ('/').percent)     