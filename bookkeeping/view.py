import sqlite3

def list_records():
    conn = sqlite3.connect("ledger.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM records ORDER BY date DESC")
    rows = cursor.fetchall()

    total_income = 0
    total_expense = 0

    for row in rows:
        id, rtype, cat, amt, note, date = row
        print(f"{id}. [{rtype}] {cat} ¥{amt} - {note} ({date})")
        if rtype == "收入":
            total_income += amt
        else:
            total_expense += amt

    balance = total_income - total_expense
    print(f"\n📈 收入总计：¥{total_income:.2f}")
    print(f"📉 支出总计：¥{total_expense:.2f}")
    print(f"💰 当前余额：¥{balance:.2f}")

    conn.close()

if __name__ == "__main__":
    list_records()