def remove_stopwords(tokens: list, stopwords: list) -> list:

    return [i for i in tokens if i not in stopwords]