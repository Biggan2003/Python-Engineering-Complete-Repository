# 🐍 Python Engineering — 05. Object-Oriented Programming

> **Purpose:** Learn Python Object-Oriented Programming from absolute
> fundamentals to advanced Python object-model concepts.
>
> This chapter is intentionally detailed. Every major concept includes a
> clear definition, mental model, syntax, examples, behaviour, common
> mistakes, and engineering perspective.
>
> **Language:** English only.

------------------------------------------------------------------------

# 🎯 What You Should Be Able to Do After This Chapter

By the end of this chapter, you should be able to:

``` text
Understand what an object really is
        ↓
Create and design classes
        ↓
Model state and behaviour
        ↓
Use instance/class/static methods correctly
        ↓
Understand inheritance and polymorphism
        ↓
Use composition when inheritance is inappropriate
        ↓
Design encapsulated APIs
        ↓
Use abstraction and protocols
        ↓
Understand properties and descriptors
        ↓
Understand Python's data model
        ↓
Customize operators with dunder methods
        ↓
Understand object identity, equality, and hashing
        ↓
Understand MRO and super()
        ↓
Use dataclasses and __slots__
        ↓
Understand class creation and metaclasses
        ↓
Apply professional OOP design principles
```

------------------------------------------------------------------------

# 📚 Complete OOP Roadmap

``` text
05. Object-Oriented Programming
│
├── 01. OOP Fundamentals
│   ├── What is OOP?
│   ├── Object
│   ├── Class
│   ├── State
│   ├── Behaviour
│   └── Identity
│
├── 02. Classes & Objects
│   ├── Class Definition
│   ├── Object Creation
│   ├── self
│   ├── Attributes
│   ├── Methods
│   └── Object Lifecycle
│
├── 03. Initialization & Construction
│   ├── __new__
│   ├── __init__
│   ├── __del__
│   └── Construction Flow
│
├── 04. Attributes & Methods
│   ├── Instance Attributes
│   ├── Class Attributes
│   ├── Instance Methods
│   ├── Class Methods
│   └── Static Methods
│
├── 05. Inheritance
│   ├── Single Inheritance
│   ├── Multilevel Inheritance
│   ├── Multiple Inheritance
│   ├── Method Overriding
│   └── super()
│
├── 06. Polymorphism
│   ├── Method Polymorphism
│   ├── Duck Typing
│   ├── Structural Thinking
│   └── Protocol-Based Design
│
├── 07. Encapsulation
│   ├── Public Attributes
│   ├── _internal Convention
│   ├── __name Mangling
│   └── Controlled Access
│
├── 08. Abstraction
│   ├── Abstract Interfaces
│   ├── ABC
│   ├── abstractmethod
│   └── Protocols
│
├── 09. Properties
│   ├── @property
│   ├── Getter
│   ├── Setter
│   ├── Deleter
│   └── Computed Attributes
│
├── 10. Python Data Model
│   ├── Dunder Methods
│   ├── __str__
│   ├── __repr__
│   ├── __eq__
│   ├── __hash__
│   ├── __len__
│   ├── __contains__
│   ├── __getitem__
│   ├── __call__
│   └── Operator Overloading
│
├── 11. MRO & Multiple Inheritance
│   ├── Method Resolution Order
│   ├── C3 Linearization
│   ├── super()
│   └── Cooperative Inheritance
│
├── 12. Composition & Design
│   ├── Composition
│   ├── Aggregation
│   ├── Dependency Injection
│   ├── Coupling
│   └── Cohesion
│
├── 13. Dataclasses
│   ├── @dataclass
│   ├── field()
│   ├── frozen
│   ├── slots
│   └── post_init
│
├── 14. __slots__
│   ├── Attribute Storage
│   ├── Memory Optimization
│   └── Trade-offs
│
├── 15. Descriptors
│   ├── __get__
│   ├── __set__
│   ├── __delete__
│   └── Descriptor Protocol
│
├── 16. Metaclasses
│   ├── type
│   ├── Class Creation
│   ├── Custom Metaclasses
│   └── __init_subclass__
│
├── 17. Advanced Object Concepts
│   ├── Identity vs Equality
│   ├── Mutability
│   ├── Copying
│   ├── Hashability
│   ├── Callable Objects
│   └── Object Introspection
│
└── 18. Professional OOP Design
    ├── SOLID
    ├── Composition over Inheritance
    ├── Interface Design
    ├── Dependency Inversion
    ├── Testing
    └── Maintainability
```

------------------------------------------------------------------------

# 🧠 01. What Is Object-Oriented Programming?

**Object-Oriented Programming (OOP) is a programming paradigm in which a
program is designed around objects that combine state and behaviour.**\
An object represents some entity or concept, while its attributes
describe its state and its methods describe what it can do.\
Instead of thinking only in terms of a sequence of functions, OOP lets
us model a system as interacting objects with defined responsibilities.\
In Python, OOP is deeply integrated with the language because classes,
functions, modules, and even built-in values are represented as objects.

Example:

``` python
class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def study(self):
        print(f"{self.name} is studying.")


student = Student("Alice", 23)

print(student.name)
student.study()
```

Think:

``` text
Student
│
├── State
│   ├── name
│   └── age
│
└── Behaviour
    └── study()
```

### Real-World Analogy

A **class** is like a blueprint for a house.

The blueprint describes:

``` text
rooms
doors
windows
structure
```

An actual house built from that blueprint is an **object**.

Multiple houses can be created from the same blueprint, while each house
can have different state such as:

``` text
wall_color
owner
address
furniture
```

------------------------------------------------------------------------

# 👤 02. What Is an Object?

**An object is a concrete runtime entity that has identity, state, and
behaviour.**\
Its state is represented by values associated with the object, while its
behaviour is provided through methods and supported protocols.\
Every object has an identity that distinguishes that particular object
from other objects, even when two objects contain equal values.\
In Python, essentially everything you work with at runtime — integers,
strings, lists, functions, classes, and instances — is an object.

Example:

``` python
name = "Alice"
numbers = [1, 2, 3]
```

Both are objects:

``` text
"Alice"
→ str object

[1, 2, 3]
→ list object
```

You can inspect an object's type and identity:

``` python
print(type(name))
print(id(name))
```

------------------------------------------------------------------------

# 🏗️ 03. What Is a Class?

**A class is a Python object that defines a structure and behaviour from
which instances can be created.**\
It provides a namespace where methods, attributes, and other class-level
definitions can be stored.\
When an instance is created, Python uses the class to determine how
attributes and methods should behave.\
A class is therefore more than a simple blueprint: it is itself a
runtime object participating in Python's object model.

Example:

``` python
class Student:

    def study(self):
        print("Studying...")
```

The class defines behaviour, but no specific student instance exists
until we create one:

``` python
student = Student()
```

------------------------------------------------------------------------

# 🧩 04. Class vs Object

``` text
CLASS
→ definition / template / type

OBJECT
→ actual runtime instance
```

Example:

``` python
class Car:
    pass


car1 = Car()
car2 = Car()
```

Here:

``` text
Car
→ class

car1
→ object

car2
→ object
```

Both objects belong to the same class:

``` python
print(type(car1) is Car)
print(type(car2) is Car)
```

------------------------------------------------------------------------

# 🧠 05. The Three Core Properties of an Object

A useful conceptual model is:

``` text
OBJECT
│
├── Identity
│   └── Which object is this?
│
├── State
│   └── What data does it currently contain?
│
└── Behaviour
    └── What can it do?
```

Example:

``` python
class BankAccount:

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
```

For:

``` python
account = BankAccount("Alice", 1000)
```

we have:

``` text
Identity
→ this particular account object

State
→ owner = "Alice"
→ balance = 1000

Behaviour
→ deposit()
```

------------------------------------------------------------------------

# 🔑 06. Object Identity

**Object identity answers the question: "Is this exactly the same
object?"**\
Python provides the `is` operator for identity comparison, which checks
whether two references point to the same object.\
Identity is different from equality because two separate objects can
contain the same value while still being different objects.\
Identity becomes especially important when dealing with mutable objects,
sentinels, object lifecycle, and checks such as `value is None`.

Example:

``` python
a = [1, 2, 3]
b = a
c = [1, 2, 3]

print(a is b)   # True
print(a is c)   # False
print(a == c)   # True
```

Remember:

``` text
is
→ same object?

==
→ equal value/meaning?
```

------------------------------------------------------------------------

# 🏷️ 07. Attributes

