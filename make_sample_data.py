import os
import random
import pandas as pd

random.seed(1)

FIRST_NAMES = ["Nora", "Liam", "Maya", "Omar", "Zara", "Ethan", "Layla",
               "Ryan", "Sofia", "Adam", "Hana", "Leo", "Mina", "Kian", "Dina",
               "Samir", "Tara", "Felix", "Iris", "Jonas", "Lena", "Mateo",
               "Nadia", "Oscar", "Pia", "Rami", "Sana", "Theo", "Uma", "Yusuf"]
LAST_NAMES = ["Hart", "Cole", "Reed", "Khan", "Lane", "Stone",
              "Wells", "Frost", "Park", "Dale", "Brooks", "Chase",
              "Dunn", "Ellis", "Flynn", "Grant", "Hayes", "Ivey",
              "Jarvis", "Keane", "Lowe", "Marsh", "Nash", "Oakes",
              "Price", "Quinn", "Rowe", "Shaw", "Tate", "Vance"]
CLASSES = ["1st", "2nd"]
TEXT_SCORES = ["absent", "ninety", "N/A", "eighty five"]

os.makedirs("sample_input", exist_ok=True)


def make_row():
    name = random.choice(FIRST_NAMES) + " " + random.choice(LAST_NAMES)
    cls = random.choice(CLASSES)
    score = random.randint(40, 100)
    return [name, cls, score]


def make_messy(name, cls, score):
    if random.random() < 0.15:
        name = name + " "
    r = random.random()
    if r < 0.10:
        name = name.lower()
    elif r < 0.15:
        name = name.upper()
    if random.random() < 0.10:
        cls = cls.upper()
    if random.random() < 0.05:
        score = random.choice(TEXT_SCORES)
    return [name, cls, score]


for number in range(1, 6):
    clean = [make_row() for i in range(40)]
    rows = [make_messy(*r) for r in clean]

    for i in range(2):
        rows.append(make_messy(*random.choice(clean)))

    for i in range(2):
        position = random.randint(0, len(rows))
        rows.insert(position, [None, None, None])

    df = pd.DataFrame(rows, columns=["Name", "Class", "Score"])
    df.to_excel("sample_input/class_" + str(number) + ".xlsx", index=False)
    print("Created class_" + str(number) + ".xlsx with", len(df), "rows")