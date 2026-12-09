//if文

let score = 91;

if(score >= 80){
    console.log("合格")
}else{
    console.log("不合格")
}

//else if

if(score >= 90){
    console.log("とてもいいです")
}else if(score >= 70){
    console.log("良いです")
}else if(score >= 50){
    console.log("もう少し勉強してね")
}else{
    console.log("残念ですね")
}


//==================================//

let price = 2000;
let customer = "seinior";

if(customer === "student"){
    price = price * 0.3;
}else if (customer === "seinior"){
    price = price / 2;
}else{
     price = price;
}

console.log(`${customer}の場合は${price}です`)