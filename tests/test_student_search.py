"""find_student için birim testleri (senaryo sırasıyla)."""
import copy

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


def test_s8_queries_do_not_change_records_or_order():
    students = copy.deepcopy(STUDENTS)

    find_student(students, "20260002")
    find_student(students, "99999999")
    find_student(students, "")

    assert students == STUDENTS


def test_s8_repeated_query_returns_same_result():
    students = copy.deepcopy(STUDENTS)

    first = find_student(students, "02026004")
    second = find_student(students, "02026004")

    assert first == second == {"student_no": "02026004", "full_name": "Oğuz Eren"}


def test_s8_changing_returned_record_does_not_change_source():
    students = copy.deepcopy(STUDENTS)

    result = find_student(students, "20260001")
    result["full_name"] = "Değiştirilmiş Ad"

    assert students == STUDENTS
