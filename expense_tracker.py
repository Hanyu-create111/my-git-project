# expense_tracker.py - 第三版：新增預算檢查功能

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

def check_budget(limit):
    total = calculate_total()
    if total > limit:
        print(f"警示：已超出預算 {total - limit} 元！")
    else:
        print(f"預算內：還剩餘 {limit - total} 元。")

if __name__ == "__main__":
    add_expense("午餐", 120)
    add_expense("飲料", 45)
    show_expenses()
    check_budget(200)