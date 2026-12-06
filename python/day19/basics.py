# 変数と出力
a = 7
b = 2
print(a / b)      # 3.5
print(a // b)     # 3
print(a % b)      # 1
print(a ** b)     # 49(べき乗)

# 条件
if a > 5 and b > 0:
    print("OK")
else:
    print("NG")

# ループ
for i in range(3):       # 0, 1, 2
    print("i =", i)

total = 0
for i in range(1, 6):    # 1〜5
    total += i
print("合計", total)

# 関数
def square(x):
    return x * x

print(square(4))

# f文字列(C++の cout << より簡単に値を埋め込める)
name = "robot"
print(f"{name} の2乗は {square(4)}")