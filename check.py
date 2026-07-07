root = r'c:\Users\suman\Downloads\perez-personal-portfolio-template-2024-10-30-14-22-46-utc\light-version'
with open(root + r'\index.html', 'rb') as f:
    data = f.read()
crlf = data.count(b'\r\n')
lf = data.count(b'\n') - crlf
print(f'CRLF: {crlf}, LF-only: {lf}')
idx = data.find(b'Synergistically seize')
print(f'Synergistically idx: {idx}')
if idx >= 0:
    print(repr(data[idx:idx+120]))
idx2 = data.find(b'Energistically')
print(f'Energistically idx: {idx2}')
if idx2 >= 0:
    print(repr(data[idx2:idx2+120]))
