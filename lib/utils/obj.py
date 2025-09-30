




from functools import reduce


def get_obj_attr(obj, str, raise_on_not_found=False):
    """
    Examples
    a = A()

    a.b = B()
    a.b.c = B()
    a.b.c.d = []
    a.b.c.d.append({
        "asd": True
    })

    a._get_attr("b.c.d[1]['asd']") == True
    """
    if not str:
        return obj
    if not obj:
        return None

    def get_attr(obj, attr):
        if not obj:
            return None
        if isinstance(obj, dict):
            return obj.get(attr, None)
        if isinstance(obj, list):
            try:
                return obj[int(attr)]
            except:
                return None
        if hasattr(obj, attr):
            return getattr(obj, attr, None)
        return None

    attrs = str.split('.')
    for attr in attrs:
        attr = attr.strip()
        if attr.endswith(']'):
            attr, index = attr[:-1].split('[')
            obj = get_attr(obj, attr)
            obj = get_attr(obj, index)
        else:
            obj = get_attr(obj, attr)
        if obj is None:
            if raise_on_not_found:
                raise AttributeError(f'Attribute {attr} not found')
            return None
    return obj
    


def set_obj_attr(obj, attr, value):
    parts = attr.split(".")
    for part in parts[:-1]:
        if part.isdigit():
            part = int(part)
        if not isinstance(obj, dict):
            if not hasattr(obj, part):
                setattr(obj, part, {})
            obj = getattr(obj, part)
        else:
            if part not in obj:
                obj[part] = {}
            obj = obj[part]
    # set the value
    if parts[-1].isdigit():
        parts[-1] = int(parts[-1])
    if not isinstance(obj, dict):
        setattr(obj, parts[-1], value)
    else:
        obj[parts[-1]] = value

# def set_obj_attr(obj, attr, value):
#     """
#     Examples
#     a = A()
#     set_obj_attr(a, "b.c.d['asd']", True)
#     a.b.c.d[1]['asd'] == True

#     a = {}
#     set_obj_attr(a, "b.c.d['asd']", True)
#     a['b']['c']['d'][1]['asd'] == True
#     """
#     attrs = attr.split('.')
#     for attr in attrs[:-1]:
#         if isinstance(obj, dict):
#             obj = obj.setdefault(attr, {})
#         else:
#             try:
#                 obj = getattr(obj, attr)
#             except AttributeError:
#                 setattr(obj, attr, {})
#                 obj = getattr(obj, attr)
#     if isinstance(obj, dict):
#         obj[attrs[-1]] = value
#     else:
#         setattr(obj, attrs[-1], value)

def unset_obj_attr(obj, attr):
    """
    Deletes the specified attribute from the object.
    
    Examples
    a = A()
    set_obj_attr(a, "b.c.d.asdf", True)
    unset_obj_attr(a, "b.c.d.asdf")
    """
    parts = attr.split(".")
    for part in parts[:-1]:
        if part.isdigit():
            part = int(part)
        if not isinstance(obj, dict):
            obj = getattr(obj, part)
        else:
            obj = obj[part]
    # delete the attribute
    if parts[-1].isdigit():
        parts[-1] = int(parts[-1])
    
    
    if not isinstance(obj, dict):
        try:
            delattr(obj, parts[-1])
        except AttributeError as ex:
            # if can't delete attribute, just set to None
            try:
                setattr(obj, parts[-1], None)
            except:
                pass
    else:
        try:
            del obj[parts[-1]]
        except:
            pass
        
class ObjectFromDict(object):

    def __repr__(self):
        return str(self.__dict__)


    def to_dict(self):
        # Convert all nested ObjectFromDict members to dict
        return {k: v.to_dict() if isinstance(v, ObjectFromDict) else v for k, v in self.__dict__.items()}

def dict_to_obj(d,stopper={}):
    if isinstance(d, dict):
        n = {}
        for item in d:
            if item in stopper and stopper[item] is True:
                n[item] = d[item]
            else:
                n[item] = dict_to_obj(d[item], stopper.get(item, {}))
        _ret = ObjectFromDict()
        _ret.__dict__.update(n)
        return _ret
    else:
        return d


def is_flat_dict(data):
    if not isinstance(data, dict):
        return False

    for key, value in data.items():
        if not isinstance(key, str) or not isinstance(value, str):
            return False

    return True