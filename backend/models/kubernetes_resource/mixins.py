







class LifecycleMixins:

    def delete(self, *args, **kwargs):
        setattr(self, "__is_deleting", True)
        return super().delete(*args, **kwargs)


    @property
    def is_deleting(self):
        return getattr(self, "__is_deleting", False)
    


    @property
    def exists(self):
        """
        Check if the Resource exists
        """
        return self.pk is not None