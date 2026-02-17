import os
def test_disk_exists():
    disks = os.listdir("/dev")
    assert "sda" in disks or "vda" in disks

def test_root_partition_present():
    result = os.popen("df -h /").read()
    assert "/" in result
