import pandas as pd

marks = [45, 60, 75, 90, 35, 85]
high_marks = [m for m in marks if m >= 50]
print(high_marks)

data = {
    "name": ["Ali", "Sara", "Ahmed", "Hina"],
    "marks": [75,90,60,85]
}

df = pd.DataFrame(data)
print(df.head(2))
print(df.sort_values(by="marks", ascending=False))