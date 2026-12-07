//ベーシックなコード
console.log("Hello, World!");

//変数と定数の宣言

let message = "こんにちは！"; 
console.log(message);

const pi = 3.14; //定数

let name = "佐藤";
let age = 20;

console.log(name);
console.log(age);
console.log(`私の名前は${name}です。年齢は${age}歳です。`); //テンプレート文字列

//関数

function sayHello() {
    console.log("こんにちは！");
};
sayHello();
//関数に渡す値を引数と呼ぶ（a, b）
let number1 = 10;
let number2 = 20;

function add(a, b) {
    return a + b; //戻り値 returnは関数の処理結果を返す

}

const result = add(number1, number2);
console.log(`5 + 3 = ${result}`);

//============================//

let tanka = 1700;
let kosu = 20;

function calc_subtotal(price, quantity) {
    return price * quantity;
};

const subtotal = calc_subtotal(tanka, kosu);
const total = subtotal * 1.1; //消費税10％
const shipping = 400 + total; //送料400円

console.log(`小計: ${subtotal}円`);//小計: 34000円
console.log(`合計: ${total}円`);//合計: 37400円
console.log(`送料込み合計: ${shipping}円`);//送料込み合計: 37800円

