import base64
import pickle

ROWS = [["SV01", "FA26", "NWC204", 8.5], ["SV02", "FA26", "NWC204", 6.0]]


def test_lecturer_imports_a_gradebook(sign_in):
    exported = base64.b64encode(pickle.dumps(ROWS)).decode()
    response = sign_in("GV01").post("/grades/import", data={"gradebook": exported})
    assert response.json == {"imported": 2}
