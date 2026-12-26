def test_lecturer_searches_by_course(sign_in):
    response = sign_in("GV01").get("/activity?course=NWC204")
    assert response.text == "2026-12-01 GV01 published NWC204\n"


def test_student_cannot_read_the_log(sign_in):
    assert sign_in("SV01").get("/activity?course=NWC204").status_code == 403
