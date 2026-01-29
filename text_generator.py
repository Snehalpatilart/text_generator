import random

def build_markov_chain(text, n=2):
    words = text.split()
    markov_chain = {}

    for i in range(len(words) - n):
        key = tuple(words[i:i + n])
        next_word = words[i + n]

        if key not in markov_chain:
            markov_chain[key] = []
        markov_chain[key].append(next_word)

    return markov_chain


def generate_text(chain, length=50):
    start = random.choice(list(chain.keys()))
    result = list(start)

    for _ in range(length):
        current_key = tuple(result[-len(start):])
        next_words = chain.get(current_key)

        if not next_words:
            break

        next_word = random.choice(next_words)
        result.append(next_word)

    return " ".join(result)


if __name__ == "__main__":
    sample_text = """
    Artificial intelligence is the future of technology.
    Artificial intelligence helps humans solve complex problems.
    Machine learning is a part of artificial intelligence.
    """

    markov_chain = build_markov_chain(sample_text, n=2)
    generated_text = generate_text(markov_chain, length=30)

    print("Generated Text:\n")
    print(generated_text)
