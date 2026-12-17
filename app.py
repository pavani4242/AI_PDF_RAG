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

# import pymupdf


# import pymupdf


# def create_chunks(text, chunk_size=500, overlap=50):

#     paragraphs = text.split("\n\n")

#     chunks = []
#     current_chunk = ""

#     for paragraph in paragraphs:

#         paragraph = paragraph.strip()

#         if not paragraph:
#             continue

#         if len(current_chunk) + len(paragraph) <= chunk_size:

#             current_chunk += paragraph + "\n\n"

#         else:

#             if current_chunk:
#                 chunks.append(current_chunk.strip())

#             current_chunk = paragraph + "\n\n"

#     if current_chunk:
#         chunks.append(current_chunk.strip())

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

#the above is upto the sentence corrctely splitting chunking code which  can't make chunks  for . , , , !, ......like this symbols






#this wwas the updated  for those symbols


# import pymupdf
# import re


# def split_into_sentences(text):

#     sentences = re.split(r'(?<=[.!?])\s+', text)

#     return sentences


# def create_chunks(text, chunk_size=500, overlap=50):

#     sentences = split_into_sentences(text)

#     chunks = []

#     current_chunk = ""

#     for sentence in sentences:

#         sentence = sentence.strip()

#         if not sentence:
#             continue

#         if len(current_chunk) + len(sentence) <= chunk_size:

#             current_chunk += sentence + " "

#         else:

#             if current_chunk:
#                 chunks.append(current_chunk.strip())

#             current_chunk = sentence + " "

#     if current_chunk:
#         chunks.append(current_chunk.strip())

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


#upto the above that was the code without overlapping





#now with overlapping code is here
import pymupdf
import re

def clean_text(text):
    text = re.sub(r'\n+', ' ', text)   # new lines -> space
    text = re.sub(r'\s+', ' ', text)   # many spaces -> one space
    return text.strip()

# Step 1: Split text into sentences
def split_into_sentences(text):
    sentences = re.split(r'(?<=[.!?])\s+', text)
    return sentences


# Step 2: Create chunks with overlap
def create_chunks(text, chunk_size=500, overlap=2):

    sentences = split_into_sentences(text)

    chunks = []
    current_chunk = []
    current_length = 0

    for sentence in sentences:

        sentence = sentence.strip()

        if not sentence:
            continue

        # Check whether adding this sentence exceeds chunk size
        if current_length + len(sentence) <= chunk_size:

            current_chunk.append(sentence)
            current_length += len(sentence) + 1

        else:

            # Save current chunk
            chunks.append(" ".join(current_chunk))

            # Keep last 'overlap' sentences
                        # Keep last 'overlap' sentences
            current_chunk = current_chunk[-overlap:]

            # Remove overlap sentences until the new sentence fits
            while current_chunk and sum(len(s) + 1 for s in current_chunk) + len(sentence) > chunk_size:
                current_chunk.pop(0)

            # Add the new sentence
            current_chunk.append(sentence)
            current_length = sum(len(s) + 1 for s in current_chunk)


    # Add final chunk
    if current_chunk:
        chunks.append(" ".join(current_chunk))

    return chunks


# Step 3: Extract text from PDF
pdf_path = "pdfs/abstart_docx.pdf"

document = pymupdf.open(pdf_path)

full_text = ""

for page in document:
    text = page.get_text()
    full_text += text + "\n"

document.close()

full_text = clean_text(full_text)

# Step 4: Create chunks
chunks = create_chunks(full_text, chunk_size=500, overlap=2)


# Step 5: Display chunks
print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks):

    print(f"\n--- Chunk {i + 1} ---")
    print(chunk)
    print("Length:", len(chunk))