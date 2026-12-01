# Plantillas LaTeX del Consejo de Estudiantes de la Universidad de Zaragoza

Plantillas de los documentos del Consejo de Estudiantes de la Universidad de Zaragoza (CEUZ): convocatorias,
actas, informes y acuerdos de la Comisión Permanente, certificados y documentos generales, con la identidad
corporativa de la Universidad. Todos los ejemplos usan nombres y fechas inventados.

**Empieza por la [guía de los documentos](plantillas/guia-de-uso.pdf)**, que vale también para quien no use LaTeX: tipos de documento y quién los firma, numeración, aspecto,
qué hacer antes de firmar y publicar, y qué hacer cuando cambia la Comisión Permanente, incluidos los puestos en otros órganos que dependen de ella. La última sección explica las plantillas LaTeX.

## Qué hay

| Archivo | Para qué |
|---|---|
| `plantillas/ceuz.sty` | Estilo común (página, colores, cabecera, pie, marca «BORRADOR», firma). No se toca al redactar. |
| `plantillas/config.tex` | Quién firma y la marca «BORRADOR». Lo único que se cambia al empezar un curso. |
| `plantillas/convocatoria.tex` | Convocatoria de Pleno (`Co_AAAA_NNN`) |
| `plantillas/acta-pleno.tex` | Acta de Pleno, con la asistencia en columna por centro |
| `plantillas/informe-permanente.tex` | Informe de la Comisión Permanente (`ICP_AAAA_NNN`) |
| `plantillas/acuerdo-permanente.tex` | Acuerdo de la Comisión Permanente (`ACP_AAAA_NNN`) |
| `plantillas/documento.tex` | Documento general: propuestas, comunicados, guías |
| `plantillas/certificado-suplencia.tex` | Certificado de suplencia rellenable (art. 7.3 RCEUZ) |
| `plantillas/justificante-asistencia.tex` | Justificantes de asistencia, uno por página |
| `plantillas/guia-de-uso.tex` | La guía de uso (hecha con las propias plantillas) |
| `herramientas/comprobar-pdf.py` | Comprueba que un PDF se puede firmar (sin `/OpenAction`, `/AA` ni JavaScript) |
| `herramientas/separar-paginas.py` | Separa un PDF en un archivo por página (justificantes) |

## Compilar

Con XeLaTeX: la primera línea de cada `.tex` lo indica (`% !TEX program = xelatex`).

```bash
cd plantillas
latexmk convocatoria.tex
```

En Overleaf: sube la carpeta `plantillas/` y elige **XeLaTeX** en «Menu → Compiler».

## Fuente

Las plantillas usan Myriad Pro, la del Manual de identidad corporativa de la Universidad, si encuentran
`plantillas/fuentes/MyriadPro-Regular.otf`, `-Bold.otf`, `-It.otf` y `-BoldIt.otf`. Es de pago, así que no
está en el repositorio (el `.gitignore` impide subirla). Sin ella se usa Source Sans 3 (paquete `sourcesans`),
su pariente libre.

## Identidad

Página «oficio» del [Manual de identidad corporativa de la Universidad de Zaragoza](https://gic.unizar.es/sites/gic/files/identidadCorporativa/manual-completo-1474.pdf)
(pág. 82) con los recursos oficiales de [gic.unizar.es](https://gic.unizar.es/recursos-identidad-corporativa):
logotipo del Consejo (`img/logo-ceuz.pdf`), marca de agua (`img/sello-agua.png`) y elemento «unizar.es»
(`img/unizar-es.pdf`). Azul Pantone 653 (`#223D71`) y sus tramas del 80 % y del 50 %. Los detalles, en la guía.

La estructura sigue la de las [plantillas del Consejo de Estudiantes de Ciencias](https://github.com/cienzdel/plantillas-latex).
