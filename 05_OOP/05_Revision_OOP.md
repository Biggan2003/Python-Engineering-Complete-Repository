# 🐍 Python Engineering — 05. OOP Revision

> **Purpose:** Fast but meaningful revision of Python Object-Oriented
> Programming.
>
> Use this file when you already understand the detailed chapter and
> want to refresh the complete OOP concept quickly.
>
> **Rule:** Do not memorize isolated keywords. Use the mental models,
> comparisons, and examples to recall how Python OOP actually works.

------------------------------------------------------------------------

# 🧭 OOP in One View

``` text
Object-Oriented Programming
│
├── Object
│   ├── Identity
│   ├── State
│   └── Behaviour
│
├── Class
│   ├── Attributes
│   └── Methods
│
├── Construction
│   ├── __new__()
│   └── __init__()
│
├── Methods
│   ├── Instance → self
│   ├── Class    → cls
│   └── Static   → neither
│
├── Inheritance
│   ├── Single
│   ├── Multilevel
│   ├── Hierarchical
│   └── Multiple
│
├── Polymorphism
│   ├── Overriding
│   ├── Duck Typing
│   └── Protocols
│
├── Encapsulation
│   ├── public
│   ├── _internal
│   └── __name mangling
│
├── Abstraction
│   ├── ABC
│   └── Protocol
│
├── Python Data Model
│   ├── Dunder Methods
│   ├── Properties
│   ├── Descriptors
│   └── Operator Overloading
│
├── Object Model
│   ├── Identity
│   ├── Equality
│   ├── Hashing
│   ├── Mutability
│   └── Attribute Lookup
│
└── Advanced Design
    ├── Composition
    ├── Dependency Injection
    ├── Dataclasses
    ├── __slots__
    ├── __init_subclass__
    └── Metaclasses
```

------------------------------------------------------------------------

# 🧠 01. What Is OOP?

**Object-Oriented Programming is a programming paradigm that organizes
software around objects containing state and behaviour.**\
An object's attributes represent its state, while its methods and
supported protocols represent what it can do.\
OOP helps us model real or conceptual entities as independent components
that interact with one another.\
Python deeply supports OOP because classes, functions, built-in values,
and user-defined instances are all objects.

``` text
Object
├── State
└── Behaviour
```

------------------------------------------------------------------------

# 👤 02. Object

**An object is a runtime entity that has identity, state, and
behaviour.**\
Identity distinguishes one object from another, even when two objects
contain equal values.\
State represents the data currently associated with the object, while
behaviour represents operations the object supports.\
In Python, integers, strings, lists, functions, classes, and custom
instances are all objects.

``` python
name = "Alice"
numbers = [1, 2, 3]
```

------------------------------------------------------------------------

# 🏗️ 03. Class

**A class is a runtime object that defines the structure and behaviour
from which instances can be created.**\
It provides a namespace containing methods, attributes, and other
definitions associated with that type.\
Instances use the class and its inheritance hierarchy to determine how
attribute and method lookup behaves.\
Most normal Python classes are themselves instances of the metaclass
`type`.

``` python
class Student:
    pass


student = Student()
```

``` text
Student → class
student → object / instance
```

------------------------------------------------------------------------

# 🔑 04. Identity

**Object identity answers whether two references point to the exact same
runtime object.**\
Python uses the `is` operator for identity comparison rather than
comparing the objects' values.\
Two different objects can contain identical values while still having
different identities.\
Identity is especially important for mutable objects and singleton-style
checks such as `value is None`.

``` python
a = [1, 2]
b = a
c = [1, 2]

a is b   # True
a is c   # False
a == c   # True
```

------------------------------------------------------------------------

# 📦 05. State

**State is the collection of values that currently describe an object's
condition at a particular point in time.**\
In ordinary Python classes, state is commonly stored through instance
attributes assigned with `self`.\
Changing mutable instance attributes changes the object's state while
normally keeping the same object identity.\
Understanding state is essential because OOP behaviour often depends on
the current state of the object.

``` python
class BankAccount:

    def __init__(self, balance):
        self.balance = balance
```

Here:

``` text
balance → part of the object's state
```

------------------------------------------------------------------------

# ⚙️ 06. Behaviour

**Behaviour describes the operations an object can perform or the
responses it provides when used by other code.**\
In Python OOP, behaviour is commonly implemented through methods and
data-model protocols.\
For example, an account can deposit money, a list can be indexed, and a
custom object can define how `+` behaves.\
Good object design places behaviour close to the state and
responsibility it logically belongs to.

``` python
class BankAccount:

    def deposit(self, amount):
        self.balance += amount
```

------------------------------------------------------------------------

# 👤 07. `self`

**`self` is the conventional first parameter of an instance method and
refers to the current object instance.**\
It allows a method to access and modify the state belonging to that
particular instance.\
Python does not reserve the name `self`, but using another name is
strongly discouraged because `self` is the universal convention.\
When `obj.method()` is evaluated, the instance is passed to the method
as its first argument.

