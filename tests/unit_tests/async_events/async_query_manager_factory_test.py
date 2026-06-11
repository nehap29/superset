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

from superset.async_events.async_query_manager_factory import AsyncQueryManagerFactory


def test_factory_init_sets_none() -> None:
    factory = AsyncQueryManagerFactory()
    assert factory._async_query_manager is None


@patch("superset.async_events.async_query_manager_factory.load_class_from_name")
def test_factory_init_app(mock_load_class: MagicMock) -> None:
    mock_manager_instance = MagicMock()
    mock_load_class.return_value.return_value = mock_manager_instance

    app = MagicMock()
    app.config = {
        "GLOBAL_ASYNC_QUERY_MANAGER_CLASS": "some.module.ClassName",
    }

    factory = AsyncQueryManagerFactory()
    factory.init_app(app)

    mock_load_class.assert_called_once_with("some.module.ClassName")
    mock_manager_instance.init_app.assert_called_once_with(app)


@patch("superset.async_events.async_query_manager_factory.load_class_from_name")
def test_factory_instance_returns_manager(mock_load_class: MagicMock) -> None:
    mock_manager_instance = MagicMock()
    mock_load_class.return_value.return_value = mock_manager_instance

    app = MagicMock()
    app.config = {
        "GLOBAL_ASYNC_QUERY_MANAGER_CLASS": "some.module.ClassName",
    }

    factory = AsyncQueryManagerFactory()
    factory.init_app(app)

    result = factory.instance()
    assert result is mock_manager_instance
