from utils.storage_utils import get_disk_usage, get_memory_usage

def test_disk_usage():
    result = get_disk_usage()
    assert "/" in result

def test_memory_usage():
    result = get_memory_usage()
    assert "Mem" in result