``` python
class Student:

    def introduce(self):
        print("I am a student.")


student = Student()

student.introduce()
```

Conceptually:

``` python
Student.introduce(student)
```

------------------------------------------------------------------------

# 🏗️ 08. `__new__()` vs `__init__()`

**`__new__()` participates in creating or returning an instance, while
`__init__()` initializes an instance after it has been created.**\
This means object creation and object initialization are separate stages
in Python's data model.\
Most classes only need `__init__()`, while `__new__()` is mainly
relevant to advanced object creation and immutable types.\
A common interview mistake is saying that `__init__()` creates the
object itself.

``` text
Class(...)
   ↓
__new__()
   ↓
instance created
   ↓
__init__()
   ↓
instance initialized
```

------------------------------------------------------------------------

# 🏷️ 09. Attributes

**An attribute is a named value associated with an object or class.**\
Attributes commonly represent state, configuration, metadata, or
class-level information.\
Python performs attribute lookup dynamically using the instance, class
hierarchy, and descriptor protocol.\
This dynamic attribute system is one of the most important foundations
of Python's object model.

``` python
student.name
```

Here:

``` text
name → attribute
```

------------------------------------------------------------------------

# 📌 10. Instance vs Class Attributes

**Instance attributes belong to individual objects, while class
attributes are stored on the class and can be shared through normal
instance lookup.**\
Instance attributes are normally created with `self.attribute`, often
inside `__init__()`.\
Class attributes are useful for constants, configuration, and values
that conceptually belong to the class.\
Care is required with mutable class attributes because multiple
instances may reference the same mutable object.

``` python
class Student:

    school = "ABC School"

    def __init__(self, name):
        self.name = name
```

``` text
school → class attribute
name   → instance attribute
```

------------------------------------------------------------------------

# ⚙️ 11. Three Method Types

**Instance methods operate on a particular object and normally receive
`self` automatically through instance binding.**\
Class methods operate at the class level and receive `cls` automatically
when called through the class or instance.\
Static methods are functions stored in the class namespace that receive
neither `self` nor `cls` automatically.\
Choosing the correct method type should depend on what state the
operation actually needs.

``` text
Instance Method
→ self

Class Method
→ cls

Static Method
→ no automatic argument
```

------------------------------------------------------------------------

# 🏛️ 12. Class Method

**A class method is a method bound to the class rather than to one
specific instance.**\
It is created using `@classmethod` and receives the class as its first
argument, conventionally named `cls`.\
Class methods are useful for modifying class-level state and creating
alternative constructors.\
Using `cls(...)` also allows the method to work naturally with
subclasses.

``` python
class User:

    def __init__(self, name):
        self.name = name

    @classmethod
    def from_string(cls, value):
        return cls(value.strip())
```

------------------------------------------------------------------------

# ⚡ 13. Static Method

**A static method is a function defined inside a class that does not
automatically receive either the instance or the class.**\
It is created with `@staticmethod` and is useful when an operation
conceptually belongs to a class but does not need object state.\
Static methods are therefore closer to normal functions than instance or
class methods.\
Do not use `@staticmethod` simply because it looks advanced; use it when
the class namespace provides meaningful organization.

``` python
class Math:

    @staticmethod
    def add(a, b):
        return a + b
```

------------------------------------------------------------------------

# 🏭 14. Alternative Constructor

**An alternative constructor is usually a class method that provides
another way to create an object from a different input
representation.**\
It keeps object creation logic close to the class instead of forcing
every caller to perform the same conversion manually.\
Using `cls(...)` makes the construction method work naturally with
subclasses.\
Common sources include strings, dictionaries, configuration data,
database rows, and API responses.

``` python
class User:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, data):
        name, age = data.split(",")
        return cls(name, int(age))
```

------------------------------------------------------------------------

# 🧬 15. Inheritance

**Inheritance allows a subclass to derive accessible behaviour and
attributes from one or more base classes.**\
It can reduce duplication and allow specialized classes to extend a
common abstraction.\
Inheritance should represent a meaningful subtype relationship rather
than being used only as a code-reuse shortcut.\
Python supports single, multilevel, hierarchical, and multiple
inheritance.

``` python
class Animal:

    def speak(self):
        print("Sound")


class Dog(Animal):
    pass
```

``` text
Animal
  ↓
Dog
```

------------------------------------------------------------------------

# 🔄 16. Method Overriding

**Method overriding occurs when a subclass provides its own
implementation of a method already defined by a base class.**\
During normal lookup on the subclass instance, the subclass
implementation is found before the inherited implementation.\
Overriding allows different subclasses to maintain a common interface
while providing specialized behaviour.\
It is a fundamental mechanism for inheritance-based polymorphism.

``` python
class Animal:

    def speak(self):
        print("Sound")


class Dog(Animal):

    def speak(self):
        print("Bark")
```

------------------------------------------------------------------------

# 🧠 17. `super()`

