import re


def create_valid_name(real_str: str) -> str:
    """
    Container should be named according the following rules:
    [a-zA-Z0-9][a-zA-Z0-9_.-]

    assert create_valid_name('test') == 'test'
    assert create_valid_name('test ') == 'test'
    assert create_valid_name('test ciao') == 'test-ciao'
    assert create_valid_name('test-1-') == 'test-1'
    # Try with numerical values 

    assert create_valid_name('1*&%234') == '1234'

    """
    real_str = real_str.lower()
    real_str = re.sub(r'[^a-z0-9]', '-', real_str)
    real_str = re.sub(r'-+', '-', real_str)
    real_str = real_str.strip('-')
    return real_str




def validate_memory_units(value: str):
    """
    Limits and requests for memory are measured in bytes. You can express memory as a plain integer or as a fixed-point number using one of these quantity suffixes: E, P, T, G, M, k. You can also use the power-of-two equivalents: Ei, Pi, Ti, Gi, Mi, Ki. For example, the following represent roughly the same value
    """
    valid_units = ['E', 'P', 'T', 'G', 'M', 'k', 'Ei', 'Pi', 'Ti', 'Gi', 'Mi', 'Ki']
    value = value.strip()
    if not value:
        raise ValueError('Empty value is not valid for memory units')
    
    # Split digit and unit parts
    digit_part = ''
    unit_part = ''
    for c in value:
        if c.isdigit():
            digit_part += c
        else:
            unit_part += c
    if not digit_part:
        raise ValueError('No digit part found')
    if unit_part not in valid_units:
        raise ValueError(f'Invalid unit part {unit_part}, valid units are {valid_units}')
    return value


def validate_cpu_units(value: float):
    """
    Limits and requests for CPU are measured in cpu units. One cpu, in Kubernetes, is equivalent to 1 vCPU/Core for cloud providers and 1 hyperthread on bare-metal Intel processors.
    """
    if value < 0:
        raise ValueError('CPU units cannot be negative')
    return value
