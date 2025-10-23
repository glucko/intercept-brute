from functools import reduce

def main():
    GREEK = "αβγδεζηθικλμνξοπρστυφχψω"
    GREEK_DICT = {letter: index for index, letter in enumerate(GREEK)}

    LATIN = "abcdefghijklmnopqrstuvwxyz"
    LATIN_DICT = {letter: index for index, letter in enumerate(LATIN)}

    print("Hello from codebreaking!")

def kasinski(alphabet, alphabet_dict, code):
    pass
    
def viginere(alphabet, alphabet_dict, code, key):
    decoded = []
    for idx, letter in enumerate(code):
        new_char = letter
        if letter in alphabet_dict:
            cur_key = key[i % len(key)]
            new_char = caeser(alphabet, alphabet_dict, letter, cur_key)
        decoded.append(new_char)
    return "".join(decoded)

def caeser(alphabet, alphabet_dict, code, key):
    decoded = []
    for letter in code:
        new_char = letter
        if letter in alphabet_dict:
            cur_idx = alphabet_dict[letter]
            new_char = alphabet[wrap(cur_idx+key)]
        decoded.append(new_char)

    return "".join(decoded)

##################
# helper functions
##################
def factors(n):
    return set(reduce(
        list.__add__,
        ([i, n//i] for i in range(1, int(n**0.5) + 1) if n % i == 0)))

def wrap(num, max, min=0):
    span = max - min
    return ((num - min) % span) + min

if __name__ == "__main__":
    main()
