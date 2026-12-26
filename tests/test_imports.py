import json

ROWS = [["SV01", "FA26", "NWC204", 8.5], ["SV02", "FA26", "NWC204", 6.0]]


def test_lecturer_imports_a_gradebook(sign_in):
    response = sign_in("GV01").post(
        "/grades/import", data={"gradebook": json.dumps(ROWS)}
    )
    assert response.json == {"imported": 2}


def test_malformed_gradebook_is_rejected(sign_in):
    response = sign_in("GV01").post("/grades/import", data={"gradebook": "gASV"})
    assert response.status_code == 400
