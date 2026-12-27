import re


def clean_text(text):
    text = text.lower()
    text = text.replace("\\", " ")
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def tokenize(text):
    return re.findall(
        r"\w+(?:['’]\w+)*|[^\w\s]",
        text
    )


def encode_and_pad(text, vocab, max_length):

    tokens = tokenize(text)

    encoded = [
        vocab.get(token, vocab["<UNK>"])
        for token in tokens
    ]

    encoded = encoded[:max_length]

    padding_length = max_length - len(encoded)

    encoded += [vocab["<PAD>"]] * padding_length

    return encoded