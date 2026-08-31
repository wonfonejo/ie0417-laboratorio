# Laboratorio: control de versiones y documentación automática

IE0417 - Diseño de Software para Ingeniería

Estudiante: Julián Brenes Zúñiga  
Carné: C31329

## Enlaces

Repositorio de entrega:

https://github.com/wonfonejo/ie0417-laboratorio

Sitio web público:

https://ie0417-documentacion.netlify.app/

Documentación C++ con Doxygen:

https://ie0417-documentacion.netlify.app/cpp/

Documentación Python con Sphinx:

https://ie0417-documentacion.netlify.app/python/

## Proyectos seleccionados

### Eigen

Proyecto C++ utilizado para la generación de documentación mediante Doxygen.

Repositorio original:

https://gitlab.com/libeigen/eigen

Commit analizado:

`cc36112318a3192d9f1b46526c2a74828bcfe72b`

Debido al tamaño del proyecto completo, la generación se realizó sobre el subsistema `Eigen/src/Core`.

### python-control

Proyecto Python utilizado para la generación de documentación mediante Sphinx.

Repositorio original:

https://github.com/python-control/python-control

Commit analizado:

`a7754794dcc9d3ef2060cc1b2486bd42b73395cc`

## Regeneración de la documentación

Los repositorios externos se mantienen fuera del repositorio de entrega. La estructura local utilizada durante el laboratorio fue:

```text
Desktop/
├── ie0417-laboratorio/
└── ie0417-proyectos/
    ├── eigen/
    └── python-control/
```

### Doxygen

Desde la raíz de `ie0417-laboratorio`:

```powershell
doxygen doxygen\Doxyfile 2>&1 | Tee-Object -FilePath doxygen\build.log
```

La documentación HTML se genera inicialmente en:

```text
generated/html/
```

Para preparar la documentación de C++ dentro del sitio estático:

```powershell
New-Item site\cpp -ItemType Directory -Force
Copy-Item generated\html\* site\cpp -Recurse -Force
```

### Sphinx

Crear un entorno virtual desde la raíz del laboratorio:

```powershell
python -m venv .venv
```

Instalar las dependencias de documentación:

```powershell
.\.venv\Scripts\python.exe -m pip install -r sphinx\requirements-docs.txt
```

Instalar `python-control` en modo editable:

```powershell
.\.venv\Scripts\python.exe -m pip install -e ..\ie0417-proyectos\python-control
```

Generar la referencia de API, excluyendo los módulos de pruebas:

```powershell
.\.venv\Scripts\sphinx-apidoc.exe -f -e -o sphinx\source\api ..\ie0417-proyectos\python-control\control ..\ie0417-proyectos\python-control\control\tests
```

Construir la documentación HTML:

```powershell
.\.venv\Scripts\sphinx-build.exe -E -a -b html sphinx\source site\python 2>&1 | Tee-Object -FilePath sphinx\build.log
```

## Herramientas utilizadas

- Git: `2.49.0.windows.1`
- cloc: `2.10`
- Doxygen: `1.18.0`
- Graphviz: `16.0.0`
- Python: `3.11.9`
- Sphinx: `9.0.4`
- numpydoc: `1.10.0`
- Furo: `2025.12.19`
- Netlify CLI: `27.4.1`

## Contenido principal del repositorio

- `git/learn-git-branching.md`: documentación de los niveles realizados en Learn Git Branching.
- `git/evidencias/`: capturas correspondientes a los niveles y mapas de progreso.
- `doxygen/Doxyfile`: configuración utilizada para generar la documentación de Eigen Core.
- `doxygen/mainpage.md`: página principal utilizada por Doxygen.
- `doxygen/build.log`: registro de generación de Doxygen.
- `doxygen/evidencias/`: capturas representativas de la documentación generada.
- `sphinx/source/`: configuración y fuentes utilizadas por Sphinx.
- `sphinx/requirements-docs.txt`: dependencias necesarias para regenerar la documentación.
- `sphinx/build.log`: registro de generación de Sphinx.
- `sphinx/evidencias/`: capturas representativas de la documentación generada.
- `site/`: versión estática publicada del sitio.
- `informe.md`: selección de proyectos, análisis de las documentaciones y comparación entre Doxygen y Sphinx.
