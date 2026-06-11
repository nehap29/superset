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
import pytest

from superset.errors import (
    ERROR_TYPES_TO_ISSUE_CODES_MAPPING,
    ErrorLevel,
    ISSUE_CODES,
    SupersetError,
    SupersetErrorType,
)


def test_superset_error_type_values() -> None:
    assert SupersetErrorType.FRONTEND_CSRF_ERROR == "FRONTEND_CSRF_ERROR"
    assert SupersetErrorType.GENERIC_DB_ENGINE_ERROR == "GENERIC_DB_ENGINE_ERROR"
    assert SupersetErrorType.SYNTAX_ERROR == "SYNTAX_ERROR"


def test_error_level_values() -> None:
    assert ErrorLevel.INFO == "info"
    assert ErrorLevel.WARNING == "warning"
    assert ErrorLevel.ERROR == "error"


def test_superset_error_post_init_adds_issue_codes() -> None:
    error = SupersetError(
        message="Test error",
        error_type=SupersetErrorType.GENERIC_DB_ENGINE_ERROR,
        level=ErrorLevel.ERROR,
    )
    assert error.extra is not None
    assert "issue_codes" in error.extra
    expected_codes = ERROR_TYPES_TO_ISSUE_CODES_MAPPING[
        SupersetErrorType.GENERIC_DB_ENGINE_ERROR
    ]
    assert len(error.extra["issue_codes"]) == len(expected_codes)
    for issue in error.extra["issue_codes"]:
        assert "code" in issue
        assert "message" in issue
        assert issue["code"] in expected_codes


def test_superset_error_post_init_preserves_existing_extra() -> None:
    error = SupersetError(
        message="Test error",
        error_type=SupersetErrorType.GENERIC_DB_ENGINE_ERROR,
        level=ErrorLevel.ERROR,
        extra={"custom_key": "custom_value"},
    )
    assert error.extra is not None
    assert error.extra["custom_key"] == "custom_value"
    assert "issue_codes" in error.extra


def test_superset_error_post_init_no_issue_codes_for_unmapped_type() -> None:
    error = SupersetError(
        message="Test error",
        error_type=SupersetErrorType.FRONTEND_CSRF_ERROR,
        level=ErrorLevel.ERROR,
    )
    assert error.extra is None


def test_superset_error_to_dict_with_extra() -> None:
    error = SupersetError(
        message="Something went wrong",
        error_type=SupersetErrorType.GENERIC_BACKEND_ERROR,
        level=ErrorLevel.ERROR,
        extra={"detail": "more info"},
    )
    result = error.to_dict()
    assert result["message"] == "Something went wrong"
    assert result["error_type"] == SupersetErrorType.GENERIC_BACKEND_ERROR
    assert "extra" in result
    assert result["extra"]["detail"] == "more info"


def test_superset_error_to_dict_without_extra() -> None:
    error = SupersetError(
        message="CSRF error",
        error_type=SupersetErrorType.FRONTEND_CSRF_ERROR,
        level=ErrorLevel.WARNING,
    )
    result = error.to_dict()
    assert result["message"] == "CSRF error"
    assert result["error_type"] == SupersetErrorType.FRONTEND_CSRF_ERROR
    assert "extra" not in result


def test_issue_codes_are_populated() -> None:
    assert len(ISSUE_CODES) > 0
    assert 1000 in ISSUE_CODES
    assert 1002 in ISSUE_CODES


def test_error_types_to_issue_codes_mapping_consistency() -> None:
    for error_type, codes in ERROR_TYPES_TO_ISSUE_CODES_MAPPING.items():
        assert isinstance(error_type, SupersetErrorType)
        for code in codes:
            assert code in ISSUE_CODES, (
                f"Issue code {code} for {error_type} not found in ISSUE_CODES"
            )


@pytest.mark.parametrize(
    "error_type,expected_code_count",
    [
        (SupersetErrorType.RESULTS_BACKEND_ERROR, 3),
        (SupersetErrorType.CONNECTION_ACCESS_DENIED_ERROR, 2),
        (SupersetErrorType.GENERIC_DB_ENGINE_ERROR, 1),
    ],
)
def test_superset_error_issue_code_counts(
    error_type: SupersetErrorType, expected_code_count: int
) -> None:
    error = SupersetError(
        message="test",
        error_type=error_type,
        level=ErrorLevel.ERROR,
    )
    assert error.extra is not None
    assert len(error.extra["issue_codes"]) == expected_code_count
