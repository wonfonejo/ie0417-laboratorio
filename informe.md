# Informe del laboratorio

## 1. Selección de proyectos

### 1.1 Proyecto C++: Eigen

Para la documentación con Doxygen se seleccionó Eigen, una biblioteca de C++ orientada al álgebra lineal y al cálculo numérico.

- Repositorio: https://gitlab.com/libeigen/eigen
- Commit analizado: `cc36112318a3192d9f1b46526c2a74828bcfe72b`
- Licencia principal: Mozilla Public License 2.0
- Herramienta de medición: `cloc`

El proyecto completo contiene 1572 archivos relevantes de C/C++ y 277526 líneas de código. Debido a este tamaño, para la generación de documentación se seleccionó específicamente el subsistema `Eigen/src/Core`.

Este subsistema contiene 221 archivos y 92368 líneas de código, por lo que supera ampliamente los requisitos mínimos del laboratorio y mantiene un alcance más manejable para la generación de documentación.

El subsistema también contiene 16581 líneas de comentarios. Esto proporciona una base suficiente para observar qué información puede obtener Doxygen directamente de comentarios estructurados y qué elementos puede inferir a partir del propio código.

### 1.2 Proyecto Python: python-control

Para la documentación mediante Sphinx se seleccionó python-control, una biblioteca orientada al análisis y diseño de sistemas de control.

- Repositorio: https://github.com/python-control/python-control
- Commit analizado: `a7754794dcc9d3ef2060cc1b2486bd42b73395cc`
- Licencia: BSD 3-Clause
- Herramienta de medición: `cloc`

El proyecto contiene 156 archivos Python y 36884 líneas de código, además de 21060 líneas de comentarios.

python-control fue seleccionado por tratarse de un proyecto real relacionado directamente con aplicaciones de ingeniería y por utilizar docstrings en sus módulos, clases y funciones. Esto permite analizar de forma clara el funcionamiento de `autodoc`, `numpydoc` y otras herramientas de Sphinx para generar una referencia de API.

## 2. Documentación con Doxygen

### 2.1 Configuración utilizada

Se generó un `Doxyfile` propio para documentar el subsistema `Eigen/src/Core`. La configuración principal incluyó:

- Nombre del proyecto: `Eigen Core`.
- Identificación de la versión mediante el commit `cc361123`.
- Procesamiento recursivo del subsistema seleccionado.
- Inclusión de archivos C y C++.
- Generación de documentación HTML.
- Extracción de las entidades disponibles en el código.
- Navegación por archivos, clases, estructuras y espacios de nombres.
- Exploración del código fuente mediante `SOURCE_BROWSER`.
- Generación de diagramas mediante Graphviz.
- Uso de MathJax para representar fórmulas matemáticas.
- Una página principal propia mediante `mainpage.md`.

La documentación generada se encuentra publicada en:

https://ie0417-documentacion.netlify.app/cpp/

### 2.2 Resultado generado

La documentación permite navegar entre archivos, clases, funciones, estructuras y espacios de nombres del subsistema Core. También presenta relaciones entre entidades, referencias al código fuente y distintos diagramas generados mediante Graphviz.

La página principal identifica el subsistema analizado, el commit utilizado y el proyecto original.

### 2.3 Análisis de la documentación

La página principal proporciona una introducción breve al subsistema seleccionado y permite acceder al resto de la documentación generada.

Doxygen organiza gran parte de la información a partir de la estructura del código C++. Las páginas de clases muestran información como la declaración de la clase, tipos públicos, funciones miembro y relaciones de herencia. Un ejemplo representativo es la documentación de `Eigen::Matrix`, donde aparecen la descripción de la clase, su jerarquía y sus miembros.

Las páginas correspondientes a archivos muestran las entidades declaradas dentro de cada archivo y sus dependencias. En `Complex.h`, por ejemplo, Doxygen muestra las clases, espacios de nombres y funciones encontradas, además de un gráfico de dependencias.

La generación mediante Graphviz permite visualizar relaciones que serían más difíciles de reconocer únicamente leyendo el código. Se obtuvo, entre otros, un gráfico de dependencias entre los directorios `Eigen`, `src` y `Core`.

Doxygen también permite acceder directamente al código fuente. La vista de `Complex.h` muestra el archivo con numeración de líneas y enlaces hacia entidades conocidas por la herramienta, lo que facilita pasar de la documentación a la implementación.

