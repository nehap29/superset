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
from wtforms import Form

from superset.forms import (
    CommaSeparatedListField,
    filter_not_empty_values,
    JsonListField,
)


class JsonListForm(Form):
    items = JsonListField()


class CommaSeparatedForm(Form):
    items = CommaSeparatedListField()


def test_json_list_field_value_empty() -> None:
    form = JsonListForm()
    form.items.data = []
    assert form.items._value() == "[]"


def test_json_list_field_value_with_data() -> None:
    form = JsonListForm()
    form.items.data = ["foo", "bar"]
    assert form.items._value() == '["foo", "bar"]'


def test_json_list_field_process_formdata_valid() -> None:
    form = JsonListForm()
    form.items.process_formdata(['["a", "b", "c"]'])
    assert form.items.data == ["a", "b", "c"]


def test_json_list_field_process_formdata_empty_string() -> None:
    form = JsonListForm()
    form.items.process_formdata([""])
    assert form.items.data == []


def test_json_list_field_process_formdata_empty_list() -> None:
    form = JsonListForm()
    form.items.process_formdata([])
    assert form.items.data == []


def test_comma_separated_field_value_empty() -> None:
    form = CommaSeparatedForm()
    form.items.data = []
    assert form.items._value() == ""


def test_comma_separated_field_value_with_data() -> None:
    form = CommaSeparatedForm()
    form.items.data = ["foo", "bar", "baz"]
    assert form.items._value() == "foo, bar, baz"


def test_comma_separated_field_process_formdata() -> None:
    form = CommaSeparatedForm()
    form.items.process_formdata(["a, b, c"])
    assert form.items.data == ["a", "b", "c"]


def test_comma_separated_field_process_formdata_strips_whitespace() -> None:
    form = CommaSeparatedForm()
    form.items.process_formdata(["  x ,  y  ,  z  "])
    assert form.items.data == ["x", "y", "z"]


def test_comma_separated_field_process_formdata_empty() -> None:
    form = CommaSeparatedForm()
    form.items.process_formdata([])
    assert form.items.data == []


def test_filter_not_empty_values_none() -> None:
    assert filter_not_empty_values(None) is None


def test_filter_not_empty_values_empty_list() -> None:
    assert filter_not_empty_values([]) is None


def test_filter_not_empty_values_all_empty() -> None:
    assert filter_not_empty_values(["", 0, None, False]) is None


def test_filter_not_empty_values_mixed() -> None:
    result = filter_not_empty_values(["hello", "", "world", None])
    assert result == ["hello", "world"]


def test_filter_not_empty_values_all_valid() -> None:
    result = filter_not_empty_values(["a", "b", "c"])
    assert result == ["a", "b", "c"]
