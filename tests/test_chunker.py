from pipelines.chunker import Chunker

# Simulate output from DocumentLoader
sample_doc = {
    "report.pdf": [
        "This is a long block of text from a PDF. " * 30,  # Simulated block
        "Another paragraph from a PDF section. " * 20
    ]
}

chunker = Chunker()
for fname, blocks in sample_doc.items():
    chunks = chunker.chunk_document(fname, blocks)
    print(f"📄 {fname} - {len(chunks)} chunks")
    for c in chunks[:2]:
        print(f"🧩 {c['chunk_id']} → {c['text'][:60]}...\n")