**An attribute is a named value associated with an object or class.**\
Attributes are commonly used to represent object state, configuration,
metadata, or class-level information.\
Python resolves attribute access dynamically through mechanisms
involving the instance, class, inheritance hierarchy, and descriptors.\
Because attributes are dynamic in Python, an object can often gain or
change attributes during its lifetime unless its design restricts that
behaviour.

Example:

``` python
class Student:

    def __init__(self, name):
        self.name = name


student = Student("Alice")

print(student.name)
```

Here:

``` text
name
→ attribute
```

------------------------------------------------------------------------

# ⚙️ 08. Methods

**A method is a function associated with a class that is intended to
operate through the class's object model.**\
Instance methods normally receive the current object through the first
parameter, conventionally named `self`.\
Class methods receive the class through `cls`, while static methods
receive neither automatically.\
Methods provide the behavioural side of an object and are one of the
main ways OOP keeps related operations close to the data they operate
on.

Example:

``` python
class Student:

    def study(self):
        print("Studying")


student = Student()

student.study()
```

------------------------------------------------------------------------

# 👤 09. `self`

**`self` is the conventional name for the first parameter of an instance
method and represents the current instance on which that method
operates.**\
It allows the method to access instance attributes and call other
instance methods through that particular object.\
Python does not reserve the word `self`; another name can technically be
used, but using `self` is the universal professional convention.\
When you write `student.study()`, Python effectively supplies the
`student` object as the first argument to the method.

Example:

``` python
class Student:

    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"I am {self.name}.")


student = Student("Alice")

student.introduce()
```

Conceptually:

``` python
student.introduce()
```

is closely related to:

``` python
Student.introduce(student)
```

------------------------------------------------------------------------

# 🏗️ 10. `__new__()` and `__init__()`

**`__new__()` is responsible for creating or returning an instance,
while `__init__()` initializes an instance after it has been created.**\
This distinction is important because object creation and object
initialization are separate stages in Python's data model.\
Most everyday classes only need `__init__()`, while `__new__()` becomes
useful for immutable types, custom instance creation, caching, and
advanced object-control patterns.\
Understanding the difference prevents the common misconception that
`__init__()` itself creates the object.

Basic flow:

``` text
Class(...)
   ↓
__new__()
   ↓
object created
   ↓
__init__()
   ↓
object initialized
```

Example:

``` python
class Student:

    def __new__(cls, name):
        print("Creating object")
        return super().__new__(cls)

    def __init__(self, name):
        print("Initializing object")
        self.name = name


student = Student("Alice")
```

------------------------------------------------------------------------

# 🧱 11. `__init__()`

**`__init__()` is an initializer method that configures the state of an
already-created instance.**\
It is automatically called when an instance is normally constructed
through `ClassName(...)`.\
It is commonly used to assign instance attributes, validate initial
data, and establish invariants that should hold after construction.\
It does not return the new object; its return value must be `None`.

Example:

``` python
class User:

    def __init__(self, username, age):
        self.username = username
        self.age = age


user = User("alice", 23)
```

------------------------------------------------------------------------

# 🗑️ 12. `__del__()`

**`__del__()` is a finalizer method that Python may call when an
object's lifetime is ending, but it should not be treated as a
deterministic resource-management mechanism.**\
Its execution timing depends on Python's object-lifetime and
garbage-collection behaviour and can be affected by reference cycles or
interpreter shutdown.\
Because of this unpredictability, external resources such as files,
sockets, and database connections should normally be managed using
context managers instead.\
Use `__del__()` only when you understand its lifecycle implications and
have a specific reason to implement it.

Prefer:

``` python
with open("data.txt") as file:
    data = file.read()
```

instead of relying on:

``` python
def __del__(self):
    ...
```

for resource cleanup.

------------------------------------------------------------------------

# 📦 13. Instance Attributes

**Instance attributes are attributes associated with one particular
object rather than automatically shared by all instances.**\
They are normally created by assigning through `self`, most commonly
inside `__init__()`.\
Each instance can therefore have different values for the same attribute
name while using the same class definition.\
Instance attributes are the normal mechanism for storing per-object
state in Python classes.

Example:

``` python
class Student:

    def __init__(self, name):
        self.name = name


student1 = Student("Alice")
student2 = Student("Bob")
```

State:

``` text
student1.name → Alice
student2.name → Bob
```

------------------------------------------------------------------------

# 🏛️ 14. Class Attributes

**A class attribute is an attribute stored on the class and is available
through the class and, through normal lookup, its instances.**\
It is commonly used for constants, configuration, counters, or
information that logically belongs to the class rather than one
particular object.\
If an instance creates an attribute with the same name, that instance
attribute normally takes precedence during instance lookup.\
Mutable class attributes require special care because multiple instances
can access the same underlying object.

Example:

``` python
class Student:

    school = "ABC School"

    def __init__(self, name):
        self.name = name
```

------------------------------------------------------------------------

# ⚠️ 15. Mutable Class Attribute Trap

Bad when each object needs its own list:

``` python
class Team:
    members = []
```

All instances can refer to the same list.

Better:

``` python
class Team:

    def __init__(self):
        self.members = []
```

Mental model:

``` text
Class attribute
→ potentially shared object

Instance attribute
→ separate state per instance
```

------------------------------------------------------------------------

# 🔧 16. Instance Methods

**An instance method is a method designed to operate on one particular
object instance and normally receives that instance as `self`.**\
It can read and modify instance state and can also access class-level
behaviour through normal attribute lookup.\
Instance methods are the most common method type when behaviour depends
on the object's individual state.\
They are appropriate for operations such as `account.deposit()`,
`student.study()`, or `car.start()`.

Example:

``` python
class BankAccount:

    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
```

------------------------------------------------------------------------

# 🏛️ 17. Class Methods

**A class method is a method bound to the class rather than to one
particular instance.**\
It is created using `@classmethod`, and Python automatically supplies
the class as the first argument, conventionally named `cls`.\
Class methods are useful for changing class-level state and for creating
alternative constructors that produce instances of the appropriate
class.\
They are especially valuable in inheritance hierarchies because `cls`
refers to the class through which the method was called.

Example:

``` python
class User:

    def __init__(self, name):
        self.name = name

    @classmethod
    def from_uppercase(cls, name):
        return cls(name.lower())


user = User.from_uppercase("ALICE")

print(user.name)
```

------------------------------------------------------------------------

# ⚡ 18. Static Methods

**A static method is a function stored inside a class namespace that
does not receive an instance or class automatically.**\
It is defined using `@staticmethod` and is appropriate when an operation
logically belongs to the class but does not need object or class state.\
A static method behaves much like a normal function, but placing it
inside the class can communicate conceptual ownership and improve
organization.\
It should not be used simply to make code look more object-oriented; the
method should genuinely fit the class's conceptual responsibility.

Example:

``` python
class MathUtils:

    @staticmethod
    def add(a, b):
        return a + b


print(MathUtils.add(10, 20))
```

------------------------------------------------------------------------

# 📊 19. Method Type Comparison

| Method Type | Decorator | Automatic First Argument | Main Use |
|---|---|---|---|
| Instance | None | `self` | Instance state/behaviour |
| Class | `@classmethod` | `cls` | Class state / alternative constructors |
| Static | `@staticmethod` | None | Utility related to class concept |

Mental model:

``` text
instance method
→ self

class method
→ cls

static method
→ neither
```

------------------------------------------------------------------------

# 🏭 20. Alternative Constructors

**An alternative constructor is a class method that provides another way
to create instances from a different input representation.**\
Instead of forcing every caller to manually transform external data
before construction, the class can provide a named construction method.\
Using `cls(...)` inside the method keeps the constructor compatible with
subclasses, which is an important advantage over hard-coding the base
class name.\
This pattern is especially useful when objects can originate from
strings, dictionaries, database records, configuration files, or API
responses.

Example:

``` python
class User:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, data):
        name, age = data.split(",")
        return cls(name, int(age))


user = User.from_string("Alice,23")
```

------------------------------------------------------------------------

# 🧬 21. Inheritance

**Inheritance is a mechanism through which a subclass derives behaviour
and attributes from one or more base classes.**\
It allows a class to specialize an existing abstraction instead of
implementing everything again from scratch.\
Inheritance is most appropriate when the subclass genuinely represents a
specialized form of the parent concept and should be substitutable where
the parent is expected.\
Python supports single, multilevel, hierarchical, and multiple
inheritance.

Example:

``` python
class Animal:

    def speak(self):
        print("Animal sound")


class Dog(Animal):
    pass


dog = Dog()

dog.speak()
```

