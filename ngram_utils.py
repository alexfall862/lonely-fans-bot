def get_ngrams(words, n):
    return [words[i:i+n] for i in range(len(words) - n + 1)]
