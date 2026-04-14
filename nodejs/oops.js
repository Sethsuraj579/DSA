// using this keywword to access the object
/*function Person(name, age) {
    this.name = name;
    this.age = age;
    this.sayHello = function() {
        console.log("Hello, my name is " + this.name);
    };
}   
// creating an object
const person4 = new Person("Alice", 30);
const person5 = new Person("Bob", 25);
// accessing the object
console.log(person1.name); // Alice
console.log(person2.age); // 25

// calling the method
person1.sayHello(); // Hello, my name is Alice*/

class Person {
    constructor(name, age) {
        this.name = name;
        this.age = age;
    }
    sayHello() {
        console.log("Hello, my name is " + this.name);
    }
}
// creating an object
const person1 = new Person("Alice", 30);
const person2 = new Person("Bob", 25);
// accessing the object
console.log(person1.name); // Alice
console.log(person2.age); // 25

// calling the method
person1.sayHello(); // Hello, my name is Alice

class Student extends Person {
    constructor(name, age, studentId) {
        super(name, age); // calling the parent constructor
        this.studentId = studentId;
    }
    study() {
        console.log(this.name + " is studying.");
    }
}

// creating an object
/*const student1 = new Student("Charlie", 20, "S12345");
const student2 = new Student("David", 22, "S67890");
// accessing the object
console.log(student1.name); // Charlie
console.log(student2.age); // 22

// calling the method
student1.sayHello(); // Hello, my name is Charlie
student2.study(); // Charlie is studying.*/

module.exports= {
    Person: Person,
    Student: Student
};