------------------------------------------------------------------------

# 🌳 22. Types of Inheritance

### Single Inheritance

``` text
Animal
   ↓
Dog
```

### Multilevel Inheritance

``` text
Animal
   ↓
Mammal
   ↓
Dog
```

### Hierarchical Inheritance

``` text
       Animal
       /    \
      /      \
    Dog      Cat
```

### Multiple Inheritance

``` text
Flyer ───┐
         ├── Duck
Swimmer ─┘
```

------------------------------------------------------------------------

# 🔄 23. Method Overriding

**Method overriding occurs when a subclass provides its own
implementation of a method that is also defined by a parent class.**\
When the subclass instance performs normal attribute lookup, the
subclass implementation is typically found before the inherited
implementation.\
Overriding allows a specialized object to preserve a common interface
while changing the behaviour appropriate to that object.\
It is one of the main mechanisms used to implement runtime polymorphism
in traditional inheritance-based designs.

Example:

``` python
class Animal:

    def speak(self):
        print("Animal sound")


class Dog(Animal):

    def speak(self):
        print("Bark")


Dog().speak()
```

------------------------------------------------------------------------

# 🧠 24. `super()`

**`super()` provides a proxy for accessing the next implementation in
Python's method resolution order rather than simply meaning "my direct
parent."**\
It is commonly used inside overriding methods to extend existing
behaviour instead of replacing it completely.\
Because `super()` follows the MRO, it is essential for cooperative
multiple inheritance and should not be understood as a hard-coded
parent-class call.\
Using `super()` generally produces more flexible inheritance hierarchies
than explicitly naming a parent class.

Example:

``` python
class Animal:

    def __init__(self, name):
        self.name = name


class Dog(Animal):

    def __init__(self, name, breed):
        super().__init__(name)
        self.breed = breed
```

------------------------------------------------------------------------

# 🧠 25. Method Resolution Order — MRO

**Method Resolution Order (MRO) is the ordered sequence Python uses to
search for methods and attributes across a class and its inheritance
hierarchy.**\
It becomes especially important when multiple inheritance creates more
than one possible path through the hierarchy.\
Python uses the C3 linearization algorithm to construct a consistent MRO
that respects local precedence and inheritance ordering constraints.\
You can inspect a class's MRO using `ClassName.mro()` or
`ClassName.__mro__`.

Example:

``` python
class A:
    pass


class B(A):
    pass


class C(B):
    pass


print(C.mro())
```

Conceptually:

``` text
C
↓
B
↓
A
↓
object
```

### The diamond case

The MRO matters most when two parents share the same base class.

``` python
class Base:
    def greet(self):
        print("Base")


class Left(Base):
    def greet(self):
        print("Left")
        super().greet()


class Right(Base):
    def greet(self):
        print("Right")
        super().greet()


class Child(Left, Right):
    pass


Child().greet()
print([cls.__name__ for cls in Child.__mro__])
```

Output:

``` text
Left
Right
Base
['Child', 'Left', 'Right', 'Base', 'object']
```

Inside `Left`, `super()` called `Right`, which is **not** a parent of
`Left`. That is why `super()` means "next in the MRO", and why `Base` runs
only once.

------------------------------------------------------------------------

# 🔀 26. Multiple Inheritance

**Multiple inheritance means that a class directly inherits from more
than one base class.**\
Python supports this feature and uses MRO to determine which
implementation should be selected when multiple bases provide compatible
attributes or methods.\
Multiple inheritance can model useful relationships such as mixins and
cooperative class hierarchies, but careless designs can become difficult
to understand.\
When using it, every participating class should be designed with MRO and
cooperative `super()` calls in mind.

Example:

``` python
class Flyer:

    def fly(self):
        print("Flying")


class Swimmer:

    def swim(self):
        print("Swimming")


class Duck(Flyer, Swimmer):
    pass
```

------------------------------------------------------------------------

# 🦆 27. Polymorphism

**Polymorphism means that the same operation or interface can be used
with different objects while each object provides behaviour appropriate
to itself.**\
The caller focuses on what operation is available rather than
necessarily depending on the concrete implementation behind that
operation.\
Python supports polymorphism through inheritance, duck typing,
protocols, operator overloading, and its dynamic object model.\
Good polymorphism reduces conditional logic because the object itself
can determine how the requested operation behaves.

Example:

``` python
class Dog:

    def speak(self):
        print("Bark")


class Cat:

    def speak(self):
        print("Meow")


def make_sound(animal):
    animal.speak()


make_sound(Dog())
make_sound(Cat())
```

------------------------------------------------------------------------

# 🦆 28. Duck Typing

**Duck typing is Python's behavioural approach to polymorphism in which
code often cares about whether an object supports the required operation
rather than whether it belongs to a particular declared class.**\
The idea is commonly summarized as "if it behaves like the required
object, it can be used as that object."\
This approach makes Python APIs flexible because unrelated classes can
participate in the same operation if they provide a compatible
interface.\
The trade-off is that incompatible behaviour may only become visible at
runtime unless static typing or explicit protocols are also used.

Example:

``` python
class FileLogger:

    def write(self, message):
        print(f"FILE: {message}")


class ConsoleLogger:

    def write(self, message):
        print(f"CONSOLE: {message}")


def log(logger, message):
    logger.write(message)
```

Both objects satisfy the required behaviour.

------------------------------------------------------------------------

# 🔒 29. Encapsulation

**Encapsulation is the practice of keeping related state and behaviour
together while controlling how implementation details are exposed to the
rest of the program.**\
Its purpose is not merely to hide variables, but to establish a clear
boundary between a class's public interface and its internal
implementation.\
Python relies heavily on conventions and protocols rather than strict
private-field enforcement, so developers communicate intended visibility
through naming and API design.\
Good encapsulation allows internal implementation to change without
forcing every caller to change with it.

------------------------------------------------------------------------

# 📢 30. Public Attributes

**A public attribute is an attribute that a class intentionally exposes
as part of its usable interface.**\
Public attributes can normally be accessed and modified directly by
external code without violating the intended API contract.\
They are appropriate when direct access is simple, safe, and does not
require validation or additional behaviour.\
Python generally prefers simple public interfaces when extra abstraction
would provide no practical benefit.

Example:

``` python
class Student:

    def __init__(self, name):
        self.name = name


student = Student("Alice")

print(student.name)
```

------------------------------------------------------------------------

# 🔐 31. `_internal` Convention

**A single leading underscore is a Python naming convention that
communicates that an attribute, method, or module-level name is intended
for internal or non-public use.**\
It does not prevent access and therefore should not be described as true
private enforcement.\
The convention communicates an API boundary to other developers and can
influence wildcard imports in modules.\
Professional Python code often uses this convention instead of adding
unnecessary access-control machinery.

Example:

``` python
class Account:

    def __init__(self, balance):
        self._balance = balance
```

------------------------------------------------------------------------

# 🔒 32. `__name` and Name Mangling

**A double leading underscore on a class attribute triggers Python's
name-mangling mechanism.**\
Python transforms the name internally to include the class name, which
helps prevent accidental name collisions in subclasses.\
Name mangling is not a security feature and does not make data
inaccessible to determined code.\
It is mainly useful when a base class needs internal implementation
names that should be less likely to collide with subclass attributes.

Example:

``` python
class Account:

    def __init__(self):
        self.__balance = 100
```

Conceptually:

``` text
__balance
→ _Account__balance
```

------------------------------------------------------------------------

# 🎭 33. Abstraction

**Abstraction means exposing the essential operations of a component
while hiding implementation details that users of the component do not
need to understand.**\
A good abstraction allows code to depend on what an object can do rather
than on every detail of how it does it.\
Abstraction can be implemented through normal class APIs, abstract base
classes, protocols, and carefully designed interfaces.\
The goal is not to hide everything, but to expose the right level of
detail for the caller.

------------------------------------------------------------------------

# 🧱 34. Abstract Base Classes — ABC

**An Abstract Base Class (ABC) is a class designed to define an
interface or common contract that concrete subclasses are expected to
implement.**\
Python provides the `abc` module and `ABC` base class for defining
abstract methods that prevent incomplete subclasses from being
instantiated normally.\
ABCs are useful when a hierarchy has a meaningful shared conceptual
contract and explicit inheritance-based relationships are desirable.\
They provide stronger structural expectations than informal duck typing
while still fitting Python's dynamic object model.

Example:

``` python
import math
from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass


class Circle(Shape):

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2
```

------------------------------------------------------------------------

# 🧩 35. Protocols

