from lashtest import tag


def test_tags_are_applied_before_execution(pytestconfig):
    pytestconfig.addinivalue_line("markers", "smoke: smoke tests")
    pytestconfig.addinivalue_line("markers", "api: API tests")

    @tag("smoke", "api")
    def test_get_user(client):
        return client.get("/user")

    marks = getattr(test_get_user, "pytestmark", [])
    assert {mark.name for mark in marks} == {"smoke", "api"}
