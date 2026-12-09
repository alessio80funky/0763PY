#if文

score = 91

if score >= 80:
    print("合格")
else:
    print("不合格")


#elif

if score >= 90:
    print("とてもいいです")
elif score >= 70:
    print("良いです")
elif score >= 50:
    print("もう少し勉強してね")
else:
    print("残念ですね")


#=========================================#

price = 2000
customer = "seinior"

if customer == "student":
    price = price * 0.3
elif customer == "seinior":
    price = price / 2
else:
    price = price

print(f"{customer}の場合は{round(price)}です")