import io, re

dump = r'C:\Users\Sofia\AppData\Local\Temp\opencode\dump_C_IL2D5_2.txt'
lines = io.open(dump, encoding='utf-8').read().splitlines()

# Build ES dict from dump, skipping =dupN entries
ES = {}
for line in lines:
    m = re.match(r'^(\d+)( =dup\d+)?\|', line)
    if m and not m.group(2):  # has key, not a dup
        k = int(m.group(1))
        rest = line[m.end():]
        if rest.startswith('|'):
            rest = rest[1:]
        ES[k] = rest

# Write the Python file
content = 'FILL_DUPES = True\nES = {\n'
for k in sorted(ES.keys()):
    val = ES[k]
    # Escape double quotes for safety
    val_esc = val.replace('\\', '\\\\').replace("'", r"\'")
    content += f'{k}: "{val_esc}",\n'
content += '}\n'

with open('es-work/applied/es_C_IL2D5_2.py', 'w', encoding='utf-8') as f:
    f.write(content)
print('File written successfully')
print('Number of keys:', len(ES))
print('Keys:', sorted(ES.keys())[:5], '...', sorted(ES.keys())[-5:])
