# from importlib.resources import Resource
# from typing import List
# import vcr

# from django.test import TestCase

# from lib.k8s.resource import Pod, Resource


# from config import IS_KUBERENETES_POD
# from kubernetes import client, config
# import vcr
# from lib.k8s.resource import Pod

# from lib.k8s.resource.types.namespace import Namespace
# from lib.k8s.resource.types.service import Service



# class KResourceModelHookTestCase(TestCase):
#     """
#     Ensures that Django models are able to create Kubernetes resources when saved
#     """

#     TEST_NAMESPACE = "integration-tests-kresource-creation"
#     _created_resources: List[Resource]

#     def _(self, created_resource):
#         self._created_resources.append(created_resource)
#         return created_resource

#     @vcr.use_cassette("tests/integration/vcr_cassettes/kresource_setup.yaml")
#     @classmethod    
#     def setUpClass(self) -> None:
#         """
#         Create namespace integration tests
#         """
#         self._created_resources = []
#         namespace = Namespace.create(self.TEST_NAMESPACE)
#         self.namespace = self._(self,namespace)


#     @vcr.use_cassette("tests/integration/vcr_cassettes/kresource_teardown.yaml")
#     @classmethod
#     def tearDownClass(self) -> None:
#         """
#         Delete all created resources
#         """
#         for resource in self._created_resources:
#             resource.delete()


#     def test_client_connection(self):
#         """
#         Test that the client is able to connect to the Kubernetes API
#         """
#         if IS_KUBERENETES_POD:
#             config.load_incluster_config()
#         else:
#             config.load_kube_config()
            
#         client.CoreV1Api()

#     @vcr.use_cassette("tests/integration/vcr_cassettes/kresource_pod.yaml")
#     def test_create_pod(self):
#         """
#         Leveraging on hooks, saving the Container model will create a Kubernetes Pod
#         """
#         resource = self._(
#             Pod.create(
#                 image="nginx",
#                 container_name="integration-test-nginx",
#                 name="integration-test-nginx",
#                 namespace=self.TEST_NAMESPACE,
#             )
#         )

#         assert resource.name == "integration-test-nginx"
#         assert resource.namespace == self.TEST_NAMESPACE

#     @vcr.use_cassette("tests/integration/vcr_cassettes/kresource_svc.yaml")
#     def test_create_service(self):
#         """
#         Leveraging on hooks, saving the Container model will create a Kubernetes Pod
#         """
#         resource = self._(
#             Service.create(
#                 name="integration-test-nginx-svc",
#                 namespace=self.TEST_NAMESPACE,
#                 selector={"app": "integration-test-nginx"},
#                 ports=[{
#                     "port": 80,
#                     "targetPort": 80,
#                     "protocol": "TCP",
#                     "name": "http",
#                     "nodePort": 30080,
#                 }],
#                 type="ClusterIP"
                
#             )
#         )

#         assert resource.name == "integration-test-nginx-svc"
#         assert resource.namespace == self.TEST_NAMESPACE
        
        
#     # @vcr.use_cassette("tests/integration/vcr_cassettes/kresource_ingress.yaml")
#     # def test_create_service(self):
#     #     """
#     #     Leveraging on hooks, saving the Container model will create a Kubernetes Pod
#     #     """
#     #     resource = self._(
#     #         Service.create(
#     #             name="integration-test-nginx-svc",
#     #             namespace=self.TEST_NAMESPACE,
#     #             selector={"app": "integration-test-nginx"},
#     #             ports=[{
#     #                 "port": 80,
#     #                 "targetPort": 80,
#     #                 "protocol": "TCP",
#     #                 "name": "http",
#     #                 "nodePort": 30080,
#     #             }],
#     #             type="ClusterIP"
                
#     #         )
#     #     )

#     #     assert resource.name == "integration-test-nginx-svc"
#     #     assert resource.namespace == self.TEST_NAMESPACE