**`super()` provides a proxy for accessing the next implementation in
the class's Method Resolution Order.**\
It is commonly used when an overriding method wants to extend existing
behaviour instead of completely replacing it.\
It is not simply a synonym for "direct parent class," especially in
multiple inheritance.\
Correct use of `super()` is essential for cooperative inheritance
hierarchies.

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

# 🧭 18. MRO

**Method Resolution Order (MRO) is the ordered sequence Python follows
when searching for attributes and methods in an inheritance
hierarchy.**\
It becomes particularly important when a class has multiple base classes
and more than one possible lookup path exists.\
Python constructs the MRO using the C3 linearization algorithm, which
preserves important ordering constraints.\
You can inspect the MRO using `Class.mro()` or `Class.__mro__`.

``` python
class A: pass
class B(A): pass
class C(B): pass

print(C.mro())
```

Conceptually:

``` text
C → B → A → object
```

Diamond inheritance:

``` python
class Base: pass
class Left(Base): pass
class Right(Base): pass
class Child(Left, Right): pass

print([cls.__name__ for cls in Child.__mro__])
# ['Child', 'Left', 'Right', 'Base', 'object']
```

Inside `Left`, `super()` reaches `Right`: the next class in the MRO, not
necessarily a parent.

------------------------------------------------------------------------

# 🔀 19. Multiple Inheritance

**Multiple inheritance means that a class directly inherits from more
than one base class.**\
Python supports it and uses MRO to determine which implementation is
selected during attribute lookup.\
Multiple inheritance can be useful for mixins and cooperative class
hierarchies, but it can also create complexity.\
When using it, the participating classes should cooperate through
compatible `super()` calls.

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

# 🦆 20. Polymorphism

**Polymorphism means that a common operation or interface can work with
different objects while each object provides appropriate behaviour.**\
The caller can focus on the required operation instead of depending on
every concrete implementation detail.\
Python supports polymorphism through inheritance, duck typing,
protocols, and operator/data-model methods.\
Good polymorphism can reduce large conditional blocks because behaviour
is delegated to the object.

``` python
class Dog:
    def speak(self):
        print("Bark")


class Cat:
    def speak(self):
        print("Meow")


def make_sound(animal):
    animal.speak()
```

------------------------------------------------------------------------

# 🦆 21. Duck Typing

**Duck typing is Python's behavioural approach where compatibility
depends primarily on whether an object provides the required
operations.**\
The caller does not necessarily need the object to inherit from a
specific base class.\
This allows unrelated classes to work with the same function when they
provide a compatible interface.\
The trade-off is that incompatibilities can appear at runtime unless
static typing or protocols provide additional checking.

``` python
def log(writer):
    writer.write("Hello")
```

Any object with a suitable `write()` method may work.

------------------------------------------------------------------------

# 🔒 22. Encapsulation

**Encapsulation means keeping related state and behaviour together while
establishing a boundary around implementation details.**\
The purpose is to provide a clear public interface so callers do not
need to depend on internal implementation choices.\
Python relies heavily on conventions rather than strict private-field
enforcement.\
Good encapsulation makes code easier to modify because internal changes
can occur without unnecessarily changing callers.

``` text
Public API
    ↓
Internal implementation
```

------------------------------------------------------------------------

# 🔐 23. `_name` vs `__name`

**A single leading underscore communicates that a name is intended for
internal or non-public use, but it does not prevent external access.**\
A double leading underscore triggers name mangling, which changes the
internal attribute name to reduce accidental collisions in subclasses.\
Neither mechanism should be considered a security feature or a way to
make data truly inaccessible.\
These conventions mainly communicate design intent and protect against
accidental name conflicts.

``` text
name
→ public

_name
→ internal convention

__name
→ name mangling
```

------------------------------------------------------------------------

# 🎭 24. Abstraction

**Abstraction means exposing the essential interface of a component
while hiding implementation details that callers do not need to
understand.**\
It allows developers to depend on what an object can do rather than on
exactly how it performs the operation.\
Python supports abstraction through normal interfaces, abstract base
classes, protocols, and disciplined API design.\
The goal is not to hide every detail but to expose the appropriate level
of complexity.

------------------------------------------------------------------------

# 🧱 25. Abstract Base Class

**An Abstract Base Class (ABC) defines a common contract that concrete
subclasses are expected to implement.**\
Python's `abc` module provides `ABC` and `abstractmethod` for declaring
abstract operations.\
A class with unimplemented abstract methods cannot normally be
instantiated until the required methods are implemented.\
ABCs are useful when an explicit inheritance-based interface is
appropriate.

``` python
from abc import ABC, abstractmethod


class Shape(ABC):

    @abstractmethod
    def area(self):
        pass
```

------------------------------------------------------------------------

# 🧩 26. Protocol

