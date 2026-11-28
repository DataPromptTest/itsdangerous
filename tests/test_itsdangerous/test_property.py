from __future__ import annotations

from hypothesis import given
from hypothesis import strategies as st

from itsdangerous.serializer import Serializer
from itsdangerous.url_safe import URLSafeSerializer

json_values = st.recursive(
    st.none() | st.booleans() | st.integers() | st.text(),
    lambda children: st.lists(children) | st.dictionaries(st.text(), children),
    max_leaves=10,
)


@given(json_values)
def test_serializer_round_trip(value: object) -> None:
    serializer = Serializer("secret-key")
    assert serializer.loads(serializer.dumps(value)) == value


@given(json_values)
def test_url_safe_serializer_round_trip(value: object) -> None:
    serializer = URLSafeSerializer("secret-key")
    assert serializer.loads(serializer.dumps(value)) == value
