ALPHABET = "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ"
M = len(ALPHABET)


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def mod_inverse(a, m):
    for x in range(1, m):
        if (a * x) % m == 1:
            return x
    raise ValueError("Не існує оберненого елемента")


def validate_keys(a1, a2):
    if gcd(a1, M) != 1 or gcd(a2, M) != 1:
        raise ValueError("a1 і a2 повинні бути взаємно простими з 33")


def encrypt_char(ch, a1, b1, a2, b2):
    if ch not in ALPHABET:
        return ch

    x = ALPHABET.index(ch)
    y1 = (a1 * x + b1) % M
    y2 = (a2 * y1 + b2) % M

    return ALPHABET[y2]


def decrypt_char(ch, a1, b1, a2, b2):
    if ch not in ALPHABET:
        return ch

    a2_inv = mod_inverse(a2, M)
    a1_inv = mod_inverse(a1, M)

    y = ALPHABET.index(ch)
    x1 = (a2_inv * (y - b2)) % M
    x = (a1_inv * (x1 - b1)) % M

    return ALPHABET[x]


def encrypt_text(text, a1, b1, a2, b2):
    validate_keys(a1, a2)
    return ''.join(encrypt_char(ch, a1, b1, a2, b2) for ch in text.upper())


def decrypt_text(text, a1, b1, a2, b2):
    validate_keys(a1, a2)
    return ''.join(decrypt_char(ch, a1, b1, a2, b2) for ch in text.upper())
