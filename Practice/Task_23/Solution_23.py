import pandas as pd

names= ["Ali", "Sara", "Ahmed", "Hina"]
marks = [85, 65,90,55]
students = {
    "name": names,
    "marks":marks
}

names.append("Usman")
marks.append(70)

df = pd.DataFrame(students)

print(df[df["marks"]>=70])
print(len(df))
