def get_num_words(text):
    words = text.split()
    return len(words)


def get_chars_dict(text):
    chars = {}
    for c in text:
        lowered = c.lower()
        if lowered in chars:
            chars[lowered] += 1
        else:
            chars[lowered] = 1
    return chars

def sort_on(count):
    return count["count"]

def dict_to_list(chars):
    char_list = []
    for char, count in chars.items():
        char_list.append({
            "char":char,
            "count": count
        })
    char_list.sort(key=sort_on, reverse=True)
    return char_list

def alphabetical(char_list):
    for i in char_list:
        char = i["char"]
        count = i["count"]
        if char.isalpha():
            print(f"{char}: {count}")