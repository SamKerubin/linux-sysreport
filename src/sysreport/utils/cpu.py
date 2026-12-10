import os
import time


class CPUInfo:
    @staticmethod
    def __parse_cpu_model() -> str:
        with open("/proc/cpuinfo", "r", encoding="utf-8") as cpu_info:
            for line in cpu_info:
                if line.startswith("model name"):
                    return line.split(":")[1].strip()

        return "Unknown"

    @staticmethod
    def __parse_cpu_khz_cpuinfo(cpu_id) -> int | None:
        with open("/proc/cpuinfo", "r", encoding="utf-8") as cpu_info:
            content = cpu_info.read()

            for section in content.strip().split("\n\n"):
                fields = {}
                for line in section.splitlines():
                    key, value = line.split(":")

                    fields[key.strip()] = value.strip()

                if fields["processor"] != cpu_id:
                    continue

                try:
                    return int(float(fields["cpu MHz"])) * 1000
                except (ValueError, TypeError, KeyError):
                    return None

        return None

    @staticmethod
    def __read_cpu_activity() -> list[tuple]:
        cores_activity = []
        with open("/proc/stat", "r", encoding="utf-8") as proc_stat:
            for line in proc_stat:
                if not line.startswith("cpu"):
                    break

                times = [float(x) for x in line.split()[1:]]
                total = sum(times)
                idle = times[4] + times[3]

                cores_activity.append((total, idle))

        return cores_activity

    @staticmethod
    def get_cpu_info_report(options) -> dict[str, str | float | dict | tuple]:
        report = {}

        if options.cpu_model:
            report["cpu_model"] = CPUInfo.__parse_cpu_model()

        if options.load_avg:
            report["load_average"] = os.getloadavg()

        if options.core_temp:
            report["cpu_temp"] = None
            try:
                THERMAL_ZONE_BASE_PATH = "/sys/class/thermal/"
                thermal_zones = [
                    dir
                    for dir in os.listdir(THERMAL_ZONE_BASE_PATH)
                    if dir.startswith("thermal_zone")
                ]

                selected = ""
                for zone in thermal_zones:
                    zone_type_path = os.path.join(THERMAL_ZONE_BASE_PATH, zone, "type")
                    with open(zone_type_path, "r", encoding="utf-8") as zone_type:
                        line = zone_type.readline()
                        line = line.strip()
                        if (
                            line != "acpitz"
                            and line != "x86_pkg_temp"
                            and line != "k10temp"
                            and line != "cpu-thermal"
                            and line != "cpu_thermal"
                            and line != "soc-thermal"
                            and line != "soc_thermal"
                        ):
                            continue

                        selected = zone
                        break

                temp_path = os.path.join(THERMAL_ZONE_BASE_PATH, selected, "temp")
                with open(temp_path, "r", encoding="utf-8") as temp:
                    line = temp.readline()
                    report["cpu_temp"] = int(line)
            except OSError:
                pass

        if options.cpu_freq_per_core:
            cpu_khz = []
            CPU_FREQ_BASE_PATH = "/sys/devices/system/cpu/"

            cores = [
                dir
                for dir in os.listdir(CPU_FREQ_BASE_PATH)
                if dir.startswith("cpu") and dir[3:].isdigit()
            ]
            for core in cores:
                path = os.path.join(
                    CPU_FREQ_BASE_PATH, core, "cpufreq/scaling_cur_freq"
                )

                if not os.path.exists(path):
                    khz = CPUInfo.__parse_cpu_khz_cpuinfo(core[3:])
                    cpu_khz.append(khz)
                    continue

                with open(path, "r", encoding="utf-8") as core_freq:
                    khz = int(core_freq.readline().strip())
                    cpu_khz.append(khz)

            report["cpu_khz"] = {x: cpu_khz[x] for x in range(len(cpu_khz))}

        if options.cpu_usage_avg or options.cpu_usage_per_core:
            activity1 = CPUInfo.__read_cpu_activity()
            time.sleep(0.5)
            activity2 = CPUInfo.__read_cpu_activity()

            cpu_usage = {}

            if options.cpu_usage_avg:
                avg_total_delta = activity2[0][0] - activity1[0][0]
                avg_idle_delta = activity2[0][1] - activity1[0][1]

                cpu_usage = {
                    "avg": (1.0 - (avg_idle_delta / avg_total_delta)) * 100
                    if avg_total_delta > 0
                    else 0
                }

            if options.cpu_usage_per_core:
                for x in range(1, len(activity1)):
                    total_delta = activity2[x][0] - activity1[x][0]
                    idle_delta = activity2[x][1] - activity1[x][1]

                    cpu_usage[str(x - 1)] = (
                        (1.0 - (idle_delta / total_delta)) * 100
                        if total_delta > 0
                        else 0
                    )

            report["cpu_usage"] = cpu_usage

        return report