**A protocol defines a behavioural interface based on the operations an
object provides rather than requiring that the object inherit from a
particular base class.**\
Python's `typing.Protocol` is designed primarily for structural static
typing, allowing type checkers to recognize compatible objects even when
they have no explicit relationship.\
Protocols fit Python's duck-typing philosophy while adding useful static
documentation and verification.\
They are especially valuable for designing flexible APIs that should
accept independent implementations.

Example:

``` python
from typing import Protocol


class Logger(Protocol):

    def write(self, message: str) -> None:
        ...


class ConsoleLogger:

    def write(self, message: str) -> None:
        print(message)
```

The class does not need to inherit from `Logger` to structurally satisfy
the protocol for static type checking.

------------------------------------------------------------------------

# 🏠 36. Composition

**Composition is an OOP design technique where one object contains or
collaborates with other objects to build larger behaviour.**\
Instead of saying that one class "is a" specialized version of another
class, composition usually models a "has a" relationship between
independent components.\
Composition often produces more flexible designs because components can
be replaced without changing the entire inheritance hierarchy.\
It is one of the most important alternatives to inheritance in
professional Python development.

Example:

``` python
class Engine:

    def start(self):
        print("Engine started")


class Car:

    def __init__(self, engine):
        self.engine = engine

    def start(self):
        self.engine.start()
```

Relationship:

``` text
Car
└── has an Engine
```

------------------------------------------------------------------------

# 🔗 37. Aggregation

**Aggregation is a form of object composition where an object uses other
objects that can conceptually exist independently of the container.**\
The contained object is not necessarily created or owned exclusively by
the containing object.\
This differs from stronger ownership relationships where the lifetime of
the component is tightly controlled by the parent object.\
The distinction is mainly useful for design reasoning rather than as a
special Python language feature.

Example:

``` python
class Teacher:
    pass


class Department:

    def __init__(self, teachers):
        self.teachers = teachers
```

The teachers can exist independently of the department object.

------------------------------------------------------------------------

# ⚖️ 38. Inheritance vs Composition

``` text
INHERITANCE
→ is-a

Dog is an Animal

COMPOSITION
→ has-a

Car has an Engine
```

Prefer inheritance when:

``` text
The subtype relationship is genuinely meaningful
+
Substitution makes sense
+
The hierarchy remains simple
```

Prefer composition when:

``` text
You want interchangeable components
+
Behaviour can be assembled
+
There is no genuine subtype relationship
```

------------------------------------------------------------------------

# 🧰 39. Properties

**A property allows an attribute-like interface to execute controlled
logic when a value is read, assigned, or deleted.**\
It is created with the `@property` decorator or directly with Python's
`property()` mechanism.\
Properties are useful when a value needs validation, computation,
transformation, lazy access, or controlled mutation without forcing
callers to change from attribute syntax to method calls.\
They provide an important mechanism for maintaining a clean public API
while hiding internal implementation details.

Example:

``` python
class Person:

    def __init__(self, age):
        self._age = age

    @property
    def age(self):
        return self._age
```

Usage:

``` python
person.age
```

not:

``` python
person.age()
```

------------------------------------------------------------------------

# ✏️ 40. Property Setter

**A property setter defines the logic that should execute when external
code assigns a value to a property.**\
Setters are commonly used to validate input and maintain invariants
before changing internal state.\
They allow the public API to remain simple while ensuring that invalid
state cannot easily enter the object.\
A setter is useful when assignment needs behaviour; if direct assignment
is already safe, a normal public attribute may be clearer.

Example:

``` python
class Person:

    def __init__(self, age):
        self.age = age

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if value < 0:
            raise ValueError("Age cannot be negative")

        self._age = value
```

------------------------------------------------------------------------

# 🗑️ 41. Property Deleter

**A property deleter defines what should happen when the property is
deleted with the `del` statement.**\
It is useful when deleting a value requires cleanup, state changes, or
controlled behaviour instead of simply removing an attribute.\
Like getters and setters, deleters allow a class to preserve a stable
public attribute-style API while controlling internal behaviour.\
Most classes do not need property deleters, but they are part of
Python's complete property mechanism.

Example:

``` python
class User:

    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    @name.deleter
    def name(self):
        del self._name
```

------------------------------------------------------------------------

# 🪄 42. Dunder / Magic Methods

**Dunder methods are special methods whose names begin and end with
double underscores and participate in Python's data model protocols.**\
They allow user-defined objects to integrate with built-in syntax and
operations such as `print()`, `len()`, arithmetic, comparison,
iteration, indexing, and context management.\
They are not simply ordinary methods that should be called directly in
normal application code; Python syntax usually invokes them
automatically.\
Understanding dunder methods is essential for advanced Python OOP
because they explain how custom objects behave like built-in types.

Examples:

``` text
__init__
__new__
__str__
__repr__
__eq__
__hash__
__len__
__getitem__
__iter__
__next__
__call__
__enter__
__exit__
```

------------------------------------------------------------------------

# 🖨️ 43. `__str__`

**`__str__()` defines a human-readable string representation of an
object.**\
Python uses it when `str(obj)` is called and normally when `print(obj)`
displays the object.\
The method should return a string that is useful to users or general
output rather than a highly technical debugging representation.\
Providing a good `__str__()` method makes custom objects much easier to
work with interactively and in application output.

Example:

``` python
class Student:

    def __init__(self, name):
        self.name = name

    def __str__(self):
        return f"Student: {self.name}"


print(Student("Alice"))
```

------------------------------------------------------------------------

# 🔍 44. `__repr__`

**`__repr__()` defines a developer-oriented representation of an object
intended to be useful for debugging and inspection.**\
Python uses it when `repr(obj)` is called and often when an object
appears inside containers such as lists or dictionaries.\
A good representation should communicate enough information to
understand what object is being inspected and, where practical, resemble
a useful reconstruction expression.\
Unlike `__str__()`, `__repr__()` should prioritize clarity for
developers and debugging rather than presentation for end users.

Example:

``` python
class Student:

    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Student(name={self.name!r})"
```

Quick comparison:

``` text
__str__
→ user-friendly

__repr__
→ developer-friendly
```

------------------------------------------------------------------------

# ⚖️ 45. Equality — `__eq__`

**`__eq__()` defines how two objects of a class should be compared for
equality when using the `==` operator.**\
Without a custom equality implementation, user-defined objects normally
inherit identity-based equality behaviour from `object`.\
A custom `__eq__()` should compare meaningful state and should return
`NotImplemented` when it cannot meaningfully compare against the other
operand type.\
Equality design becomes especially important when objects are used in
collections, tests, caching, or domain models.

Example:

``` python
class Student:

    def __init__(self, student_id):
        self.student_id = student_id

    def __eq__(self, other):
        if not isinstance(other, Student):
            return NotImplemented

        return self.student_id == other.student_id
```

⚠️ Defining `__eq__()` without `__hash__()` makes Python set `__hash__`
to `None`, so instances of this `Student` class cannot be put in a set or
used as dictionary keys. The next section shows the fix.

------------------------------------------------------------------------

# 🔐 46. Hashing — `__hash__`

**Hashing converts an object into a hash value used by hash-based
collections such as sets and dictionaries.**\
Objects that compare equal must have equal hash values whenever they are
hashable, otherwise hash-based collections can behave incorrectly.\
Mutable objects whose equality-relevant state can change should
generally not be used as hash keys because changing their hash after
insertion breaks collection invariants.\
Python makes a class unhashable when it defines `__eq__()` without also
defining `__hash__()`.

Example:

``` python
class User:

    def __init__(self, user_id):
        self.user_id = user_id

    def __eq__(self, other):
        if not isinstance(other, User):
            return NotImplemented

        return self.user_id == other.user_id

    def __hash__(self):
        return hash(self.user_id)


print(len({User(1), User(1), User(2)}))
```

Output:

``` text
2
```

`__eq__()` and `__hash__()` must be based on the **same** fields.

Core rule:

``` text
a == b
→ hash(a) must equal hash(b)
```

------------------------------------------------------------------------

# 🧠 47. `is` vs `==`

**`is` checks object identity, while `==` checks equality according to
the objects' equality semantics.**\
Identity asks whether two references point to the same object, whereas
equality asks whether the objects should be considered equivalent in
value or meaning.\
Using `is` for ordinary value comparisons is a common Python mistake and
can produce behaviour that depends on object identity or implementation
details.\
A classic correct use of `is` is checking against the singleton `None`.

``` python
value = None

if value is None:
    print("No value")
```

Remember:

