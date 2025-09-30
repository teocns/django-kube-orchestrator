from yaml import dump



def resource_to_yaml(resource_data: dict, filename: str):
    """
    Writes a resource metadata to a yaml file
    """
    with open(filename, 'w+') as f:
        f.write(dump(resource_data))


