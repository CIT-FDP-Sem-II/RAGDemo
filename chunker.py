def split_text(text: str, chunk_size: int = 1000, overlap:int = 200):#text - 10000
    chunks = []
    start = 0
    while start < len(text): #0 < 10000, 800 < 10000, 1600 < 10000, 2400 < 10000
        end = start + chunk_size #1000, 1800, 2600, 3400
        chunk = text[start: end] #0:1000, 800:1800, 1600:2600, 2400:3400       
        if chunk.strip():
            chunks.append(chunk)
        start += chunk_size - overlap #800,1600, 2400, 3600
    return chunks
