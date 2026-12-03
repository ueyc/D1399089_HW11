# HW11 第三題：折扣碼轉換報表
# 姓名：吳宜蓁　學號：D1399089

# ===== 共用學號輸入設定 =====
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# ===== 原始資料（依固定公式建立）=====
records = [
    {"id": f"{student_id}-R1", "visits": 40+S, "raw_orders": str(4+S%3)},
    {"id": f"{student_id}-R2", "visits": 20+S, "raw_orders": "0"},
    {"id": f"{student_id}-R3", "visits": 30+S, "raw_orders": ""},
    {"id": f"{student_id}-R4", "visits": 10+S, "raw_orders": None},
    {"id": f"{student_id}-R5", "visits": 10+S, "raw_orders": "-1"},
    {"id": f"{student_id}-R6", "visits": 2, "raw_orders": "3"},
    {"id": f"{student_id}-R7", "visits": 0, "raw_orders": "0"},
    {"id": f"{student_id}-R8", "visits": 10+S, "raw_orders": "2.5"},
    {"id": f"{student_id}-R9", "visits": 10+S, "raw_orders": str(2+S%2)},
]

# ===== 測試一、測試二：測試二只把 R6 的 visits 改成 3 =====
for test_name in ["測試一", "測試二"]:
    if test_name == "測試二":
        records[5]["visits"] = 3       # 模擬來源資料更正

    print()
    print("學號", student_id, test_name, "R6設定", records[5])

    # 每次都從零開始統計
    counts = {"有效": 0, "缺漏": 0, "格式錯誤": 0, "範圍錯誤": 0}
    total_visits = 0
    total_orders = 0

    for record in records:
        visits = record["visits"]
        raw = record["raw_orders"]

        if raw is None:                # 缺漏：不轉型、不納入統計
            counts["缺漏"] += 1
            print(record["id"], "缺漏")
            continue

        try:
            orders = int(raw)
        except ValueError:             # 只捕捉轉型錯誤（含空字串、"2.5"）
            counts["格式錯誤"] += 1
            print(record["id"], "格式錯誤")
            continue

        if not (0 <= orders <= visits):
            counts["範圍錯誤"] += 1
            print(record["id"], "範圍錯誤")
            continue

        # 有效資料："0" 是合法的 0
        counts["有效"] += 1
        total_visits += visits
        total_orders += orders
        if visits > 0:
            rate = orders / visits
        else:
            rate = None
        print(record["id"], "有效", "兌換次數", orders, "單筆轉換率", rate)

    if total_visits > 0:
        overall_rate = total_orders / total_visits
    else:
        overall_rate = None

    print("四類筆數：", counts, "合計", sum(counts.values()), "／資料筆數", len(records))
    print("有效總到站人次：", total_visits)
    print("有效總兌換次數：", total_orders)
    print("加總轉換率：", overall_rate)
