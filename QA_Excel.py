import re
import pypdf
import pandas as pd

def extract_qa_from_pdf(pdf_path):
    # Extract all text from the PDF
    reader = pypdf.PdfReader(pdf_path)
    full_text = ""
    for page in reader.pages:
        text = page.extract_text()
        if text:
            full_text += text + "\n"
            
    # Clean up excess whitespaces/newlines to make regex matching reliable
    # Normalizing line breaks helps handle instances where text spans multiple lines
    full_text = re.sub(r'\s+', ' ', full_text)

    # This matches "Q:" followed by anything up to the next "?"
    # and "A:" followed by anything until it hits the next "Q:" (or ends)
    # Using lookahead (?=Q:|$) ensures it stops right before the next question or at EOF.
    qa_pattern = re.compile(r'Q:\s*(.*?)\?\s*A:\s*(.*?)(?=Q:|$)', re.IGNORECASE)

    # Find all occurrences
    matches = qa_pattern.findall(full_text)

    questions = []
    answers = []

    for q, a in matches:
        # Re-attach the question mark since the group inside the regex excludes it
        questions.append(f"Q: {q.strip()}?")
        answers.append(f"A: {a.strip()}")

    # Store in a pandas DataFrame
    df = pd.DataFrame({
        'Questions': questions,
        'Answers': answers
    })

    return df

# --- Execution ---
pdf_filename = "pdf name"
output_excel = "Excel_Output.xlsx"

try:
    print(o:=f"Extracting Q&A pairs from '{pdf_filename}'...")
    df_qa = extract_qa_from_pdf(pdf_filename)
    
    # Save the dataframe to an Excel spreadsheet
    df_qa.to_excel(output_excel, index=False)
    print(f"Success! Extracted {len(df_qa)} pairs.")
    print(f"File saved to: {output_excel}")
    
    # Preview the first few rows
    print("\nPreview of extracted data:")
    print(df_qa.head())

except FileNotFoundError:
    print(f"Error: The file '{pdf_filename}' was not found. Please check the path.")
except Exception as e:
    print(f"An error occurred: {e}")