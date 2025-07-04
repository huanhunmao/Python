import sqlite3
from datetime import datetime

def safe_input(prompt):
    return input(prompt).encode('utf-8', 'ignore').decode('utf-8')

def add_record():
    rtype = safe_input("类型（收入/支出）：")
    category = safe_input("分类（工资/餐饮等）：")
    amount = float(safe_input("金额："))
    note = safe_input("备注（可选）：")
    date = safe_input("日期（默认今天，回车跳过）：") or datetime.now().strftime("%Y-%m-%d")

    conn = sqlite3.connect("ledger.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO records (type, category, amount, note, date)
        VALUES (?, ?, ?, ?, ?)
    """, (rtype, category, amount, note, date))

    conn.commit()
    conn.close()

    print("✅ 记录添加成功")

if __name__ == "__main__":
    add_record()