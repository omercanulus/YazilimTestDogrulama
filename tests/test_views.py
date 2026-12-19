"""Hazır ilk adım: S1'in yalnızca sayfa başlığı beklentisi.

S1'in diğer kontrollerini ve sonraki senaryoların testlerini siz ekleyiniz.
"""


def test_s1_page_heading(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")

def get_page(client, params=None):
    """Ana sayfayı GET ile istemek ıcın, 200 dondugunu dogrula ve HTMLı ver."""
    response = client.get("/", params or {})
    assert response.status_code == 200
    return response.content.decode("utf-8")


def test_s1_initial_page_has_search_form(client):
    html = get_page(client)

    assert "<form" in html
    assert 'method="get"' in html
    assert 'id="student-no"' in html
    assert 'name="student_no"' in html
    assert 'type="text"' in html
    assert "required" not in html
    assert 'id="search-button"' in html


def test_s1_initial_page_shows_guidance_without_result(client):
    html = get_page(client)

    assert 'id="search-message"' in html
    assert "Öğrenci numarası giriniz." in html
    assert 'id="student-result"' not in html



def test_s2_shows_ada_deniz_card(client):
    html = get_page(client, {"student_no": "20260001"})

    assert "Öğrenci bulundu." in html
    assert 'id="student-result"' in html
    assert 'id="result-student-no">20260001<' in html
    assert 'id="result-full-name">Ada Deniz<' in html



def test_s3_shows_ege_kaya_card(client):
    html = get_page(client, {"student_no": "20260002"})

    assert 'id="result-student-no">20260002<' in html
    assert 'id="result-full-name">Ege Kaya<' in html
    assert "Ada Deniz" not in html



def test_s4_unknown_number_shows_not_found_without_card(client):
    html = get_page(client, {"student_no": "99999999"})

    assert "Öğrenci bulunamadı." in html
    assert 'id="student-result"' not in html


def test_s6_empty_query_shows_guidance_without_card(client):
    html = get_page(client, {"student_no": ""})

    assert "Öğrenci numarası giriniz." in html
    assert "Öğrenci bulunamadı." not in html
    assert 'id="student-result"' not in html


def test_e1_surrounding_spaces_are_ignored(client):
    html = get_page(client, {"student_no": "  20260001  "})

    assert "Öğrenci bulundu." in html
    assert 'id="result-full-name">Ada Deniz<' in html


def test_e1_only_spaces_counts_as_empty_query(client):
    html = get_page(client, {"student_no": "   "})

    assert "Öğrenci numarası giriniz." in html
    assert 'id="student-result"' not in html
