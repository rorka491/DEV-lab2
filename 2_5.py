letter_mapping = {
    "a": "A", "b": "B", "c": "C", "d": "D", "e": "E",
    "f": "F", "g": "G", "h": "H", "i": "I", "j": "J",
    "k": "K", "l": "L", "m": "M", "n": "N", "o": "O",
    "p": "P", "q": "Q", "r": "R", "s": "S", "t": "T",
    "u": "U", "v": "V", "w": "W", "x": "X", "y": "Y",
    "z": "Z"
}

def to_upper(text: str) -> str:
    result = []
    for char in text:
        result.append(letter_mapping.get(char, char))
    return ''.join(result)


print(to_upper("ddd DdddD DDDd DDDD DdddddD fghgfergerger"))
print(to_upper("HEFHLHFEHeIhLEhGUYEgrfehgh E G B EHFBbfjbwhjb ehbhgbhsbgJBBHJEBebfJEHbfergerger"))