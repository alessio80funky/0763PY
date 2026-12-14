score = 80

#if score >= 80
    #print("合格")

    #File "C:\Users\xxxx\xxxx\xxxx\0763PY\pythonC\err.py", line 3
    #if score >= 80
    #              ^
#SyntaxError: expected ':'


#try/except

#userName = "alessio"

try:
    print("処理を開始します")

    print(userName)
except Exception as error: #自動的にエラーのメッセージ出すための書き方（英語）
    print(f"エラー：{error}")
    