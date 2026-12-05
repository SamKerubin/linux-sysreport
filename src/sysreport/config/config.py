import os
import tomllib

from sysreport.config.defaults import DEFAULT_CONFIG_FILE_CONTENT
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

        with open(FILE_PATH, "rb") as f:
            config = tomllib.load(f)

        return ConfigValidator.validate(config)
