





def from_ports_str_to_list(ports: str) -> list:
    """
    Returns a list of ports from a string
    Examples: 
    - '80,443' -> [80, 443]
    - '80' -> [80]
    - '62000-62002' -> [62000, 62001, 62002]
    - '62000-62002,62004' -> [62000, 62001, 62002, 62004]

    """
    ports_list = []

    for port in ports.split(','):
        if '-' in port:
            start, end = port.split('-')
            ports_list.extend(range(int(start), int(end) + 1))
        else:
            ports_list.append(int(port))
    
    return ports_list