class MemoryUsage:
    @staticmethod
    def get_memory_report(options) -> dict[str, float]:
        lookup_fields = None
        if options.try_swap:
            lookup_fields = ("MemTotal", "MemAvailable", "SwapTotal", "SwapFree")
        else:
            lookup_fields = ("MemTotal", "MemAvailable")

        report = {}

        with open("/proc/meminfo", "r", encoding="utf-8") as proc_meminfo:
            for line in proc_meminfo:
                if line.startswith(lookup_fields):
                    split = line.split(":")

                    key = split[0].lower()
                    value = split[1].strip()[:-3]

                    report[key] = int(value)

        return report