Parte de la información presentada procede directamente de los comentarios existentes en Eigen. Sin embargo, Doxygen también puede inferir información como firmas, miembros, relaciones de herencia, archivos, espacios de nombres y dependencias aunque esas relaciones no estén descritas explícitamente en comentarios.

Para una persona desarrolladora nueva, esta documentación facilita conocer la organización del subsistema, localizar clases y funciones concretas y comprender algunas relaciones estructurales sin tener que explorar manualmente todos los archivos del proyecto.

Como limitación, algunos elementos aparecen incompletos debido a que solamente se documentó `Eigen/src/Core` y no el proyecto completo. Algunas referencias existentes en los comentarios apuntan a grupos o elementos definidos fuera del subsistema seleccionado.

Las evidencias utilizadas se encuentran en:

- `doxygen/evidencias/01-main-page.png`
- `doxygen/evidencias/02-directory-graph.png`
- `doxygen/evidencias/03-class-page.png`
- `doxygen/evidencias/04-file-page.png`
- `doxygen/evidencias/05-source-code.png`

### 2.4 Advertencias encontradas

La generación final terminó sin errores críticos.

El registro completo se conserva en `doxygen/build.log`. Durante la construcción aparecieron advertencias relacionadas principalmente con referencias hacia grupos no incluidos dentro del alcance seleccionado, ambigüedades al relacionar documentación con determinadas entidades y algunas construcciones complejas de C++.

Una de las advertencias más frecuentes fue `Found non-existing group`. Esto se relaciona principalmente con la decisión de documentar únicamente `Eigen/src/Core`, ya que algunos comentarios hacen referencia a grupos definidos en otras partes del proyecto.

También aparecieron advertencias de análisis de determinadas construcciones y referencias que Doxygen no pudo relacionar de forma única. A pesar de estas advertencias, la generación HTML finalizó correctamente y las entidades principales del subsistema pueden navegarse normalmente.

## 3. Documentación con Sphinx

### 3.1 Configuración utilizada

Para python-control se creó una configuración propia de Sphinx dentro del repositorio del laboratorio. El proyecto se trabajó desde un entorno virtual independiente y se instaló python-control en modo editable para permitir que `autodoc` pudiera importar e inspeccionar sus módulos.

Las principales extensiones utilizadas fueron:

- `sphinx.ext.autodoc`, para generar documentación a partir de módulos, clases, funciones y docstrings.
- `sphinx.ext.autosummary`, como apoyo para la generación de referencias de API.
- `sphinx.ext.viewcode`, para incluir enlaces hacia el código fuente.
- `numpydoc`, para interpretar correctamente el estilo de docstrings utilizado por python-control.

Inicialmente se utilizó `sphinx.ext.napoleon`, pero durante la generación aparecieron varios problemas al interpretar determinados docstrings. Debido a que python-control utiliza principalmente el estilo NumPy, se sustituyó por `numpydoc`, lo que permitió reducir los problemas de interpretación y obtener una construcción final sin errores.

La referencia de API se generó mediante `sphinx-apidoc`. Los módulos correspondientes a `control.tests` fueron excluidos, ya que forman parte de la infraestructura interna de pruebas y producían numerosas advertencias de importación que no aportaban información útil para la documentación de la API pública.

Para la presentación se utilizó el tema Furo y se creó un `toctree` que integra la página narrativa con la referencia automática de API.

Las dependencias necesarias para reproducir la documentación se registraron en `sphinx/requirements-docs.txt`.

La documentación publicada se encuentra en:

https://ie0417-documentacion.netlify.app/python/

### 3.2 Resultado generado

El sitio generado mediante Sphinx contiene una portada principal, buscador, navegación lateral, índices y acceso a la referencia de los módulos de python-control.

La portada conecta dos tipos de contenido: una página narrativa escrita específicamente para el laboratorio y una referencia de API generada automáticamente a partir del paquete `control`.

La navegación permite recorrer módulos como `control.statesp`, `control.statefbk`, `control.xferfcn` y otros componentes de la biblioteca.

### 3.3 Análisis de la documentación

La portada funciona como punto de entrada a la documentación y utiliza un `toctree` para integrar las diferentes secciones. Desde ella es posible acceder tanto a la descripción general del proyecto como a la referencia automática de la API.

