import os
import time


class SystemSpecs:
    @staticmethod
    def __parse_os_release_properties(options) -> tuple[str, str]:
        if not options.sys_name and not options.sys_version:
            return "", ""

        distro_name, distro_version = "", ""

        with open("/etc/os-release", "r", encoding="utf-8") as os_release_file:
            for line in os_release_file:
                if line.startswith("NAME") and options.sys_name:
                    distro_name = line.split("=")[1].strip()
                elif line.startswith("VERSION_ID") and options.sys_version:
                    distro_version = line.split("=")[1].replace('"', "").strip()

        return distro_name, distro_version

    @staticmethod
    def get_system_specs_report(options) -> dict[str, str | float]:
        report = {}

        distro_name, distro_version = SystemSpecs.__parse_os_release_properties(options)

        if options.sys_name:
            report["name"] = distro_name

        if options.sys_version:
            report["version_id"] = distro_version

        if options.uptime:
            before = time.time()
            with open("/proc/uptime", "r", encoding="utf-8") as uptime_file:
                uptime_line = uptime_file.readline()

                after = time.time()
                delta = after - before

                uptime_secs = float(uptime_line.split(" ")[0]) + delta

            report["uptime"] = uptime_secs

        uname = os.uname()

        if options.k_version:
            report["k_ver"] = uname.release

        if options.arch:
            report["arch"] = uname.machine

        if options.k_name:
            report["k_name"] = uname.sysname

        return report