**A protocol defines a structural interface based on the operations an
object provides rather than requiring explicit inheritance.**\
Python's `typing.Protocol` supports this style primarily for static type
checking.\
It fits naturally with Python's duck-typing philosophy because unrelated
classes can satisfy the same interface through compatible behaviour.\
Protocols are useful for flexible APIs and dependency boundaries.

``` python
from typing import Protocol


class Logger(Protocol):

    def write(self, message: str) -> None:
        ...
```

------------------------------------------------------------------------

# 🏠 27. Composition

**Composition is a design technique where one object contains or
collaborates with other objects to provide larger behaviour.**\
It usually represents a "has-a" relationship instead of the "is-a"
relationship represented by inheritance.\
Composition often provides more flexibility because components can be
replaced without changing a class hierarchy.\
It is one of the most important tools for reducing unnecessary
inheritance.

``` python
class Engine:

    def start(self):
        print("Engine started")


class Car:

    def __init__(self, engine):
        self.engine = engine
```

``` text
Car
└── has an Engine
```

------------------------------------------------------------------------

# ⚖️ 28. Inheritance vs Composition

``` text
Inheritance
→ is-a

Dog is an Animal


Composition
→ has-a

Car has an Engine
```

Use inheritance when:

``` text
Subtype relationship is real
+
Substitution makes sense
+
Hierarchy remains understandable
```

Use composition when:

``` text
Behaviour can be assembled
+
Components should be replaceable
+
No genuine subtype relationship exists
```

------------------------------------------------------------------------

# 🧰 29. Properties

**A property provides attribute-style access while allowing Python to
execute custom logic when the value is read, assigned, or deleted.**\
Properties are useful for validation, computed values, lazy behaviour,
and controlled access to internal state.\
They allow a class to preserve a simple public interface while changing
the internal implementation later.\
The `@property` decorator is the most common way to create a property.

``` python
class Person:

    def __init__(self, age):
        self._age = age

    @property
    def age(self):
        return self._age
```

------------------------------------------------------------------------

# ✏️ 30. Property Setter

**A property setter defines what happens when a caller assigns a new
value to a property.**\
It is commonly used to validate data before storing it in the object's
internal state.\
This allows invalid state to be rejected while preserving normal
attribute assignment syntax.\
Setters should be used when assignment needs behaviour; otherwise a
normal public attribute may be simpler.

``` python
@age.setter
def age(self, value):

    if value < 0:
        raise ValueError("Age cannot be negative")

    self._age = value
```

------------------------------------------------------------------------

# 🪄 31. Dunder Methods

**Dunder methods are special methods whose names begin and end with
double underscores and participate in Python's data model.**\
They allow custom objects to integrate with built-in syntax such as
`print()`, `len()`, comparisons, arithmetic, indexing, iteration, and
calling.\
Python normally invokes these methods automatically when the
corresponding operation is performed.\
Understanding dunder methods is essential for making custom objects
behave naturally like Python's built-in types.

Common examples:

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
__call__
```

------------------------------------------------------------------------

# 🖨️ 32. `__str__` vs `__repr__`

**`__str__()` provides a human-friendly representation of an object,
while `__repr__()` provides a developer-oriented representation.**\
`str(obj)` and normally `print(obj)` use the string representation,
while `repr(obj)` explicitly requests the representation intended for
inspection.\
Container displays commonly rely on `repr()` for their contained
objects.\
A useful `__repr__()` should make debugging and object inspection
easier.

``` text
__str__
→ user-friendly

__repr__
→ developer/debugging
```

------------------------------------------------------------------------

# ⚖️ 33. `__eq__`

**`__eq__()` defines how objects of a class participate in equality
comparison using the `==` operator.**\
A custom equality implementation normally compares meaningful state
instead of object identity.\
When comparison with another type is unsupported, returning
`NotImplemented` allows Python to handle the comparison appropriately.\
Equality design becomes important when objects are used in tests,
collections, caching, or domain models.

``` python
def __eq__(self, other):
    if not isinstance(other, Student):
        return NotImplemented

    return self.id == other.id
```

------------------------------------------------------------------------

# 🔐 34. `__hash__`

**`__hash__()` provides a hash value used by hash-based collections such
as dictionaries and sets.**\
If two objects compare equal and are hashable, they must produce equal
hash values.\
Objects whose equality-relevant state can change should generally not be
used as dictionary keys because their hash relationship may become
invalid.\
Defining `__eq__()` without `__hash__()` sets `__hash__` to `None`, which
makes instances unhashable.

``` text
a == b
→ hash(a) == hash(b)
```

------------------------------------------------------------------------

# 📏 35. `__len__`

**`__len__()` defines how an object responds to Python's `len()`
operation.**\
It allows custom objects to participate in the standard sizing protocol
used by built-in containers.\
The returned value should represent a valid non-negative integer
length.\
This is an example of protocol-based Python design: callers use
`len(obj)` without needing to know the object's internal storage.

``` python
class Team:

    def __len__(self):
        return len(self.members)
