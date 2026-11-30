def collect_codes(raw_codes, saved=None):
  result = []
  if saved is not None:
    for code in saved:
      if code not in result:
        result.append(code)

  for item in raw_codes:
    cleaned = item.strip().upper()
    if cleaned and cleaned not in result:
      result.append(cleaned)

  return result


student_id = input("請輸入完整學號：").strip().upper()
tail = student_id[-3:]
a = int(student_id[-3])
b = int(student_id[-2])
c = int(student_id[-1])
s = a + b + c

saved = ["BASE"]
raw_a = [" welcome" + tail + " ", "WELCOME" + tail, "   "]
raw_b = [" new" + tail + " ", " vip" + tail]

activity_a = collect_codes(raw_a, saved=saved)
activity_b = collect_codes(raw_b)

print(f"學號：{student_id}")
print("活動A：", activity_a)
print("活動B：", activity_b)
print("原始saved：", saved)
print("原始raw_a：", raw_a)
print("空資料：", collect_codes([]))