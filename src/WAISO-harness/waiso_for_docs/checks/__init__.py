"""Docs の検査 K'_Docs と、成果物の型 Y_Docs。読み込むと waiso_auth に登録する。

型は qmd と markdown の YAML の type で決まるので、拡張子の登録 artifact.register は呼ばない。
"""
from waiso_auth import artifact
from waiso_auth.checks import register
from waiso_for_docs import DOMAIN, TYPES
from waiso_for_docs.checks import (
          language,
          link,
          readability,
          sentence,
          status,
          structure,
          terms,
)

register({"docs-items": structure.check_items, "docs-status": status.check,
          "docs-placeholder": structure.check_placeholder, "docs-numbering": structure.check_numbering,
          "docs-sentence": sentence.check_sentence, "docs-paragraph": sentence.check_paragraph,
          "docs-link": link.check, "docs-terms": terms.check, "docs-language": language.check,
          "docs-readability": readability.check}, DOMAIN)
artifact.register_types(set(TYPES), DOMAIN)
