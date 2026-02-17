import os

def get_disk_usage():
    output = os.popen("df -h /").read()
    return output

def get_memory_usage():
    output = os.popen("free -h").read()
    return output

