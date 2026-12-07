#string  文字列型

message = "hello python"

print(message)
print(message.upper())#HELLO PYTHON
print(message.replace("python", "world"))#hello world

#int (integer -> 完全なる) & float（浮き）  整数・所数

score = 85
count = 3
height = 180.5
average = 90.3

print(type(score))#<class 'int'>
print(type(count))#<class 'int'>
print(type(height))#<class 'float'>
print(type(average))#<class 'float'>

result = score / count
print(round(result))#四捨五入メソッド それ以外のメソッドはインストールする必要がある

# bool  真偽値型

isStudent = True
isAdult = False

age = 17

print(isStudent)#True
print(isAdult)#False

print(age >= 18)#False
print(age < 18)#True

