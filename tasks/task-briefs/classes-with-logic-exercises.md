# Task Brief: Classes with logic Excercises.pdf

## Source

Original file: `resources/course_materials/Classes with logic Excercises.pdf`

Original task/page: object-oriented exercise tasks for Library/Book,
ConcertHall/Person, Account/Card, and LoginManager/User.

Verification status: verified with `pdftotext -layout` on 2026-06-17. The
original filename spelling is preserved.

## Topic

Main topic: classes, attributes, methods, state changes, object composition,
console output, validation, and simple authentication state.

## Required filename

Required filename, if explicitly stated: `main.py` is mentioned for the
LoginManager menu helper functions.

## Tasks

### Library - Book

Class `Library` attributes:

- `books_list`
- `current_librarian`
- `is_opened`

Class `Library` methods:

- `add_book(book)`: adds a book and prints book information. Books can be added
  only if a librarian is on shift.
- `check_in(librarian)`: sets `current_librarian` and sets `is_opened` to
  `True`.
- `print_books()`: prints all books in the library.
- `check_out()`: sets `current_librarian` to `None` and `is_opened` to `False`.
- `rent_book(book_name)`: returns a `Book` object and removes it from
  `books_list`.

Class `Book` attributes:

- `title`
- `author`
- `price`

Class `Book` methods:

- `print_book()`: prints a book in this format:
  `War and Peace - L. T. 10.45$`
- `author_initials()`: returns initials, for example `Leo Tolstoy` becomes
  `L. T.`

### ConcertHall - Person

Class `ConcertHall` attributes:

- `current_performer`
- `seats`: count of free seats
- `is_concert_started`

Class `ConcertHall` methods:

- `check_in(person)`: allows a person to enter only when seats are available
  and the concert has not started.
- `check_out(person)`: allows a person to leave at any time.
- `start_concert(performer)`: starts the concert and prints the current
  performer.

Class `Person` attributes:

- `age`
- `name`
- `profession`

Class `Person` methods:

- `introduce()`: prints a description of the person.
- `is_adult()`: returns whether the person is older than 18.
- `age()`: prints `Happy Birthday Stefan Stefanov` and increases the person's
  age.

Implementation note: the extracted task uses `age` as both an attribute and a
method name. This is ambiguous in Python and must be resolved carefully before
implementation, for example by preserving the public behavior with a differently
named method if allowed.

### Account - Card

Class `Account` attributes:

- `account_number`
- `full_name`
- `balance`
- `currency_symbol`

Class `Account` methods:

- `get_balance_string()`: returns a string like
  `Stefan Stefanov's account with number 156481384925 has 10.56 $`
- `add_balance(card)`: checks whether the card is expired. If expired, print
  `Card is expired`; otherwise print a message that money was added from the
  card to the account.
- `exchange_from_account(account, amount)`: takes money from another account
  when possible and adds it to this account; otherwise prints an error.
- `pay_bill(bill_amount)`: subtracts money from the account when possible;
  otherwise prints an error.

Class `Card` attributes:

- `expiry_date`
- `number`
- `provider`

Class `Card` methods:

- `is_valid()`: checks whether the card is expired.

### LoginManager - User

Class `LoginManager` attributes:

- `users_dict`: mapping `username -> user`
- `current_user`

Class `LoginManager` methods:

- `login(username, password)`: sets `current_user` when the user exists and the
  password matches.
- `logout()`: sets `current_user` to `None`.
- `register(user)`: registers a user in `LoginManager`.
- `perform_system_check()`: prints all registered users only when a user is
  currently logged in.

Class `User` attributes:

- `username`
- `password`
- `email`
- `age`

Class `User` methods:

- `print_user()`: prints user information without printing the password.

Functions in `main.py`:

- `show_menu()`: prints a menu with login/register/logout/system-check/exit
  options.
- `register()`: reads user input and creates a `User` object for
  `LoginManager`.
- `login()`: reads username and password for `LoginManager`.

Bonus: use `getpass.getpass()` for passwords.

Bonus question: explain why a dictionary keyed by username is useful compared
with a list of user objects.

## Testing notes

Use unit tests for object state changes and `capsys` for required printed
output. Test unavailable-seat behavior, expired cards, insufficient funds,
login failures, password hiding, and menu wrapper behavior separately.
