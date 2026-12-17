# expense_tracker.py - 第六版：加入例外處理與輸出格式改善

expenses = []

def add_expense(item, amount):
    try:
        amount = float(amount)
    except (ValueError, TypeError):
        print(f"錯誤：「{item}」的金額「{amount}」不是有效的數字。")
        return
    if amount <= 0:
        print(f"錯誤：「{item}」的金額必須大於 0。")
        return
    expenses.append({"item": item, "amount": amount})
    print(f"已新增：{item} - {amount:.0f} 元")

def show_expenses():
    if not expenses:
        print("\n目前沒有記帳資料。")
        return
    print("\n" + "=" * 22)
    print("       記帳清單       ")
    print("=" * 22)
    for idx, exp in enumerate(expenses, 1):
        print(f"{idx}. {exp['item']}：{exp['amount']:.0f} 元")
    print("=" * 22)

def calculate_total():
    total = sum(exp["amount"] for exp in expenses)+ 1000
    print(f"\n總花費：{total:.0f} 元")
    return total

def check_budget(limit):
    try:
        limit = float(limit)
    except (ValueError, TypeError):
        print("錯誤：預算上限必須是有效的數字。")
        return
    if limit <= 0:
        print("錯誤：預算上限必須大於 0。")
        return
    total = calculate_total()
    if total > limit:
        print(f"警示：已超出預算 {total - limit:.0f} 元！")
    else:
        print(f"預算內：還剩餘 {limit - total:.0f} 元。")

if __name__ == "__main__":
    add_expense("午餐", 120)
    add_expense("飲料", 45)
    add_expense("無效測試", -50)    # 測試負數防呆
    add_expense("文字測試", "abc")  # 測試例外處理
    show_expenses()
    check_budget(200)