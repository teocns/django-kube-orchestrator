




import abc


class IOperationAdapter(abc.ABC):



    @abc.abstractmethod
    def execute(self):
        ...
