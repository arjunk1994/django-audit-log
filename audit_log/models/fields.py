from django.db import models
from django.conf import settings
from audit_log import registration

class LastUserField(models.ForeignKey):
    """
    A field that keeps the last user that saved an instance
    of a model. None will be the value for AnonymousUser.
    """

    def __init__(self, to=None, null=True, editable=False, on_delete=None, **kwargs):
        if to is None:
            to = getattr(settings, 'AUTH_USER_MODEL', 'auth.User')
        if on_delete is None:
            on_delete = models.SET_NULL
        super(LastUserField, self).__init__(to=to, null=null, editable=editable, on_delete=on_delete, **kwargs)

    def contribute_to_class(self, cls, name):
        super(LastUserField, self).contribute_to_class(cls, name)
        reg = registration.FieldRegistry(self.__class__)
        reg.add_field(cls, self)


class LastSessionKeyField(models.CharField):
    """
    A field that keeps a reference to the last session key that was used
    to access the model.
    """

    def __init__(self, *args, **kwargs):
        kwargs.setdefault('max_length', 40)
        kwargs.setdefault('null', True)
        kwargs.setdefault('editable', False)
        super(LastSessionKeyField, self).__init__(*args, **kwargs)

    def contribute_to_class(self, cls, name):
        super(LastSessionKeyField, self).contribute_to_class(cls, name)
        reg = registration.FieldRegistry(self.__class__)
        reg.add_field(cls, self)


class CreatingUserField(LastUserField):
    """
    A field that keeps track of the user that created a model instance.
    This will only be set once upon an INSERT in the database.
    """
    pass


class CreatingSessionKeyField(LastSessionKeyField):
    """
    A field that keeps track of the last session key with which a model
    instance was created.
    This will only be set once upon an INSERT in the database.
    """
    pass
