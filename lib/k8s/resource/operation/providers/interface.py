



import abc


class IResourceOperationProvider(abc.ABC):

    @staticmethod
    def create(*args, **kwargs):
        pass

    @staticmethod
    def delete(cls, *args, **kwargs):
        pass

    @staticmethod
    def read(cls, *args, **kwargs):
        pass

    @staticmethod
    def update(cls, *args, **kwargs):
        pass



