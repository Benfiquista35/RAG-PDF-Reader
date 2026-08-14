from pathlib import Path

import pymupdf


CAMINHO_PDF = "documentos/materia.pdf"


def extrair_paginas_pdf(caminho: str) -> list[dict]:
    """
    Extrai o texto do PDF página a página.
    """
    caminho_pdf = Path(caminho)

    if not caminho_pdf.exists():
        raise FileNotFoundError(
            f"O ficheiro não existe: {caminho_pdf}"
        )

    paginas = []

    with pymupdf.open(caminho_pdf) as documento:
        for numero, pagina in enumerate(
            documento,
            start=1,
        ):
            texto = pagina.get_text().strip()

            paginas.append(
                {
                    "pagina": numero,
                    "texto": texto,
                    "fonte": caminho_pdf.name,
                }
            )

    return paginas


def main():
    paginas = extrair_paginas_pdf(
        CAMINHO_PDF
    )

    print(
        f"Foram processadas {len(paginas)} páginas."
    )

    for pagina in paginas:
        numero = pagina["pagina"]
        texto = pagina["texto"]
        fonte = pagina["fonte"]

        print(
            f"\n--- {fonte} | Página {numero} ---"
        )

        if texto:
            # Mostramos o texto para ver se esta correto
            print(texto)
        else:
            print("[Página sem texto extraído]")


if __name__ == "__main__":
    main()