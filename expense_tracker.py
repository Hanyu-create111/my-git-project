# expense_tracker.py - 第一版：基礎新增與顯示功能

expenses = []

def add_expense(item, amount):
    expenses.append({"item": item, "amount": amount})
    print(f"已新增：{item} - {amount} 元")

def show_expenses():
    print("\n--- 記帳清單 ---")
    for idx, exp in enumerate(expenses, 1):
        print(f"{idx}. {exp['item']}：{exp['amount']} 元")

if __name__ == "__main__":
    add_expense("午餐", 120)
    add_expense("飲料", 45)
    show_expenses()