La página `Descripción general` fue escrita manualmente para proporcionar contexto sobre el propósito de python-control, el commit utilizado y la forma en que se generó la documentación. Este tipo de información no puede obtenerse únicamente mediante introspección del código, por lo que complementa la referencia automática.

Las páginas de módulos muestran las entidades disponibles dentro de cada parte del paquete. Por ejemplo, la documentación de `control.statesp` presenta la clase `StateSpace`, sus clases base, su descripción y los elementos relacionados con ella.

Sphinx obtiene automáticamente una parte importante de esta información mediante `autodoc`. Las firmas de las funciones y los contenidos de los docstrings permiten mostrar descripciones, parámetros, tipos, valores de retorno y otra información relacionada con el uso de la API.

Un ejemplo representativo es la función `control.statefbk.lqr`. Su página muestra la firma de la función, una descripción de su propósito, expresiones matemáticas y las secciones correspondientes a parámetros y valores de retorno. Esto permite utilizar la documentación no solamente para explorar la estructura del proyecto, sino también como referencia práctica para utilizar sus funciones.

La extensión `viewcode` permite pasar desde la documentación de una entidad hacia el código fuente correspondiente. En la documentación de funciones como `lqr` aparece el enlace `[source]`, que abre una vista del módulo donde se puede observar directamente la implementación y sus docstrings.

Los índices y el buscador también ayudan a localizar clases, funciones y módulos sin tener que recorrer manualmente toda la estructura del paquete.

Para una persona usuaria nueva, esta documentación resulta especialmente útil para conocer las funciones disponibles, sus argumentos y resultados. Para una persona desarrolladora también permite relacionar la referencia de API con la implementación mediante los enlaces de `viewcode`.

Entre las limitaciones encontradas se encuentran algunas referencias internas y construcciones presentes en los docstrings originales que no pueden resolverse completamente fuera de la configuración oficial del proyecto. También se decidió excluir `control.tests`, ya que estos módulos corresponden a pruebas internas y generaban numerosos problemas de importación sin aportar contenido relevante para la referencia de API seleccionada.

Las evidencias utilizadas se encuentran en:

- `sphinx/evidencias/01-main-page.png`
- `sphinx/evidencias/02-overview.png`
- `sphinx/evidencias/03-module-page.png`
- `sphinx/evidencias/04-api-function.png`
- `sphinx/evidencias/05-viewcode.png`

### 3.4 Advertencias encontradas

La construcción final de Sphinx terminó con 0 errores y 24 advertencias.

El registro completo se conserva en `sphinx/build.log`.

Durante una primera generación aparecieron más de 150 advertencias, muchas de ellas provocadas por intentos de importar módulos de `control.tests`. Debido a que estos módulos no forman parte de la API pública que se buscaba documentar, fueron excluidos de la generación mediante `sphinx-apidoc`.

También se encontraron errores de interpretación en algunos docstrings al utilizar `napoleon`. Al sustituir esta extensión por `numpydoc`, más apropiada para el estilo utilizado por python-control, la generación pasó a finalizar sin errores.

Las advertencias restantes corresponden principalmente a objetos descritos más de una vez, referencias internas que no pueden resolverse dentro de esta configuración y algunos detalles de formato presentes en los docstrings originales.

Un caso frecuente es `duplicate object description`, que aparece cuando una entidad se expone desde más de un punto de la API. También aparecen algunas referencias internas que dependen de elementos existentes en la documentación oficial de python-control pero no en la configuración creada para este laboratorio.

Estas advertencias no impiden la generación ni la navegación de las entidades principales del proyecto, y la documentación final contiene correctamente los módulos, clases, funciones, parámetros y enlaces al código esperados.

## 4. Comparación entre Doxygen y Sphinx

### 4.1 Tabla comparativa

