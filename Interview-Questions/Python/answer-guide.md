# Python — Answer guide

Reference explanations, not a record of completed work. Explain concepts in your own words and demonstrate with a real example where relevant.

## Q01 — What are mutable and immutable objects?

Lists, dictionaries and sets are mutable. Integers, strings and tuples are immutable; a tuple can still contain a mutable object.

## Q02 — Compare list, tuple, set and dictionary.

A list is an ordered mutable sequence; tuple is an immutable sequence; set stores unique hashable elements; dict maps hashable keys to values and preserves insertion order.

## Q03 — Explain == versus is.

== compares equality; is compares identity. Use is None to check the singleton None.

## Q04 — What is the difference between / and //?

/ performs true division. // returns the floor of the quotient, so -7 // 2 is -4.

## Q05 — What is a list comprehension?

A compact expression for building a list, such as [x*x for x in range(5) if x % 2 == 0].

## Q06 — What are *args and **kwargs?

*args captures additional positional arguments as a tuple; **kwargs captures additional keyword arguments as a dictionary.

## Q07 — Why are mutable default arguments risky?

Defaults are evaluated when a function is defined, not each call. Use None and initialize the list inside the function when a new object is needed.

## Q08 — Explain shallow versus deep copy.

A shallow copy creates a new outer container but shares nested objects. A deep copy recursively copies supported nested objects.

## Q09 — What are iterators and generators?

An iterator yields successive values via __next__. A generator uses yield to suspend and resume execution, producing values lazily.

## Q10 — Explain exception handling.

try runs risky code, except handles selected exceptions, else runs if no exception occurs, and finally performs cleanup regardless of normal completion or exception.

## Q11 — Explain inheritance and polymorphism.

Inheritance allows subclasses to reuse or extend behavior; polymorphism allows different types to support the same interface with different behavior.

## Q12 — What is the time complexity of checking membership in a list versus a set?

List membership is O(n); hash-set membership is average O(1), subject to hashing and collisions. Set elements must be hashable.
