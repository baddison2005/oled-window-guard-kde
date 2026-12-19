"""Development targets. The RPM stamps this file with its compiled Qt version."""
import platform

QT_TARGET = "6.11.3" if platform.freedesktop_os_release().get("VERSION_ID") == "44" else "6.12.1"
