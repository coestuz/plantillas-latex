"""Comprueba que un PDF se puede firmar con AutoFirma o Acrobat.

Uso: python comprobar-pdf.py documento.pdf [otro.pdf ...]

Falla si el catálogo del PDF tiene una acción de apertura (/OpenAction) o
acciones adicionales (/AA), o si el PDF contiene JavaScript. hyperref añade
/OpenAction por defecto; las plantillas lo evitan con pdfstartview={}.
Los enlaces normales (/Link con /GoTo o /URI) no son un problema.
Avisa también si queda la palabra BORRADOR en el texto.
Necesita pypdf (pip install pypdf).
"""
import sys
from pypdf import PdfReader

sys.stdout.reconfigure(encoding='utf-8')


def comprobar(ruta):
    lector = PdfReader(ruta)
    raiz = lector.trailer['/Root']
    problemas = []
    if '/OpenAction' in raiz:
        problemas.append('tiene /OpenAction (acción al abrir)')
    if '/AA' in raiz:
        problemas.append('tiene /AA (acciones adicionales)')
    nombres = raiz.get('/Names')
    if nombres is not None and '/JavaScript' in nombres.get_object():
        problemas.append('tiene JavaScript en /Names')
    with open(ruta, 'rb') as f:
        if b'/JavaScript' in f.read():
            problemas.append('contiene JavaScript')
    texto = ''.join(p.extract_text() or '' for p in lector.pages)
    avisos = ['aparece la palabra BORRADOR: revisa que no quede la marca'] if 'BORRADOR' in texto else []
    estado = 'NO SE PUEDE FIRMAR' if problemas else 'se puede firmar'
    print(f'{ruta}: {estado} ({len(lector.pages)} págs.)')
    for p in problemas:
        print('  -', p)
    for a in avisos:
        print('  aviso:', a)
    return not problemas


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(0 if all([comprobar(r) for r in sys.argv[1:]]) else 1)
