import os
import shutil
from extractors.pdf_loader import load_pdf_text
from classifier.local_llm import classify_text_ollama

INPUT_DIR = os.path.join(os.getcwd(), 'input')
OUTPUT_DIR = os.path.join(os.getcwd(), 'output')

def ensure_output_folders():
    from classifier.local_llm import CATEGORIES
    for cat in CATEGORIES:
        path = os.path.join(OUTPUT_DIR, cat)
        if not os.path.exists(path):
            os.makedirs(path)

def process_files():
    if not os.path.exists(INPUT_DIR):
        print(f"Input directory not found: {INPUT_DIR}")
        return

    files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith('.pdf')]
    print(f"Found {len(files)} PDF files to process.")

    for filename in files:
        file_path = os.path.join(INPUT_DIR, filename)
        print(f"Processing: {filename}...")
        
        # 1. Extract
        text = load_pdf_text(file_path)
        if not text:
            print("  -> Failed to extract text.")
            continue
            
        # 2. Classify
        category = classify_text_ollama(text)
        print(f"  -> Classified as: {category}")
        
        # 3. Move
        dest_dir = os.path.join(OUTPUT_DIR, category)
        if not os.path.exists(dest_dir):
             os.makedirs(dest_dir) # Should exist, but safety check
        
        dest_path = os.path.join(dest_dir, filename)
        
        # Avoid overwrite
        counter = 1
        base, ext = os.path.splitext(filename)
        while os.path.exists(dest_path):
            dest_path = os.path.join(dest_dir, f"{base}_{counter}{ext}")
            counter += 1
            
        shutil.move(file_path, dest_path)
        print(f"  -> Moved to {category}/")

if __name__ == "__main__":
    ensure_output_folders()
    process_files()
