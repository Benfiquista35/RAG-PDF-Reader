from pathlib import Path

import pymupdf


CAMINHO_PDF = "documentos/materia.pdf"

TAMANHO_CHUNK = 200 ## Tamanho de cada chunk
OVERLAP = 40 ## Sobreposição entre chunks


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

    with pymupdf.open(caminho_pdf) as documento: # responsavel por abrir o PDF
        for numero, pagina in enumerate(
            documento,
            start=1,
        ):
            texto = pagina.get_text().strip()

            if texto:
                paginas.append(
                    {
                        "pagina": numero,
                        "texto": texto,
                        "fonte": caminho_pdf.name,
                    }
                )

    return paginas


def criar_chunks_paginas(
    paginas: list[dict],
    tamanho_chunk: int = 200,# definimos o tamanho de cada chunk
    overlap: int = 40, # definimos a sobreposição entre chunks(overlap)
) -> list[dict]:
    """
    Divide o texto de cada página em chunks,
    mantendo a fonte e o número da página.
    """
    #handle em erros 
    if tamanho_chunk <= 0:
        raise ValueError(
            "O tamanho do chunk deve ser positivo."
        )

    if overlap < 0:
        raise ValueError(
            "O overlap não pode ser negativo."
        )

    if overlap >= tamanho_chunk:
        raise ValueError(
            "O overlap deve ser menor "
            "do que o tamanho do chunk."
        )

    chunks = []
    passo = tamanho_chunk - overlap # passo é o tamanho do chunk menos a sobreposição
    # este bloco vai ser responsavel por enumerar e organizar todos os chunks
    for pagina in paginas: 
        palavras = pagina["texto"].split()
        numero_chunk_pagina = 1

        for inicio in range(
            0,
            len(palavras),
            passo,
        ):
            fim = inicio + tamanho_chunk
            palavras_chunk = palavras[inicio:fim]

            if not palavras_chunk:
                continue

            texto_chunk = " ".join(
                palavras_chunk
            )

            chunk = {
                "id": len(chunks),
                "chunk_pagina": numero_chunk_pagina,
                "texto": texto_chunk,
                "fonte": pagina["fonte"],
                "pagina": pagina["pagina"],
            }

            chunks.append(chunk)
            numero_chunk_pagina += 1

            if fim >= len(palavras):
                break

    return chunks


def main():
    paginas = extrair_paginas_pdf(
        CAMINHO_PDF
    )

    chunks = criar_chunks_paginas(
        paginas=paginas,
        tamanho_chunk=TAMANHO_CHUNK,
        overlap=OVERLAP,
    )

    print(
        f"Páginas com texto: {len(paginas)}"
    )

    print(
        f"Total de chunks: {len(chunks)}"
    )

    for chunk in chunks:
        quantidade_palavras = len(
            chunk["texto"].split()
        )

        print(
            f"\n========== CHUNK {chunk['id']} =========="
        )

        print(
            f"Fonte: {chunk['fonte']}"
        )

        print(
            f"Página: {chunk['pagina']}"
        )

        print(
            f"Chunk da página: "
            f"{chunk['chunk_pagina']}"
        )

        print(
            f"Palavras: {quantidade_palavras}"
        )

        print("\nTexto:")

        print(chunk["texto"])


if __name__ == "__main__":
    main()