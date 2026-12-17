from pdf_loader import extract_text_from_pdf
from chunking import create_chunks
from embeddings import create_embeddings
from vector_store import store_chunks

pdf_path = "pdfs/abstart_docx.pdf"

full_text = extract_text_from_pdf(pdf_path)
chunks = create_chunks(full_text, chunk_size=500, overlap=2)

print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks[:3]):
    print(f"\n--- Chunk {i + 1} ---")
    print(chunk)
    print("Length:", len(chunk))

embeddings = create_embeddings(chunks)
print("\nEmbeddings shape:", embeddings.shape)
print("First 5 numbers of chunk 1:", embeddings[0][:5])

collection = store_chunks(chunks, embeddings)
print("Stored in vector DB:", collection.count())