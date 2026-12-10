import os


class DiskUsage:
    @staticmethod
    def __parse_device_properties(path) -> tuple[str, str]:
        mount_device, disk_fs_type = "", ""

        with open("/proc/mounts", "r", encoding="utf-8") as proc_mounts:
            for line in proc_mounts:
                split = line.split()
                if split[1] == path:
                    mount_device = split[0]
                    disk_fs_type = split[2]
                    break

        return mount_device, disk_fs_type

    @staticmethod
    def __report_disk(path, options) -> dict | str:
        report = {}

        mount_device, disk_fs_type = DiskUsage.__parse_device_properties(path)
        if not mount_device:
            return "Not a mounted device"

        disk_metadata = os.statvfs(path)

        report["total_space"] = disk_metadata.f_blocks * disk_metadata.f_frsize
        report["free_space"] = disk_metadata.f_bfree * disk_metadata.f_frsize
        report["usable_space"] = disk_metadata.f_bavail * disk_metadata.f_frsize

        if options.device_mounted:
            report["mount_device"] = mount_device

        if options.fs:
            report["disk_fs_type"] = disk_fs_type

        return report

    @staticmethod
    def get_disk_usage_report(options) -> dict:
        report = {}
        report["/"] = DiskUsage.__report_disk("/", options)

        if options.try_boot and os.path.exists("/sys/firmware/efi"):
            report["/boot"] = DiskUsage.__report_disk("/boot", options)

        for disk in options.extra_disks:
            report[disk] = DiskUsage.__report_disk(disk, options)

        return report
