import pytest


@pytest.mark.parametrize("sort", ["id", "name"])
def test_lecturer_can_sort_the_list(sign_in, sort):
    response = sign_in("GV01").get(f"/students?sort={sort}")
    assert [row["id"] for row in response.json] == ["SV01", "SV02"]


def test_unknown_sort_key_is_rejected(sign_in):
    response = sign_in("GV01").get("/students?sort=id;DROP TABLE users")
    assert response.status_code == 400
