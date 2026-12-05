import csv, statistics as st
from pathlib import Path
import os



def letter(score):
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

def get_students(file):
    dict_reader = csv.DictReader(file)
    students = list(dict_reader)
    return students

def calculate_stats(students, students_with_numeric_score):
    numeric_scores = [float(i.get('score')) for  i in students_with_numeric_score]
    mean = round(st.mean(numeric_scores), 4)
    median = st.median(numeric_scores)
    lowest = min(numeric_scores)
    highest = max(numeric_scores)
    display_msg = f'''
Total Number of students: {len(students)}
Total Number of students with numeric score: {len(numeric_scores)}
Total Number of students with non-numeric score: {len(students) - len(numeric_scores)}
Mean Score: {mean}
Median Score: {median}
Highest Score: {sorted(students_with_numeric_score,key=lambda i:int(i.get('score')))[-1].get('name')} ({highest})
Lower Score: {sorted(students_with_numeric_score,key=lambda i:int(i.get('score')))[0].get('name')} ({lowest})
'''
    print(display_msg)

    with open('report.txt', 'w') as file:
        file.write('name,score,grade\n')
    with open('report.txt', 'a') as file:
        for student in students_with_numeric_score:
            info = f"{student.get('name')},{student.get('score')},{letter(float(student.get('score')))}\n"
            file.write(info)



        

def main(file_name):
    path_obj = Path(file_name)
    base_dir = Path(__file__).resolve().parent
    os.chdir(base_dir)
    if path_obj.exists():
        with open(file_name, 'r') as file:
            students = get_students(file)
            students_with_numeric_score = list()
            numeric_scores = list()
            students_grade = dict()
            for student in students:
                try:
                    score = float(student.get('score'))
                    numeric_scores.append(score)
                    students_with_numeric_score.append(student)
                    students_grade[student.get('name')] = letter(score)
                except ValueError:
                    print(f"Skipping {student.get('name')}: score '{student.get('score')}' is not a number.\n")
        calculate_stats(students, students_with_numeric_score)
    else:
        print(f"File with name/path '{file_name}' doesn't exist in the gradebook folder.")


file_name = input('Enter the csv file path or name if in the current directory/folder: ')
main(file_name)