```

------------------------------------------------------------------------

# 📦 36. `__getitem__`

**`__getitem__()` defines how an object responds to subscription syntax
such as `obj[key]`.**\
It allows custom classes to provide sequence-like or mapping-like
access.\
The key can be an integer, string, slice, or another value appropriate
to the class's design.\
Implementing this protocol allows objects to integrate naturally with
indexing and slicing syntax.

``` python
class Collection:

    def __getitem__(self, index):
        return self.items[index]
```

------------------------------------------------------------------------

# 🔁 37. `__iter__`

**`__iter__()` defines how an object provides an iterator for Python's
iteration protocol.**\
It allows the object to work with `for` loops, comprehensions, and other
iteration-based operations.\
A common implementation returns an iterator over an internal
collection.\
More advanced implementations can return custom iterator objects that
calculate values lazily.

``` python
def __iter__(self):
    return iter(self.items)
```

------------------------------------------------------------------------

# 📞 38. `__call__`

**`__call__()` makes an instance callable, allowing an object to be used
with function-call syntax such as `obj()`.**\
This is useful when an object needs to maintain state while exposing a
function-like interface.\
Callable objects are common in strategies, validators, callbacks,
configurable processors, and decorators.\
The object remains a normal instance with attributes while also behaving
like a callable.

``` python
class Multiplier:

    def __init__(self, factor):
        self.factor = factor

    def __call__(self, value):
        return value * self.factor
```

------------------------------------------------------------------------

# 🧩 39. Descriptors

**A descriptor is an object that defines one or more of `__get__()`,
`__set__()`, or `__delete__()` and controls attribute access when stored
on a class.**\
Descriptors are one of the fundamental mechanisms behind Python's
attribute system and are used by features such as properties and method
binding.\
They allow developers and frameworks to intercept attribute reads,
writes, and deletion.\
Understanding descriptors is a major step toward understanding Python's
deeper object model.

``` text
Descriptor
├── __get__
├── __set__
└── __delete__
```

------------------------------------------------------------------------

# 🔍 40. Data vs Non-Data Descriptors

**A data descriptor defines `__set__()` and/or `__delete__()` (usually
alongside `__get__()`) and receives higher priority during attribute
lookup.**\
A non-data descriptor normally defines only `__get__()` and can be
overridden by an instance attribute of the same name.\
This distinction explains subtle behaviour in properties, methods, and
custom attribute-management systems.\
Understanding this precedence is important when working with advanced
Python frameworks.

``` text
Data descriptor
→ higher priority

Non-data descriptor
→ instance dictionary can override
```

------------------------------------------------------------------------

# 🔗 41. Bound Methods

**A bound method is produced when a normal function defined on a class
is accessed through an instance.**\
Python's descriptor mechanism binds the instance to the function so that
the method receives the object as its first argument.\
This is why `obj.method()` works without explicitly writing `obj` as the
first argument.\
Understanding bound methods explains the deeper mechanism behind `self`.

``` python
obj.method()
```

is effectively equivalent in behaviour to:

``` python
Class.method(obj)
```

------------------------------------------------------------------------

# 🧠 42. Attribute Lookup

**Attribute lookup is the process Python uses to determine which value
should be returned for an expression such as `obj.name`.**\
The process involves descriptors, the instance namespace, the class, and
the inheritance hierarchy.\
Descriptor precedence can change which value wins when the same name
exists in multiple locations.\
This mechanism explains many advanced features of Python OOP, including
properties and method binding.

Simplified mental model:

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

------------------------------------------------------------------------

# 🧮 43. Operator Overloading

**Operator overloading allows custom objects to define how Python
operators behave through special methods.**\
For example, `+` can be customized through `__add__()`, while equality
uses `__eq__()`.\
This allows domain objects such as vectors, money values, dates, or
matrices to interact naturally with Python syntax.\
Operators should only be overloaded when the resulting behaviour is
intuitive and semantically meaningful.

``` python
class Point:

    def __add__(self, other):
        return Point(
            self.x + other.x,
            self.y + other.y
        )
```

------------------------------------------------------------------------

# 🧮 44. Dataclasses

**A dataclass is a class designed primarily for structured data where
Python can automatically generate common methods and initialization
boilerplate.**\
The `dataclasses` module can generate methods such as `__init__()` and
`__repr__()` and can provide equality behaviour according to
configuration.\
Dataclasses are useful for domain models, configuration objects,
messages, and value-like data containers.\
They still remain normal Python classes and can contain custom methods
and business logic.

``` python
from dataclasses import dataclass


@dataclass
class Student:
    name: str
    age: int
```

------------------------------------------------------------------------

# ❄️ 45. Frozen Dataclass

**A frozen dataclass prevents normal reassignment of its fields after
initialization, creating an immutable-style interface.**\
This is useful for objects whose values should remain stable after
construction.\
Frozen does not automatically make every nested object deeply immutable,
because referenced mutable objects can still be changed.\
It is especially useful for value-like domain objects where mutation
would be undesirable.

``` python
from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: int
    y: int
