# Organizador de Arquivos

Script em Python que organiza uma pasta bagunçada: separa os arquivos em `imagens/`, `textos/` e `outros/` de acordo com a extensão.

```
Downloads/                    Downloads/
├── foto.png                  ├── imagens/
├── notas.txt        →        │   └── foto.png
├── trabalho.pdf              ├── textos/
└── musica.mp3                │   ├── notas.txt
                              │   └── trabalho.pdf
                              └── outros/
                                  └── musica.mp3
```

## Como usar

Só precisa do Python 3, sem instalar nada.

```bash
# Simula antes, sem mover nada
python organizador.py --path ~/Downloads --dry-run

# Organiza de verdade
python organizador.py --path ~/Downloads

# Mostra só o resumo no final
python organizador.py --path ~/Downloads --quiet
```

Saída:

```
[MOVE] foto.png  ->  imagens/foto.png
[MOVE] notas.txt  ->  textos/notas.txt

Resumo:
  Imagens:   1
  Textos:    1
  Outros:    0
  Ignorados: 0
  Erros:     0
```

## Regras

| Pasta | Extensões |
|---|---|
| `imagens/` | jpg, jpeg, png, gif, webp |
| `textos/` | txt, pdf, docx, md |
| `outros/` | todo o resto |

- **Não sobrescreve:** se já existir um arquivo com o mesmo nome no destino, o novo vira `nome (1).ext`, `nome (2).ext` e assim por diante.
- **`--dry-run`:** mostra o que seria feito sem mexer em nada, pra conferir antes.
- **Subpastas ficam onde estão:** o script só move arquivos soltos na pasta escolhida.
- **Erros não param o script:** um arquivo com problema é contado no resumo e o resto continua.

## Stack

Python 3, só com biblioteca padrão (`os`, `shutil`, `argparse`).
