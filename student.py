def get_student(name, usn, college, city, email):
    return {
        "name": name.strip(),
        "usn": usn.strip().upper(),
        "college": college.strip(),
        "city": city.strip(),
        "email": email.strip().lower(),
    }


if _name_ == "_main_":
    s = get_student(
        input("Name: "),
        input("USN: "),
        input("College: "),
        input("City: "),
        input("Email: "),
    )
    print(s)
from student import get_student


def test_get_student():
    s = get_student("Sanjana Bagodi", "01fe25ica048", "KLE Tech", "Hubballi", "Sanjana@Example.com")
    assert s == {
        "name": "Sanjana Bagodi",
        "usn": "01FE25ICA048",
        "college": "KLE Tech",
        "city": "Hubballi",
        "email": "sanjana@example.com",
    }