```

A plain `@dataclass` compares by fields and is **not hashable**; a frozen
one is hashable when all of its fields are.

------------------------------------------------------------------------

# 🪄 46. `__slots__`

**`__slots__` declares a fixed set of permitted instance attributes and
can prevent the usual per-instance `__dict__` from being created.**\
This can reduce memory usage for applications that create very large
numbers of small objects.\
It can also restrict accidental creation of undeclared attributes, but
it introduces trade-offs with dynamic attributes, inheritance, weak
references, and some tooling.\
Use it for a measured design requirement rather than simply because it
is an advanced feature.

``` python
class Point:

    __slots__ = ("x", "y")
```

------------------------------------------------------------------------

# 🔄 47. Mutability

**Mutability describes whether an object's state can be changed after
the object has been created.**\
Lists and dictionaries are mutable, while strings, integers, and tuples
are immutable in their own structure.\
Mutability affects aliasing, copying, hashing, function behaviour, and
class design.\
Understanding mutability is essential for preventing accidental
shared-state bugs.

``` text
Mutable
→ state can change

Immutable
→ object value/state cannot be changed in place
```

------------------------------------------------------------------------

# 🔄 48. Shallow vs Deep Copy

**A shallow copy creates a new outer object but keeps references to the
same nested objects.**\
A deep copy recursively copies nested objects where the copying
machinery supports it, producing a more independent structure.\
The distinction matters when objects contain nested mutable lists,
dictionaries, or custom objects.\
Choosing between shallow and deep copy should depend on ownership and
mutation requirements.

``` text
Shallow
outer → copied
nested → shared

Deep
outer → copied
nested → copied recursively
```

------------------------------------------------------------------------

# 🏭 49. Classes Are Objects

**In Python, a class is itself a runtime object rather than merely a
compile-time definition.**\
This means classes have identity, attributes, a type, and can be passed
around or assigned to variables like other objects.\
Most user-defined classes are instances of the metaclass `type`.\
This object model is the foundation for Python's powerful
metaprogramming capabilities.

``` python
class Student:
    pass

print(type(Student))
```

Typical result:

``` text
<class 'type'>
```

------------------------------------------------------------------------

# 🧠 50. `type`

**`type` is both the built-in used to inspect an object's type and the
default metaclass used to create most Python classes.**\
With one argument, `type(obj)` returns the object's type.\
With three arguments, `type(name, bases, namespace)` can dynamically
create a class.\
This demonstrates that class creation itself is part of Python's runtime
object model.

------------------------------------------------------------------------

# 🏭 51. Metaclass

**A metaclass is a class whose instances are classes rather than
ordinary application objects.**\
Python's default metaclass for normal classes is `type`, which controls
the creation of those class objects.\
Custom metaclasses can validate or modify classes during class creation
and are used by some advanced frameworks.\
They are powerful but should generally be avoided when decorators,
descriptors, or `__init_subclass__()` can solve the problem more simply.

``` text
Object instance
      ↓
    Class
      ↓
  Metaclass
      ↓
     type
```

------------------------------------------------------------------------

# 🏗️ 52. `__init_subclass__`

**`__init_subclass__()` is a class hook that runs when a subclass is
created.**\
It provides a convenient way for a base class to validate, register, or
configure subclasses without requiring a full custom metaclass.\
It is useful for plugin systems, class registration, and enforcing
subclass conventions.\
For many subclass-customization tasks, it is simpler and easier to
maintain than metaclasses.

------------------------------------------------------------------------

# 🔎 53. Introspection

**Introspection is the ability to inspect objects, classes, attributes,
methods, and types while the program is running.**\
Python provides built-in tools such as `type()`, `id()`, `dir()`,
`vars()`, `getattr()`, and `hasattr()`.\
The `inspect` module provides additional tools for examining functions,
classes, signatures, and source-related information.\
Introspection is useful for debugging and frameworks but excessive
dynamic inspection can reduce readability.

``` python
type(obj)
id(obj)
dir(obj)
vars(obj)
hasattr(obj, "name")
getattr(obj, "name")
```

------------------------------------------------------------------------

# 🧰 54. Dependency Injection

**Dependency Injection is a design technique where an object receives
the components it depends on from outside instead of constructing them
internally.**\
This reduces coupling because the class does not need to know how its
dependencies are created.\
It also makes testing easier because fake or alternative implementations
can be supplied.\
Constructor injection is usually the clearest form of dependency
injection in Python.

``` python
class Service:

    def __init__(self, database):
        self.database = database
