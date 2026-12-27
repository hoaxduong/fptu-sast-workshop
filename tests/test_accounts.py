def test_reset_code_has_six_digits(sign_in):
    client = sign_in("SV01")
    assert client.post("/account/reset-code").json == {"status": "sent"}
    with client.session_transaction() as session:
        assert len(session["reset_code"]) == 6


def test_library_sync_returns_a_digest(sign_in):
    response = sign_in("SV01").post("/account/library-sync", data={"password": "x"})
    assert len(response.json["digest"]) == 32
