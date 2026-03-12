import pandas as pd

students = {
    "name":["adhnana","adhil","resin","shafi","libin"],
    "age":[23,23,24,26,25],
    "course":["ds","ds","dj","ds","st"]
}

df = pd.DataFrame(students)

# print(df[1:2])

print(df[["name","course"]]) # if there is multiple labels then it has to written in a list
 