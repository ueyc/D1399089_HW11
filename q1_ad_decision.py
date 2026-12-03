# HW11 第一題：廣告素材真的值得加碼嗎？
# 姓名：吳宜蓁　學號：D1399089

# ===== 共用學號輸入設定 =====
student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
S = int(tail)
print("學號：", student_id)
print("學號末三碼：", tail, "資料參數 S：", S)

# ===== 原始資料（依固定公式建立）=====
N = 100 + S
CPA_LIMIT = 80 + S
ads = [
    {"id": f"{student_id}-A", "impressions": 0, "clicks": 0, "spend": 0, "orders": 0},
    {"id": f"{student_id}-B", "impressions": 100*N, "clicks": 2*N, "spend": CPA_LIMIT, "orders": 0},
    {"id": f"{student_id}-C", "impressions": 100*N, "clicks": 2*N, "spend": 2*CPA_LIMIT, "orders": 2},
    {"id": f"{student_id}-D", "impressions": 100*N, "clicks": N*(1+S%2), "spend": CPA_LIMIT, "orders": 2},
    {"id": f"{student_id}-E", "impressions": 100*N, "clicks": 3*N, "spend": 2*CPA_LIMIT + 2*(S%3-1), "orders": 2},
]

# ===== 測試一、測試二：只調整 CTR 門檻，用同一套規則重新計算 =====
tests = [("測試一", 0.02), ("測試二", 0.025)]

for test_name, CTR_MIN in tests:
    print()
    print("學號", student_id, test_name, "CTR門檻", CTR_MIN, "CPA門檻", CPA_LIMIT)
    for ad in ads:
        # 先判斷曝光是否為 0，避免除以零（不用 try/except 代替前置判斷）
        if ad["impressions"] == 0:
            ctr = None
        else:
            ctr = ad["clicks"] / ad["impressions"]

        # 沒有訂單時 CPA 是 None，不可當成 0
        if ad["orders"] > 0:
            cpa = ad["spend"] / ad["orders"]
        else:
            cpa = None

        # 依優先順序決定，每支素材只給一種決策
        if ctr is None:
            decision = "尚無曝光"
        elif ctr >= CTR_MIN and ad["orders"] > 0 and ad["spend"] / ad["orders"] <= CPA_LIMIT:
            # 短路 and：orders 為 0 時不會再計算 spend / orders
            decision = "加碼"
        elif ctr >= CTR_MIN:
            decision = "改落地頁"
        else:
            decision = "換素材"

        print(ad["id"], "CTR", ctr, "CPA", cpa, "決策", decision)
