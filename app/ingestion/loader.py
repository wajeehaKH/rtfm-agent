from pathlib import Path


def load_documents(directory: str):
    documents = []

    path = Path(directory)

    for file in path.rglob("*"):
        if file.is_file():
            text = file.read_text(encoding="utf-8")

            documents.append(
                {
                    "source": str(file),
                    "content": text,
                }
            )

    return documents
