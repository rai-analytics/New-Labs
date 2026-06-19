import pandas as pd
student_name = "Rai Abdul Rehman"
student_id = "bsf2207510"
class_section = "B"
stuent_cgpa = 3.3
join_date = "17-09-2022"
leaving_date = "17-05-2026"
type_of_degree = "Bachelor of Business Administration (BBA) Hons"
is_employed = False
current_salary = None
current_designation = None
last_updated = "2026-05-06"
is_enrolled = True
is_active = True
has_passed = True
data = {
    'Name': ['Haider', 'Abbas', 'Mohammad', 'Ali'],
    'Age': [22, 23, 22, 25],
    'Enrolled': [True, False, True, True],
    'join_Date': ['2023-01-19', 'None', '2023-01-19', '2023-01-19']
}
df = pd.DataFrame(data)
print(df)
print(df.dtypes)
print(student_name,type(student_name))
print(student_id,type(student_id))
print(class_section,type(class_section))
print(stuent_cgpa,type(stuent_cgpa))
print(join_date,type(join_date))
print(leaving_date,type(leaving_date))
print(type_of_degree,type(type_of_degree))
print(is_employed,type(is_employed))
print(current_salary,type(current_salary))
print(current_designation,type(current_designation))
print(last_updated,type(last_updated))
if has_passed:
  print("Student has passed the exam!CONGRATULATIONS")
else:
  print("Student has not passed the exam, NEEDS ATTENTION")