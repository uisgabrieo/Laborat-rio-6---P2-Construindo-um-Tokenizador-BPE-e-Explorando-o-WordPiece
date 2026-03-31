import re

# corpus de treinamento simulado com frequências de cada palavra
CORPUS_INICIAL = {
    'l o w </w>': 5,
    'l o w e r </w>': 2,
    'n e w e s t </w>': 6,
    'w i d e s t </w>': 3
}


class BPETokenizer:

    def __init__(self, vocab):
        self.vocab = dict(vocab)

    # varre o vocabulário e conta quantas vezes cada par de símbolos aparece lado a lado
    def get_stats(self):
        pairs = {}
        for word, freq in self.vocab.items():
            symbols = word.split()
            for i in range(len(symbols) - 1):
                pair = (symbols[i], symbols[i + 1])
                pairs[pair] = pairs.get(pair, 0) + freq
        return pairs

    # substitui todas as ocorrências isoladas do par por um token fundido
    def merge_vocab(self, pair):
        v_out = {}
        bigram = re.escape(' '.join(pair))
        pattern = re.compile(r'(?<!\S)' + bigram + r'(?!\S)')
        replacement = ''.join(pair)
        for word in self.vocab:
            new_word = pattern.sub(replacement, word)
            v_out[new_word] = self.vocab[word]
        self.vocab = v_out

    # executa o loop de treinamento BPE por n iterações, imprimindo cada fusão
    def train(self, n_merges=5):
        for i in range(n_merges):
            stats = self.get_stats()
            best = max(stats, key=lambda p: stats[p])
            self.merge_vocab(best)
            print(f"Iteração {i + 1}: par fundido = {best}")
            print(f"  vocab = {self.vocab}\n")
