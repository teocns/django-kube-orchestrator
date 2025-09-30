import abc




class IResource(abc.ABC):
    
    kind: str
    name: str
    namesspace: str

    body: dict

    
    @abc.abstractclassmethod
    def create(cls, *args, **kwargs):
        raise NotImplementedError

    @abc.abstractclassmethod
    def read(cls, *args, **kwargs):
        raise NotImplementedError
    
    @abc.abstractclassmethod
    def update(cls, *args, **kwargs):
        raise NotImplementedError
    
    @abc.abstractclassmethod
    def delete(cls, *args, **kwargs):
        raise NotImplementedError
    


    @abc.abstractmethod
    def default_body(cls, *args, **kwargs):
        raise NotImplementedError

