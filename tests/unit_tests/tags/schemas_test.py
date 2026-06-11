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
from marshmallow import ValidationError

from superset.tags.schemas import (
    TagGetResponseSchema,
    TagObjectSchema,
    TagPostBulkSchema,
    TagPostSchema,
    TagPutSchema,
)


def test_tag_get_response_schema() -> None:
    schema = TagGetResponseSchema()
    result = schema.load({"id": 1, "name": "my-tag", "type": "custom"})
    assert result["id"] == 1
    assert result["name"] == "my-tag"
    assert result["type"] == "custom"


def test_tag_object_schema_valid() -> None:
    schema = TagObjectSchema()
    result = schema.load({"name": "test-tag"})
    assert result["name"] == "test-tag"


def test_tag_object_schema_empty_name() -> None:
    schema = TagObjectSchema()
    with pytest.raises(ValidationError):
        schema.load({"name": ""})


def test_tag_object_schema_with_description() -> None:
    schema = TagObjectSchema()
    result = schema.load({"name": "tag1", "description": "A description"})
    assert result["description"] == "A description"


def test_tag_object_schema_with_objects_to_tag() -> None:
    schema = TagObjectSchema()
    result = schema.load(
        {"name": "tag1", "objects_to_tag": [["dashboard", 1], ["chart", 2]]}
    )
    assert len(result["objects_to_tag"]) == 2


def test_tag_post_schema_inherits_tag_object() -> None:
    schema = TagPostSchema()
    result = schema.load({"name": "new-tag"})
    assert result["name"] == "new-tag"


def test_tag_put_schema_inherits_tag_object() -> None:
    schema = TagPutSchema()
    result = schema.load({"name": "updated-tag"})
    assert result["name"] == "updated-tag"


def test_tag_post_bulk_schema() -> None:
    schema = TagPostBulkSchema()
    result = schema.load(
        {"tags": [{"name": "tag-a"}, {"name": "tag-b", "description": "desc"}]}
    )
    assert len(result["tags"]) == 2
    assert result["tags"][0]["name"] == "tag-a"
    assert result["tags"][1]["description"] == "desc"
