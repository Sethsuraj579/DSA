//console.log("hello world!, Welcome to my fist javaScript program")

/*let a= 17;
console.log(a);
let b= 20;
console.log(a*b);
let c= a+b;
console.log(c);*/


const a = 10;
const b = a*a

// imperative programming
/*let isEven;
if (b % 2 == 0) {
    isEven = true;
}
else {
    isEven = false;
} 
console.log(isEven); */

// declarative programming
/*const isEven = (b) => b % 2 == 0 ? true : false;
console.log(isEven(b));*/

// create a pure function
/*const isEven = (b) => b % 2 == 0 ? true : false;
console.log(isEven(b));*/
// create a pure function with a default parameter
/*const isEven = (b = 0) => b % 2 == 0 ? true : false;
console.log(isEven(b));*/

// create a pure function with a default parameter and a callback function
/*const isEven = (b = 0, callback) => {
    if (callback) {
        return callback(b);
    }
    return b % 2 == 0 ? true : false;
}
console.log(isEven(b, (b) => b % 2 == 0 ? true : false));*/

/*function printfirstmessage(name, mcback) {
    console.log(name)
    //MessageChannel(mcback) // this is a callback function
    mcback("suraj") // this is a callback function
}
function printsecondmessage(name) {
    console.log("hello world!, Welcome to my second javaScript program")
}
printfirstmessage("hello", printsecondmessage) // this is a callback function*/

/*const isEven = (b) => {
    return b % 2 == 0
}

let printresult = (evenfn, b) => {
    if (evenfn(b)) {
        console.log(`${b} even number`)
    } else {
        console.log("odd number")
    }
}
printresult(isEven, 16)*/
