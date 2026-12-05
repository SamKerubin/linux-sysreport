import os
import tomllib

from sysreport.config.defaults import (
    DEFAULT_CONFIG_FILE_CONTENT,
    DEFAULT_CPU_CONFIG,
    DEFAULT_DISK_CONFIG,
    DEFAULT_MEMORY_CONFIG,
    DEFAULT_NETWORK_CONFIG,
    DEFAULT_PORTS_CONFIG,
    DEFAULT_POWER_CONFIG,
    DEFAULT_SYSTEM_CONFIG,
)
from sysreport.config.models import Config
from sysreport.config.validator import ConfigValidator

CONFIG_PATH = f"{os.environ.get('HOME')}/.config/sysreport/"
FILE_PATH = f"{CONFIG_PATH}/sysreport.toml"


class SysreportConfig:
    @staticmethod
    def __create_default_config() -> None:
        os.makedirs(CONFIG_PATH, exist_ok=True)
        with open(FILE_PATH, "w", encoding="utf-8") as f:
            f.write(DEFAULT_CONFIG_FILE_CONTENT)

    @staticmethod
    def load() -> Config:
        if not os.path.exists(FILE_PATH):
            SysreportConfig.__create_default_config()

        try:
            with open(FILE_PATH, "rb") as f:
                config = tomllib.load(f)
        except tomllib.TOMLDecodeError:
            config = {
                "cpu": DEFAULT_CPU_CONFIG,
                "disk": DEFAULT_DISK_CONFIG,
                "memory": DEFAULT_MEMORY_CONFIG,
                "network": DEFAULT_NETWORK_CONFIG,
                "ports": DEFAULT_PORTS_CONFIG,
                "power": DEFAULT_POWER_CONFIG,
                "system": DEFAULT_SYSTEM_CONFIG,
            }

        return ConfigValidator.validate(config)
