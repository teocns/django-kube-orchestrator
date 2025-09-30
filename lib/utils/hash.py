

import hashlib
def md5(string:str) -> str:
    return hashlib.md5(string.encode('utf-8')).hexdigest()


def is_md5(string:str) -> bool:
    return len(string) == 32 and string.isalnum()