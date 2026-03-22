from pdfminer.high_level import extract_text

def extracted_resume_text(file_path):

    text = extract_text(file_path)

    return text

#Word Count in Resume
def count_resume_words(text):

    if not text:
        return 0
    
    #spliit text into words
    words = text.split()

    #Count words
    word_count = len(words)

    return word_count