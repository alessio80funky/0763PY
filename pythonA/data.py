#データ型

#プリミティブ型

name = "John"  # 文字列型 str
age = 30       # 整数型  int
height = 1.75  # 少数型 float
is_student = True  # 真偽値型 bool

#参照型

array = [1, 2, 3, 4, 5]  # リスト型 list

data = {
    "name": "Alice",
    "age": 25,
    "is_student": False
    }  # 辞書型 dict

data_total = (1, 2, 3)  # タプル型 tuple


#がたが違うとできることが変わる

age = 20

print(age + 5)

#print("hello" + 5) 文字列と数値を連結しようとするとエラーになる

print(f"hello + {5}")  # 文字列に変換してから連結する