| Dimensión | Doxygen en C++ | Sphinx en Python |
|---|---|---|
| Fuente principal de la información | Obtiene gran parte de la información directamente de la estructura del código C++, además de aprovechar comentarios estructurados existentes en archivos, clases y funciones. | Obtiene la información principalmente mediante importación de módulos, introspección y docstrings procesados por extensiones como `autodoc` y `numpydoc`. |
| Configuración y proceso de generación | Requiere configurar un `Doxyfile` con rutas de entrada, patrones de archivos, opciones de extracción, navegación, código fuente y diagramas. Una vez configurado, puede analizar directamente los archivos C++. | Requiere configurar `conf.py`, extensiones, rutas de importación, tema, `toctree` y generación de archivos de API. También necesita un entorno Python capaz de importar correctamente el paquete. |
| Organización y navegación | La navegación se organiza principalmente según la estructura del código: archivos, clases, estructuras, espacios de nombres, funciones y jerarquías. | La navegación depende en mayor medida de la estructura definida mediante páginas `.rst`, `toctree` y la referencia de API generada. Permite integrar con facilidad contenido narrativo y referencia técnica. |
| Documentación de API | Puede extraer firmas, miembros, relaciones de herencia, estructuras y funciones directamente del código C++, incluso cuando algunos elementos no tienen comentarios detallados. | `autodoc` obtiene firmas, clases, funciones y métodos al importar los módulos. Los docstrings determinan gran parte del nivel de detalle de parámetros, retornos y descripciones. |
| Diagramas y referencias cruzadas | Tiene una ventaja clara en la generación automática de diagramas estructurales mediante Graphviz, como jerarquías, dependencias e inclusión de archivos. | Puede crear referencias cruzadas muy completas entre entidades y enlazar hacia el código mediante `viewcode`, pero no genera por defecto el mismo nivel de diagramas estructurales que Doxygen. |
| Contenido narrativo | Puede incorporar páginas adicionales, como `mainpage.md`, pero su organización está principalmente orientada a documentar la estructura del código. | Integra de forma natural páginas narrativas escritas manualmente junto con la referencia de API, lo que permite explicar propósito, uso y organización del proyecto. |
| Dependencia de comentarios o docstrings | Puede generar bastante información útil aun cuando los comentarios sean limitados, porque analiza directamente declaraciones y relaciones del código. Los comentarios mejoran las explicaciones y documentación semántica. | La calidad de la referencia depende considerablemente de la calidad y formato de los docstrings. Si los docstrings están incompletos o contienen sintaxis incompatible, la documentación también lo refleja. |
| Facilidad de mantenimiento | Una vez configurado, resulta relativamente sencillo regenerar la documentación cuando cambia el código. Sin embargo, proyectos grandes pueden producir muchos avisos y una cantidad considerable de archivos HTML. | Es sencillo de mantener cuando la estructura del paquete y los docstrings son consistentes, aunque cambios de dependencias o problemas de importación pueden afectar la generación mediante `autodoc`. |
| Audiencia principal | Resulta especialmente útil para personas desarrolladoras que necesitan comprender la estructura interna, relaciones entre clases y organización del código C++. | Resulta muy adecuado tanto para personas usuarias de una biblioteca como para desarrolladores, ya que combina explicación narrativa, referencia de API y acceso al código fuente. |
| Fortalezas y limitaciones | Su principal fortaleza es la capacidad de analizar la estructura del código y generar relaciones y diagramas automáticamente. Como limitación, la documentación puede resultar muy extensa y menos orientada al uso práctico de una API. | Su principal fortaleza es la flexibilidad para combinar documentación narrativa con una API detallada y bien presentada. Como limitación, depende de que los módulos puedan importarse correctamente y de que los docstrings tengan una estructura compatible. |

### 4.2 Análisis comparativo

#### 1. ¿Cuál herramienta produjo información útil con menos configuración y por qué?

En este laboratorio, Doxygen produjo información estructural útil con menos intervención sobre el código fuente. Una vez configuradas las rutas, patrones de archivos y opciones principales del `Doxyfile`, fue capaz de identificar automáticamente clases, funciones, archivos, espacios de nombres y relaciones entre entidades.

Sphinx requirió más preparación. Fue necesario crear un entorno virtual, instalar dependencias, configurar extensiones, resolver el acceso al paquete, generar los archivos de API mediante `sphinx-apidoc` y ajustar el procesamiento de los docstrings. También fue necesario excluir los módulos de pruebas y sustituir `napoleon` por `numpydoc` para obtener una construcción final sin errores.

Sin embargo, esta diferencia depende del tipo de información que se busque. Doxygen produjo con mayor facilidad información sobre la estructura interna del código, mientras que Sphinx permitió obtener una documentación más orientada al uso de la API.

