import psutil

def get_cpu_usage():
    cpu = psutil.cpu_percent(interval=1)
    return cpu
