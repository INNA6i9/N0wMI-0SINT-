from n0wmi_osint.about import DEVELOPER_INFO
from n0wmi_osint.guard import is_command_blocked


def test_developer_metadata():
    assert DEVELOPER_INFO["founder"] == "N0Y0N"
    assert "YIIB6I9" in DEVELOPER_INFO["aliases"]
    assert "Cqcpzxllc" in DEVELOPER_INFO["aliases"]


def test_guard_default():
    assert is_command_blocked("ls -la") is False
