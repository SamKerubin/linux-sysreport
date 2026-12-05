DEFAULT_CPU_CONFIG = {
    "cpu_model": True,
    "cpu_usage_per_core": True,
    "cpu_usage_avg": True,
    "load_avg": True,
    "core_temp": True,
    "cpu_freq_per_core": True,
    "cpu_freq_avg": True,
}

DEFAULT_DISK_CONFIG = {
    "extra_disks": [],
    "device_mounted": True,
    "fs": True,
    "try_boot": True,
}

DEFAULT_MEMORY_CONFIG = {"try_swap": True}

DEFAULT_NETWORK_CONFIG = {}

DEFAULT_PORTS_CONFIG = {"protocols": ["tcp", "udp"], "listen_only": False}

DEFAULT_POWER_CONFIG = {"device_types": ["ac", "bat"]}

DEFAULT_SYSTEM_CONFIG = {
    "sys_name": True,
    "sys_version": True,
    "k_version": True,
    "k_name": True,
    "arch": True,
    "uptime": True,
}

DEFAULT_CONFIG_FILE_CONTENT = (
    "[cpu]\n"
    "cpu_model = true\n"
    "cpu_usage_per_core = true\n"
    "cpu_usage_avg = true\n"
    "load_avg = true\n"
    "core_temp = true\n"
    "cpu_freq_per_core = true\n"
    "cpu_freq_avg = true\n"
    "\n"
    "[disk]\n"
    "extra_disks = []\n"
    "device_mounted = true\n"
    "fs = true\n"
    "try_boot = true\n"
    "\n"
    "[memory]\n"
    "try_swap = true\n"
    "\n"
    "[network]\n"
    "\n"
    "[ports]\n"
    'protocols = ["tcp", "udp"]\n'
    "listen_only = false\n"
    "\n"
    "[power_supply]\n"
    'device_types = ["ac", "bat"]\n'
    "\n"
    "[system]\n"
    "sys_name = true\n"
    "sys_version = true\n"
    "k_version = true\n"
    "k_name = true\n"
    "arch = true\n"
    "uptime = true\n"
    "\n"
)
