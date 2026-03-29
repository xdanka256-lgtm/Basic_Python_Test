
def most_common_word(story: tuple[str, ...]) -> str:
    dict_counter = {}
    for sentence in story:
        sentence = sentence.lower()
        sentence = sentence.replace(".", "")
        sentence = sentence.replace(",", "")
        words = sentence.split()

        for word in words:
            if word not in dict_counter:
                dict_counter[word] = 1
            else:
                dict_counter[word] += 1
    the_word = ""
    the_word_counter = 0
    for word in dict_counter:
        if dict_counter[word] > the_word_counter:
            the_word = word
            the_word_counter = dict_counter[word]
    return f"{the_word} \n{the_word_counter} times"
story = (
    "The little fox saw the little bird and the little cat.",
    "The fox was happy because the little bird sang, and the little cat jumped.",
    "The little fox, the little bird, and the little cat became friends."
)
print(most_common_word(story))