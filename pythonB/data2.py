#list  配列

#            0        1        2
fruits = ["りんご","バナナ","みかん"]

print(fruits[0])

print(fruits[1])

print(fruits)#['りんご', 'バナナ', 'みかん']

fruits.append("ブドウ")

print(fruits)#['りんご', 'バナナ', 'みかん', 'ブドウ']

print(fruits[3])

#dict  辞書型

student = {
    "name":"佐藤",
    "age": 25,
    "score": 90
}

print(student)#{'name': '佐藤', 'age': 25, 'score': 90}

print(student["name"])#佐藤

print(student["score"])#90

#tuple  タプル

colors = ("赤","青","黄色")

print(colors[0])#赤
print(colors[1])#青

colors[0] = "緑"#タプルの場合は代入できません

print(colors)


#=============================================================#

#配列の置き換え

colors2 = ["赤","青","黄色"]

print(colors2[0])#赤
print(colors2[1])#青

colors2[0] = "緑"

print(colors2)#['緑', '青', '黄色']