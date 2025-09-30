

from lib.utils.obj import is_flat_dict
from lib.utils.container import validate_cpu_units, validate_memory_units





import random
import string

def generate_random_string(length=15):
    """Generates a random string of specified length"""
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))



class ContainerSpecs:
    """
    ContainerIdentifiers generate unique resource identifier for a container.
    """

    identifier: str
    
    tags: dict

    neko_admin_password: str
    neko_user_password: str

    cpu: str
    memory: str


    def __init__(
        self,
        identifier: str,
        neko_admin_password,
        neko_user_password,
        memory=None,
        cpu=None,
        tags=None
    ) -> None:
        self.identifier = identifier
        self.neko_admin_password = neko_admin_password
        self.neko_user_password = neko_user_password
        self.tags = tags or {}
        self.cpu = cpu
        self.memory = memory

    @classmethod
    def create(cls,**kwargs):
        """
        Create a new ContainerSpecs
        """
        return cls(
            identifier=generate_random_string(),
            **kwargs
        )
    

    def validate(self):
        if self.cpu is not None:
            validate_cpu_units(self.cpu)
        if self.memory is not None:
            validate_memory_units(self.memory)
        if not is_flat_dict(self.tags):
            raise ValueError("Tags must be a flat dict")

    def update_from_kwargs(self,**specs):
        """
        Update the specs from a dict
        """
        for k,v in specs.items():
            if hasattr(self,k):
                setattr(self,k,v)