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
import logging
from unittest.mock import MagicMock

import pytest

from superset.stats_logger import (
    BaseStatsLogger,
    DummyStatsLogger,
    StatsdStatsLogger,
)


def test_base_stats_logger_key_with_prefix() -> None:
    logger = DummyStatsLogger(prefix="myprefix")
    assert logger.key(".metric") == "myprefix.metric"


def test_base_stats_logger_key_without_prefix() -> None:
    logger = DummyStatsLogger(prefix="")
    assert logger.key("metric") == "metric"


def test_base_stats_logger_incr_raises() -> None:
    with pytest.raises(NotImplementedError):
        BaseStatsLogger().incr("key")


def test_base_stats_logger_decr_raises() -> None:
    with pytest.raises(NotImplementedError):
        BaseStatsLogger().decr("key")


def test_base_stats_logger_timing_raises() -> None:
    with pytest.raises(NotImplementedError):
        BaseStatsLogger().timing("key", 1.0)


def test_base_stats_logger_gauge_raises() -> None:
    with pytest.raises(NotImplementedError):
        BaseStatsLogger().gauge("key", 1.0)


def test_dummy_stats_logger_incr(caplog: pytest.LogCaptureFixture) -> None:
    logger = DummyStatsLogger()
    with caplog.at_level(logging.DEBUG, logger="superset.stats_logger"):
        logger.incr("test_key")
    assert "test_key" in caplog.text


def test_dummy_stats_logger_decr(caplog: pytest.LogCaptureFixture) -> None:
    logger = DummyStatsLogger()
    with caplog.at_level(logging.DEBUG, logger="superset.stats_logger"):
        logger.decr("test_key")
    assert "test_key" in caplog.text


def test_dummy_stats_logger_timing(caplog: pytest.LogCaptureFixture) -> None:
    logger = DummyStatsLogger()
    with caplog.at_level(logging.DEBUG, logger="superset.stats_logger"):
        logger.timing("test_key", 123.45)
    assert "test_key" in caplog.text
    assert "123.45" in caplog.text


def test_dummy_stats_logger_gauge(caplog: pytest.LogCaptureFixture) -> None:
    logger = DummyStatsLogger()
    with caplog.at_level(logging.DEBUG, logger="superset.stats_logger"):
        logger.gauge("test_key", 42.0)
    assert "test_key" in caplog.text


def test_statsd_stats_logger_with_client() -> None:
    mock_client = MagicMock()
    logger = StatsdStatsLogger(statsd_client=mock_client)
    logger.incr("test")
    mock_client.incr.assert_called_once_with("test")


def test_statsd_stats_logger_decr() -> None:
    mock_client = MagicMock()
    logger = StatsdStatsLogger(statsd_client=mock_client)
    logger.decr("test")
    mock_client.decr.assert_called_once_with("test")


def test_statsd_stats_logger_timing() -> None:
    mock_client = MagicMock()
    logger = StatsdStatsLogger(statsd_client=mock_client)
    logger.timing("test", 100.5)
    mock_client.timing.assert_called_once_with("test", 100.5)


def test_statsd_stats_logger_gauge() -> None:
    mock_client = MagicMock()
    logger = StatsdStatsLogger(statsd_client=mock_client)
    logger.gauge("test", 99.9)
    mock_client.gauge.assert_called_once_with("test", 99.9)
