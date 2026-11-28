from itsdangerous import URLSafeSerializer


def test_url_safe_round_trip_keeps_nested_values() -> None:
    serializer = URLSafeSerializer("secret-key")
    value = {"id": 7, "tags": ["a", "b"], "meta": {"active": True}}
    assert serializer.loads(serializer.dumps(value)) == value
