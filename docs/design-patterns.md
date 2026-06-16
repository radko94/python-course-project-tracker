# Design Patterns

## Purpose

This file defines how design patterns may be used in this Python course project.

Design patterns are allowed, but they must be used carefully.

The goal is not to make the project look artificially advanced. The goal is to use patterns only when they make the code easier to understand, extend, test, or defend.

## Main rule

Use a design pattern only when it solves a real problem in this project.

Do not use design patterns only to show off.

Every pattern must be:

```text id="8splb4"
justified
simple
testable
documented
tailored to the project
explainable during defense
```

## Course compatibility

This is a Python Programming university course project.

The course focuses on:

```text id="e99y7n"
basic Python syntax
console programs
functions
data structures
file handling
exceptions
modules
classes
objects
OOP modeling
basic design patterns
```

Design patterns must not hide the beginner-level Python logic required by the course.

For homework/classwork tasks, prefer simple functions unless the task explicitly requires OOP or stateful modeling.

## When to use a design pattern

A pattern may be used when:

```text id="4msvfk"
the task has repeated behavior with small variations
the code needs interchangeable algorithms
the code creates related objects
the code needs a clean interface over messy logic
the code needs separation between storage and business logic
the code has commands/actions that should be isolated
the code needs observable state changes
the implementation will become clearer with the pattern
the pattern can be explained simply during defense
```

## When not to use a design pattern

Do not use a pattern when:

```text id="sq9vix"
a simple function is enough
the task is a small beginner exercise
the pattern adds more code than value
the pattern makes the code harder to explain
the pattern is used only because it sounds professional
the pattern requires unnecessary inheritance
the pattern requires unnecessary abstract base classes
the pattern makes testing harder
```

## Allowed patterns

Allowed patterns for this project:

```text id="nxt2ie"
Strategy
Factory Method
Repository
Command
Adapter
Facade
Observer
```

Other patterns require explicit justification before implementation.

## Pattern decision guide

Use this guide before adding a pattern:

```text id="6y3rly"
No repeated variation or stateful boundary -> simple function
Repeated algorithm/rule variations -> Strategy
Object creation varies by task/file/user type -> Factory Method
Storage must be swapped or tested separately -> Repository
Menu actions or user operations need isolated handlers -> Command
External/library/course-file interface is awkward -> Adapter
Several internal steps need one simple public entrypoint -> Facade
Multiple objects must react to one state change -> Observer
```

Prefer Pythonic implementations:

```text id="dt1p7h"
functions as strategies before strategy classes
dictionaries of callables before command classes for small menus
dataclasses for simple data models
Protocol for lightweight interchangeable interfaces
ABC only when runtime enforcement is genuinely useful
composition before inheritance
```

Do not use:

```text id="ai8pbp"
Singleton for course tasks
Abstract Factory unless there are real object families
Builder unless object construction is genuinely multi-step and complex
Visitor unless many operations must vary across many stable object types
deep inheritance only to demonstrate OOP
```

## Course task fit

Good pattern candidates in the audited materials:

```text id="feokqm"
classwork5 food/trip pricing: Strategy only if multiple pricing rules are required
classwork8 file workflows: Facade or Adapter when read/transform/write steps repeat
classwork9 games: Strategy for scoring/guess feedback only if variants appear
Classes with logic LoginManager/User: Repository if users are stored in memory/file
Classes with logic menu: Command if menu actions grow beyond simple if/elif
final course project: Repository, Command, Facade, or Observer when the domain needs them
```

Most arithmetic, string, list, and single-function homework tasks should not use
design patterns.

## Strategy pattern

Use Strategy when the project needs interchangeable algorithms.

Possible uses:

```text id="sq0aaz"
different validation rules
different pricing rules
different file-processing rules
different game scoring rules
different sorting/filtering approaches
```

Example project fit:

```text id="36xiyb"
password validation strategy
pizza/order pricing strategy
student/file processing strategy
game guess-checking strategy
```

Do not use Strategy for one simple `if` statement.

In Python, a strategy can be a function. Use strategy classes only when each
strategy needs its own state or several related methods.

## Factory Method pattern

Use Factory Method when the project needs controlled object creation.

Possible uses:

```text id="l9js4b"
creating task handlers
creating game objects
creating parser objects
creating different user/account/book objects
creating file processors based on file type
```

