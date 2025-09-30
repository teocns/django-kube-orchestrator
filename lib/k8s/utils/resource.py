
import re
import time
from typing import Union

from lib.k8s.utils.strings import snake_to_camel
from lib.utils.obj import set_obj_attr, unset_obj_attr
from ..resource.types import ResourceBody

def validate_resource_name(name):
    # Regex = ^[a-z0-9]([-a-z0-9]*[a-z0-9])?$
    return re.match(r'^[a-z0-9]([-a-z0-9]*[a-z0-9])?$', name) is not None



def apply_version_to_body(self,body: Union[ResourceBody, dict], version=str(time.time())):
    """
    Applies a version to the body of the resource
    """
    if type(body) is dict:
        if not 'labels' in body['metadata']:
            body['metadata']['labels'] = {}
        body['metadata']['labels']['version'] = version
    elif body is object:
        if not getattr(body.metadata, 'labels', None):
            body.metadata.labels = {}
        body.metadata.labels['version'] = version




def sanitize_body_for_creation(body: ResourceBody):
    """
    Deletes the following fields from the body:
    creation_timestamp   
    resource_version  
    self_link   
    uid   
    """
    is_subscriptable = hasattr(body,'__getitem__')

    metadata_field_names = ['creation_timestamp', 'resource_version', 'self_link', 'uid','managed_fields']

    for field_name in metadata_field_names:
        unset_obj_attr(body, f'metadata.{field_name}')
        unset_obj_attr(body, f'metadata.{snake_to_camel(field_name)}')

        # if field_name in body['metadata']:
        #     del body['metadata'][field_name]
        # if snake_to_camel(field_name) in body['metadata']:
        #     del body['metadata'][snake_to_camel(field_name)]
