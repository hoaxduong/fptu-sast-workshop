def test_average_score_of_a_term(sign_in):
    response = sign_in("GV01").get("/reports/averages?term=FA26")
    assert response.json == [{"course": "NWC204", "students": 2, "average": 7.25}]


def test_student_cannot_open_the_report(sign_in):
    assert sign_in("SV01").get("/reports/averages?term=FA26").status_code == 403