Do not use Factory Method when direct class construction is clearer.

## Repository pattern

Use Repository when the project needs separation between business logic and data storage.

Possible uses:

```text id="2lhqs1"
users stored in memory or file
books stored in memory or file
accounts stored in memory or file
task results stored in JSON/CSV/text files
```

Good use:

```text id="9j6xbo"
LoginManager uses UserRepository instead of directly managing file storage.
```

Do not use Repository for tiny exercises with one local list.

## Command pattern

Use Command when user actions or menu operations need to be represented as separate executable objects/functions.

Possible uses:

```text id="mit1ni"
console menu actions
login/logout/register actions
file-processing tasks
game actions
course task execution
```

Good use:

```text id="hiv856"
A menu maps user choices to command functions.
```

Do not use Command if a simple `if/elif` menu is enough.

In small console menus, a dictionary mapping menu choices to functions is often
the cleanest Command-style implementation.

## Adapter pattern

Use Adapter when existing code or external library behavior needs to be converted to a project-friendly interface.

Possible uses:

```text id="a7lhmq"
wrapping matplotlib plotting
wrapping file readers
wrapping CSV parsing
wrapping external data formats
normalizing course task inputs
```

Do not use Adapter when the interface is already simple.

## Facade pattern

Use Facade when a feature contains several internal steps and needs one simple public interface.

Possible uses:

```text id="g2j25r"
file processing workflow
course task runner
game engine
report/export workflow
library/account/login subsystem
```

Good use:

```text id="o13gwu"
A FileProcessingFacade reads input, transforms data, and writes output.
```

Do not use Facade to hide only one function call.

## Observer pattern

Use Observer when multiple parts of the project need to react to state changes.

Possible uses:

```text id="cgb7yt"
game events
login/logout events
library book rental events
account balance changes
task execution logs
```

Do not use Observer unless there are real subscribers/listeners.

Observer is mainly for larger final-project features. Do not add it to
homework functions just to log output.

## Pattern documentation requirement

Every implemented pattern must be documented.

Add documentation in:

```text id="s3nbko"
docs/design-patterns.md
```

or in a dedicated section of the relevant feature documentation.

Required documentation format:

```text id="bymed2"
Pattern:
Location:
Problem solved:
Why simple code was not enough:
How it is tailored to this project:
How it is tested:
```

Example:

```text id="2fod2q"
Pattern: Repository
Location: src/.../users/repository.py
Problem solved: separates user storage from login logic
Why simple code was not enough: login logic should not depend on file format
How it is tailored to this project: supports in-memory storage for tests and file storage for app usage
How it is tested: unit tests use in-memory repository; integration tests verify file repository
```

## Research requirement

Before implementing a pattern:

```text id="uzmz3z"
research the pattern if uncertain
check Python-specific implementation style
avoid Java-style overengineering
prefer Pythonic simplicity
verify that the pattern fits the actual project problem
```

Use official Python documentation where relevant.

For pattern concepts, prefer reliable educational references or established books/articles.

Do not copy large generic implementations.

Tailor the pattern to this project.

## Testing requirement

Every pattern implementation must have tests.

Tests must verify:

```text id="mad6uj"
the public behavior
the interchangeable parts
the expected state changes
the edge cases
the simpler use case
the course requirement compatibility
```

Do not test only that classes exist.

Test behavior.

## Python-specific guidance

Python does not always need heavy pattern structures.

Prefer:

```text id="dbscmb"
functions
dataclasses when useful
protocols only when justified
composition over inheritance
simple dictionaries for dispatch
small classes with clear responsibility
```

Avoid:

```text id="xs8dvv"
unnecessary abstract base classes
deep inheritance chains
Java-style boilerplate
empty interfaces
large pattern frameworks
```

## Pattern selection workflow

Before using a pattern, answer:

```text id="vv9vy3"
1. What exact problem does this solve?
2. What would the simple solution look like?
3. Why is the simple solution not enough?
4. Which pattern fits best?
5. Can this be explained during defense?
6. Can it be tested easily?
7. Does it preserve course compatibility?
```

If the answers are weak, do not use the pattern.

## Final rule

Design patterns are tools, not goals.

Use the smallest pattern implementation that improves the project.

If a pattern makes the code harder to read, remove it.