#### 2. ¿Cuál resultado ayuda mejor a comprender la arquitectura del proyecto?

El resultado de Doxygen ayuda mejor a comprender la arquitectura interna del proyecto. La navegación por clases, archivos, espacios de nombres y jerarquías permite observar cómo se relacionan los diferentes elementos del código.

Los diagramas generados mediante Graphviz aportan información adicional que no aparece de forma tan directa en Sphinx. Por ejemplo, los gráficos de dependencias permiten visualizar relaciones entre directorios o archivos sin tener que deducirlas manualmente a partir de los `include`.

Sphinx permite comprender la organización en módulos y paquetes, pero su enfoque resulta más cercano a la interfaz pública del software que a su arquitectura interna.

#### 3. ¿Cuál resultado ayuda mejor a aprender a utilizar la API?

Sphinx resultó más útil para aprender a utilizar la API.

En funciones como `control.statefbk.lqr`, la documentación muestra directamente la firma, el propósito de la función, parámetros, tipos, valores de retorno y expresiones matemáticas asociadas. Esto permite entender rápidamente cómo debe llamarse una función y qué resultados produce.

La combinación de docstrings, `numpydoc`, navegación lateral y buscador hace que la documentación de Sphinx funcione bien como referencia de uso. Doxygen también presenta firmas y descripciones, pero en el proyecto analizado su resultado está más orientado a explorar la estructura del código C++.

#### 4. ¿Qué problemas del código fuente quedaron expuestos al generar la documentación?

La generación de ambas documentaciones permitió identificar problemas que no resultan tan evidentes al observar únicamente el código.

En Eigen aparecieron numerosas referencias hacia grupos que Doxygen no podía encontrar dentro del subsistema `Core`. Esto muestra que parte de la documentación del proyecto depende de elementos definidos en otras secciones del repositorio. También aparecieron referencias ambiguas y algunas construcciones de C++ que Doxygen no pudo interpretar completamente.

En python-control aparecieron docstrings con referencias duplicadas, objetos expuestos desde diferentes puntos de la API, etiquetas internas no definidas y algunos problemas de formato. También se observó que los módulos de pruebas requieren dependencias o condiciones adicionales para poder importarse correctamente.

La generación automática funciona de esta forma también como una herramienta de revisión, ya que permite detectar inconsistencias en comentarios, docstrings y referencias que podrían pasar desapercibidas durante el desarrollo normal.

#### 5. ¿Qué cambios integraría al flujo de desarrollo para mantener la documentación actualizada?

La documentación debería generarse como parte del flujo normal de desarrollo y no únicamente al final de una versión.

En C++ resultaría conveniente mantener los comentarios estructurados junto con las clases y funciones que describen, revisar periódicamente referencias rotas y regenerar Doxygen después de cambios importantes en interfaces o estructuras.

En Python, los docstrings deberían actualizarse al mismo tiempo que cambian las firmas de las funciones. También sería conveniente mantener las páginas narrativas y la estructura del `toctree` dentro del mismo repositorio que el código.

En ambos casos, las configuraciones de Doxygen y Sphinx deberían versionarse junto con el proyecto para que cualquier desarrollador pueda regenerar la documentación de manera reproducible.

#### 6. ¿Qué verificaciones automatizaría en integración continua?

En un sistema de integración continua se podría ejecutar automáticamente la generación completa de ambas documentaciones en cada cambio relevante.

Para Doxygen se verificaría que la generación finalice sin errores críticos y se podría registrar o controlar la cantidad de advertencias para detectar aumentos inesperados.

Para Sphinx se ejecutaría `sphinx-build` y se exigiría que la construcción termine sin errores. También se podrían comprobar enlaces internos, importaciones de módulos y referencias no resueltas.

Adicionalmente, sería útil verificar que los archivos HTML principales se generan correctamente, que existen las rutas esperadas y que el sitio estático puede construirse antes de realizar un despliegue. De esta forma, los problemas en la documentación podrían detectarse en el mismo momento en que se introduce un cambio en el código.
## 5. Publicación del sitio

## 5. Publicación del sitio

Las documentaciones generadas con Doxygen y Sphinx se integraron en un único sitio web estático.

La estructura utilizada fue:

- Portada principal:
  https://ie0417-documentacion.netlify.app/