```

------------------------------------------------------------------------

# 🔗 55. Coupling

**Coupling describes how strongly one component depends on another
component's implementation or internal details.**\
High coupling means changes in one component are more likely to force
changes elsewhere.\
Low coupling makes components easier to replace, test, and modify
independently.\
Composition, dependency injection, and stable interfaces are common ways
to reduce unnecessary coupling.

------------------------------------------------------------------------

# 🧲 56. Cohesion

**Cohesion describes how closely the responsibilities inside a component
belong together.**\
High cohesion means a class has a focused purpose and its methods and
data naturally support that purpose.\
Low cohesion produces classes that handle unrelated responsibilities and
become harder to understand and maintain.\
Professional OOP generally aims for high cohesion and low unnecessary
coupling.

------------------------------------------------------------------------

# 🎯 57. SOLID — Quick Revision

``` text
S → Single Responsibility Principle
O → Open/Closed Principle
L → Liskov Substitution Principle
I → Interface Segregation Principle
D → Dependency Inversion Principle
```

### SRP

A class should have a focused responsibility and a focused reason to
change.

### OCP

Stable components should generally allow new behaviour through extension
rather than repeated modification of existing logic.

### LSP

Subtypes should remain behaviourally substitutable for their base types.

### ISP

Clients should not be forced to depend on methods or interfaces they do
not need.

### DIP

High-level logic should depend on abstractions rather than unnecessary
concrete implementation details.

------------------------------------------------------------------------

# 🚨 58. Most Common OOP Mistakes

``` text
❌ Forgetting self
❌ Confusing class and instance attributes
❌ Sharing mutable class attributes accidentally
❌ Thinking __init__ creates the object
❌ Treating _name as truly private
❌ Treating __name as security
❌ Using is for ordinary value comparison
❌ Overusing inheritance
❌ Creating giant classes
❌ Using staticmethod without a real reason
❌ Overusing metaclasses
❌ Ignoring MRO with multiple inheritance
❌ Mutating objects used as hash keys
❌ Copying nested mutable objects incorrectly
❌ Making every small function into a class
```

------------------------------------------------------------------------

# ⚡ 59. Critical Comparisons

| Comparison | Correct Mental Model |
|---|---|
| Class vs Object | Definition/type vs runtime instance |
| State vs Behaviour | Data vs actions |
| `self` vs `cls` | Instance vs class |
| `__new__` vs `__init__` | Create/return vs initialize |
| Instance vs Class Attribute | Per-object vs class-level |
| Instance vs Class vs Static Method | `self` vs `cls` vs neither |
| Inheritance vs Composition | is-a vs has-a |
| `is` vs `==` | Identity vs equality |
| `_name` vs `__name` | Convention vs name mangling |
| `__str__` vs `__repr__` | User output vs developer representation |
| ABC vs Protocol | Explicit inheritance contract vs structural interface |
| Mutable vs Immutable | Changeable state vs fixed value |
| Shallow vs Deep Copy | Nested references shared vs recursively copied |
| Coupling vs Cohesion | Dependency strength vs responsibility relatedness |
| Class vs Metaclass | Instance creator/type vs class creator |

------------------------------------------------------------------------

# 🧠 60. OOP Design Decision Tree

``` text
Do I need an object?
        │
        ├── No → A function/module may be simpler
        │
        └── Yes
             ↓
       What state exists?
             ↓
       What behaviour exists?
             ↓
       What should be public?
             ↓
       What should remain internal?
             ↓
       Does it have an "is-a" relationship?
             │
             ├── Yes → Consider inheritance
             │
             └── No
                  ↓
             "has-a" relationship?
                  │
                  └── Yes → Consider composition
                               ↓
                       Can dependencies vary?
                               │
                               └── Yes → Dependency Injection
```

------------------------------------------------------------------------

# 🧪 61. Mini Practical Example

``` python
# Import the tools required to create an Abstract Base Class.
from abc import ABC, abstractmethod


# Define an abstract base class for all payment processors.
# This class defines the common contract that every payment method must follow.
class PaymentProcessor(ABC):

    # Any concrete payment processor must implement the pay() method.
    @abstractmethod
    def pay(self, amount: float) -> None:
        pass


# Concrete implementation for card payments.
# It follows the PaymentProcessor contract by implementing pay().
class CardPayment(PaymentProcessor):

    def pay(self, amount: float) -> None:
        print(f"Paid {amount} using card.")


# Another concrete implementation of the same payment interface.
# This demonstrates polymorphism because it provides its own pay() behaviour.
class WalletPayment(PaymentProcessor):

    def pay(self, amount: float) -> None:
        print(f"Paid {amount} using wallet.")


# Checkout does not create a payment processor internally.
# Instead, it receives one from outside — this is Dependency Injection.
class Checkout:

    # Store the supplied payment processor as instance state.
    def __init__(self, processor: PaymentProcessor):
        self.processor = processor

    # Complete the payment after validating the amount.
    def complete(self, amount: float) -> None:

        # Reject invalid payment amounts before processing.
        if amount <= 0:
            raise ValueError("Amount must be positive")

        # Call the common pay() interface.
        # The actual implementation depends on the processor object.
        self.processor.pay(amount)


# Inject a CardPayment object into Checkout.
checkout = Checkout(CardPayment())

