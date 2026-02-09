
import zipfile
import xml.etree.ElementTree as ET
import sys

def extract_text_from_docx(docx_path, output_path):
    try:
        with zipfile.ZipFile(docx_path) as z:
            xml_content = z.read('word/document.xml')
        
        tree = ET.fromstring(xml_content)
        text = []
        
        # XML namespace for Word documents
        ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
        
        for p in tree.findall('.//w:p', ns):
            paragraph_text = []
            for t in p.findall('.//w:t', ns):
                if t.text:
                    paragraph_text.append(t.text)
            text.append(''.join(paragraph_text))
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(text))
            
        print(f"Successfully extracted text to {output_path}")

    except Exception as e:
        print(f"Error extracting text: {e}")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python read_docx.py <docx_path> <output_path>")
        sys.exit(1)
    
    docx_path = sys.argv[1]
    output_path = sys.argv[2]
    extract_text_from_docx(docx_path, output_path)
