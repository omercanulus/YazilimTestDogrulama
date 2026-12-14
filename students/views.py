from django.shortcuts import render

from student_data import STUDENTS
from student_search import find_student


def search(request):
    """Öğrenci sorgulama sayfasını gösterir ve GET sorgusunu işler."""
    student = None
    message = "Öğrenci numarası giriniz."
    student_no = request.GET.get("student_no")

    if student_no is not None:
        student = find_student(STUDENTS, student_no)
        if student:
            message = "Öğrenci bulundu."
        else:
            message = "Öğrenci bulunamadı."

    context = {"student": student, "student_no": student_no or "", "message": message}
    return render(request, "students/search.html", context)