- Documentación Doxygen:
  https://ie0417-documentacion.netlify.app/cpp/

- Documentación Sphinx:
  https://ie0417-documentacion.netlify.app/python/

La portada permite acceder directamente a ambas documentaciones y presenta de forma resumida los proyectos utilizados y las herramientas de documentación aplicadas.

El sitio fue desplegado mediante Netlify utilizando la carpeta `site/` como contenido estático final. Debido al tamaño del sitio, aproximadamente 175 MB y más de 17000 archivos, el despliegue mediante Netlify Drop resultó poco práctico. Por esta razón se utilizó Netlify CLI para realizar el despliegue.

La verificación pública se realizó el 31 de agosto de 2026 utilizando una ventana privada del navegador.

Durante la prueba se comprobó:

- Acceso a la portada sin autenticación.
- Acceso correcto a las rutas `/cpp/` y `/python/`.
- Funcionamiento de los enlaces desde la portada.
- Navegación entre clases, archivos y código fuente en Doxygen.
- Funcionamiento de los diagramas generados mediante Graphviz.
- Navegación entre módulos, funciones y páginas de código fuente en Sphinx.
- Funcionamiento de los estilos, imágenes, scripts, enlaces internos y buscadores.

Las tres rutas permanecieron accesibles públicamente después del despliegue.
## 6. Uso de Git y GitHub

## 6. Uso de Git y GitHub

El desarrollo del laboratorio se organizó utilizando ramas separadas para las principales partes del trabajo.

Entre las ramas utilizadas se encuentran:

- `git-branching`, para la documentación de los niveles de Learn Git Branching.
- `project-selection`, para la selección y análisis inicial de los proyectos.
- `doxygen-docs`, para la configuración y generación de la documentación de Eigen Core.
- `sphinx-docs`, para la configuración y generación de la documentación de python-control.
- `static-site`, para la integración y publicación del sitio estático.
- `final-report`, para la elaboración del informe final.

La rama `main` se mantuvo como línea principal estable. Las diferentes ramas se integraron mediante `merge`, utilizando commits de integración explícitos para conservar en el historial la separación entre las principales partes del laboratorio.

Esta estrategia permitió trabajar cada componente de forma independiente y posteriormente reunirlos en una versión estable del repositorio.

También se utilizó un archivo `.gitignore` para evitar versionar elementos como el entorno virtual de Python, archivos de caché y configuración local de Netlify.

El historial completo puede consultarse mediante:

`git log --graph --oneline --decorate --all`

Esta salida permite observar las ramas utilizadas, sus commits y los puntos donde fueron integradas nuevamente en la rama principal.

## 6.1 Historial del repositorio

Como evidencia de la estrategia de ramas e integración utilizada durante el laboratorio, se obtuvo la siguiente salida mediante git log --graph --oneline --decorate --all:

* 45a0f5d (HEAD -> main, tag: v1.0-laboratorio, origin/main, origin/HEAD) Fix README formatting and encoding
*   e315549 Merge final report
|\
| * a8bbebd (origin/final-report, final-report) Add Git history evidence
| * 29de354 Complete final report and README
|/
*   302b79f Merge static documentation site
|\
| * 013566e (origin/static-site, static-site) Ignore local Netlify configuration
| * 3ac40e9 Build static documentation site
|/
*   e95074a Merge Sphinx documentation
|\
| * 5b4c0e1 (origin/sphinx-docs, sphinx-docs) Add python-control selection evidence
| * 9dcf366 Configure Sphinx documentation for python-control
* |   8e12ed7 Merge Doxygen documentation
|\ \
| * | f0484c4 (origin/doxygen-docs, doxygen-docs) Add Eigen selection evidence
| * | 39e0b75 Configure Doxygen documentation for Eigen Core
| |/
* | 3e91eac Merge project selection
|\|
| * 00e8b68 (origin/project-selection, project-selection) Define Eigen Core documentation scope
| * 243fe48 Document selected open source projects
|/
*   c8dc364 Merge Git branching work
|\
| * 510f429 (origin/git-branching, git-branching) Complete Git branching exercises and analysis
|/
* d4c1c00 Initialize laboratory repository

El historial muestra el desarrollo de las partes principales en ramas independientes y su integración posterior en main. También supera el mínimo de ocho commits sustantivos solicitado para el laboratorio.