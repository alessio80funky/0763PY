//string

let message = "hello javascript";

console.log(message);
console.log(message.toUpperCase())//HELLO JAVASCRIPT
console.log(message.replace("javascript", "world"))//hello world

//number  数値型

let score = 85;
let count = 3;
let height = 180.5;
let average = 90.3;

console.log(typeof(score));//number
console.log(typeof(count));//number
console.log(typeof(height));//number
console.log(typeof(average));//number

result = score / count;
console.log(Math.round(result));//四捨五入メソッド

//boolean  真偽値型

isStudent = true;
isAdult = false;

age = 17;

console.log(isStudent);//true
console.log(isAdult);//false

console.log(age >= 18)//false
console.log(age < 18)//true