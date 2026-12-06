
#1

i= 0
total = 0
for i in range(101):    # 0〜100
    total += i

print("合計", total)

#2
def is_even(n):
    if n % 2 == 0:
        return True
    else:
        return False
for n in range(0,6):
    print(f"{n}は偶数か？ {is_even(n)}")

#3
def function_seven(n):
    s = n * 7
    return s

for n in range(1, 10):
    print(f"{n}*7は{function_seven(n)}")


#4
def max_of_three(a, b, c):
    if (a > b and a > c):
        return a
    elif (b > a and b > c):
        return b
    else:
        return c
max = max_of_three(3,9,5)
print(f"3,9,5の中で最大値は{max}")

#5
def three_fizz(x):
    if x % 3 == 0:
        return "Fizz"
    else:
        return x

for i in range(1, 31):
    print(f"{three_fizz(i)}")
