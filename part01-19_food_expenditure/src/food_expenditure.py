# Write your solution here
eat_freq = int(input("How many times a week do you eat at the student cafeteria?"))
lunch_price = float(input("The price of a typical student lunch?"))
grocery_spent = float(input("How much money do you spend on groceries in a week?"))
weekly_cafeteria_expense = eat_freq * lunch_price
weekly_grocery_expense = grocery_spent
total_weekly_expend = weekly_cafeteria_expense + weekly_grocery_expense
daily_expend = (total_weekly_expend) / 7
print("Average food expenditure:")
print(f"Daily: {daily_expend} euros")
print(f"Weekly: {grocery_spent + (eat_freq * lunch_price)} euros")