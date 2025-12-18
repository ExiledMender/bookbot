char_dict = {'t': 29493, 'h': 19176, 'e': 44538, ' ': 70480}

def from_dict_to_list(char_dict):
    char_list = []
    for char, count in char_dict.items():
        char_list.append({
            "char":char,
            "count": count
        })
    return char_list

def sort_on(count):
    return count["count"]

result = from_dict_to_list(char_dict)
result.sort(key=sort_on, reverse=True)

def alphabetical(result):
    for i in result:
        char = i["char"]
        count = i["count"]
        if char.isalpha():
            print(f"{char}: {count}")

alphabetical(result)