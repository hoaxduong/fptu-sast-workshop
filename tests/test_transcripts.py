def test_download_a_transcript(sign_in):
    response = sign_in("SV01").get("/transcripts/download?file=SV01.txt")
    assert response.status_code == 200
    assert "NWC204 8.5" in response.text
