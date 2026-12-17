# expense_tracker.py - 第二版：新增總金額計算功能

expenses = []

def add_expense(item, amount):
    expenses.append({"item": item, "amount": amount})
    print(f"已新增：{item} - {amount} 元")

def show_expenses():
    print("\n--- 記帳清單 ---")
    for idx, exp in enumerate(expenses, 1):
        print(f"{idx}. {exp['item']}：{exp['amount']} 元")

def calculate_total():
    total = sum(exp["amount"] for exp in expenses)
    print(f"\n總花費：{total} 元")
    return total

if __name__ == "__main__":
    add_expense("午餐", 120)
    add_expense("飲料", 45)
    show_expenses()
    calculate_total()