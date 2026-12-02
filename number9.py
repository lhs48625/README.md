from pathlib import Path
import argparse
from llama_index.core import SimpleDirectoryReader
from helpers import lexical_answer, sample_documents, html_text, fetch_example_web
documents = sample_documents()
result = lexical_answer(documents, "반품 기한")
print(result["answer"])
print([source["name"] for source in result["sources"]])
unknown = lexical_answer(documents, "화성 중력")
print(unknown["answer"])


root = Path(__file__).resolve().parents[2] / "data"
documents = SimpleDirectoryReader(
input_files=[str(root / "sample_policy.pdf")]
).load_data()
print("PDF 문서 수:", len(documents))
print(html_text((root / "sample_page.html").read_text(encoding="utf-8")))
parser = argparse.ArgumentParser()
parser.add_argument("--web", action="store_true")
if parser.parse_args().web:
    print(fetch_example_web()[:200])