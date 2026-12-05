import csv, statistics as st
from pathlib import Path
import os

csv_file_name = input('Enter students score csv file name: ')
base_dir = Path(__file__).resolve().parent.parent.parent
print(base_dir)
path_obj = Path(base_dir/'exercises'/'scores'/f"{csv_file_name}")
print(path_obj)
if path_obj.exists():
    with open(path_obj, 'r') as file:
        reader = csv.DictReader(file)
        students = list(reader)
        scores = [float(student.get('score')) for  student in students]
        print()
        print(f'Mean Score: {st.mean(scores)}')
        print(f"Median Score: {st.median(scores)}")
        top_student = students[0]
        bottom_student = students[-1]
        print(f"""
    
Top Student:
Name:   {top_student.get('name')}
Course: {top_student.get('course')}
Score:  {top_student.get('score')}

Bottom Student:
Name:   {bottom_student.get('name')}
Course: {bottom_student.get('course')}
Score:  {bottom_student.get('score')}
        """)
else:
    print(f"File with name '{csv_file_name}' doesn't exists in the scores directory")
        

