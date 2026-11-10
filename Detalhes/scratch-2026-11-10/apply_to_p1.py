# -*- coding: utf-8 -*-
"""
Aplica as adições aprovadas diretamente em MATERIAS/P1 - Direito Administrativo.md
"""
import shutil
from blocks_data import build_blocks

TARGET_FILE = 'MATERIAS/P1 - Direito Administrativo.md'

with open(TARGET_FILE, 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines in target file before: {len(lines)}")

# 1. Correção pontual da linha 138
old_line_target = "| **Foro processual (Justiça Federal)** | Sim, se federal (CF, art. 109, I) | Sim, se federal | **Não** — mesmo sendo federal, litiga na Justiça Estadual (exceção expressa do art. 109, I, CF) | Não — Justiça Estadual |\n"
new_line_target = "| **Foro processual (Justiça Federal)** | Sim, se federal (CF, art. 109, I) | Sim, se federal (CF, art. 109, I) | **Sim, se federal (CF, art. 109, I)** (exceções: falência, acidente de trabalho, JE e JT) | **Não** — mesmo federal, litiga na Justiça Estadual (CF art. 109, I e Súmula 556/STF) |\n"

replaced_138 = False
for i, line in enumerate(lines):
    if "**Foro processual (Justiça Federal)**" in line:
        print(f"Found line {i+1}: {line.strip()}")
        lines[i] = new_line_target
        replaced_138 = True
        break

assert replaced_138, "Erro: Não encontrou a linha 138 para corrigir"
print("Correção da linha 138 aplicada com sucesso!")

# 2. Inserção dos blocos
blocks = build_blocks()
print(f"Total blocks to insert: {len(blocks)}")

inserted_count = 0
for heading, content in blocks.items():
    found_idx = -1
    heading_clean = heading.strip()
    for i, line in enumerate(lines):
        if line.strip() == heading_clean:
            found_idx = i
            break
        elif line.strip().startswith(heading_clean):
            found_idx = i
            break
    
    if found_idx == -1:
        for i, line in enumerate(lines):
            if heading_clean.lower() in line.strip().lower() and line.startswith('#'):
                found_idx = i
                break
                
    if found_idx != -1:
        print(f"Found heading '{heading_clean[:40]}...' at line {found_idx+1}")
        insert_pos = found_idx + 1
        if insert_pos < len(lines) and (lines[insert_pos].strip().startswith('- [ ] status') or lines[insert_pos].strip().startswith('- [x] status')):
            insert_pos += 1
        
        content_lines = [l + '\n' for l in content.strip().split('\n')]
        insertion = ['\n'] + content_lines + ['\n']
        lines[insert_pos:insert_pos] = insertion
        inserted_count += 1
    else:
        print(f"WARNING: Heading NOT found: '{heading_clean}'")

assert inserted_count == len(blocks), f"Erro: Apenas {inserted_count}/{len(blocks)} blocos inseridos"
print(f"Successfully processed {inserted_count}/{len(blocks)} blocks")

with open(TARGET_FILE, 'w', encoding='utf-8') as f:
    f.writelines(lines)

print(f"New line count in target file after: {len(lines)}")
