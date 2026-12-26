def test_grades_require_sign_in(client):
    assert client.get("/").status_code == 401


def test_wrong_password_is_rejected(client):
    response = client.post("/login", data={"user_id": "SV01", "password": "nope"})
    assert response.status_code == 401


def test_student_sees_only_their_own_grades(sign_in):
    page = sign_in("SV02").get("/").text
    assert "NWC204" in page
    assert "6.0" in page
    assert "8.5" not in page


def test_sign_out_ends_the_session(sign_in):
    client = sign_in("SV01")
    client.post("/logout")
    assert client.get("/").status_code == 401
