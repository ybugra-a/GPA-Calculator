import pandas as pd

df = pd.read_csv(r"note_data.csv")
note_dictionary = dict(zip(df['100luk'], df['4luk']))

Lesson_note_over_4 = []
Lesson_credits_pool = []
Lessons_name, Lessons_note, Lessons_credit = [], [], []

print("Enter \"q\" to quit.")

while True:
    #Info input
    Lesson_name = input("Lesson Name: ")
    if Lesson_name == "q":
        break
    Lesson_note = int(input("Lesson Note: "))
    if Lesson_note == "q":
        break
    Lesson_credit = int(input("Lesson Credit: "))
    if Lesson_credit == "q":
        break

    #Getting infos to array
    Lessons_name.append(Lesson_name)
    Lessons_note.append(Lesson_note)
    Lessons_credit.append(Lesson_credit)

    #Convertion
    Converted_note = note_dictionary.get(Lesson_note, "Couldn't find note")

    #Arrays
    Lesson_note_over_4.append(Converted_note)
    Lesson_credits_pool.append(Lesson_credit)

def GPA_calculation(Lesson_note_over_4, Lesson_credits_pool): #GPA Calculation part

    total_credit = 0
    GPA_pool = 0

    for note, credit in zip(Lesson_note_over_4, Lesson_credits_pool):
        total_credit += credit
        GPA_pool += (credit * note)

    GPA = GPA_pool / total_credit
    return GPA

for name, note, credit in zip(Lessons_name, Lessons_note, Lessons_credit):
    print("\n------------------------\n")
    print(f"Lesson Name: {name}")
    print(f"Lesson Note: {note}")
    print(f"Lesson Credit: {credit}")
print("\nGPA : ", GPA_calculation(Lesson_note_over_4, Lesson_credits_pool))