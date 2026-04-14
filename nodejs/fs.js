/*function greet(name) {
    console.log("Hello, " + name);
}
greet("Seth"); // Hello, Seth
 
console.log(a); // undefined
var a = 10; // hoisting
console.log(a); // 10

console.log(add(5, 10)); 
function add(x, y) {
    return x + y;
} // function declaration*/

var add = function(x, y) { // function expression
    return x + y;
}
console.log(add(5, 10));


/*let test1 = (x, y) => {
    return x + y;
} // explicit return arrow function
let test2 = (x, y) => x + y; // implicit return arrow function
let test3 = x => x + 10; // single parameter arrow function
let test4 = () => 10; // no parameter arrow function

console.log(test1(5, 10)); // 15
console.log(test2(3, 10)); // 13
console.log(test3(5)); // 15
console.log(test4()); // 10
console.log(test1(5, 10) + test2(3, 10)); // 28
console.log(test3(5) + test4()); // 25*/

// method chaining
/*let str = "Hello, World!";
let result = str.toLowerCase().replace("hello", "hi").concat(" How are you?").trim();
console.log(result); // hi, world! How are you?*/

// template literals

/*let name = "Seth";
console.log(`Hello,
World! ${name}`); // Hello, World! Seth
let age = 23;
let address = "New York, NY";*/

/*function add(x, y) {
    console.log(x + y);
}
function subtract(x, y) {
    console.log(x - y);
}

function multiply(x, y) {
    console.log( x * y);
}

function divide(x, y) {
    console.log(x / y);
}

/*let result1 = calculate(add, 5, 10);    // 15
let result2 = calculate(subtract, 10, 5); // 5
let result3 = calculate(multiply, 5, 10); // 50
let result4 = calculate(divide, 10, 5);   // 2

console.log(result1); // 15
console.log(result2); // 5
console.log(result3); // 50 
console.log(result4); // 2*/

// IIFE (Immediately Invoked Function Expression)
/*(function() {
    console.log("This is an IIFE");
})();*/

// IIFE with parameters
/*(function(name) {
    console.log("Hello, " + name);
})("Seth"); // Hello, Seth*/

// IIFE with return value
/*let result = (function(x, y) {
    return x + y;
})(5, 10); // 15
console.log(result)*/

// IIFE with closure
/*function outerFunction() {
    let outerVariable = "I am outside!";
    return function innerFunction() {
        console.log(outerVariable);
    }
}
let innerFunc = outerFunction();
innerFunc(); // I am outside!*/

// modularization
/*module.exports = {
    addition: add,
    subtraction: subtract,
    multiplication: multiply,
    division: divide
};*/
