

"""
Test that redis connection is working properly
"""

from django.test import TestCase
import redis

import time



from lib.cache.redis import redis_client



class RedisTest(TestCase):

    def test_redis_connection(self):

        assert redis_client.ping()