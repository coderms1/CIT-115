# routines.py

'''
This program uses functions with required parameters
to display routines for weekdays and weekends.
'''

lstWeekdays = ["monday", "tuesday", "wednesday", "thursday", "friday"]
lstWeekend = ["saturday", "sunday"]


def weekdayRoutine(sDay):
    print(f"\nYour routine for {sDay}:")
    print("Eat breakfast.")
    print("Pack your backpack.")
    print("Head to class! 📚")


def weekendRoutine(sDay):
    print(f"\nYour routine for {sDay}:")
    print("Sleep in.")
    print("Eat a late breakfast.")
    print("Enjoy some free time! 😎")


sDay = input("What day is it? ").lower().strip()

if sDay in lstWeekdays:
    weekdayRoutine(sDay)
elif sDay in lstWeekend:
    weekendRoutine(sDay)
else:
    print("Please enter a valid day.")
