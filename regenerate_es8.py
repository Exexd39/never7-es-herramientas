import io, re

dump = r'C:\Users\Sofia\AppData\Local\Temp\opencode\dump_C_IL2D6_3.txt'
lines = io.open(dump, encoding='utf-8').read().splitlines()

ES = {}
for line in lines:
    m = re.match(r'^(\d+)( =dup\d+)?\|', line)
    if m and not m.group(2):
        k = int(m.group(1))
        rest = line[m.end():]
        if rest.startswith('|'):
            rest = rest[1:]
        ES[k] = rest

content = 'FILL_DUPES = True\nES = {\n'
for k in sorted(ES.keys()):
    val = ES[k]
    val_esc = val.replace('\\', '\\\\').replace("'", r"\'")
    content += f'{k}: "{val_esc}",\n'
content += '}\n'

with open('es-work/applied/es_C_IL2D6_3.py', 'w', encoding='utf-8') as f:
    f.write(content)
print('Written', len(ES), 'keys')
