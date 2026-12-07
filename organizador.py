import os
import shutil
import argparse

IMAGENS = {"jpg", "jpeg", "png", "gif", "webp"}
TEXTOS = {"txt", "pdf", "docx", "md"}
ESTE_SCRIPT = os.path.abspath(__file__)


def organizar_pasta(base_path: str, dry_run: bool = False, quiet: bool = False) -> None:
    # Pastas destino
    pastas = {
        "imagens": os.path.join(base_path, "imagens"),
        "textos": os.path.join(base_path, "textos"),
        "outros": os.path.join(base_path, "outros"),
    }

    # Cria pastas
    for p in pastas.values():
        if not dry_run:
            os.makedirs(p, exist_ok=True)

    # Contadores
    contagem = {"imagens": 0, "textos": 0, "outros": 0, "ignorados": 0, "erros": 0}

    # Lista itens do diretório
    for nome in os.listdir(base_path):
        origem = os.path.join(base_path, nome)

        # Ignora se não for arquivo
        if not os.path.isfile(origem):
            contagem["ignorados"] += 1
            continue

        # Ignora o próprio script (senão ele se move para outros/)
        if os.path.abspath(origem) == ESTE_SCRIPT:
            contagem["ignorados"] += 1
            continue

        # Extensão
        partes = nome.lower().rsplit(".", 1)
        ext = partes[1] if len(partes) == 2 else ""

        # Decide categoria
        if ext in IMAGENS:
            categoria = "imagens"
        elif ext in TEXTOS:
            categoria = "textos"
        else:
            categoria = "outros"

        destino = os.path.join(pastas[categoria], nome)

        # Evita sobrescrever arquivo com mesmo nome
        if os.path.exists(destino):
            base, ext2 = os.path.splitext(nome)
            i = 1
            while True:
                novo_nome = f"{base} ({i}){ext2}"
                novo_destino = os.path.join(pastas[categoria], novo_nome)
                if not os.path.exists(novo_destino):
                    destino = novo_destino
                    break
                i += 1

        # Move
        try:
            if not quiet:
                acao = "[DRY]" if dry_run else "[MOVE]"
                print(f"{acao} {nome}  ->  {os.path.relpath(destino, base_path)}")

            if not dry_run:
                shutil.move(origem, destino)

            contagem[categoria] += 1
        except Exception as e:
            contagem["erros"] += 1
            if not quiet:
                print(f"[ERRO] {nome}: {e}")

    # Resumo final
    print("\nResumo:")
    print(f"  Imagens:   {contagem['imagens']}")
    print(f"  Textos:    {contagem['textos']}")
    print(f"  Outros:    {contagem['outros']}")
    print(f"  Ignorados: {contagem['ignorados']}")
    print(f"  Erros:     {contagem['erros']}")


def main():
    parser = argparse.ArgumentParser(
        description="Organizador simples de arquivos (imagens/textos/outros)."
    )
    parser.add_argument(
        "--path", default=".", help="Pasta para organizar (padrão: pasta atual)."
    )
    parser.add_argument(
        "--dry-run", action="store_true", help="Simula sem mover arquivos."
    )
    parser.add_argument(
        "--quiet", action="store_true", help="Não mostra logs de cada arquivo."
    )
    args = parser.parse_args()

    base_path = os.path.abspath(args.path)
    organizar_pasta(base_path, dry_run=args.dry_run, quiet=args.quiet)


if __name__ == "__main__":
    main()
