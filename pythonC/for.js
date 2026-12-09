//for文

for(i = 0; i < 5; i++){
    console.log(i);
};

//for..in

let fruits = ["apple", "banana","orange"];

//indexを順番に出力　ー＞注意！
for (let x in fruits){
    console.log(x);
};
//データを順番に出力
for (let x of fruits){
    console.log(x);
};