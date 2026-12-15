"""find_student için birim testleri (senaryo sırasıyla)."""
from student_data import STUDENTS
from student_search import find_student


def test_s2_finds_ada_deniz_by_number():
    result = find_student(STUDENTS, "20260001")

    assert result == {"student_no": "20260001", "full_name": "Ada Deniz"}



def test_s3_finds_ege_kaya_not_first_record():
    result = find_student(STUDENTS, "20260002")

    assert result == {"student_no": "20260002", "full_name": "Ege Kaya"}



def test_s4_unknown_number_returns_none():
    assert find_student(STUDENTS, "99999999") is None


def test_s5_partial_number_does_not_match():
    assert find_student(STUDENTS, "2026") is None


def test_s6_empty_query_returns_none():
    assert find_student(STUDENTS, "") is None
