from tokenizador_bpe import BPETokenizer, CORPUS_INICIAL

# Tarefa 1 — validação: o par ('e', 's') deve ter contagem máxima de 9
# newest contribui com 6 ocorrências e widest com 3, totalizando 9
tokenizer = BPETokenizer(CORPUS_INICIAL)
stats = tokenizer.get_stats()

assert stats[('e', 's')] == 9, f"Esperado 9, obtido {stats[('e', 's')]}"
assert max(stats, key=lambda p: stats[p]) == ('e', 's'), "('e', 's') deveria ser o par mais frequente"

print("Tarefa 1 OK: ('e', 's') =", stats[('e', 's')])
