import re
import os

xml_path = r'conference_temp\word\document.xml'
if not os.path.exists(xml_path):
    print(f"Error: {xml_path} not found")
    exit(1)

with open(xml_path, 'r', encoding='utf-8') as f:
    content = f.read()

# Extract content between <w:t> and </w:t> tags
texts = re.findall(r'<w:t[^>]*>(.*?)</w:t>', content)

with open('conference_text.txt', 'w', encoding='utf-8') as f:
    for t in texts:
        f.write(t + '\n')

print("Extraction successful")
