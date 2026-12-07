#ベーシックなコード
print("Hello, World!")

#変数

message = "こんにちは！" #変数ー＞パイソンの場合は宣言なし
print(message)

pi = 3.14 #定数ー＞パイソンの場合は変数のみ

name = "佐藤"
age = 20

print(name)
print(age)
print(f"私の名前は{name}です。年齢は{age}歳です。") #f文字列

#関数

def say_hello():
    print("こんにちは！")

say_hello()


#引数ありの関数と戻り値ありの関数
 
tanka = 1000
kosu = 3

def calc_subtota(a, b):
    return a * b

subtotal = calc_subtota(tanka, kosu)
total = subtotal * 1.1 #消費税10％
shipping = 500 + total

print(f"小計：{subtotal}円")
print(f"合計：{round(total)}円")#round()四捨五入を行うメソッドです
print(f"送料込み合計：{round(shipping)}円")


