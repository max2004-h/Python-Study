import random

letters = [
    'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o',
    'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D',
    'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S',
    'T', 'U', 'V', 'W', 'X', 'Y', 'Z'
]

numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

symbols = ['@', '*'
           '!', '#', '$', '-', '%', '&', '(', ')', '+']

print("1단계(쉬움), 2단계(어려움) 비밀번호를 생성합니다.")

nr_letters = int(input("몇 개의 문자를 넣으실 건가요?"))
nr_symbols = int(input("몇 개의 특수기호를 넣으실 건가요?"))
nr_numbers = int(input("몇 개의 숫자를 넣으실 건가요?"))

letter = random.sample(letters, nr_letters)
number = random.sample(numbers, nr_numbers)
symbol = random.sample(symbols, nr_symbols)
print(letter)
print(number)
print(symbol)

one_password = ''
for a in letter:
  one_password += a
  print(one_password)

for b in number:
  one_password += b
  print(one_password)

for c in symbol:
  one_password += c
  print(one_password)

print(f"1단계 비밀번호는 {one_password}입니다.")

one_password = list(one_password)
print(one_password)
random.shuffle(one_password)
print(one_password)

second_password = ''
for d in one_password:
  second_password += d
  print(second_password)

print(f"2단계 비밀번호는 {second_password}입니다.")
