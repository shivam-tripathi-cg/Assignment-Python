# q1
def sum_even_pos(n, pos=1):
    if n == 0:
        return 0
    digit = n % 10
    if pos % 2 == 0:
        return digit + sum_even_pos(n // 10, pos + 1)
    return sum_even_pos(n // 10, pos + 1)


# q2
def reverse_num(n, rev=0):
    if n == 0:
        return rev
    return reverse_num(n // 10, rev * 10 + (n % 10))


# q3
def is_palindrome(s, left=0, right=None):
    if right is None:
        right = len(s) - 1
    if left >= right:
        return True
    if s[left] != s[right]:
        return False
    return is_palindrome(s, left + 1, right - 1)


# q4
def count_char(s, ch, idx=0):
    if idx == len(s):
        return 0
    count = 1 if s[idx] == ch else 0
    return count + count_char(s, ch, idx + 1)


# q5
def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)


# q6
def is_prime(n, divisor=2):
    if n <= 1:
        return False
    if divisor * divisor > n:
        return True
    if n % divisor == 0:
        return False
    return is_prime(n, divisor + 1)


# q7
def remove_char(s, ch, idx=0):
    if idx == len(s):
        return ""
    if s[idx] == ch:
        return remove_char(s, ch, idx + 1)
    return s[idx] + remove_char(s, ch, idx + 1)


# q8
def dec_to_bin(n):
    if n == 0:
        return "0"
    if n == 1:
        return "1"
    return dec_to_bin(n // 2) + str(n % 2)


# q9
def is_only_digits(s, idx=0):
    if idx == len(s):
        return True
    if s[idx] < '0' or s[idx] > '9':
        return False
    return is_only_digits(s, idx + 1)


# q10
def sum_digits(n):
    if n == 0:
        return 0
    return (n % 10) + sum_digits(n // 10)

def digital_root(n):
    if n < 10:
        return n
    return digital_root(sum_digits(n))