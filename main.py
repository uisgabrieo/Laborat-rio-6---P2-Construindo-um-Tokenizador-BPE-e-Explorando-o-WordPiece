from tokenizador_bpe import BPETokenizer, CORPUS_INICIAL
from transformers import AutoTokenizer

# Tarefa 2: treina o tokenizador BPE por 5 iterações imprimindo cada fusão
print("=== Tarefa 2: Loop de Fusão ===\n")
tokenizer_bpe = BPETokenizer(CORPUS_INICIAL)
tokenizer_bpe.train(n_merges=5)

# Tarefa 3: tokenização com WordPiece usando o BERT multilíngue
print("=== Tarefa 3: WordPiece (BERT Multilíngue) ===")
tokenizer_bert = AutoTokenizer.from_pretrained("bert-base-multilingual-cased")

frase = "Os hiper-parâmetros do transformer são inconstitucionalmente difíceis de ajustar."
tokens = tokenizer_bert.tokenize(frase)

print(f"Frase : {frase}")
print(f"Tokens: {tokens}")
