root = r'c:\Users\suman\Downloads\perez-personal-portfolio-template-2024-10-30-14-22-46-utc\light-version'
with open(root + r'\index.html', 'rb') as f:
    data = f.read()

idx = data.find(b'Energistically')
print(f'idx: {idx}')
if idx >= 0:
    chunk = data[idx-200:idx+400]
    print(repr(chunk))
