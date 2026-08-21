#from here


# import pymupdf

# pdf_path = "pdfs/abstart_docx.pdf"

# document = pymupdf.open(pdf_path)

# full_text = ""

# for page in document:
#     text = page.get_text()
#     full_text += text + "\n"

# document.close()

# print(full_text)


#the above code is for only text extraction only




 #this is a basic chunking of character chunking
# import pymupdf


# def create_chunks(text, chunk_size=500, overlap=50):

#     chunks = []

#     start = 0

#     while start < len(text):

#         end = start + chunk_size

#         chunk = text[start:end]

#         chunks.append(chunk)

#         start = end - overlap

#     return chunks


# pdf_path = "pdfs/abstart_docx.pdf"

# document = pymupdf.open(pdf_path)

# full_text = ""

# for page in document:
#     text = page.get_text()
#     full_text += text + "\n"

# document.close()


# chunks = create_chunks(full_text)

# print("Number of chunks:", len(chunks))

# for i, chunk in enumerate(chunks):

#     print(f"\n--- Chunk {i + 1} ---")

#     print(chunk)



#upto here it is basic chunking like character chunking









#from here this is a paragraph chunking which is more effective than character chunking

import pymupdf


import pymupdf


def create_chunks(text, chunk_size=500, overlap=50):

    paragraphs = text.split("\n\n")

    chunks = []
    current_chunk = ""

    for paragraph in paragraphs:

        paragraph = paragraph.strip()

        if not paragraph:
            continue

        if len(current_chunk) + len(paragraph) <= chunk_size:

            current_chunk += paragraph + "\n\n"

        else:

            if current_chunk:
                chunks.append(current_chunk.strip())

            current_chunk = paragraph + "\n\n"

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks


pdf_path = "pdfs/abstart_docx.pdf"

document = pymupdf.open(pdf_path)

full_text = ""

for page in document:
    text = page.get_text()
    full_text += text + "\n"

document.close()


chunks = create_chunks(full_text)

print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks):

    print(f"\n--- Chunk {i + 1} ---")
    print(chunk)

pdf_path = "pdfs/abstart_docx.pdf"

document = pymupdf.open(pdf_path)

full_text = ""

for page in document:
    text = page.get_text()
    full_text += text + "\n"

document.close()


chunks = create_chunks(full_text)

print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks):

    print(f"\n--- Chunk {i + 1} ---")

    print(chunk)