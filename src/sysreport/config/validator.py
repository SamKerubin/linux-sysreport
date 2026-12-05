from sysreport.config.defaults import (
    DEFAULT_CPU_CONFIG,
    DEFAULT_DISK_CONFIG,
    DEFAULT_MEMORY_CONFIG,
    DEFAULT_NETWORK_CONFIG,
    DEFAULT_PORTS_CONFIG,
    DEFAULT_POWER_CONFIG,
    DEFAULT_SYSTEM_CONFIG,
)
from sysreport.config.models import (
    Config,
    CPUConfig,
    DiskConfig,
    MemoryConfig,
    NetworkConfig,
    PortsConfig,
    PortsProtocolEnum,
    PowerSupplyConfig,
    PowerSupplyTypeEnum,
    SystemConfig,
)


def get_or_default(d, field, valid_type, default):
    value = d.get(field, default)
    if not isinstance(value, valid_type):
        return default
    return value


def get_or_default_array(d, field, valid_type, default):
    values = get_or_default(d, field, list, default)
    for v in values:
        if not isinstance(v, valid_type):
            values.remove(v)

    if not values:
        return default

    return values


def get_or_default_array_enum(d, field, valid_enum, default):
    values = list(set(get_or_default(d, field, list, default)))
    for v in values:
        if v not in valid_enum:
            values.remove(v)

    if not values:
        return default

    return values


