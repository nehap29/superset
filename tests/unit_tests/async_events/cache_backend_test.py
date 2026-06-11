# Licensed to the Apache Software Foundation (ASF) under one
# or more contributor license agreements.  See the NOTICE file
# distributed with this work for additional information
# regarding copyright ownership.  The ASF licenses this file
# to you under the Apache License, Version 2.0 (the
# "License"); you may not use this file except in compliance
# with the License.  You may obtain a copy of the License at
#
#   http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing,
# software distributed under the License is distributed on an
# "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
# KIND, either express or implied.  See the License for the
# specific language governing permissions and limitations
# under the License.
from unittest.mock import MagicMock, patch

from superset.async_events.cache_backend import (
    RedisCacheBackend,
)


@patch("superset.async_events.cache_backend.redis.Redis")
@patch("superset.async_events.cache_backend.RedisCache.__init__", return_value=None)
def test_redis_cache_backend_set(
    mock_parent_init: MagicMock, mock_redis: MagicMock
) -> None:
    mock_client = MagicMock()
    mock_redis.return_value = mock_client

    backend = RedisCacheBackend(host="localhost", port=6379)
    backend.set("key", "value", ex=60)
    mock_client.set.assert_called_once_with(
        "key", "value", ex=60, px=None, nx=False, xx=False
    )


@patch("superset.async_events.cache_backend.redis.Redis")
@patch("superset.async_events.cache_backend.RedisCache.__init__", return_value=None)
def test_redis_cache_backend_delete(
    mock_parent_init: MagicMock, mock_redis: MagicMock
) -> None:
    mock_client = MagicMock()
    mock_redis.return_value = mock_client

    backend = RedisCacheBackend(host="localhost", port=6379)
    backend.delete("key1", "key2")
    mock_client.delete.assert_called_once_with("key1", "key2")


@patch("superset.async_events.cache_backend.redis.Redis")
@patch("superset.async_events.cache_backend.RedisCache.__init__", return_value=None)
def test_redis_cache_backend_publish(
    mock_parent_init: MagicMock, mock_redis: MagicMock
) -> None:
    mock_client = MagicMock()
    mock_redis.return_value = mock_client

    backend = RedisCacheBackend(host="localhost", port=6379)
    backend.publish("channel", "message")
    mock_client.publish.assert_called_once_with("channel", "message")


@patch("superset.async_events.cache_backend.redis.Redis")
@patch("superset.async_events.cache_backend.RedisCache.__init__", return_value=None)
def test_redis_cache_backend_pubsub(
    mock_parent_init: MagicMock, mock_redis: MagicMock
) -> None:
    mock_client = MagicMock()
    mock_redis.return_value = mock_client

    backend = RedisCacheBackend(host="localhost", port=6379)
    backend.pubsub()
    mock_client.pubsub.assert_called_once()


@patch("superset.async_events.cache_backend.redis.Redis")
@patch("superset.async_events.cache_backend.RedisCache.__init__", return_value=None)
def test_redis_cache_backend_xadd(
    mock_parent_init: MagicMock, mock_redis: MagicMock
) -> None:
    mock_client = MagicMock()
    mock_redis.return_value = mock_client

    backend = RedisCacheBackend(host="localhost", port=6379)
    backend.xadd("stream", {"key": "val"})
    mock_client.xadd.assert_called_once_with("stream", {"key": "val"}, "*", None)


@patch("superset.async_events.cache_backend.redis.Redis")
@patch("superset.async_events.cache_backend.RedisCache.__init__", return_value=None)
def test_redis_cache_backend_xrange(
    mock_parent_init: MagicMock, mock_redis: MagicMock
) -> None:
    mock_client = MagicMock()
    mock_redis.return_value = mock_client

    backend = RedisCacheBackend(host="localhost", port=6379)
    backend.xrange("stream")
    mock_client.xrange.assert_called_once_with(
        "stream", "-", "+", RedisCacheBackend.MAX_EVENT_COUNT
    )


@patch("superset.async_events.cache_backend.redis.Redis")
@patch("superset.async_events.cache_backend.RedisCache.__init__", return_value=None)
def test_redis_cache_backend_xrange_with_count(
    mock_parent_init: MagicMock, mock_redis: MagicMock
) -> None:
    mock_client = MagicMock()
    mock_redis.return_value = mock_client

    backend = RedisCacheBackend(host="localhost", port=6379)
    backend.xrange("stream", count=50)
    mock_client.xrange.assert_called_once_with("stream", "-", "+", 50)


@patch("superset.async_events.cache_backend.redis.Redis")
@patch("superset.async_events.cache_backend.RedisCache.__init__", return_value=None)
def test_redis_cache_backend_from_config(
    mock_parent_init: MagicMock, mock_redis: MagicMock
) -> None:
    config = {
        "CACHE_REDIS_HOST": "redis.example.com",
        "CACHE_REDIS_PORT": 6380,
        "CACHE_REDIS_DB": 2,
        "CACHE_REDIS_PASSWORD": "secret",
        "CACHE_KEY_PREFIX": "myprefix",
        "CACHE_DEFAULT_TIMEOUT": 600,
        "CACHE_REDIS_SSL": True,
        "CACHE_REDIS_USER": "myuser",
    }
    backend = RedisCacheBackend.from_config(config)
    assert isinstance(backend, RedisCacheBackend)


@patch("superset.async_events.cache_backend.redis.Redis")
@patch("superset.async_events.cache_backend.RedisCache.__init__", return_value=None)
def test_redis_cache_backend_from_config_defaults(
    mock_parent_init: MagicMock, mock_redis: MagicMock
) -> None:
    backend = RedisCacheBackend.from_config({})
    assert isinstance(backend, RedisCacheBackend)
