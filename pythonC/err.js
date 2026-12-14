let score = 80;

//if score >= 80 { //波線のところに軽くカーソルをあてるとひんとがでます。
    //'(' expected.
    //console.log("合格")
//}

//C:\Users\xxxx\xxxx\xxxx\0763PY\pythonC\err.js:3
//if score >= 80 {
//   ^^^^^

//SyntaxError: Unexpected identifier 'score'


//try/catch

//let userName = "Alessio"

try{
    console.log("処理を開始します");

    console.log(userName);
}catch(error){
    console.log(`エラー：${error.message}`)
}