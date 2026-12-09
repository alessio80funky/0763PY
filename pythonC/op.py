#比較演算子

a = 10
b = 20

print(a == b) #等しいかどうか->False
print(a != b) #等しくないかどうか->True
print(a > b) #aがbより大きいかどうか->False
print(a < b) #aがbより小さいかどうか->True
print(a >= b) #aがb以上かどうか->False
print(a <= b) #aがb以下かどうか->True


#論理演算子
#     True      True
print(a > 5 and b < 30) #True  プログラムはTrueになるためにはすべての条件がTrueでないとだめです
#     True      False
print(a > 5 and b > 30)#False 　一つでもFalseあればプログラム全体はFalseになる

#     True     False
print(a > 5 or b < 10)#True どちらかTrueなら結果Trueです
#     True     True
print(a > 5 or b > 10)#True　全部Trueなら結果Trueです
#     False    False
print(a < 5 or b < 10)#False　全部Falseなら結果Falseです

print(not(a > 5))#否定演算子　元々True -> False


age = 18
score = 75
#    True           False
if age >= 18 and score >= 80:
   print('申し込みができます')
else:
   print('申し込みができません')

#結果はFalse

age = 17
score = 75
#    False         False
if age > 18 or score > 80:
   print('message')
else:
    print('else')

#結果はFalse