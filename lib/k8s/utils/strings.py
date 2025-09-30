def snake_to_camel(string):
    parts = string.split('_')
    return parts[0] + ''.join(part.capitalize() for part in parts[1:])