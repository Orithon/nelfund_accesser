# 1st April 2026

def student_access_fund_analyzer(students):

    accessed = 0
    no_access_students = []
    number_of_students = len(students)

    for student in students:
        if student.get("accessed"):
            accessed += 1
        else:
            no_access_students.append(student.get("name","Unknown"))

    not_accessed = number_of_students - accessed

    if number_of_students == 0:
        percent_not_accessed = 0
    else:
        percent_not_accessed =( not_accessed / number_of_students) * 100

    return_dict = {
        "Total Students": number_of_students,
        "Accessed": accessed,
        "Not Accessed": not_accessed,
        "Percent Not Accessed": round(percent_not_accessed,2),
        "Students without access" : no_access_students
    }

    return return_dict


student_list = [
    {"name":"Tunde", "accessed": True},
    {"name":"Ben", "accessed": False},
    {"name":"Benanaih", "accessed": False}
]
print(student_access_fund_analyzer(student_list))


