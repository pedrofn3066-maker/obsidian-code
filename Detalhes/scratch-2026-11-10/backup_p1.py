# -*- coding: utf-8 -*-
import sys
import shutil

SOURCE_FILE = 'MATERIAS/P1 - Direito Administrativo.md'
BACKUP_FILE = 'scratch/P1_Direito_Administrativo_backup.md'

shutil.copyfile(SOURCE_FILE, BACKUP_FILE)
print(f"Backup criado com sucesso em: {BACKUP_FILE}")
