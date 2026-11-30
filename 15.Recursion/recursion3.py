# q1
def print_message(message, n):
    if n <= 0:
        return
    print(message)
    print_message(message, n - 1)


# q2
def print_even(n, current=2):
    if current > n:
        return
    print(current, end=" ")
    print_even(n, current + 2)


# q3
def sum_odd(n):
    if n <= 0:
        return 0
    if n % 2 == 0:
        return sum_odd(n - 1)
    return n + sum_odd(n - 2)


# q4
def count_digit(number, target):
    if number == 0:
        return 0
    match = 1 if number % 10 == target else 0
    return match + count_digit(number // 10, target)


# q5
def product_digits(n):
    if n < 10:
        return n
    return (n % 10) * product_digits(n // 10)


# q6
def first_digit(n):
    if n < 10:
        return n
    return first_digit(n // 10)


# q7
def contains_digit(number, target):
    if number == 0:
        return False
    if number % 10 == target:
        return True
    return contains_digit(number // 10, target)


# q8
def string_length(s, idx=0):
    try:
        _ = s[idx]
        return 1 + string_length(s, idx + 1)
    except IndexError:
        return 0


# q9
def count_vowels(s, idx=0):
    try:
        ch = s[idx]
        is_vowel = 1 if (ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u') else 0
        return is_vowel + count_vowels(s, idx + 1)
    except IndexError:
        return 0


# q10
def is_palindrome(word):
    def get_len(s, idx=0):
        try:
            _ = s[idx]
            return 1 + get_len(s, idx + 1)
        except IndexError:
            return 0

    def check(left, right):
        if left >= right:
            return True
        if word[left] != word[right]:
            return False
        return check(left + 1, right - 1)

    return check(0, get_len(word) - 1)