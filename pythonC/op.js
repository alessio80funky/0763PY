//比較演算子

let a = 10;
let b = 20;

console.log(a === b)//等しいかどうか ->  注意：==　はあまり使わない
console.log(a !== b)//等しくないかどうか->  注意：!=　はあまり使わない
console.log(a > b)//aがbより大きいかどうか
console.log(a < b)//がbより小さいかどうか
console.log(a >= b)//aがb以上かどうか
console.log(a <= b)//aがb以下かどうか


//論理演算子

console.log(a > 5 && b < 30)//true
console.log(a > 5 && b > 30)//false

console.log(a > 5 || b < 10)//true
console.log(a > 5 || b > 10)//true
console.log(a < 5 || b < 10)//false

console.log(!(a > 5))//否定演算子　元々true -> false