# Start the checkout process with a valid amount.
checkout.complete(500)
```

Concepts involved:

``` text
ABC
↓
Abstraction

CardPayment / WalletPayment
↓
Polymorphism

Checkout has processor
↓
Composition

Processor supplied externally
↓
Dependency Injection

complete()
↓
Encapsulated business operation
```

------------------------------------------------------------------------

# 🎤 62. Interview Quick Fire

### What is OOP?

A paradigm that organizes software around objects containing state and
behaviour.

### What is a class?

A runtime object/type definition used to create and describe instances.

### What is an object?

A runtime entity with identity, state, and behaviour.

### What is `self`?

The conventional first parameter representing the current instance.

### What is `__new__()`?

A method involved in creating or returning an instance.

### What is `__init__()`?

A method used to initialize an already-created instance.

### What is inheritance?

A mechanism for deriving a subclass from one or more base classes.

### What is polymorphism?

Using a common operation/interface with different object
implementations.

### What is duck typing?

Compatibility based on supported behaviour rather than required
inheritance.

### What is encapsulation?

Keeping state and behaviour together while providing a controlled public
interface.

### What is abstraction?

Exposing essential operations while hiding unnecessary implementation
details.

### What is MRO?

The method/attribute lookup order through an inheritance hierarchy.

### What is `super()`?

A proxy for accessing the next implementation in the MRO.

### What is composition?

Building behaviour by combining objects; usually a "has-a" relationship.

### What is a descriptor?

An object that controls attribute access through `__get__`, `__set__`,
and/or `__delete__`.

### What is a dataclass?

A class-oriented data structure with automatically generated common
boilerplate.

### What is `__slots__`?

A mechanism for declaring fixed instance attributes and potentially
avoiding per-instance `__dict__`.

### What is a metaclass?

A class whose instances are classes.

### What is dependency injection?

Supplying dependencies from outside instead of constructing them
internally.

------------------------------------------------------------------------

# 🏁 63. Final OOP Memory Map

``` text
                         OOP
                          │
              ┌───────────┴───────────┐
              ↓                       ↓
            CLASS                   OBJECT
              │                       │
       ┌──────┴──────┐          ┌─────┴─────┐
       ↓             ↓          ↓     ↓      ↓
   Attributes     Methods    Identity State Behaviour
                     │
          ┌──────────┼──────────┐
          ↓          ↓          ↓
       Instance    Class      Static
        self        cls       neither
                     │
                     ↓
                Inheritance
                     │
              ┌──────┴──────┐
              ↓             ↓
          Overriding       MRO
              │             │
              └──────┬──────┘
                     ↓
                Polymorphism
                     │
              ┌──────┴──────┐
              ↓             ↓
         Duck Typing     Protocol

OOP DESIGN
    │
    ├── Encapsulation
    ├── Abstraction
    ├── Composition
    ├── Dependency Injection
    ├── High Cohesion
    └── Low Coupling

PYTHON OBJECT MODEL
    │
    ├── Dunder Methods
    ├── Properties
    ├── Descriptors
    ├── Attribute Lookup
    ├── Dataclasses
    ├── __slots__
    ├── type
    ├── __init_subclass__
    └── Metaclasses
```

------------------------------------------------------------------------

# ✅ 64. OOP Mastery Checklist

``` text
FOUNDATION
☐ OOP
☐ Object
☐ Class
☐ Identity
☐ State
☐ Behaviour

CLASSES
☐ self
☐ Attributes
☐ Methods
☐ Instance attributes
☐ Class attributes

METHODS
☐ Instance method
☐ Class method
☐ Static method
☐ Alternative constructor

LIFECYCLE
☐ __new__
☐ __init__
☐ __del__ limitations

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
☐ Polymorphism
☐ Duck typing
☐ Protocols
☐ Operator overloading

ENCAPSULATION
☐ Public
☐ _internal
☐ __name mangling
☐ Properties

ABSTRACTION
☐ ABC
☐ abstractmethod
☐ Protocol

PYTHON DATA MODEL
☐ __str__
☐ __repr__
☐ __eq__
☐ __hash__
☐ __len__
☐ __getitem__
☐ __iter__
☐ __call__
☐ Descriptors
☐ Attribute lookup

ADVANCED
☐ Dataclasses
☐ Frozen dataclasses
☐ __slots__
☐ Mutability
☐ Shallow copy
☐ Deep copy
☐ Introspection
☐ type
☐ __init_subclass__
☐ Metaclasses

DESIGN
☐ Composition
☐ Aggregation
☐ Dependency Injection
☐ Coupling
☐ Cohesion
☐ SOLID
☐ Inheritance vs composition

ENGINEERING
☐ Clear public APIs
☐ Focused responsibilities
☐ Testable classes
☐ Replaceable dependencies
☐ Avoid unnecessary inheritance
☐ Avoid unnecessary metaprogramming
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
> **Revision:** `05_Revision_OOP.md`
>
> **Next:** `06_Modules_Packages_Files.md`
