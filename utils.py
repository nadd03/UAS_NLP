from pypdf import PdfReader
from transformers import T5Tokenizer, T5ForConditionalGeneration
import torch

# Gunakan model yang sudah ada di laptop kamu (T5-small)
tokenizer = T5Tokenizer.from_pretrained("t5-small")
model = T5ForConditionalGeneration.from_pretrained("t5-small")

def read_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content + " "
    return text

def summarize_text(text):
    # 1. PECAH TEKS MENJADI POTONGAN (CHUNKING)
    # T5-small maksimal menerima 512 token, jadi kita pecah teks per ~1000 karakter
    max_chunk_length = 1000 
    chunks = [text[i:i + max_chunk_length] for i in range(0, len(text), max_chunk_length)]
    
    summaries = []

    for chunk in chunks:
        if len(chunk.strip()) < 50: # Abaikan potongan yang terlalu pendek
            continue
            
        input_text = "summarize: " + chunk
        inputs = tokenizer.encode(
            input_text, 
            return_tensors="pt", 
            max_length=512, 
            truncation=True
        )

        # 2. GENERASI RINGKASAN PER POTONGAN
        summary_ids = model.generate(
            inputs,
            max_length=150, 
            min_length=40, 
            length_penalty=2.0,
            num_beams=4,
            early_stopping=True
        )
        
        chunk_summary = tokenizer.decode(summary_ids[0], skip_special_tokens=True)
        summaries.append(chunk_summary)

    # 3. GABUNGKAN SEMUA HASIL
    # Menambahkan poin-poin agar hasilnya lebih rapi seperti ChatGPT
    final_output = "### Ringkasan Poin-Poin:\n\n"
    for s in summaries:
        final_output += f"- {s.capitalize()}\n"
        
    return final_output