``` text
is → identity
== → equality
```

------------------------------------------------------------------------

# ➕ 48. Operator Overloading

**Operator overloading allows a class to define how standard Python
operators behave when used with its objects.**\
Python implements this through special methods such as `__add__()`,
`__sub__()`, `__mul__()`, and comparison methods.\
This allows domain-specific objects to interact naturally with Python
syntax when the operation has a clear and meaningful interpretation.\
Operator overloading should be intuitive; redefining an operator in a
surprising way can make code difficult to understand.

Example:

``` python
class Point:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Point):
            return NotImplemented

        return Point(
            self.x + other.x,
            self.y + other.y
        )


p1 = Point(2, 3)
p2 = Point(4, 5)

p3 = p1 + p2

print(p3.x, p3.y)
```

Output:

``` text
6 8
```

Returning `NotImplemented` lets Python try the other operand and then
raise a clear `TypeError`, instead of failing with a confusing
`AttributeError`.

------------------------------------------------------------------------

# 📏 49. `__len__`

**`__len__()` defines the size or length of a custom object for Python's
`len()` operation.**\
When an object implements this protocol, calling `len(obj)` allows the
object to behave like standard sized containers.\
The returned value must represent a valid non-negative integer length.\
This is a good example of Python's protocol-oriented design because
callers do not need to know how the object's internal storage works.

Example:

``` python
class Team:

    def __init__(self, members):
        self.members = members

    def __len__(self):
        return len(self.members)
```

------------------------------------------------------------------------

# 📦 50. `__getitem__`

**`__getitem__()` defines how an object responds to indexing and
subscription syntax such as `obj[key]`.**\
It allows custom objects to provide sequence-like or mapping-like access
without exposing their internal storage directly.\
The key can be an integer, string, slice, or another appropriate object
depending on the class design.\
Implementing this protocol can make domain-specific objects integrate
naturally with Python's indexing syntax.

Example:

``` python
class Collection:

    def __init__(self, items):
        self.items = items

    def __getitem__(self, index):
        return self.items[index]


collection = Collection([10, 20, 30])

print(collection[1])
```

------------------------------------------------------------------------

# 🔁 51. `__iter__`

**`__iter__()` defines how an object provides an iterator that can be
used by Python's iteration protocol.**\
It allows objects to work naturally with `for` loops, comprehensions,
and other iteration-based operations.\
A common implementation returns an iterator over an internal collection,
while more advanced classes may return a custom iterator object.\
This is another example of Python preferring behavioural protocols over
rigid inheritance requirements.

Example:

``` python
class Team:

    def __init__(self, members):
        self.members = members

    def __iter__(self):
        return iter(self.members)
```

------------------------------------------------------------------------

# 📞 52. `__call__`

**`__call__()` makes an object callable, meaning the object can be used
with function-call syntax such as `obj()`.**\
A callable object is useful when an object needs to maintain state while
presenting a function-like interface.\
This pattern is common in strategies, configurable processors,
validators, callbacks, and decorators.\
The object remains an instance with attributes while also behaving like
a function when called.

Example:

``` python
class Multiplier:

    def __init__(self, factor):
        self.factor = factor

    def __call__(self, value):
        return value * self.factor


double = Multiplier(2)

print(double(10))
```

Output:

``` text
20
```

------------------------------------------------------------------------

# 🧠 53. Object Attribute Lookup

**Attribute lookup is the process Python uses to determine what object
or value should be returned when code evaluates an expression such as
`obj.name`.**\
The lookup mechanism considers the instance dictionary, the class
hierarchy, and descriptors, with descriptor precedence affecting the
final result.\
Understanding attribute lookup explains why properties work, why methods
become bound methods, and why class attributes can be accessed through
instances.\
This mechanism is one of the foundations of Python's object model.

A simplified mental model:

``` text
obj.name
   ↓
data descriptor on the class or its bases (MRO)?
   ↓ no
instance dictionary?
   ↓ no
other attribute on the class or its bases (MRO)?
(non-data descriptor or plain class attribute)
   ↓ no
__getattr__(), if defined
   ↓ no
AttributeError
```

Base classes are not a separate last step: every "on the class" lookup
already walks the full MRO. `__getattr__()` is called only when the normal
lookup fails.

------------------------------------------------------------------------

# 🧩 54. Descriptors

**A descriptor is an object that defines one or more of `__get__()`,
`__set__()`, or `__delete__()` and controls attribute access when stored
on a class.**\
Descriptors are a fundamental mechanism behind properties, methods, many
ORM fields, and other advanced Python frameworks.\
They allow a class to intercept and customize how attributes are read,
assigned, or deleted.\
Understanding descriptors is a major step from normal Python OOP into
Python's deeper object model.

Basic structure:

``` python
class Descriptor:

    def __get__(self, instance, owner):
        ...

    def __set__(self, instance, value):
        ...

    def __delete__(self, instance):
        ...
```

Working example — a reusable validator:

``` python
class Positive:

    def __set_name__(self, owner, name):
        self.name = name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return instance.__dict__[self.name]

    def __set__(self, instance, value):
        if value <= 0:
            raise ValueError(f"{self.name} must be positive")
        instance.__dict__[self.name] = value


class Product:
    price = Positive()

    def __init__(self, price):
        self.price = price


print(Product(10).price)
# Product(-5)   # ValueError: price must be positive
```

Output:

``` text
10
```

------------------------------------------------------------------------

# 🔍 55. Data vs Non-Data Descriptors

**A data descriptor defines `__set__()` and/or `__delete__()` (usually
alongside `__get__()`) and has higher precedence than an instance
dictionary entry during attribute lookup.**\
A non-data descriptor defines only `__get__()` and can be overridden by
an instance attribute of the same name.\
This distinction explains subtle but important behaviour in Python's
attribute lookup system.\
Properties are commonly data descriptors, while ordinary functions
stored on classes behave as non-data descriptors through their
method-binding mechanism.

``` text
Data descriptor
→ __set__ and/or __delete__ (usually with __get__)
→ higher lookup priority

Non-data descriptor
→ usually __get__ only
→ instance attribute can override it
```

------------------------------------------------------------------------

# 🔗 56. Bound Methods

**A bound method is a callable object produced when a normal function
stored on a class is accessed through an instance.**\
Python's function descriptor behaviour automatically binds the instance
as the first argument, which is why `obj.method()` works without
explicitly writing `obj` as an argument.\
This binding behaviour is a direct consequence of Python's descriptor
protocol and is deeper than simply thinking that `self` is automatically
inserted by syntax.\
Understanding bound methods helps explain how ordinary instance methods
actually work internally.

Conceptually:

``` python
student.study()
```

produces a bound callable equivalent in effect to:

``` python
Student.study(student)
```

------------------------------------------------------------------------

# 🧱 57. `__slots__`

**`__slots__` allows a class to declare a fixed set of instance
attributes and can prevent the normal per-instance `__dict__` from being
created.**\
This can reduce memory usage when creating very large numbers of small
objects and can also restrict accidental creation of undeclared
attributes.\
However, `__slots__` introduces trade-offs involving inheritance, weak
references, dynamic attributes, and certain serialization patterns.\
It should therefore be used for a concrete design or memory reason
rather than simply because it is an advanced feature.

Example:

``` python
class Point:

    __slots__ = ("x", "y")

    def __init__(self, x, y):
        self.x = x
        self.y = y
```

------------------------------------------------------------------------

# 🧮 58. Dataclasses

**A dataclass is a class designed primarily for storing structured data
while automatically generating common methods such as `__init__()`,
`__repr__()`, and often equality-related behaviour.**\
Python's `dataclasses` module reduces repetitive boilerplate for
data-oriented classes while still allowing normal methods and custom
behaviour.\
Dataclasses are especially useful for domain models, configuration
objects, messages, and simple value-like objects.\
They are not a replacement for every class; use them when the class's
primary purpose is structured data representation.

Example:

``` python
from dataclasses import dataclass


@dataclass
class Student:
    name: str
    age: int


student = Student("Alice", 23)

print(student)
```

------------------------------------------------------------------------

# ⚙️ 59. `field()` in Dataclasses

**`field()` provides fine-grained control over how an individual
dataclass field behaves.**\
It can configure defaults, default factories, representation, comparison
participation, initialization behaviour, and other field-level options.\
It is particularly important when a field requires a new mutable default
object for every instance.\
Using `default_factory` avoids accidentally sharing one mutable object
between all dataclass instances.

Example:

``` python
from dataclasses import dataclass, field


@dataclass
class Team:
    members: list[str] = field(default_factory=list)
```

