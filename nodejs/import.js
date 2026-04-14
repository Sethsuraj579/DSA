const calculate = require('./fs.js')

calculate.addition(5, 10); // 15
calculate.subtraction(10, 5); // 5
calculate.multiplication(5, 10); // 50
calculate.division(10, 5); // 2

const object = require('./oops.js')

const Person = object.Person
const Student = object.Student

const person1 = new Person("Alice", 30);
const person2 = new Person("Bob", 25);

const student1 = new Student("Charlie", 20, "S12345");
const student2 = new Student("David", 22, "S67890");

// accessing the object
console.log(person1.name); // Alice
console.log(person2.age); // 25

console.log(student1.name); // Charlie
console.log(student2.age); // 22

// calling the method
person1.sayHello(); // Hello, my name is Alice
student2.study(); // Charlie is studying.


