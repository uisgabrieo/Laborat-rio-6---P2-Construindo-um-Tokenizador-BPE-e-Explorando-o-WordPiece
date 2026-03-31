# Lab 6 - P2: Tokenizador BPE e WordPiece

## Estrutura

```
tokenizador/
├── tokenizador_bpe.py   # classe BPETokenizer com get_stats e merge_vocab
├── main.py              # executa as tarefas 2 e 3
└── test_tokenizador.py  # validação da tarefa 1
```

## Como rodar

```bash
pip install transformers

# roda o laboratório completo (tarefas 2 e 3)
python main.py

# validação da tarefa 1
python test_tokenizador.py
```

> Na primeira execução o `main.py` baixa o modelo `bert-base-multilingual-cased` (~700 MB).

## O que são os tokens com `##`? (WordPiece)

No BERT e em outros modelos que usam WordPiece, o prefixo `##` marca que aquele fragmento é uma **continuação de palavra** — ele aparece colado ao pedaço anterior, sem espaço. Por exemplo, `inconstitucionalmente` pode virar `inconstitucional` + `##mente`.

Isso resolve o problema de vocabulário desconhecido (*out-of-vocabulary*): em vez de guardar só palavras inteiras, o modelo aprende fragmentos comuns. Qualquer palavra nova pode ser quebrada nesses pedaços — no limite, letra por letra — então ele nunca trava diante de um termo que nunca viu. O vocabulário fica compacto (entre 30 mil e 120 mil tokens) sem perder cobertura.

---

## Uso de IA Generativa

A IA usada foi o **Claude**, da Anthropic.

O Claude ajudou a organizar as ideias e filtrar o que realmente importava em cada etapa — tanto no código quanto neste README. Partes da implementação, como a expressão regular em `merge_vocab` e a estrutura geral do projeto, foram feitas com auxílio direto do Claude. A redação deste arquivo também contou com esse suporte.

Todo o conteúdo foi lido, compreendido e validado manualmente.
