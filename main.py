from PyPDF2 import PdfReader
import re
import io
import sys

#regex = '[+](\d{3})\d{2}[- ]\d{7}'
regex = '(?:\+(\d{3}))?\d{2}\-\d{7}'
#fullname = 'C:/Users/alexk/OneDrive/Desktop/My CV/2025/PDF/Alex KH - CV - ENG.docx.pdf'
length = len(sys.argv)
try:
    if length >= 2:
        fullname = sys.argv[1]
    else:
        fullname = 'C:/Users/alexk/OneDrive/Desktop/My CV/2025/PDF/Alex KH - CV - ENG.pdf'

    for index in range(1, length):
        print(sys.argv[index])
except IndexError:
    print('Out of range')

print(length)
#fullname = 'C:\\Users\\alexk\\DesktopAlex K - CV.pdf'
with open(fullname, 'rb') as file:  #optional

    #reader = PdfReader(fullname)
    reader = PdfReader(file)    #optionmal
    number_of_pages = len(reader.pages)
    page = reader.pages[0]
    text = page.extract_text()
    #found = re.search('[+]([0-9]{3})[0-9]{2}[- ][0-9]{7}', text)
    #found = re.search("[+]?(972)", text)
    found = re.search(regex, text)
    print(text)
    if (pos := text.find('@')):
        print(pos)




