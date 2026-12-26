def test_student_reads_their_grades(sign_in):
    response = sign_in("SV02").get("/api/students/SV02/grades")
    assert response.json == [{"term": "FA26", "course": "NWC204", "score": 6.0}]


def test_sign_in_is_required(client):
    assert client.get("/api/students/SV02/grades").status_code == 401
