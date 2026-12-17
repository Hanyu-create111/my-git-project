# expense_tracker.py - 第四版：改善預算檢查並增加輸入驗證

expenses = []

def add_expense(item, amount):
    if not isinstance(amount, (int, float)) or amount <= 0:
        print(f"錯誤：「{item}」的金額必須是大於 0 的數字。")
        return
    expenses.append({"item": item, "amount": amount})
    print(f"已新增：{item} - {amount} 元")

def show_expenses():
    if not expenses:
        print("\n目前沒有記帳資料。")
        return
    print("\n--- 記帳清單 ---")
    for idx, exp in enumerate(expenses, 1):
        print(f"{idx}. {exp['item']}：{exp['amount']} 元")

def calculate_total():
    total = sum(exp["amount"] for exp in expenses)
    print(f"\n總花費：{total} 元")
    return total

def check_budget(limit):
    if not isinstance(limit, (int, float)) or limit <= 0:
        print("錯誤：預算上限必須是大於 0 的數字。")
        return
    total = calculate_total()
    if total > limit:
        print(f"警示：已超出預算 {total - limit} 元！")
    else:
        print(f"預算內：還剩餘 {limit - total} 元。")

if __name__ == "__main__":
    add_expense("午餐", 120)
    add_expense("飲料", 45)
    add_expense("無效測試", -50)  # 測試輸入驗證
    show_expenses()
    check_budget(200)