------------------------------------------------------------------------

# ❄️ 60. Frozen Dataclasses

**A frozen dataclass prevents normal attribute reassignment after
initialization, providing an immutable-style interface for the generated
class.**\
It is useful for value-like objects where changing state after
construction would violate the intended design.\
Frozen does not mean that every nested object is deeply immutable;
referenced mutable objects can still potentially be changed.\
Use frozen dataclasses when stable value semantics are more important
than mutable object state.

Example:

``` python
from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: int
    y: int
```

### Dataclasses and hashing

| Declaration | `==` compares fields? | Hashable? |
|---|---|---|
| `@dataclass` | Yes | No |
| `@dataclass(frozen=True)` | Yes | Yes, if all fields are hashable |
| `@dataclass(eq=False)` | No (identity) | Yes (identity) |

``` python
print(len({Point(1, 2), Point(1, 2)}))
```

Output:

``` text
1
```

------------------------------------------------------------------------

# 🪄 61. `__post_init__`

**`__post_init__()` is a dataclass hook that runs after the generated
`__init__()` method has initialized the instance.**\
It is useful for validation, derived fields, normalization, or
additional initialization logic that depends on multiple fields.\
It allows developers to keep the convenience of generated initialization
while still supporting custom setup behaviour.\
When inheritance is involved, dataclass initialization should be
designed carefully because generated constructors and parent
initialization do not automatically behave exactly like hand-written
constructors.

Example:

``` python
from dataclasses import dataclass


@dataclass
class User:

    name: str
    age: int

    def __post_init__(self):
        if self.age < 0:
            raise ValueError("Age cannot be negative")
```

------------------------------------------------------------------------

# 🧠 62. Mutability

**Mutability describes whether an object's state can be changed after
the object has been created.**\
Mutable objects such as lists and dictionaries can change their contents
while retaining their identity, whereas immutable objects such as
strings and tuples cannot be modified in place.\
Mutability affects copying, hashing, aliasing, function arguments,
caching, and object design decisions.\
Understanding mutability is essential for avoiding unexpected
shared-state bugs in OOP.

Example:

``` python
items = [1, 2, 3]

items.append(4)
```

The same list object changed state.

------------------------------------------------------------------------

# 🔄 63. Shallow vs Deep Copy

**A shallow copy creates a new outer object while keeping references to
the same nested objects, whereas a deep copy recursively copies nested
objects where possible.**\
This distinction matters when objects contain mutable structures such as
lists of lists or dictionaries containing lists.\
A shallow copy can therefore still share internal state with the
original object even though the outer objects are different.\
Use `copy.copy()` and `copy.deepcopy()` deliberately based on the
ownership and mutability requirements of your design.

Example:

``` python
import copy

original = [[1, 2], [3, 4]]

shallow = copy.copy(original)
deep = copy.deepcopy(original)
```

Mental model:

``` text
Shallow
outer object copied
nested objects shared

Deep
outer object copied
nested objects copied recursively
```

------------------------------------------------------------------------

# 🧠 64. Class Objects

**A class in Python is itself an object, which means classes have
identity, type, attributes, and behaviour like other runtime objects.**\
Most ordinary user-defined classes are instances of the metaclass
`type`, which is itself involved in constructing class objects.\
This makes Python's object model highly uniform because classes can be
passed around, assigned to variables, inspected, and dynamically
created.\
Understanding that classes are objects is the foundation for
understanding metaclasses and advanced class customization.

Example:

``` python
class Student:
    pass


print(type(Student))
```

Typical output:

``` text
<class 'type'>
```

------------------------------------------------------------------------

# 🏭 65. `type`

**`type` is the standard metaclass used to create most Python classes,
and it also provides the built-in mechanism for inspecting an object's
type.**\
When used with one argument, `type(obj)` returns the object's type; with
three arguments, `type(name, bases, namespace)` can dynamically create a
class.\
This dual role demonstrates that Python's classes are runtime objects
created through a class-construction mechanism.\
Understanding `type` provides the conceptual bridge between ordinary OOP
and metaprogramming.

Example:

``` python
Student = type(
    "Student",
    (),
    {"greet": lambda self: print("Hello")}
)

student = Student()

student.greet()
```

------------------------------------------------------------------------

# 🧠 66. Metaclass

**A metaclass is a class whose instances are classes rather than
ordinary application objects.**\
It controls or customizes aspects of class creation, including how the
class object is constructed and potentially modified before it becomes
available to the program.\
Python's default metaclass is `type`, which is why most classes
automatically have `type` as their metaclass.\
Custom metaclasses are powerful but should be used only when simpler
mechanisms such as decorators, descriptors, or `__init_subclass__()`
cannot express the required design clearly.

Mental model:

``` text
object instance
    ↓
class

class
    ↓
metaclass

metaclass
    ↓
type
```

------------------------------------------------------------------------

# 🏗️ 67. `__init_subclass__`

**`__init_subclass__()` is a class hook that runs when a subclass is
created and provides a simpler way to customize subclass creation than a
full custom metaclass.**\
It can validate subclass configuration, automatically register
subclasses, or enforce conventions across a class hierarchy.\
Because it is implemented directly on the base class, it is often easier
to understand and maintain than custom metaclass logic.\
Use it when customization is needed at subclass definition time but does
not require controlling the entire metaclass machinery.

Example:

``` python
class Plugin:

    registry = []

    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        Plugin.registry.append(cls)


class MyPlugin(Plugin):
    pass
```

------------------------------------------------------------------------

# 🔎 68. Introspection

**Introspection is the ability of a program to inspect objects, classes,
attributes, methods, and types at runtime.**\
Python provides extensive introspection capabilities through functions
and attributes such as `type()`, `dir()`, `id()`, `vars()`, `getattr()`,
`hasattr()`, and `inspect`.\
Introspection is useful for debugging, frameworks, serialization,
testing, and dynamic programming.\
It should be used carefully in core business logic because excessive
runtime dynamism can reduce readability and static analyzability.

Useful tools:

``` python
type(obj)
id(obj)
dir(obj)
vars(obj)
hasattr(obj, "name")
getattr(obj, "name")
```

------------------------------------------------------------------------

# 🧩 69. `getattr()` and `setattr()`

**`getattr()` retrieves an attribute dynamically by name, while
`setattr()` assigns an attribute dynamically using a string name.**\
These functions are useful when attribute names are determined at
runtime rather than being known directly in source code.\
They are common in serializers, configuration systems, frameworks, and
reflection-heavy applications.\
Because they reduce static visibility, they should be used carefully
when ordinary attribute access would be clearer.

Example:

``` python
class User:
    pass


user = User()

setattr(user, "name", "Alice")

print(getattr(user, "name"))
```

------------------------------------------------------------------------

# 🧠 70. Dependency Injection

**Dependency Injection (DI) is a design technique where an object
receives the components it depends on from outside instead of
constructing those components internally.**\
This reduces coupling because the class does not need to know how its
dependencies are created.\
It also improves testing because fake or alternative implementations can
be supplied easily.\
Constructor injection is often the simplest and clearest form of
dependency injection in Python.

Bad coupling:

``` python
class Service:

    def __init__(self):
        self.database = MySQLDatabase()
```

Better:

``` python
class Service:

    def __init__(self, database):
        self.database = database
```

Now:

``` python
service = Service(database)
```

------------------------------------------------------------------------

# 🔗 71. Coupling

**Coupling describes how strongly one component depends on the
implementation or internal details of another component.**\
High coupling means a change in one component is likely to force changes
in many other components.\
Low coupling makes systems easier to modify, test, replace, and reason
about because components communicate through clearer boundaries.\
Composition, dependency injection, and stable interfaces are common
techniques for reducing unnecessary coupling.

------------------------------------------------------------------------

# 🧲 72. Cohesion

**Cohesion describes how closely the responsibilities and behaviours
inside a component belong together.**\
High cohesion means a class has a focused purpose and its methods and
data naturally support that purpose.\
Low cohesion often produces "god classes" that handle unrelated
responsibilities and become difficult to maintain.\
Professional OOP generally aims for high cohesion together with low
unnecessary coupling.

------------------------------------------------------------------------

# 🎯 73. Single Responsibility Principle

**The Single Responsibility Principle (SRP) says that a class or module
should have a focused responsibility and therefore a focused reason to
change.**\
It does not mean that every class must contain exactly one method or one
line of logic.\
The goal is to prevent unrelated responsibilities from becoming tightly
coupled inside one component.\
A class responsible for database access, email delivery, PDF generation,
and payment processing is usually a sign that responsibilities need
separation.

