#variant 3
#Daily Calorie Budget Tracker
budget = int(input("Enter your daily colorie budget: "))
print(f"Welcome! Daily budget: {budget} kcal")
if budget>=2500:
    print("User tpe: Athlete")
else:
    print("User type: Standart")
colories_consumed = 0
colories_burned = 0
while True:
    print("[1] Log meal  [2] Log workout  [3] Check status  [4] Exit")
    ur_choice=int(input("Your choice: "))
    if ur_choice == 1:
        meal_colories=int(input("Enter meal calories: "))
        colories_consumed+=meal_colories
        print(f"Meal logged. Total consumed: {colories_consumed} kcal")
    elif ur_choice == 2:
        colories_burned2=int(input("Enter colories burned: "))
        colories_burned+=colories_burned2
        if colories_burned>=colories_consumed:
            print(f"Cannot log: burned calories ({colories_burned2}) exceed total consumed ({colories_consumed}).")
        elif colories_burned2<0:
            print("Invalid amount. Please enter a positive value.")
        else:
            print(f"Workout logged. Total burned: {colories_burned} kcal")
        
    elif ur_choice == 3:
        net_colories = colories_consumed - colories_burned
        remaining=budget-net_colories
        print(f"Consumed: {colories_consumed} kcal" "\n" f"Burned: {colories_burned} kcal" "\n" f"Net: {net_colories} kcal" "\n" f"Remaining budget: {remaining} kcal")
    elif ur_choice == 4:
        print(f"Session ended. Consumed: {colories_consumed} kcal | Burned: {colories_burned} kcal | Net: {net_colories} kcal")
    else:
        print("Error message!!!")


