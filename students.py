#!/usr/bin/env python3
# students.py
# نمونه‌ی ساده برای مدیریت و مرتب‌سازی لیست دانشجوها

from dataclasses import dataclass, asdict
from typing import List, Literal
import json

SortKey = Literal["firstname", "lastname", "sid"]

@dataclass
class Student:
    firstname: str
    lastname: str
    sid: str

class StudentManager:
    def __init__(self, initial: List[Student] = None):
        self.students: List[Student] = list(initial) if initial else []

    def add(self, firstname: str, lastname: str, sid: str) -> None:
        """اضافه کردن دانشجو (شبیه .add/.append)"""
        self.students.append(Student(firstname, lastname, sid))

    def extend_from_list_of_dicts(self, lst: List[dict]) -> None:
        """اضافه کردن چند دانشجو از لیستی از دیکشنری‌ها"""
        for d in lst:
            self.add(d["firstname"], d["lastname"], d["sid"])

    def sort_by(self, key: SortKey, reverse: bool = False) -> List[Student]:
        """
        برمی‌گرداند لیست مرتب‌شده بر اساس key.
        stable sort پایتون تضمین می‌کند که ترتیب برابرها حفظ شود.
        """
        if key not in ("firstname", "lastname", "sid"):
            raise ValueError("key must be 'firstname', 'lastname' or 'sid'")
        return sorted(self.students, key=lambda s: getattr(s, key).lower(), reverse=reverse)

    def print_table(self, lst: List[Student] = None) -> None:
        """پرینت زیبا (ستونی)"""
        lst = lst if lst is not None else self.students
        print(f"{'Firstname':<15} {'Lastname':<15} {'SID':<12}")
        print("-" * 44)
        for s in lst:
            print(f"{s.firstname:<15} {s.lastname:<15} {s.sid:<12}")

    def to_json(self) -> str:
        return json.dumps([asdict(s) for s in self.students], ensure_ascii=False, indent=2)

# --- نمونهٔ استفاده ---
def demo():
    mgr = StudentManager([
        Student("Ali", "Karimi", "401123456"),
        Student("Sara", "Ahmadi", "401987654"),
    ])

    # Developers: اضافه کردن اطلاعات خودشون (می‌تونی چند بار این رو صدا بزنی)
    mgr.add("Parsa", "Darsarayi", "402001234")
    mgr.add("Ali", "Zarifi", "402005678")
    mgr.add("Zahra", "Ahmadi", "402009999")

    print("=== Original ===")
    mgr.print_table()

    print("\n=== Sorted by firstname ===")
    by_first = mgr.sort_by("firstname")
    mgr.print_table(by_first)

    print("\n=== Sorted by lastname ===")
    by_last = mgr.sort_by("lastname")
    mgr.print_table(by_last)

    print("\n=== Sorted by sid ===")
    by_sid = mgr.sort_by("sid")
    mgr.print_table(by_sid)

    # اگر خواستی خروجی JSON هم بگیری:
    # print("\nJSON:")
    # print(mgr.to_json())

if __name__ == "__main__":
    demo()
