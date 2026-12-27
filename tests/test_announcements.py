def test_search_counts_matches(sign_in):
    page = sign_in("SV01").get("/announcements/search?q=NWC204").text
    assert "Results for NWC204" in page
    assert "1 found" in page


def test_preview_shows_the_title(sign_in):
    response = sign_in("GV01").post(
        "/announcements/preview", data={"title": "Exam moved"}
    )
    assert response.text == "<h1>Exam moved</h1>"
