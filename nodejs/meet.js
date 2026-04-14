// This code defines two person objects with properties and methods, and a function to log their names and greetings.
let person = {
    name: "John",
    age: 30,
    greet: function() {
        console.log("Hello, my name is " + this.name);
    }
}

let person2 = { 
    name: "Jane",
    age: 25,
    greet: function() {  
        console.log("Hello, my name is " + this.name);
    }
}

function meet(person1, person2) {  // This function takes two person objects as arguments and logs their names and greetings
    console.log("Meeting between " + person1.name + " and " + person2.name);

    // call the greet method of each person object
    person1.greet();
    person2.greet();
}

meet(person, person2)

let greet = function(name, age) {  // This function takes a name and age as arguments and logs a greeting message
    console.log("Hello, my name is " + this.name + " and I am " + age + " years old.");
}

greet.call(person2, "Jane", 25)  // This calls the greet function with the person2 object
greet.apply(person2,["John", 30])  // This calls the greet function with the person object

let greet2 = greet.bind(person2, "Jane", 25)  // This binds the greet function to the person2 object
console.log(greet2)  // This logs the bound function bind function is used to create a new function with a specific context
greet2()  // This calls the bound function, which logs the greeting message with the person2 object context