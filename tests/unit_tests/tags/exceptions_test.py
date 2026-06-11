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
from marshmallow.validate import ValidationError

from superset.commands.exceptions import CommandException, UpdateFailedError
from superset.tags.exceptions import (
    InvalidTagNameError,
    TagNotFoundError,
    TagUpdateFailedError,
)


def test_invalid_tag_name_error_is_validation_error() -> None:
    error = InvalidTagNameError()
    assert isinstance(error, ValidationError)


def test_invalid_tag_name_error_field_name() -> None:
    error = InvalidTagNameError()
    assert error.kwargs.get("field_name") == "name" or "name" in str(error)


def test_tag_update_failed_error_is_update_failed() -> None:
    error = TagUpdateFailedError()
    assert isinstance(error, UpdateFailedError)


def test_tag_not_found_error_is_command_exception() -> None:
    error = TagNotFoundError()
    assert isinstance(error, CommandException)
