import os
import psutil

import config

CORES = psutil.cpu_count() or 1


def get_cpu():
    return psutil.cpu_percent(interval=None)


def get_ram():
    mem = psutil.virtual_memory()
    used = mem.used / 1024 ** 3
    total = mem.total / 1024 ** 3
    return mem.percent, used, total


def get_disk():
    path = os.path.abspath(os.sep)
    disk = psutil.disk_usage(path)
    used = disk.used / 1024 ** 3
    total = disk.total / 1024 ** 3
    return disk.percent, used, total


def get_processes():
    result = []
    attrs = ["pid", "name", "cpu_percent", "memory_info", "status"]

    for p in psutil.process_iter(attrs):
        info = p.info
        if info["memory_info"] is None:
            continue

        result.append({
            "pid": info["pid"],
            "name": info["name"] or "unknown",
            "cpu": (info["cpu_percent"] or 0) / CORES,
            "ram": info["memory_info"].rss / 1024 ** 2,
            "status": info["status"],
        })

    return result


def is_protected(pid, name):
    if pid == os.getpid():
        return True
    return name.lower() in config.PROTECTED


def kill_process(pid):
    try:
        psutil.Process(pid).terminate()
        return True, "Process terminated."
    except psutil.NoSuchProcess:
        return False, "Process no longer exists."
    except psutil.AccessDenied:
        return False, "Access denied. Run as administrator."
    except Exception as e:
        return False, str(e)


if __name__ == "__main__":
    get_cpu()
    import time
    time.sleep(1)
    print("CPU:", get_cpu())
    print("RAM:", get_ram())
    print("Disk:", get_disk())
    for p in get_processes()[:5]:
        print(p)
