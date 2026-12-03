# HW11 第二題：再行銷邀請名單
# 姓名：吳宜蓁　學號：D1399089

# ===== 共用學號輸入設定 =====
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# ===== 原始資料（依固定公式建立）=====
BUDGET = 100 + S
candidates = [
    {"id": f"{student_id}-A", "cost": BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-A", "cost": BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-B", "cost": 1, "unsubscribed": True},
    {"id": f"{student_id}-C", "cost": BUDGET+1, "unsubscribed": False},
    {"id": f"{student_id}-D", "cost": BUDGET-BUDGET//2, "unsubscribed": False},
    {"id": f"{student_id}-E", "cost": 0, "unsubscribed": False},
    {"id": f"{student_id}-F", "cost": 1, "unsubscribed": False},
    {"id": f"{student_id}-G", "cost": 0, "unsubscribed": False},
]

# ===== 測試一、測試二：只調整人數上限 =====
tests = [("測試一", 3), ("測試二", 4)]

for test_name, MAX_SENDS in tests:
    print()
    print("學號", student_id, test_name, "預算", BUDGET, "人數上限", MAX_SENDS)

    # 每組測試都從完整預算、空名單、索引 0 開始
    remaining = BUDGET
    sent_ids = []
    i = 0
    checked = 0

    while i < len(candidates):
        if len(sent_ids) >= MAX_SENDS:
            break                      # 人數已滿，後面的名單不再檢查

        person = candidates[i]
        i += 1                         # 在可能 continue 之前先更新索引
        checked += 1

        if person["id"] in sent_ids:
            print(person["id"], "重複", "剩餘預算", remaining, "成功人數", len(sent_ids))
            continue
        if person["unsubscribed"]:
            print(person["id"], "已退訂", "剩餘預算", remaining, "成功人數", len(sent_ids))
            continue
        if person["cost"] > remaining:
            # 不 break：後面可能有較便宜（甚至免費）的對象
            print(person["id"], "預算不足", "剩餘預算", remaining, "成功人數", len(sent_ids))
            continue

        remaining -= person["cost"]
        sent_ids.append(person["id"])
        print(person["id"], "已發送", "剩餘預算", remaining, "成功人數", len(sent_ids))

    print("成功 ID：", sent_ids)
    print("總花費：", BUDGET - remaining)
    print("剩餘預算：", remaining)
    print("已檢查筆數：", checked)
    print("未檢查筆數：", len(candidates) - checked)
