
from django.test import TestCase

from lib.k8s.utils.lock import KubernetesResourceLock as Lock


class KubernetesResourceLockTest(TestCase):


    def test_kubernetes_resource_lock(self):

        lock = Lock("test","test",blocking=False)

        self.assertTrue(lock.acquire())

        self.assertTrue(lock.lock.locked())

        self.assertFalse(lock.acquire())

        lock.release()

        self.assertFalse(lock.lock.locked())

        self.assertTrue(lock.acquire())



