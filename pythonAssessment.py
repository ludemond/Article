import re
from collections import Counter

WORD_RE = re.compile(r"\b[a-z]+\b", re.I)


def count_specific_word(text, search_word):
    if not text or not search_word:
        return 0
    pattern = r"\b" + re.escape(search_word.lower()) + r"\b"
    return len(re.findall(pattern, text.lower()))


def identify_most_common_word(text):
    if not text or not text.strip():
        return None
    words = WORD_RE.findall(text.lower())
    return None if not words else Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text):
    words = WORD_RE.findall(text.lower())
    return 0 if not words else round(sum(len(w) for w in words) / len(words), 2)


def count_paragraphs(text):
    if not text or not text.strip():
        return 1
    return len([p for p in re.split(r"\n\s*\n", text.strip()) if p.strip()]) or 1


def count_sentences(text):
    if not text or not text.strip():
        return 1
    return len([s for s in re.split(r"[.!?]+", text.strip()) if s.strip()]) or 1


def read_article_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    except Exception as error:
        print(f"Error reading file: {error}")
    return ""


def run_complete_analysis(text):
    results = {
        'Paragraphs': count_paragraphs(text),
        'Sentences': count_sentences(text),
        'Average Word Length': calculate_average_word_length(text),
        'Most Common Word': identify_most_common_word(text),
    }
    for label, value in results.items():
        print(f"{label}: {value}")


def run_interactive_analysis(text):
    choice = ''
    while choice != '7':
        print('\n1.Count word 2.Most common 3.Avg length 4.Paragraphs 5.Sentences 6.All 7.Exit')
        choice = input('Choose 1-7: ').strip()
        if choice == '1':
            word = input('Search word: ').strip()
            print(count_specific_word(text, word)) if word else print('Enter a word.')
        elif choice == '2':
            print(identify_most_common_word(text) or 'None')
        elif choice == '3':
            print(calculate_average_word_length(text))
        elif choice == '4':
            print(count_paragraphs(text))
        elif choice == '5':
            print(count_sentences(text))
        elif choice == '6':
            run_complete_analysis(text)
        elif choice == '7':
            print('Goodbye!')
        else:
            print('Invalid choice.')


def main():
    text = read_article_file('news_article.txt')
    if text:
        print('Loaded article from news_article.txt')
        run_interactive_analysis(text)
    else:
        print('No text to analyze.')


if __name__ == '__main__':
    main()
