from enum import Enum

# TODO: Might add options to change format output.


class CPUConfig:
    def __init__(
        self,
        cpu_model,
        cpu_usage_per_core,
        cpu_usage_avg,
        load_avg,
        core_temp,
        cpu_freq_per_core,
        cpu_freq_avg,
    ) -> None:
        self.cpu_model: bool = cpu_model
        self.cpu_usage_per_core: bool = cpu_usage_per_core
        self.cpu_usage_avg: bool = cpu_usage_avg
        self.load_avg: bool = load_avg
        self.core_temp: bool = core_temp
        self.cpu_freq_per_core: bool = cpu_freq_per_core
        self.cpu_freq_avg: bool = cpu_freq_avg


class DiskConfig:
    def __init__(self, extra_disks, device_mounted, fs, try_boot) -> None:
        self.extra_disks: list[str] = extra_disks
        self.device_mounted: bool = device_mounted
        self.fs: bool = fs
        self.try_boot: bool = try_boot


class MemoryConfig:
    def __init__(self, try_swap) -> None:
        self.try_swap: bool = try_swap


# dunno what to add here yet,,
class NetworkConfig:
    def __init__(self) -> None:
        pass


class PortsProtocolEnum(str, Enum):
    TCP = "tcp"
    UDP = "udp"


class PortsConfig:
    def __init__(self, protocols, listen_only) -> None:
        self.protocols: set[PortsProtocolEnum] = protocols
        self.listen_only: bool = listen_only


class PowerSupplyTypeEnum(str, Enum):
    AC = "ac"
    BAT = "bat"


class PowerSupplyConfig:
    def __init__(self, device_types) -> None:
        self.device_types: set[PowerSupplyTypeEnum] = device_types


class SystemConfig:
    def __init__(self, sys_name, sys_version, k_version, k_name, arch, uptime) -> None:
        self.sys_name: bool = sys_name
        self.sys_version: bool = sys_version
        self.k_version: bool = k_version
        self.k_name: bool = k_name
        self.arch: bool = arch
        self.uptime: bool = uptime


class Config:
    def __init__(self, cpu, disk, memory, network, ports, power, system) -> None:
        self.cpu: CPUConfig = cpu
        self.disk: DiskConfig = disk
        self.memory: MemoryConfig = memory
        self.network: NetworkConfig = network
        self.ports: PortsConfig = ports
        self.power: PowerSupplyConfig = power
        self.system: SystemConfig = system
