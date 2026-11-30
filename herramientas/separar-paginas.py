"""Separa un PDF en un archivo por página (p. ej., los justificantes de asistencia).

Uso: python separar-paginas.py justificante-asistencia.pdf carpeta-de-salida [prefijo]

Escribe carpeta-de-salida/prefijo-01.pdf, prefijo-02.pdf... Si el PDF ya está
firmado, separarlo invalida la firma: se separa antes y se firma cada archivo.
Necesita pypdf (pip install pypdf).
"""
import os
import sys
from pypdf import PdfReader, PdfWriter

if len(sys.argv) < 3:
    print(__doc__)
    sys.exit(2)
origen, salida = sys.argv[1], sys.argv[2]
prefijo = sys.argv[3] if len(sys.argv) > 3 else 'justificante'
os.makedirs(salida, exist_ok=True)
for i, pagina in enumerate(PdfReader(origen).pages, 1):
    escritor = PdfWriter()
    escritor.add_page(pagina)
    with open(os.path.join(salida, f'{prefijo}-{i:02d}.pdf'), 'wb') as f:
        escritor.write(f)
    print(os.path.join(salida, f'{prefijo}-{i:02d}.pdf'))
