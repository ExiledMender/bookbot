import sys
from stats import get_num_words, get_chars_dict, dict_to_list, alphabetical


def main():
    if len(sys.argv) != 2:
      print("Usage: python3 main.py <path_to_book>")
      sys.exit(1)
    else:
      book_path = sys.argv[1]
      text = get_book_text(book_path)
      num_words = get_num_words(text)
      chars_dict = get_chars_dict(text)
      char_list = dict_to_list(chars_dict)

      print("============ BOOKBOT ============")
      print("Analyzing book found at books/frankenstein.txt...")
      print("----------- Word Count ----------")
      print(f"Found {num_words} total words")
      print("--------- Character Count -------")
      alphabetical(char_list)
      print("============= END ===============")


def get_book_text(path):
    with open(path) as f:
        return f.read()


main()