# Selección del proyecto C++

## Proyecto seleccionado

- Proyecto: Eigen
- Repositorio: https://gitlab.com/libeigen/eigen
- Lenguaje analizado: C++
- Licencia principal: Mozilla Public License 2.0
- Commit analizado: `cc36112318a3192d9f1b46526c2a74828bcfe72b`
- Herramienta de medición: `cloc`

## Tamaño del proyecto

El tamaño del proyecto se verificó mediante el siguiente comando:

`cloc . --include-ext=h,hpp,hh,hxx,c,cc,cpp,cxx`

El resultado obtenido fue:

| Lenguaje | Archivos | Líneas de código |
|---|---:|---:|
| C/C++ Header | 653 | 187331 |
| C++ | 918 | 90154 |
| C | 1 | 41 |
| Total | 1572 | 277526 |

El proyecto supera ampliamente los requisitos mínimos de 30 archivos fuente relevantes y 10000 líneas de código.

## Justificación de la selección

Eigen es una biblioteca de C++ orientada al álgebra lineal y al cálculo numérico. Incluye herramientas para trabajar con matrices, vectores, transformaciones, descomposiciones y otras operaciones utilizadas con frecuencia en aplicaciones científicas y de ingeniería.

Se seleccionó porque representa un proyecto real y de tamaño considerable, con una relación directa con aplicaciones de ingeniería. Además, su estructura permite analizar cómo Doxygen trabaja con una biblioteca C++ moderna.

## Calidad inicial de la documentación

El análisis realizado con `cloc` reportó 62780 líneas de comentarios en los archivos considerados. Esto muestra una presencia considerable de documentación dentro del código.

También se observa una organización clara de clases, funciones y módulos, además de comentarios compatibles con la generación automática de documentación.

## Posibles dificultades

La principal dificultad es el tamaño del proyecto. Eigen contiene 1572 archivos relevantes y más de 277000 líneas de código, por lo que generar documentación para todo el repositorio podría producir una cantidad muy grande de páginas y aumentar el tiempo de procesamiento.

Además, el uso intensivo de templates y archivos de cabecera puede hacer que la documentación generada sea más compleja. Debido al tamaño total del proyecto, puede resultar conveniente seleccionar un subsistema coherente para la generación de documentación.

## Alcance seleccionado para Doxygen

Debido al tamaño total de Eigen, que supera las 277000 líneas de código en los archivos analizados, se decidió limitar la generación de documentación al subsistema `Eigen/src/Core`.

Este subsistema contiene una parte central de la biblioteca, relacionada con las estructuras y operaciones fundamentales utilizadas por Eigen, y mantiene un tamaño suficientemente amplio para realizar el análisis requerido sin procesar el proyecto completo.

El tamaño del subsistema se verificó mediante:

`cloc Eigen\src\Core --include-ext=h,hpp,hh,hxx,c,cc,cpp,cxx`

El resultado obtenido fue:

| Lenguaje | Archivos | Líneas de código |
|---|---:|---:|
| C/C++ Header | 221 | 92368 |
| Total | 221 | 92368 |

Además, `cloc` reportó 16581 líneas de comentarios dentro del subsistema.

Por lo tanto, `Eigen/src/Core` supera ampliamente los requisitos mínimos de 30 archivos fuente relevantes y 10000 líneas de código, manteniendo al mismo tiempo un alcance más manejable para la generación de documentación mediante Doxygen.