from django.test import TestCase
from lib.utils.container import create_valid_name
from lib.k8s.utils.ports import from_ports_str_to_list



class TestContainerUtils(TestCase):


    def test_valid_container_name_utility(self):
        assert create_valid_name('test') == 'test'
        assert create_valid_name('test ') == 'test'
        assert create_valid_name('test ciao') == 'test-ciao'
        assert create_valid_name('test-1-') == 'test-1'
        # Try with numerical values 
        assert create_valid_name('1*&%234') == '1-234'
        assert create_valid_name('1*&% -234') == '1-234'
        assert create_valid_name('TESt') == 'test'



    def test_ports_to_list_utility(self):
        assert from_ports_str_to_list('80,443') == [80, 443]
        assert from_ports_str_to_list('80') == [80]
        assert from_ports_str_to_list('62000-62002') == [62000, 62001, 62002]
        assert from_ports_str_to_list('62000-62002,62004') == [62000, 62001, 62002, 62004] 




    # def test_validates_resource_body(self):
    #     from lib.k8s.utils.resource import validate_body
    #     from kubernetes import client
    #     from kubernetes.client.models import V1Namespace

    #     namespace = V1Namespace()
    #     namespace.metadata = client.V1ObjectMeta()
    #     namespace.metadata.name = "test"
    #     namespace.metadata.labels = {
    #         "test": "test"
    #     }

    #     validate_body(namespace.to_dict())

    #     # Test that an exception is raised if the body is invalid
    #     with self.assertRaises(Exception):
    #         validate_body({"test": "test"})
        
