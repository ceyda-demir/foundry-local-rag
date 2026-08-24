from config import CHUNK_OVERLAP, CHUNK_SIZE


class TextChunker:
    def __init__(
        self,
        chunk_size: int = CHUNK_SIZE,
        chunk_overlap: int = CHUNK_OVERLAP,
    ) -> None:
        if chunk_size <= 0:
            raise ValueError("chunk_size sıfırdan büyük olmalıdır.")

        if chunk_overlap < 0:
            raise ValueError("chunk_overlap negatif olamaz.")

        if chunk_overlap >= chunk_size:
            raise ValueError(
                "chunk_overlap, chunk_size değerinden küçük olmalıdır."
            )

        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def split_text(self, text: str) -> list[str]:
        paragraphs = [
            paragraph.strip()
            for paragraph in text.split("\n")
            if paragraph.strip()
        ]

        chunks: list[str] = []
        current_chunk = ""

        for paragraph in paragraphs:
            if not current_chunk:
                current_chunk = paragraph
                continue

            candidate = current_chunk + "\n" + paragraph

            if len(candidate) <= self.chunk_size:
                current_chunk = candidate
            else:
                chunks.append(current_chunk)

                overlap_text = current_chunk[-self.chunk_overlap:]

                current_chunk = (
                    overlap_text + "\n" + paragraph
                ).strip()

                while len(current_chunk) > self.chunk_size:
                    split_position = self._find_split_position(
                        current_chunk
                    )

                    chunk = current_chunk[:split_position].strip()

                    if chunk:
                        chunks.append(chunk)

                    overlap_start = max(
                        0,
                        split_position - self.chunk_overlap
                    )

                    current_chunk = current_chunk[
                        overlap_start:
                    ].strip()

        if current_chunk:
            chunks.append(current_chunk)

        return chunks

    def _find_split_position(self, text: str) -> int:
        search_limit = min(
            len(text),
            self.chunk_size
        )

        candidate = text[:search_limit]

        sentence_endings = [
            ". ",
            "? ",
            "! ",
            "\n",
        ]

        best_position = -1

        for ending in sentence_endings:
            position = candidate.rfind(ending)

            if position > best_position:
                best_position = position + len(ending)

        if best_position > self.chunk_size // 2:
            return best_position

        return search_limit

    def split_documents(
        self,
        documents: list[dict],
    ) -> list[dict]:
        all_chunks: list[dict] = []

        for document in documents:
            chunks = self.split_text(
                document["text"]
            )

            for chunk_index, chunk_text in enumerate(chunks):
                all_chunks.append(
                    {
                        "filename": document["filename"],
                        "chunk_index": chunk_index,
                        "text": chunk_text,
                    }
                )

        return all_chunks