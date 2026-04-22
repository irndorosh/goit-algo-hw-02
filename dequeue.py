from collections import deque


def is_palindrome(input_string):

    clean_string = "".join(input_string.lower().split())

    if not clean_string:
        return True

    char_deque = deque(clean_string)

    while len(char_deque) > 1:
        first_char = char_deque.popleft()
        last_char = char_deque.pop()

        if first_char != last_char:
            return False

    return True


test_strings = [
    "А роза упала на лапу Азора",
    "Козак з казок",
    "Я несу гусеня",
    "Python",
    "12321",
    " ",
]

print("🔍 Перевірка на паліндром:")
for s in test_strings:
    result = is_palindrome(s)
    status = "✅ Паліндром" if result else "❌ Не паліндром"
    print(f"'{s}' -> {status}")
