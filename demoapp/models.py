from django.db import models
from paradedb.indexes import BM25Index
from paradedb.search import Tokenizer


class Document(models.Model):
    title = models.TextField()
    body = models.TextField()

    class Meta:
        indexes = [
            BM25Index(
                name="document_title_bm25_idx",
                key_field="id",
                fields={
                    "id": {},
                    "title": {"tokenizer": Tokenizer.unicode_words()},
                },
            ),
        ]