Conceptual separation:

``` text
UserRepository
EmailService
PdfGenerator
PaymentService
```

instead of:

``` text
EverythingManager
```

------------------------------------------------------------------------

# 🔓 74. Open/Closed Principle

**The Open/Closed Principle says that software components should
generally be open to extension while being closed to unnecessary
modification of stable existing behaviour.**\
The principle encourages designs where new behaviour can be introduced
through new implementations rather than repeatedly editing large
conditional blocks.\
Polymorphism, composition, protocols, and strategy objects can help
achieve this goal.\
The principle is a design guideline rather than an absolute rule, and
overengineering should be avoided.

------------------------------------------------------------------------

# 🔄 75. Liskov Substitution Principle

**The Liskov Substitution Principle states that objects of a subtype
should be usable wherever objects of the base type are expected without
breaking the program's correctness assumptions.**\
A subclass should preserve the behavioural contract expected from its
parent rather than merely inheriting implementation details.\
If a subclass requires callers to handle surprising restrictions or
incompatible behaviour, inheritance may be modelling the wrong
relationship.\
This principle is one reason why "is-a" relationships must be evaluated
semantically rather than based only on code reuse.

------------------------------------------------------------------------

# 🧩 76. Interface Segregation Principle

**The Interface Segregation Principle says that clients should not be
forced to depend on methods or capabilities they do not actually
need.**\
In Python, this often means designing small focused protocols or
interfaces rather than enormous base classes with unrelated methods.\
Small interfaces make duck typing, dependency injection, testing, and
substitution easier.\
Python's `Protocol` is particularly useful when applying this principle
to statically typed interfaces.

------------------------------------------------------------------------

# 🔁 77. Dependency Inversion Principle

**The Dependency Inversion Principle encourages high-level business
logic to depend on abstractions rather than concrete low-level
implementations.**\
The purpose is to prevent important application logic from becoming
tightly coupled to databases, frameworks, network clients, or other
infrastructure details.\
In Python, protocols, abstract base classes, and dependency injection
can all be used to establish these boundaries.\
This makes implementations easier to replace and unit tests easier to
isolate.

------------------------------------------------------------------------

# 🧠 78. OOP Is Not "Make Everything a Class"

**Good OOP does not mean converting every function, value, or small
piece of logic into a class.**\
Classes are useful when an object needs state, behaviour, identity,
lifecycle, abstraction, or a meaningful interface that benefits from
object-oriented modelling.\
Python is a multi-paradigm language, so functions, modules,
comprehensions, generators, and functional techniques can be better
choices for many problems.\
Professional Python development means choosing the simplest abstraction
that accurately models the problem.

------------------------------------------------------------------------

# 🧪 79. Complete Professional Example

``` python
from abc import ABC, abstractmethod


class PaymentProcessor(ABC):

    @abstractmethod
    def pay(self, amount: float) -> None:
        pass


class CardPayment(PaymentProcessor):

    def pay(self, amount: float) -> None:
        print(f"Paid {amount} using card.")


class WalletPayment(PaymentProcessor):

    def pay(self, amount: float) -> None:
        print(f"Paid {amount} using wallet.")


class Checkout:

    def __init__(self, processor: PaymentProcessor):
        self.processor = processor

    def complete(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Amount must be positive")

        self.processor.pay(amount)


checkout = Checkout(CardPayment())

checkout.complete(500)
```

This example demonstrates:

``` text
Abstraction
      ↓
PaymentProcessor

Polymorphism
      ↓
CardPayment / WalletPayment

Composition
      ↓
Checkout has a processor

Dependency Injection
      ↓
processor supplied from outside

Encapsulation
      ↓
Checkout controls payment flow

Single Responsibility
      ↓
Each class has a focused purpose
```

------------------------------------------------------------------------

# 🚨 80. Common OOP Mistakes

## Mistake 1 — Forgetting `self`

Wrong:

``` python
class Student:

    def introduce():
        print("Hello")
```

Correct:

``` python
class Student:

    def introduce(self):
        print("Hello")
```

------------------------------------------------------------------------

## Mistake 2 — Treating `__init__()` as the constructor itself

Remember:

``` text
__new__
→ creates/returns instance

__init__
→ initializes instance
```

------------------------------------------------------------------------

## Mistake 3 — Accidentally sharing mutable class state

Avoid:

``` python
class Team:
    members = []
```

when each team should have its own list.

Prefer:

``` python
class Team:

    def __init__(self):
        self.members = []
```

------------------------------------------------------------------------

## Mistake 4 — Treating `_name` as private

``` python
_name
```

is a convention, not strict access control.

------------------------------------------------------------------------

## Mistake 5 — Treating `__name` as security

Name mangling is not encryption or security.

------------------------------------------------------------------------

## Mistake 6 — Using `is` for normal value comparison

Wrong:

``` python
if name is "Alice":
    ...
```

Prefer:

``` python
if name == "Alice":
    ...
```

Use:

``` python
if value is None:
    ...
```

for identity checks against `None`.

------------------------------------------------------------------------

## Mistake 7 — Overusing inheritance

Do not inherit merely to reuse a few methods.

Ask:

``` text
Is this genuinely an "is-a" relationship?
```

If not, consider composition.

------------------------------------------------------------------------

## Mistake 8 — Overusing `global`

Global mutable state often creates hidden dependencies.

Prefer explicit object state, parameters, and return values.

------------------------------------------------------------------------

## Mistake 9 — Writing huge classes

A class containing database access, API requests, business logic,
logging, email, and file processing is usually too broad.

------------------------------------------------------------------------

## Mistake 10 — Using advanced features unnecessarily

Do not use:

``` text
metaclasses
descriptors
multiple inheritance
__slots__
```

just because they are advanced.

Use the simplest design that solves the problem.

------------------------------------------------------------------------

# 🎤 81. Interview Questions

### Q1. What is OOP?

OOP is a programming paradigm that organizes software around objects
containing state and behaviour.

### Q2. What is a class?

A class is a runtime object that defines structure and behaviour from
which instances can be created.

### Q3. What is an object?

An object is a runtime entity with identity, state, and behaviour.

### Q4. What is `self`?

`self` is the conventional first parameter of an instance method and
refers to the current instance.

### Q5. What is the difference between `__new__()` and `__init__()`?

``` text
__new__
→ creates/returns the instance

__init__
→ initializes the instance
```

### Q6. Instance attribute vs class attribute?

``` text
Instance attribute
→ per-object state

Class attribute
→ class-level state, commonly shared through instances
```

### Q7. Instance vs class vs static method?

``` text
Instance
→ self

Class
→ cls

Static
→ no automatic self/cls
```

### Q8. What is inheritance?

Inheritance allows a subclass to derive behaviour and attributes from
one or more base classes.

### Q9. What is polymorphism?

Polymorphism allows a common operation/interface to work with different
object implementations.

### Q10. What is duck typing?

Duck typing focuses on whether an object supports the required behaviour
rather than requiring a particular class.

### Q11. What is encapsulation?

Encapsulation organizes state and behaviour behind a controlled public
interface while keeping implementation details internal.

### Q12. What is abstraction?

Abstraction exposes essential operations while hiding unnecessary
implementation details.

### Q13. What is an ABC?

An Abstract Base Class defines a common contract that concrete
subclasses are expected to implement.

### Q14. What is a Protocol?

A Protocol defines a structural interface based on supported operations,
primarily for static type checking.

### Q15. What is MRO?

MRO is the order Python uses to search for attributes and methods in an
inheritance hierarchy.

### Q16. What algorithm does Python use for MRO?

Python uses C3 linearization.

### Q17. What does `super()` do?

It provides access to the next implementation in the MRO.

### Q18. What is a descriptor?

An object implementing `__get__`, `__set__`, and/or `__delete__` that
controls attribute access.

### Q19. What is `__slots__`?

A mechanism for declaring a fixed set of instance attributes and
potentially avoiding the normal instance `__dict__`.

### Q20. What is a dataclass?

A class-oriented data structure for which Python can automatically
generate common methods and initialization boilerplate.

### Q21. What is a metaclass?

A class whose instances are classes.

### Q22. What is composition?

Building an object using other objects rather than relying on
inheritance.

### Q23. Inheritance vs composition?

``` text
Inheritance
→ is-a

Composition
→ has-a
```

### Q24. `is` vs `==`?

``` text
is
→ identity

==
→ equality
```

### Q25. Why must equal hashable objects have equal hashes?

