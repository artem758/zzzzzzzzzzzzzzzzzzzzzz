from typing import List


class TextChunker:
    @staticmethod
    def chunk_text(text: str, max_len: int = 500) -> List[str]:
        return [text[i:i + max_len] for i in range(0, len(text), max_len)]

    @staticmethod
    def chunk_messages(messages: list, max_len: int = 500) -> List[dict]:
        chunks = []
        for msg in messages:
            chunks.extend({
                              "role": msg["role"],
                              "content": chunk
                          } for chunk in TextChunker.chunk_text(msg["content"], max_len))
        return chunks