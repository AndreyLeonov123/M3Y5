from datetime import datetime
from django.core.management.base import BaseCommand
from schedule_app.models import Subject, Teacher, SchoolClass, Student, Schedule, Grade


class Command(BaseCommand):
    help = "Консольный интерфейс керування шкільним розкладом"

    def handle(self, *args, **options):
        while True:
            print("\n1. Додати предмет\n2. Додати вчителя\n3. Додати клас\n4. Додати учня\n5. Додати заняття\n6. Додати оцінку\n0. Вихід")
            choice = input("Оберіть дію: ").strip()
            if choice == "1":
                name = input("Назва предмета: ").strip()
                desc = input("Опис: ").strip()
                if Subject.objects.filter(name__iexact=name).exists():
                    print("Вже існує.")
                else:
                    Subject.objects.create(name=name, description=desc)
                    print("Збережено.")
            elif choice == "2":
                fn, ln, subj_name = input("Ім'я: ").strip(), input("Прізвище: ").strip(), input("Предмет: ").strip()
                subj = Subject.objects.filter(name__iexact=subj_name).first()
                if not subj:
                    print("Предмет не знайдено.")
                else:
                    Teacher.objects.create(first_name=fn, last_name=ln, subject=subj)
                    print("Збережено.")
            elif choice == "3":
                name, year = input("Клас: ").strip(), int(input("Рік: ").strip())
                if SchoolClass.objects.filter(name__iexact=name, year=year).exists():
                    print("Вже існує.")
                else:
                    SchoolClass.objects.create(name=name, year=year)
                    print("Збережено.")
            elif choice == "4":
                fn, ln = input("Ім'я: ").strip(), input("Прізвище: ").strip()
                cls_name, year = input("Клас: ").strip(), int(input("Рік: ").strip())
                cls_obj = SchoolClass.objects.filter(name__iexact=cls_name, year=year).first()
                if not cls_obj:
                    print("Клас не знайдено.")
                else:
                    Student.objects.create(first_name=fn, last_name=ln, school_class=cls_obj)
                    print("Збережено.")
            elif choice == "5":
                day = input("День тижня: ").strip()
                t = datetime.strptime(input("Час (ГГ:ХХ): ").strip(), "%H:%M").time()
                subj = Subject.objects.filter(name__iexact=input("Предмет: ").strip()).first()
                cls_obj = SchoolClass.objects.filter(name__iexact=input("Клас: ").strip(), year=int(input("Рік: ").strip())).first()
                teacher = Teacher.objects.filter(last_name__iexact=input("Прізвище вчителя: ").strip()).first()
                if not (subj and cls_obj and teacher):
                    print("Перевірте предмет, клас і вчителя.")
                else:
                    Schedule.objects.create(day_of_week=day, start_time=t, subject=subj, school_class=cls_obj, teacher=teacher)
                    print("Збережено.")
            elif choice == "6":
                student = Student.objects.filter(last_name__iexact=input("Прізвище учня: ").strip()).first()
                subj = Subject.objects.filter(name__iexact=input("Предмет: ").strip()).first()
                val = int(input("Оцінка: ").strip())
                dt = datetime.strptime(input("Дата (РРРР-ММ-ДД): ").strip(), "%Y-%m-%d").date()
                if not (student and subj):
                    print("Учня або предмет не знайдено.")
                else:
                    Grade.objects.create(student=student, subject=subj, value=val, date=dt)
                    print("Збережено.")
            elif choice == "0":
                break
