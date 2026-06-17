# Classwork 9 Task Brief

Source: `resources/course_homeworks/classwork9.docx`

## Course Topic

Dates, times, conditionals, loops, random numbers, and simple game logic.

## Tasks

1. User enters a day and a month. The program shows how many days have passed
   from the start of the year to that date.
2. User enters two birth dates. The program shows the difference between them
   as years, months, and days.
3. User enters a date. The program calculates the date exactly two months
   later. One month is counted as 30 days.
4. User enters hour and minutes. The program calculates how many hours and
   minutes remain until midnight.
5. User orders pizza delivery by entering pizza count and cola count. The
   program shows the order price and delivery time, which is two hours after
   the order. Pizza and cola prices may be chosen by the student.
6. Implement "Guess the Number". The computer chooses a random number from 0
   to 100. The player guesses, and the program says whether the secret number
   is greater, smaller, or exactly equal. The player has 10 attempts.
7. Implement "Cows and Bulls" against the computer. The computer chooses a
   4-digit number with no repeated digits. For each player guess, report cows
   and bulls. A cow means a correct digit in the wrong position. A bull means a
   correct digit in the exact position. The player has 10 attempts.

## Implementation Notes

The implementation in `src/homeworks/classwork9/` keeps the calculations and
game checks as pure functions. Random values and current time are injectable so
tests do not depend on real randomness or the system clock.
