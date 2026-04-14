/* let arr = ["34", "Seth", 45, 56.60,'abc', true, null, undefined, {name: "Seth"}, [1, 2, 3]];
let c = arr[3];
console.log(c);
console.log(arr[6]);
arr[3] =
console.log(arr);
arr.pop();
console.log(arr);
arr.push(200);
console.log(arr);
arr.shift();
console.log(arr);
arr.unshift(0);
console.log(arr);
arr.splice(1, 2);
console.log(arr);
arr.splice(1, 0, 100, 200);
console.log(arr);
arr.splice(1, 1, 300, 400);
console.log(arr);*/

/*let obj = {
    name: "Seth",
    age: 23,
    isStudent: true,
    marks: [45, 56.60, 78],
    address: {
        city: "New York",
        state: "NY"
    },
    greet: function() {
        console.log("Hello, " + this.name);
    }
};
/*console.log(obj.name);
console.log(obj.age);
console.log(obj.address.city);
console.log(obj.marks[1]);
console.log(obj.greet()); // undefined because greet function does not return anything
console.log(obj.greet); // [Function: greet]
obj.greet()  // Hello, Seth
console.log(obj["name"]); // Seth
console.log(obj["age"]); // 23
console.log(obj["address"]["city"]); // New York*/

//let arr = [1, 2, 3, 4, 5];
/*let arr1 = arr.map((x) => x * 2);
console.log(arr1); // [2, 4, 6, 8, 10]
let arr2 = arr.filter((x) => x > 2);
console.log(arr2); // [3, 4, 5]
let arr3 = arr.reduce((acc, x) => acc + x, 0); // acc = x-1 + x-2 + x-3 + ... + x-n
console.log(arr3); // 15
let arr4 = arr.reduceRight((acc, x) => acc + x, 0);
console.log(arr4); // 15
let arr5 = arr.every((x) => x > 0);
console.log(arr5); // true
let arr6 = arr.some((x) => x > 3);
console.log(arr6); // true
let arr7 = arr.find((x) => x > 3);
console.log(arr7); // 4
let arr8 = arr.findIndex((x) => x > 3);
console.log(arr8); // 3
let arr9 = arr.includes(3);
console.log(arr9); // true
let arr10 = arr.indexOf(3);
console.log(arr10); // 2
let arr11 = arr.lastIndexOf(3);
console.log(arr11); // 2
let arr12 = arr.join("-");
console.log(arr12); // 1-2-3-4-5
let arr13 = arr.slice(1, 4);
console.log(arr13); // [2, 3, 4]
let arr14 = arr.slice(-3);
console.log(arr14); // [3, 4, 5]
let arr15 = arr.concat([6, 7, 8]);
console.log(arr15); // [1, 2, 3, 4, 5, 6, 7, 8]
let arr16 = arr.reverse();
console.log(arr16); // [5, 4, 3, 2, 1]
let arr17 = arr.sort((a, b) => a - b);
console.log(arr17); // [1, 2, 3, 4, 5]
let arr18 = arr.sort((a, b) => b - a);
console.log(arr18); // [5, 4, 3, 2, 1]
let arr19 = arr.sort((a, b) => a - b).reverse();
console.log(arr19); // [5, 4, 3, 2, 1]*/

/*let arr = [ 
    {name: "Seth", age: 23, isStudent: true, marks: [45, 56.60, 78], address: {city: "New York", state: "NY"}, greet: function() {console.log("Hello, " + this.name);}},
    {name: "John", age: 25, isStudent: false, marks: [50, 60.60, 80], address: {city: "Los Angeles", state: "CA"}, greet: function() {console.log("Hello, " + this.name);}},
    {name: "Jane", age: 22, isStudent: true, marks: [55, 66.60, 88], address: {city: "Chicago", state: "IL"}, greet: function() {console.log("Hello, " + this.name);}}
]
for (let i = 0; i < arr.length; i++) {
    console.log(arr[i].name); // Seth, John, Jane
    console.log(arr[i].age); // 23, 25, 22
    console.log(arr[i].address.city); // New York, Los Angeles, Chicago
    console.log(arr[i].marks[1]); // 56.60, 60.60, 66.60
    arr[i].greet(); // Hello, Seth, Hello, John, Hello, Jane
}

for(var index in arr) {
    console.log(index + '->' + arr[index]); 
}

for(var index of arr) {
    console.log(index); 
}

for( var [index, value] of arr.entries()) {
    console.log(index + '->' + value); 
}
arr.forEach((element, index) => {
    console.log(index + '->' + element); 
}
)*/