def test_lecturer_finds_a_student_by_name(sign_in):
    response = sign_in("GV01").get("/students/search?name=Binh")
    assert response.json == [{"id": "SV02", "full_name": "Tran Thi Binh"}]


def test_student_cannot_search(sign_in):
    assert sign_in("SV01").get("/students/search?name=Binh").status_code == 403
