// array  配列

//                0       1       2
let fruits = ["りんご","バナナ","みかん"];

console.log(fruits[0]);

console.log(fruits[1]);

console.log(fruits);//[ 'りんご', 'バナナ', 'みかん' ]

fruits.push("ブドウ");

console.log(fruits);//[ 'りんご', 'バナナ', 'みかん', 'ブドウ' ]

console.log(fruits[3]);

//object  オブジェクト

let student = {
    name:"佐藤",
    age: 25,
    score: 90
}

console.log(student)//{ name: '佐藤', age: 25, score: 90 }

console.log(student.name)//佐藤

console.log(student.score)//90

//配列の置き換え

colors = ["赤","青","黄色"];

console.log(colors[0]);
console.log(colors[1]);

colors[0] = "緑";

console.log(colors);//[ '緑', '青', '黄色' ]