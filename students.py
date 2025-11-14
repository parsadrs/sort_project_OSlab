# students.py
from dataclasses import dataclass, asdict
from typing import List, Literal

SortKey = Literal["firstname", "lastname", "sid"]

@dataclass
class Student:
    firstname: str
    lastname: str
    sid: str

class StudentManager:
    def __init__(self):
        self.students: List[Student] = []

    def add(self, firstname: str, lastname: str, sid: str):
        self.students.append(Student(firstname, lastname, sid))

    def sort_by(self, key: SortKey):
        return sorted(self.students, key=lambda s: getattr(s, key).lower())

    def print_table(self, lst: List[Student] = None):
        lst = lst if lst else self.students
        print(f"{'Firstname':<15} {'Lastname':<15} {'SID':<12}")
        print("-"*44)
        for s in lst:
            print(f"{s.firstname:<15} {s.lastname:<15} {s.sid:<12}")
if __name__ == "__main__":
    # ساخت یک instance از StudentManager
    mgr = StudentManager()

    # Developers: اضافه کردن دانشجوها
    mgr.add("Parsa", "Darsarayi", "1402012268156")
    mgr.add("Daniyal", "Ebrat", "1402012268155")
    mgr.add("yo", "ya", "1402012268150")

    # نمایش جدول اصلی
    print("=== Original List ===")
    mgr.print_table()

    # نمایش مرتب‌سازی بر اساس firstname
    print("\n=== Sorted by firstname ===")
    mgr.print_table(mgr.sort_by("firstname"))

    # نمایش مرتب‌سازی بر اساس lastname
    print("\n=== Sorted by lastname ===")
    mgr.print_table(mgr.sort_by("lastname"))

    # نمایش مرتب‌سازی بر اساس SID
    print("\n=== Sorted by SID ===")
    mgr.print_table(mgr.sort_by("sid"))            