class ConfigValidator:
    @staticmethod
    def __validate_cpu(cpu) -> CPUConfig:
        cpu_model = get_or_default(
            cpu,
            "cpu_model",
            type(DEFAULT_CPU_CONFIG["cpu_model"]),
            DEFAULT_CPU_CONFIG["cpu_model"],
        )
        cpu_usage_per_core = get_or_default(
            cpu,
            "cpu_usage_per_core",
            type(DEFAULT_CPU_CONFIG["cpu_usage_per_core"]),
            DEFAULT_CPU_CONFIG["cpu_usage_per_core"],
        )
        cpu_usage_avg = get_or_default(
            cpu,
            "cpu_usage_avg",
            type(DEFAULT_CPU_CONFIG["cpu_usage_avg"]),
            DEFAULT_CPU_CONFIG["cpu_usage_avg"],
        )
        load_avg = get_or_default(
            cpu,
            "load_avg",
            type(DEFAULT_CPU_CONFIG["load_avg"]),
            DEFAULT_CPU_CONFIG["load_avg"],
        )
        core_temp = get_or_default(
            cpu,
            "core_temp",
            type(DEFAULT_CPU_CONFIG["core_temp"]),
            DEFAULT_CPU_CONFIG["core_temp"],
        )
        cpu_freq_per_core = get_or_default(
            cpu,
            "cpu_freq_per_core",
            type(DEFAULT_CPU_CONFIG["cpu_freq_per_core"]),
            DEFAULT_CPU_CONFIG["cpu_freq_per_core"],
        )
        cpu_freq_avg = get_or_default(
            cpu,
            "cpu_freq_avg",
            type(DEFAULT_CPU_CONFIG["cpu_freq_avg"]),
            DEFAULT_CPU_CONFIG["cpu_freq_avg"],
        )

        return CPUConfig(
            cpu_model=cpu_model,
            cpu_usage_per_core=cpu_usage_per_core,
            cpu_usage_avg=cpu_usage_avg,
            load_avg=load_avg,
            core_temp=core_temp,
            cpu_freq_per_core=cpu_freq_per_core,
            cpu_freq_avg=cpu_freq_avg,
        )

    @staticmethod
    def __validate_disk(disk) -> DiskConfig:
        extra_disks = get_or_default_array(
            disk,
            "extra_disks",
            str,
            DEFAULT_DISK_CONFIG["extra_disks"],
        )
        device_mounted = get_or_default(
            disk,
            "device_mounted",
            type(DEFAULT_DISK_CONFIG["device_mounted"]),
            DEFAULT_DISK_CONFIG["device_mounted"],
        )
        fs = get_or_default(
            disk, "fs", type(DEFAULT_DISK_CONFIG["fs"]), DEFAULT_DISK_CONFIG["fs"]
        )
        try_boot = get_or_default(
            disk,
            "try_boot",
            type(DEFAULT_DISK_CONFIG["try_boot"]),
            DEFAULT_DISK_CONFIG["try_boot"],
        )

        return DiskConfig(
            extra_disks=extra_disks,
            device_mounted=device_mounted,
            fs=fs,
            try_boot=try_boot,
        )

    @staticmethod
    def __validate_memory(memory) -> MemoryConfig:
        try_swap = get_or_default(
            memory,
            "try_swap",
            type(DEFAULT_MEMORY_CONFIG["try_swap"]),
            DEFAULT_MEMORY_CONFIG["try_swap"],
        )

        return MemoryConfig(try_swap=try_swap)

    @staticmethod
    def __validate_network(network) -> NetworkConfig:
        return NetworkConfig()

    @staticmethod
    def __validate_ports(ports) -> PortsConfig:
        protocols = get_or_default_array_enum(
            ports,
            "protocols",
            [e.value for e in PortsProtocolEnum],
            DEFAULT_PORTS_CONFIG["protocols"],
        )
        listen_only = get_or_default(
            ports,
            "listen_only",
            type(DEFAULT_PORTS_CONFIG["listen_only"]),
            DEFAULT_PORTS_CONFIG["listen_only"],
        )

        return PortsConfig(protocols=protocols, listen_only=listen_only)

    @staticmethod
    def __validate_power(power) -> PowerSupplyConfig:
        device_types = get_or_default_array_enum(
            power,
            "device_types",
            [e.value for e in PowerSupplyTypeEnum],
            DEFAULT_POWER_CONFIG["device_types"],
        )

        return PowerSupplyConfig(device_types=device_types)

    @staticmethod
    def __validate_system(system) -> SystemConfig:
        sys_name = get_or_default(
            system,
            "sys_name",
            type(DEFAULT_SYSTEM_CONFIG["sys_name"]),
            DEFAULT_SYSTEM_CONFIG["sys_name"],
        )
        sys_version = get_or_default(
            system,
            "sys_version",
            type(DEFAULT_SYSTEM_CONFIG["sys_version"]),
            DEFAULT_SYSTEM_CONFIG["sys_version"],
        )
        k_version = get_or_default(
            system,
            "k_version",
            type(DEFAULT_SYSTEM_CONFIG["k_version"]),
            DEFAULT_SYSTEM_CONFIG["k_version"],
        )
        k_name = get_or_default(
            system,
            "k_name",
            type(DEFAULT_SYSTEM_CONFIG["k_name"]),
            DEFAULT_SYSTEM_CONFIG["k_name"],
        )
        arch = get_or_default(
            system,
            "arch",
            type(DEFAULT_SYSTEM_CONFIG["arch"]),
            DEFAULT_SYSTEM_CONFIG["arch"],
        )
        uptime = get_or_default(
            system,
            "uptime",
            type(DEFAULT_SYSTEM_CONFIG["uptime"]),
            DEFAULT_SYSTEM_CONFIG["uptime"],
        )

        return SystemConfig(
            sys_name=sys_name,
            sys_version=sys_version,
            k_version=k_version,
            k_name=k_name,
            arch=arch,
            uptime=uptime,
        )

    @staticmethod
    def validate(conf_dict) -> Config:
        return Config(
            cpu=ConfigValidator.__validate_cpu(conf_dict.get("cpu", {})),
            disk=ConfigValidator.__validate_disk(conf_dict.get("disk", {})),
            memory=ConfigValidator.__validate_memory(conf_dict.get("memory", {})),
            network=ConfigValidator.__validate_network(conf_dict.get("network", {})),
            ports=ConfigValidator.__validate_ports(conf_dict.get("ports", {})),
            power=ConfigValidator.__validate_power(conf_dict.get("power_supply", {})),
            system=ConfigValidator.__validate_system(conf_dict.get("system", {})),
        )