Hash-based collections depend on the invariant that equal keys map to
compatible hash values.

------------------------------------------------------------------------

# 📊 82. Quick Reference Table

| Concept | Remember |
|---|---|
| OOP | Objects combine state + behaviour |
| Class | Runtime type/definition |
| Object | Runtime instance/entity |
| Identity | Which exact object? |
| State | Current object data |
| Behaviour | What object can do |
| `self` | Current instance |
| `__new__` | Instance creation stage |
| `__init__` | Instance initialization |
| `__del__` | Finalization hook; not deterministic cleanup |
| Instance attribute | Per-object state |
| Class attribute | Class-level state |
| Instance method | Receives `self` |
| Class method | Receives `cls` |
| Static method | No automatic `self`/`cls` |
| Inheritance | is-a relationship |
| Composition | has-a relationship |
| Polymorphism | Common interface, different behaviour |
| Duck typing | Behaviour-focused compatibility |
| Encapsulation | Controlled public API |
| `_name` | Internal convention |
| `__name` | Name mangling |
| Abstraction | Essential interface |
| ABC | Explicit abstract contract |
| Protocol | Structural interface |
| `super()` | Next implementation in MRO |
| MRO | Method lookup order |
| C3 | MRO algorithm |
| `@property` | Controlled attribute access |
| Dunder method | Python data-model hook |
| `__str__` | User-facing string |
| `__repr__` | Developer representation |
| `__eq__` | Equality |
| `__hash__` | Hashing |
| `__len__` | `len()` protocol |
| `__getitem__` | Indexing/subscription |
| `__iter__` | Iteration protocol |
| `__call__` | Make object callable |
| Descriptor | Controls attribute access |
| `__slots__` | Fixed slots / possible memory savings |
| Dataclass | Data-oriented class boilerplate reduction |
| `type` | Default metaclass + type inspection |
| Metaclass | Class whose instances are classes |
| `__init_subclass__` | Subclass creation hook |
| DI | Inject dependencies from outside |
| Coupling | Degree of dependency |
| Cohesion | Relatedness of responsibilities |
| SOLID | Professional design principles |

------------------------------------------------------------------------

# ⚡ 83. One-Minute OOP Mental Model

``` text
OBJECT
│
├── Identity
├── State
└── Behaviour


CLASS
│
├── Attributes
├── Methods
└── Defines object behaviour


METHODS
│
├── Instance → self
├── Class    → cls
└── Static   → neither


CONSTRUCTION
│
├── __new__
│   └── create/return instance
│
└── __init__
    └── initialize instance


INHERITANCE
│
├── Single
├── Multilevel
├── Hierarchical
└── Multiple
        ↓
       MRO
        ↓
       C3


POLYMORPHISM
│
├── Inheritance
├── Duck typing
├── Protocols
└── Operator overloading


ENCAPSULATION
│
├── public
├── _internal
└── __name-mangled


ABSTRACTION
│
├── ABC
└── Protocol


OBJECT MODEL
│
├── Properties
├── Descriptors
├── Dunder methods
├── __slots__
├── Dataclasses
└── Metaclasses


DESIGN
│
├── High cohesion
├── Low unnecessary coupling
├── Composition
├── Dependency Injection
└── SOLID
```

------------------------------------------------------------------------

# 🧪 84. Practice Checklist

``` text
OOP FUNDAMENTALS
☐ Explain OOP
☐ Explain object
☐ Explain class
☐ Explain identity
☐ Explain state
☐ Explain behaviour

CLASSES
☐ Define a class
☐ Create objects
☐ Use self
☐ Create instance attributes
☐ Create class attributes
☐ Define instance methods
☐ Define class methods
☐ Define static methods

OBJECT LIFECYCLE
☐ Understand __new__
☐ Understand __init__
☐ Understand __del__ limitations

INHERITANCE
☐ Single inheritance
☐ Multilevel inheritance
☐ Hierarchical inheritance
☐ Multiple inheritance
☐ Method overriding
☐ super()
☐ MRO
☐ C3 linearization

POLYMORPHISM
☐ Method polymorphism
☐ Duck typing
☐ Protocol-based design
☐ Operator overloading

ENCAPSULATION
☐ Public attributes
☐ _internal convention
☐ __name mangling
☐ Controlled access

ABSTRACTION
☐ ABC
☐ abstractmethod
☐ Protocol
☐ Design interfaces

PROPERTIES
☐ @property
☐ Getter
☐ Setter
☐ Deleter
☐ Computed attributes

PYTHON DATA MODEL
☐ __str__
☐ __repr__
☐ __eq__
☐ __hash__
☐ __len__
☐ __getitem__
☐ __iter__
☐ __call__
☐ Operator overloading

ADVANCED OOP
☐ Attribute lookup
☐ Descriptors
☐ Bound methods
☐ __slots__
☐ Dataclasses
☐ field()
☐ frozen dataclasses
☐ __post_init__
☐ Introspection
☐ getattr()
☐ setattr()
☐ type()
☐ __init_subclass__
☐ Metaclasses

DESIGN
☐ Composition
☐ Aggregation
☐ Dependency Injection
☐ Coupling
☐ Cohesion
☐ SRP
☐ OCP
☐ LSP
☐ ISP
☐ DIP

ENGINEERING
☐ Prefer clear APIs
☐ Avoid unnecessary inheritance
☐ Prefer composition when appropriate
☐ Keep responsibilities focused
☐ Design for testing
☐ Avoid unnecessary metaprogramming
```

------------------------------------------------------------------------

# 🏁 85. Final OOP Mastery Test

Before considering OOP complete, explain each of these **without looking
at the notes**:

``` text
1. What is an object?
2. What is a class?
3. What are identity, state, and behaviour?
4. Why is self required in instance methods?
5. What is the difference between __new__ and __init__?
6. What is an instance attribute?
7. What is a class attribute?
8. Why can mutable class attributes be dangerous?
9. What is an instance method?
10. What is a class method?
11. What is a static method?
12. What is an alternative constructor?
13. What is inheritance?
14. What is method overriding?
15. What does super() actually mean?
16. What is MRO?
17. What is C3 linearization?
18. What is multiple inheritance?
19. What is polymorphism?
20. What is duck typing?
21. What is encapsulation?
22. What does _name mean?
23. What does __name mean?
24. What is abstraction?
25. What is an abstract base class?
26. What is a Protocol?
27. What is composition?
28. What is aggregation?
29. Why is composition often preferred over inheritance?
30. What is a property?
31. What is a property setter?
32. What is a descriptor?
33. What is a data descriptor?
34. What is a non-data descriptor?
35. Why do methods become bound methods?
36. What is a dunder method?
37. What is __str__?
38. What is __repr__?
39. What is __eq__?
40. What is __hash__?
41. Why are equality and hashing related?
42. What is the difference between is and ==?
43. What is operator overloading?
44. What does __call__ do?
45. What does __getitem__ do?
46. What does __iter__ do?
47. What is __slots__?
48. What is a dataclass?
49. What is a frozen dataclass?
50. What is __post_init__?
51. What is introspection?
52. What is type?
53. What is a metaclass?
54. What does __init_subclass__ do?
55. What is dependency injection?
56. What is coupling?
57. What is cohesion?
58. What is the Single Responsibility Principle?
59. What is the Liskov Substitution Principle?
60. When should you NOT use OOP?
```

------------------------------------------------------------------------

# 🎓 86. The Most Important OOP Principle

Do not memorize OOP as a collection of keywords.

Think in this sequence:

``` text
PROBLEM
   ↓
What entities exist?
   ↓
What state do they own?
   ↓
What behaviour belongs to them?
   ↓
What should the public interface look like?
   ↓
Which objects collaborate?
   ↓
Should this relationship be inheritance or composition?
   ↓
What should be abstract?
   ↓
What should remain internal?
   ↓
How will the objects be tested?
   ↓
Can the design change without breaking callers?
```

That is the difference between:

``` text
Knowing Python OOP syntax
```

and:

``` text
Thinking like a Python Engineer
```

------------------------------------------------------------------------

# 🚀 Next Chapter

``` text
01. Python Foundation
        ↓
02. Core Python
        ↓
03. Python Data Structures
        ↓
04. Functions
        ↓
05. Object-Oriented Programming
        ↓
05. Revision — OOP
        ↓
06. Modules, Packages & File Handling
```

> **Detailed learning:** `05_OOP.md`
>
> **Fast revision:** `05_Revision_OOP.md`
>
> **Next chapter:** `06_Modules_Packages_Files.md`
