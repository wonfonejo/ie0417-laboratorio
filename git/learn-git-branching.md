# Learn Git Branching

Este documento registra los 34 niveles obligatorios de Learn Git Branching requeridos para el laboratorio de IE0417. Además, se documentan dos niveles adicionales realizados durante la práctica: `The Staging Area` y `Undoing with git restore`. En el simulador, la abreviatura `o/` representa referencias de seguimiento remoto de `origin/`.

## M1.1 - Introduction to Git Commits

Objetivo: Comprender cómo un commit crea un nuevo punto en el historial y hace avanzar automáticamente la rama activa.

Estado inicial:
- Historial: `C0 <- C1`.
- `main -> C1`.
- `HEAD -> main`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git commit` | Crea `C2` como hijo de `C1`; `main` y `HEAD` avanzan a `C2`. |
| 2 | `git commit` | Crea `C3` como hijo de `C2`; `main` y `HEAD` avanzan a `C3`. |

Estado final:
- Historial: `C0 <- C1 <- C2 <- C3`.
- `main -> C3`.
- `HEAD -> main`.

![Nivel completado](evidencias/m1-1.png)

Aprendizaje: Al crear un commit, Git añade un nuevo nodo al historial y la rama activa avanza automáticamente hacia él.

## M1.2 - Branching in Git

Objetivo: Comprender cómo crear una rama y cambiar el contexto de trabajo hacia ella sin duplicar el historial existente.

Estado inicial:
- Historial: `C0 <- C1`.
- `main -> C1`.
- `HEAD -> main`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git branch bugFix` | Crea la referencia `bugFix` apuntando al mismo commit que `main`, sin crear commits nuevos. |
| 2 | `git checkout bugFix` | Cambia la rama activa a `bugFix`; `HEAD` queda asociado a esa rama. |

Estado final:
- Historial sin cambios: `C0 <- C1`.
- `main -> C1`.
- `bugFix -> C1`.
- `HEAD -> bugFix`.

![Nivel completado](evidencias/m1-2.png)

Aprendizaje: Crear una rama no copia ni crea commits; únicamente crea una nueva referencia hacia un commit existente.

## M1.3 - Merging in Git

Objetivo: Comprender cómo integrar mediante `merge` el trabajo desarrollado de forma independiente en dos ramas.

Estado inicial:
- Historial: `C0 <- C1`.
- `main -> C1`.
- `HEAD -> main`.
- La rama `bugFix` todavía no existe.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git branch bugFix` | Crea `bugFix` apuntando a `C1`. |
| 2 | `git checkout bugFix` | Cambia la rama activa a `bugFix`. |
| 3 | `git commit` | Crea un commit nuevo sobre `bugFix`. |
| 4 | `git checkout main` | Regresa a la rama `main`. |
| 5 | `git commit` | Crea un commit distinto sobre `main`, produciendo dos líneas de desarrollo. |
| 6 | `git merge bugFix` | Integra `bugFix` en `main` y crea un commit de merge con dos padres. |

Estado final:
- `main` apunta al nuevo commit de merge.
- `bugFix` conserva el commit creado en su propia línea de desarrollo.
- `HEAD -> main`.
- El historial contiene las dos líneas de trabajo unidas por el merge.

![Nivel completado](evidencias/m1-3.png)

Aprendizaje: `merge` permite unir dos líneas de desarrollo conservando explícitamente en el historial el punto donde se integraron.

## M1.4 - Rebase Introduction

Objetivo: Comprender cómo `rebase` reaplica los cambios de una rama sobre una base diferente para obtener un historial lineal.

Estado inicial:
- Historial: `C0 <- C1`.
- `main -> C1`.
- `HEAD -> main`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git checkout -b bugFix` | Crea `bugFix` desde `C1` y cambia `HEAD` a esa rama. |
| 2 | `git commit` | Crea `C2` sobre `bugFix`. |
| 3 | `git checkout main` | Vuelve a `main`. |
| 4 | `git commit` | Crea `C3` sobre `main`, haciendo divergir las ramas. |
| 5 | `git checkout bugFix` | Vuelve a `bugFix`. |
| 6 | `git rebase main` | Reaplica el cambio de `C2` encima de `C3`, generando `C2'`. |

Estado final:
- Historial lineal: `C0 <- C1 <- C3 <- C2'`.
- `main -> C3`.
- `bugFix -> C2'`.
- `HEAD -> bugFix`.

![Nivel completado](evidencias/m1-4.png)

Aprendizaje: `rebase` reaplica commits sobre una nueva base; por ello los commits resultantes tienen nuevos identificadores, como `C2'`.

## M2.1 - Detach yo' HEAD

Objetivo: Comprender la diferencia entre tener `HEAD` asociado a una rama y hacerlo apuntar directamente a un commit.

Estado inicial:
- `main -> C2`.
- `bugFix -> C4`.
- `HEAD -> bugFix`.
- `C4` desciende de `C3`; `C2` pertenece a la otra línea del historial.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git checkout C4` | Mueve `HEAD` directamente a `C4` sin mover `main` ni `bugFix`, dejando `HEAD` detached. |

Estado final:
- `main -> C2`.
- `bugFix -> C4`.
- `HEAD -> C4` de forma directa.

![Nivel completado](evidencias/m2-1.png)

Aprendizaje: Al hacer checkout directamente sobre un commit, `HEAD` queda detached y las ramas mantienen sus referencias.

## M2.2 - Relative Refs (^)

Objetivo: Aprender a navegar hacia el padre de una referencia mediante el operador relativo `^`.

Estado inicial:
- `main -> C2`.
- `bugFix -> C4`.
- `HEAD -> bugFix`.
- El padre de `C4` es `C3`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git checkout bugFix^` | Resuelve `bugFix^` como el padre de `C4`, es decir `C3`, y mueve `HEAD` directamente allí. |

Estado final:
- `main -> C2`.
- `bugFix -> C4`.
- `HEAD -> C3` en estado detached.

![Nivel completado](evidencias/m2-2.png)

Aprendizaje: El operador `^` permite referirse al padre de un commit o de una referencia.

## M2.3 - Relative Refs #2 (~)

Objetivo: Comprender cómo retroceder varios commits con `~N` y cómo mover una rama directamente con `git branch -f`.

Estado inicial:
- `main -> C4`.
- `bugFix -> C5`.
- `HEAD -> C2`.
- Las ramas parten de `C1` y continúan por líneas distintas.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git branch -f main C6` | Fuerza `main` a apuntar a `C6`. |
| 2 | `git branch -f bugFix HEAD~2` | Desde `HEAD` en `C2`, retrocede dos padres hasta `C0` y mueve `bugFix` a ese commit. |
| 3 | `git checkout HEAD^` | Mueve `HEAD` al padre de `C2`, es decir `C1`. |

Estado final:
- `main -> C6`.
- `bugFix -> C0`.
- `HEAD -> C1`.

![Nivel completado](evidencias/m2-3.png)

Aprendizaje: `~N` permite retroceder varios commits y `git branch -f` permite mover una referencia de rama sin crear commits.

## M2.4 - Reversing Changes in Git

Objetivo: Distinguir dos formas de deshacer cambios: mover una referencia hacia atrás con `reset` o crear un commit inverso con `revert`.

Estado inicial:
- `main -> C1`.
- `pushed -> C2`.
- `local -> C3`.
- `HEAD -> local`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git reset C1` | Mueve `local` desde `C3` hasta `C1`; el cambio de `C3` deja de formar parte de la rama. |
| 2 | `git checkout pushed` | Cambia la rama activa a `pushed`. |
| 3 | `git revert C2` | Crea un nuevo commit `C2'` que deshace los cambios introducidos por `C2`. |

Estado final:
- `main -> C1`.
- `local -> C1`.
- `pushed -> C2'`.
- `HEAD -> pushed`.
- `C2` permanece en el historial antes de `C2'`.

![Nivel completado](evidencias/m2-4.png)

Aprendizaje: `reset` mueve una referencia hacia atrás, mientras que `revert` conserva el historial y añade un commit que deshace cambios anteriores.

## M3.1 - Cherry-pick Intro

Objetivo: Comprender cómo seleccionar commits específicos de otras líneas del historial y reaplicar únicamente esos cambios sobre la rama actual.

Estado inicial:
- `main -> C1`.
- `bugFix -> C3`.
- `side -> C5`.
- `another -> C7`.
- `HEAD -> main`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git cherry-pick C3 C4 C7` | Reaplica, en ese orden, los cambios de `C3`, `C4` y `C7` sobre `main`, creando `C3'`, `C4'` y `C7'`. |

Estado final:
- Historial de `main`: `C1 <- C3' <- C4' <- C7'`.
- `main -> C7'`.
- `HEAD -> main`.
- Las otras ramas conservan sus posiciones originales.

![Nivel completado](evidencias/m3-1.png)

Aprendizaje: `cherry-pick` permite incorporar commits concretos sin integrar toda la rama de la que proceden.

## M3.2 - Interactive Rebase Intro

Objetivo: Comprender cómo `rebase -i` permite seleccionar y reordenar commits antes de reconstruir una parte del historial.

Estado inicial:
- Historial lineal: `C0 <- C1 <- C2 <- C3 <- C4 <- C5`.
- `overHere -> C1`.
- `main -> C5`.
- `HEAD -> main`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git rebase -i overHere` | Abre el rebase interactivo desde `C1`; se elimina `C2` y se ordenan los commits como `C3`, `C5`, `C4`. |

Estado final:
- Historial: `C0 <- C1 <- C3' <- C5' <- C4'`.
- `overHere -> C1`.
- `main -> C4'`.
- `HEAD -> main`.

![Nivel completado](evidencias/m3-2.png)

Aprendizaje: El rebase interactivo permite modificar qué commits permanecen y en qué orden aparecen, recreándolos sobre la base elegida.


## Niveles adicionales realizados

Los siguientes dos niveles no forman parte de los 34 niveles obligatorios enumerados en el laboratorio, pero también fueron completados y se documentan como evidencia adicional del trabajo realizado.

## M3.3 - The Staging Area

Objetivo: Comprender la función del staging area y cómo `git add` permite seleccionar qué cambios formarán parte de cada commit.

Estado inicial:
- Historial: `C0 <- C1`.
- `main -> C1`.
- `HEAD -> main`.
- En el working directory se encuentran cambios en `app.js` y `styles.css`.
- El staging area se encuentra inicialmente vacío.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git add app.js` | Mueve los cambios de `app.js` al staging area, dejándolos preparados para el siguiente commit. |
| 2 | `git commit` | Crea `C2` únicamente con los cambios preparados de `app.js`; `main` avanza a `C2`. |
| 3 | `git add styles.css` | Añade los cambios de `styles.css` al staging area. |
| 4 | `git commit` | Crea `C3` con los cambios de `styles.css`; `main` avanza nuevamente hasta `C3`. |

Estado final:
- Historial: `C0 <- C1 <- C2 <- C3`.
- `main -> C3`.
- `HEAD -> main`.
- `C2` contiene los cambios de `app.js`.
- `C3` contiene los cambios de `styles.css`.

![Nivel completado](evidencias/m3-3.png)

Aprendizaje: `git add` permite decidir qué cambios se incluirán en el siguiente commit, por lo que es posible dividir modificaciones distintas en commits separados y más fáciles de comprender.

## M3.4 - Undoing with git restore

Objetivo: Comprender cómo `git restore` permite manejar cambios todavía no confirmados, tanto retirándolos del staging area como descartando modificaciones del working directory.

Estado inicial:
- Historial: `C0 <- C1`.
- `main -> C1`.
- `HEAD -> main`.
- `app.js` y `secret.env` se encuentran en el staging area.
- `experiment.js` contiene cambios en el working directory.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git restore --staged secret.env` | Retira `secret.env` del staging area sin eliminar sus cambios; el archivo vuelve a quedar como modificación no preparada. |
| 2 | `git restore experiment.js` | Descarta las modificaciones de `experiment.js` en el working directory y restaura su contenido anterior. |
| 3 | `git commit` | Crea `C2` con los cambios que permanecían preparados, correspondientes a `app.js`. |

Estado final:
- Historial: `C0 <- C1 <- C2`.
- `main -> C2`.
- `HEAD -> main`.
- El staging area queda vacío después del commit.
- `secret.env` permanece como cambio no preparado en el working directory.

![Nivel completado](evidencias/m3-4.png)

Aprendizaje: `git restore` tiene comportamientos distintos según sus argumentos: con `--staged` retira cambios del staging area sin descartarlos, mientras que aplicado a un archivo del working directory puede eliminar sus modificaciones locales.


## M4.1 - Grabbing Just 1 Commit

Objetivo: Practicar cómo trasladar un único cambio desde otra parte del historial sin incorporar los commits que lo preceden.

Estado inicial:
- `main -> C1`.
- `debug -> C2`.
- `printf -> C3`.
- `bugFix -> C4`.
- `HEAD -> bugFix`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git checkout main` | Cambia a la rama `main`. |
| 2 | `git cherry-pick C4` | Reaplica únicamente los cambios de `C4` sobre `main`, creando `C4'`. |

Estado final:
- `main -> C4'`.
- `HEAD -> main`.
- `debug -> C2`, `printf -> C3` y `bugFix -> C4` permanecen sin cambios.

![Nivel completado](evidencias/m4-1.png)

Aprendizaje: `cherry-pick` permite trasladar un commit concreto a otra rama sin incorporar necesariamente su historial previo.

## M4.2 - Juggling Commits

Objetivo: Practicar cómo corregir un commit anterior reorganizando temporalmente el historial y usando `commit --amend`.

Estado inicial:
- `main -> C1`.
- `newImage -> C2`.
- `caption -> C3`.
- `HEAD -> caption`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git rebase -i HEAD~2` | Reordena temporalmente `C2` y `C3` para colocar el commit que se quiere modificar al final. |
| 2 | `git commit --amend` | Sustituye el último commit por una versión corregida. |
| 3 | `git rebase -i HEAD~2` | Restaura el orden lógico de los cambios, recreando nuevamente los commits. |
| 4 | `git checkout main` | Cambia a `main`. |
| 5 | `git merge caption` | Avanza `main` hasta el historial corregido. |

Estado final:
- `main` y `caption` apuntan al último commit corregido.
- `HEAD -> main`.
- Los commits afectados aparecen con nuevos identificadores por haber sido reescritos.

![Nivel completado](evidencias/m4-2.png)

Aprendizaje: Un commit anterior puede corregirse reorganizando temporalmente el historial, modificándolo con `--amend` y restaurando después el orden.

## M4.3 - Juggling Commits #2

Objetivo: Practicar una alternativa para corregir un commit anterior mediante `cherry-pick` y `commit --amend`.

Estado inicial:
- `main -> C1`.
- `newImage -> C2`.
- `caption -> C3`.
- `HEAD -> caption`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git checkout main` | Cambia a `main`. |
| 2 | `git cherry-pick C2` | Reaplica `C2` sobre `main`. |
| 3 | `git commit --amend` | Modifica el commit recién reaplicado. |
| 4 | `git cherry-pick C3` | Reaplica el cambio posterior de `C3` sobre la versión corregida. |

Estado final:
- `main` apunta al último commit reaplicado.
- `HEAD -> main`.
- `newImage` y `caption` conservan las referencias a los commits originales.

![Nivel completado](evidencias/m4-3.png)

Aprendizaje: `cherry-pick` y `--amend` ofrecen otra forma de corregir un commit previo sin usar un rebase interactivo.

## M4.4 - Git Tags

Objetivo: Comprender cómo usar tags para identificar commits concretos con nombres estables y navegar hacia ellos.

Estado inicial:
- `main -> C5`.
- `side -> C3`.
- `HEAD -> main`.
- No existen todavía los tags `v0` y `v1`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git tag v0 C1` | Crea el tag `v0` apuntando a `C1`. |
| 2 | `git tag v1 C2` | Crea el tag `v1` apuntando a `C2`. |
| 3 | `git checkout C2` | Mueve `HEAD` directamente a `C2` sin mover ninguna rama. |

Estado final:
- `v0 -> C1`.
- `v1 -> C2`.
- `main -> C5`.
- `side -> C3`.
- `HEAD -> C2`.

![Nivel completado](evidencias/m4-4.png)

Aprendizaje: Los tags permiten marcar commits importantes, por ejemplo versiones, sin comportarse como ramas móviles.

## M4.5 - Git Describe

Objetivo: Comprender cómo `git describe` expresa la posición de una referencia usando el tag más cercano y la distancia hasta él.

Estado inicial:
- `v0 -> C0`.
- `v1 -> C3`.
- `main -> C2`.
- `side -> C4`.
- `bugFix -> C6`.
- `HEAD -> bugFix`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git describe main` | Describe `main` respecto al tag alcanzable más cercano. |
| 2 | `git describe side` | Describe `side` respecto al tag alcanzable más cercano. |
| 3 | `git describe bugFix` | Describe `bugFix` respecto al tag alcanzable más cercano. |
| 4 | `git commit` | Crea un nuevo commit `C7` sobre `bugFix`. |

Estado final:
- `v0 -> C0`.
- `v1 -> C3`.
- `main -> C2`.
- `side -> C4`.
- `bugFix -> C7`.
- `HEAD -> bugFix`.

![Nivel completado](evidencias/m4-5.png)

Aprendizaje: `git describe` ayuda a ubicar un commit respecto de una versión etiquetada y a expresar cuántos commits lo separan de ella.

## M5.1 - Rebasing over 9000 times

Objetivo: Practicar el encadenamiento de varios `rebase` para transformar ramas divergentes en una secuencia lineal.

Estado inicial:
- `main -> C2`.
- `bugFix -> C3`.
- `side -> C6`.
- `another -> C7`.
- `HEAD -> main`.
- Las ramas parten de líneas divergentes.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git rebase main bugFix` | Reaplica `bugFix` sobre `main`. |
| 2 | `git rebase bugFix side` | Reaplica la línea de `side` sobre el nuevo `bugFix`. |
| 3 | `git rebase side another` | Reaplica `another` sobre el nuevo `side`. |
| 4 | `git rebase another main` | Mueve/reaplica finalmente `main` al extremo del historial reorganizado. |

Estado final:
- Historial lineal hasta `C7'`.
- `main -> C7'`.
- `HEAD -> main`.

![Nivel completado](evidencias/m5-1.png)

Aprendizaje: Los rebases pueden encadenarse para linealizar varias líneas de desarrollo, usando cada resultado como base del siguiente.

## M5.2 - Multiple parents

Objetivo: Comprender cómo navegar por commits de merge eligiendo explícitamente cuál de sus padres seguir.

Estado inicial:
- `main -> C7`.
- `HEAD -> main`.
- `C6` es un commit de merge con dos padres.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git branch bugWork main^^2^` | Navega desde `main` por referencias relativas, selecciona el segundo padre del merge y crea `bugWork` en `C2`. |

Estado final:
- `main -> C7`.
- `bugWork -> C2`.
- `HEAD -> main`.

![Nivel completado](evidencias/m5-2.png)

Aprendizaje: En commits con varios padres se puede usar `^1`, `^2`, etc. para elegir qué línea ancestral seguir.

## M5.3 - Branch Spaghetti

Objetivo: Practicar la reconstrucción deliberada de varias ramas usando `cherry-pick` y el movimiento directo de referencias.

Estado inicial:
- Historial lineal original: `C0 <- C1 <- C2 <- C3 <- C4 <- C5`.
- `main -> C5`.
- `one -> C1`, `two -> C1`, `three -> C1`.
- `HEAD -> main`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git checkout one` | Cambia a la rama `one`. |
| 2 | `git cherry-pick C4 C3 C2` | Reconstruye `one` con esos cambios en el orden indicado. |
| 3 | `git checkout two` | Cambia a la rama `two`. |
| 4 | `git cherry-pick C5 C4 C3 C2` | Reconstruye `two` con una secuencia distinta de commits. |
| 5 | `git branch -f three C2` | Mueve directamente `three` hasta el commit original `C2`. |

Estado final:
- `main -> C5`.
- `three -> C2`.
- `one` apunta al último commit de su secuencia reaplicada.
- `two` apunta al último commit de su secuencia reaplicada.
- `HEAD -> two`.

![Nivel completado](evidencias/m5-3.png)

Aprendizaje: `cherry-pick` permite reconstruir una rama aplicando commits en el orden deseado, mientras `branch -f` mueve una referencia sin recrear cambios.

# Remote

## R1.1 - Clone Intro

Objetivo: Comprender cómo `git clone` crea una copia local de un repositorio remoto y establece las referencias iniciales.

Estado inicial:
- Remoto: `C0 <- C1`, con `main -> C1`.
- El repositorio local todavía no existe.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git clone` | Crea la copia local, la rama `main` y la referencia remota `o/main`. |

Estado final:
- Local: `main -> C1`, `o/main -> C1`, `HEAD -> main`.
- Remoto: `main -> C1`.

![Nivel completado](evidencias/r1-1.png)

Aprendizaje: `git clone` copia el historial y crea referencias locales que permiten seguir el estado conocido del remoto.

## R1.2 - Remote Branches

Objetivo: Comprender la diferencia entre una rama local y una referencia remota como `o/main`.

Estado inicial:
- Local: `main -> C1`, `o/main -> C1`, `HEAD -> main`.
- Remoto: `main -> C2`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git commit` | Crea `C3` localmente sobre `main`; `o/main` sigue en `C1`. |
| 2 | `git checkout o/main` | Mueve `HEAD` directamente a la referencia remota, quedando detached. |
| 3 | `git commit` | Crea `C4` desde `C1`; ninguna rama local avanza con ese commit. |

Estado final:
- Local: `main -> C3`, `o/main -> C1`, `HEAD -> C4`.
- Remoto: `main -> C2`.

![Nivel completado](evidencias/r1-2.png)

Aprendizaje: Las referencias remotas representan el último estado conocido del remoto y no se comportan como ramas locales normales.

## R1.3 - Git Fetchin'

Objetivo: Comprender cómo `git fetch` descarga cambios remotos y actualiza referencias remotas sin modificar las ramas locales.

Estado inicial:
- Local: `main -> C2`, `o/main -> C2`, `bugFix -> C3`, `o/bugFix -> C3`, `HEAD -> bugFix`.
- Remoto: `main -> C5`, `bugFix -> C7`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git fetch` | Descarga los commits nuevos y actualiza `o/main -> C5` y `o/bugFix -> C7` sin mover `main` ni `bugFix`. |

Estado final:
- Local: `main -> C2`, `bugFix -> C3`, `o/main -> C5`, `o/bugFix -> C7`, `HEAD -> bugFix`.
- Remoto: `main -> C5`, `bugFix -> C7`.

![Nivel completado](evidencias/r1-3.png)

Aprendizaje: `fetch` actualiza la información que tenemos del remoto sin integrar esos cambios en las ramas locales.

## R1.4 - Git Pullin'

Objetivo: Comprender que `git pull` combina la obtención de cambios remotos con su integración en la rama actual.

Estado inicial:
- Local: `main -> C2`, `o/main -> C1`, `HEAD -> main`.
- Remoto: `main -> C3`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git pull` | Obtiene `C3`, actualiza la referencia remota y fusiona el historial remoto con el commit local, creando `C4`. |

Estado final:
- Local: `main -> C4`, `HEAD -> main`; `C4` integra `C2` y `C3`.
- Remoto: `main -> C3`.

![Nivel completado](evidencias/r1-4.png)

Aprendizaje: `pull` equivale conceptualmente a `fetch` seguido de una integración; si las líneas divergen puede crear un commit de merge.

## R1.5 - Faking Teamwork

Objetivo: Comprender cómo se integra trabajo remoto producido por otras personas con trabajo creado localmente.

Estado inicial:
- Remoto inicial: `C0 <- C1`, `main -> C1`.
- Se parte de una copia recién clonada del repositorio.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git clone` | Crea el repositorio local y `o/main`. |
| 2 | `git fakeTeamwork 2` | Comando del simulador que crea dos commits en el remoto para representar trabajo de otra persona. |
| 3 | `git commit` | Crea un commit local independiente. |
| 4 | `git pull` | Descarga los commits remotos e integra ambas líneas mediante un merge. |

Estado final:
- Local: `main` apunta al commit de merge final; `o/main` apunta al último commit remoto simulado.
- Remoto: conserva los dos commits creados por `fakeTeamwork`.
- `HEAD -> main`.

![Nivel completado](evidencias/r1-5.png)

Aprendizaje: Cuando local y remoto avanzan por separado, `pull` puede integrar ambos historiales. `git fakeTeamwork` es un comando pedagógico del simulador, no de Git real.

## R1.6 - Git Pushin'

Objetivo: Comprender cómo `git push` publica commits locales y sincroniza la rama remota correspondiente.

Estado inicial:
- Local: `main -> C1`, `o/main -> C1`, `HEAD -> main`.
- Remoto: `main -> C1`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git commit` | Crea `C2` localmente. |
| 2 | `git commit` | Crea `C3` localmente. |
| 3 | `git push` | Envía `C2` y `C3` al remoto y actualiza `o/main`. |

Estado final:
- Local: `main -> C3`, `o/main -> C3`, `HEAD -> main`.
- Remoto: `main -> C3`.

![Nivel completado](evidencias/r1-6.png)

Aprendizaje: `push` envía al remoto los commits locales que todavía no estaban publicados.

## R1.7 - Diverged History

Objetivo: Comprender cómo resolver una divergencia entre local y remoto mediante `pull --rebase` antes de publicar.

Estado inicial:
- Remoto inicial: `main -> C1`.
- El repositorio local se crea mediante `clone`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git clone` | Crea la copia local. |
| 2 | `git fakeTeamwork` | Simula un commit nuevo en el remoto. |
| 3 | `git commit` | Crea un commit distinto localmente. |
| 4 | `git pull --rebase` | Descarga el commit remoto y reaplica el commit local encima de él. |
| 5 | `git push` | Publica el historial lineal resultante. |

Estado final:
- Local y remoto terminan en `C3'`.
- `main -> C3'`, `o/main -> C3'`, `HEAD -> main`.

![Nivel completado](evidencias/r1-7.png)

Aprendizaje: `pull --rebase` permite incorporar primero el trabajo remoto y reaplicar después los commits locales para evitar un merge adicional.

## R1.8 - Locked Main

Objetivo: Comprender cómo conservar trabajo en una rama de funcionalidad mientras `main` vuelve a alinearse con el remoto.

Estado inicial:
- Local: `main -> C2`, `o/main -> C1`, `HEAD -> main`.
- Remoto: `main -> C1`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git checkout -b feature` | Crea `feature` desde `C2` y cambia `HEAD` a esa rama. |
| 2 | `git push origin feature` | Publica `feature` en el remoto y crea `o/feature`. |
| 3 | `git branch -f main o/main` | Mueve `main` local de regreso a `C1`, donde se encuentra `o/main`. |

Estado final:
- Local: `main -> C1`, `o/main -> C1`, `feature -> C2`, `o/feature -> C2`, `HEAD -> feature`.
- Remoto: `main -> C1`, `feature -> C2`.

![Nivel completado](evidencias/r1-8.png)

Aprendizaje: Una rama de funcionalidad permite separar el trabajo nuevo de una rama principal que debe permanecer alineada con el remoto.

## R2.1 - Push Main!

Objetivo: Practicar cómo incorporar cambios remotos y seleccionar trabajo distribuido en varias ramas antes de publicar un `main` lineal.

Estado inicial:
- Local: `main -> C1`, `o/main -> C1`, `side1 -> C2`, `side2 -> C4`, `side3 -> C7`, `HEAD -> side3`.
- Remoto: `main -> C8`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git checkout main` | Cambia a `main`. |
| 2 | `git pull` | Trae `C8` y actualiza `main` con el trabajo remoto. |
| 3 | `git cherry-pick C2 C3 C4 C5 C6 C7` | Reaplica en orden los commits de las ramas laterales sobre el nuevo `main`. |
| 4 | `git push` | Publica el historial resultante. |

Estado final:
- `main` y `o/main` apuntan al último commit reaplicado.
- El remoto `main` apunta al mismo commit final.
- `HEAD -> main`.

![Nivel completado](evidencias/r2-1.png)

Aprendizaje: Se puede actualizar primero `main`, seleccionar después commits específicos de otras ramas y publicar finalmente una línea de historial controlada.

## R2.2 - Merging with remotes

Objetivo: Comprender cómo integrar trabajo remoto y varias ramas locales mediante merges sucesivos antes de publicar.

Estado inicial:
- Local: `main -> C1`, `o/main -> C1`, `side1 -> C2`, `side2 -> C4`, `side3 -> C7`, `HEAD -> side3`.
- Remoto: `main -> C8`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git checkout main` | Cambia a `main`. |
| 2 | `git pull` | Incorpora el cambio remoto `C8`. |
| 3 | `git merge side1` | Integra `side1` y crea un commit de merge. |
| 4 | `git merge side2` | Integra `side2` mediante otro merge. |
| 5 | `git merge side3` | Integra `side3` mediante un tercer merge. |
| 6 | `git push` | Publica el historial integrado. |

Estado final:
- `main -> C11`, `o/main -> C11`, `HEAD -> main`.
- `side1 -> C2`, `side2 -> C4`, `side3 -> C7`.
- Remoto: `main -> C11`.

![Nivel completado](evidencias/r2-2.png)

Aprendizaje: Los merges sucesivos conservan explícitamente las diferentes líneas de desarrollo y sus puntos de integración.

## R2.3 - Remote Tracking

Objetivo: Comprender cómo una rama local puede seguir una rama remota con un nombre diferente.

Estado inicial:
- Local: `main -> C1`, `o/main -> C1`, `HEAD -> main`.
- Remoto: `main -> C2`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git checkout -b side o/main` | Crea `side` desde `o/main` y la configura para hacer tracking del `main` remoto. |
| 2 | `git commit` | Crea un commit local sobre `side`. |
| 3 | `git pull --rebase` | Trae el cambio remoto y reaplica el commit local encima. |
| 4 | `git push` | Publica desde `side` hacia la rama remota que sigue. |

Estado final:
- Local: `main -> C1`, `side -> C3'`, `o/main -> C3'`, `HEAD -> side`.
- Remoto: `main -> C3'`.

![Nivel completado](evidencias/r2-3.png)

Aprendizaje: La relación de tracking determina con qué rama remota se sincroniza una rama local y no exige que ambas tengan el mismo nombre.

## R2.4 - Git push arguments

Objetivo: Comprender cómo indicar explícitamente qué rama local publicar, independientemente de la posición de `HEAD`.

Estado inicial:
- Local: `main -> C2`, `foo -> C3`, `o/main -> C1`, `o/foo -> C1`, `HEAD -> C0`.
- Remoto: `main -> C1`, `foo -> C1`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git push origin main` | Publica la rama local `main` en `origin/main`. |
| 2 | `git push origin foo` | Publica la rama local `foo` en `origin/foo`. |

Estado final:
- Local: `main -> C2`, `o/main -> C2`, `foo -> C3`, `o/foo -> C3`, `HEAD -> C0`.
- Remoto: `main -> C2`, `foo -> C3`.

![Nivel completado](evidencias/r2-4.png)

Aprendizaje: Los argumentos de `push` permiten publicar una rama específica aunque `HEAD` esté situado en otro lugar.

## R2.5 - Git push arguments -- Expanded!

Objetivo: Comprender la sintaxis de refspec `origen:destino` para publicar una referencia local en una rama remota diferente.

Estado inicial:
- Local: `main -> C6`, `foo -> C4`, `o/main -> C1`, `o/foo -> C1`, `HEAD -> main`.
- Remoto: `main -> C1`, `foo -> C1`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git push origin foo:main` | Usa `foo` como fuente y actualiza `main` en el remoto hasta `C4`. |
| 2 | `git push origin main^:foo` | Usa el padre de `main` (`C5`) como fuente y actualiza `foo` en el remoto. |

Estado final:
- Local: `main -> C6`, `foo -> C4`, `o/main -> C4`, `o/foo -> C5`, `HEAD -> main`.
- Remoto: `main -> C4`, `foo -> C5`.

![Nivel completado](evidencias/r2-5.png)

Aprendizaje: Un refspec separa explícitamente la referencia de origen y la de destino, por lo que sus nombres y posiciones pueden ser distintos.

## R2.6 - Fetch arguments

Objetivo: Comprender cómo un refspec de `fetch` permite descargar referencias concretas del remoto y colocarlas en ramas locales elegidas.

Estado inicial:
- Local: `main -> C1`, `foo -> C1`, `o/main -> C1`, `o/foo -> C1`, `HEAD -> C1` detached.
- Remoto: `main -> C4`, `foo -> C6`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git fetch origin C3:foo` | Trae el commit remoto `C3` y mueve/crea la rama local `foo` allí. |
| 2 | `git fetch origin C6:main` | Trae `C6` y mueve la rama local `main` hasta ese commit. |
| 3 | `git checkout foo` | Cambia `HEAD` a `foo`. |
| 4 | `git merge main` | Integra `main` en `foo` y crea el commit de merge `C7`. |

Estado final:
- Local: `main -> C6`, `foo -> C7`, `HEAD -> foo`.
- Remoto: `main -> C4`, `foo -> C6`.

![Nivel completado](evidencias/r2-6.png)

Aprendizaje: `fetch` también acepta refspecs y puede colocar directamente commits descargados en referencias locales específicas.

## R2.7 - Source of nothing

Objetivo: Comprender el significado de una fuente vacía en un refspec para eliminar una rama remota o crear una rama local.

Estado inicial:
- Local: `main -> C1`, `o/main -> C1`, `o/foo -> C1`, `HEAD -> main`.
- Remoto: `main -> C1`, `foo -> C1`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git push origin :foo` | Usa una fuente vacía para eliminar la rama remota `foo`. |
| 2 | `git fetch origin main:bar` | Trae la referencia remota `main` y crea la rama local `bar` apuntando al mismo commit. |

Estado final:
- Local: `main -> C1`, `bar -> C1`, `o/main -> C1`, `HEAD -> main`.
- Remoto: solo permanece `main -> C1`.

![Nivel completado](evidencias/r2-7.png)

Aprendizaje: Una fuente vacía en el lado de origen de un `push` permite eliminar una rama remota, mientras que un refspec de `fetch` como `main:bar` puede crear una nueva rama local a partir de una referencia remota.

## R2.8 - Pull arguments

Objetivo: Comprender cómo `git pull` puede usar refspecs para crear ramas locales a partir de referencias remotas y fusionarlas inmediatamente con la rama actual.

Estado inicial:
- Local: `main -> C4`, `o/main -> C1`, `o/bar -> C1`, `HEAD -> main`.
- Remoto: `main -> C2`, `bar -> C3`.

| Paso | Comando | Efecto sobre el repositorio |
|---:|---|---|
| 1 | `git pull origin bar:foo` | Trae la rama remota `bar` hacia la rama local `foo` y luego fusiona `foo` en la rama actual. |
| 2 | `git pull origin main:side` | Trae la rama remota `main` hacia la rama local `side` y luego fusiona `side` en la rama actual. |

Estado final:
- `main` termina en el segundo commit de merge.
- Se crean las ramas locales `foo` y `side` a partir de las referencias remotas indicadas.
- El remoto conserva `main -> C2` y `bar -> C3`.

![Nivel completado](evidencias/r2-8.png)

Aprendizaje: `git pull` aplica primero el refspec como un `fetch` y después fusiona en la rama actual la referencia local que recibió los commits.

# Mapas de progreso

## Main

![Progreso completo de Main](evidencias/main-progress.png)

## Remote

![Progreso completo de Remote](evidencias/remote-progress.png)

# Resumen de niveles completados

## Niveles obligatorios

| ID | Nivel | Estado |
|---|---|---|
| M1.1 | Introduction to Git Commits | Completado |
| M1.2 | Branching in Git | Completado |
| M1.3 | Merging in Git | Completado |
| M1.4 | Rebase Introduction | Completado |
| M2.1 | Detach yo' HEAD | Completado |
| M2.2 | Relative Refs (`^`) | Completado |
| M2.3 | Relative Refs #2 (`~`) | Completado |
| M2.4 | Reversing Changes in Git | Completado |
| M3.1 | Cherry-pick Intro | Completado |
| M3.2 | Interactive Rebase Intro | Completado |
| M4.1 | Grabbing Just 1 Commit | Completado |
| M4.2 | Juggling Commits | Completado |
| M4.3 | Juggling Commits #2 | Completado |
| M4.4 | Git Tags | Completado |
| M4.5 | Git Describe | Completado |
| M5.1 | Rebasing over 9000 times | Completado |
| M5.2 | Multiple parents | Completado |
| M5.3 | Branch Spaghetti | Completado |
| R1.1 | Clone Intro | Completado |
| R1.2 | Remote Branches | Completado |
| R1.3 | Git Fetchin' | Completado |
| R1.4 | Git Pullin' | Completado |
| R1.5 | Faking Teamwork | Completado |
| R1.6 | Git Pushin' | Completado |
| R1.7 | Diverged History | Completado |
| R1.8 | Locked Main | Completado |
| R2.1 | Push Main! | Completado |
| R2.2 | Merging with remotes | Completado |
| R2.3 | Remote Tracking | Completado |
| R2.4 | Git push arguments | Completado |
| R2.5 | Git push arguments -- Expanded! | Completado |
| R2.6 | Fetch arguments | Completado |
| R2.7 | Source of nothing | Completado |
| R2.8 | Pull arguments | Completado |

## Niveles adicionales

| ID | Nivel | Estado |
|---|---|---|
| M3.3 | The Staging Area | Completado (adicional) |
| M3.4 | Undoing with git restore | Completado (adicional) |

# Síntesis de conceptos aprendidos

A lo largo de los niveles de Learn Git Branching se trabajaron los principales mecanismos que utiliza Git para representar, modificar y compartir el historial de un proyecto. El punto de partida fue comprender que cada commit representa un estado del proyecto conectado con uno o más commits anteriores, mientras que las ramas funcionan como referencias móviles que apuntan a posiciones concretas del historial. `HEAD`, por su parte, indica el contexto actual de trabajo y normalmente está asociado a una rama, aunque también puede apuntar directamente a un commit en un estado detached.

Los primeros ejercicios mostraron cómo crear ramas y combinar líneas de desarrollo mediante `merge` y `rebase`. El `merge` conserva explícitamente la existencia de dos líneas de trabajo y puede generar un commit con varios padres. En cambio, `rebase` reaplica commits sobre una nueva base, lo que permite construir un historial más lineal, pero también implica recrear los commits y cambiar sus identificadores. Los niveles de referencias relativas permitieron navegar por el historial con expresiones como `^` y `~N`, mientras que `git branch -f` mostró que una rama puede moverse directamente hacia otro commit.

También se practicaron distintas formas de modificar o recuperar trabajo. `reset` mueve una referencia hacia un punto anterior del historial, mientras que `revert` conserva el historial y agrega un nuevo commit que deshace cambios previos. `cherry-pick` permitió trasladar commits específicos entre ramas sin integrar todo su historial. El rebase interactivo y `commit --amend` mostraron cómo reordenar, eliminar o corregir commits ya creados. Los niveles adicionales sobre el staging area y `git restore` reforzaron la diferencia entre cambios existentes en el working directory, cambios preparados para confirmar y cambios ya almacenados en commits.

Los ejercicios de repositorios remotos introdujeron la relación entre ramas locales, ramas del repositorio remoto y referencias de seguimiento como `o/main`, abreviatura utilizada por el simulador para `origin/main`. Se comprobó que `fetch` descarga información y actualiza referencias remotas sin modificar las ramas locales, mientras que `pull` obtiene cambios y posteriormente los integra. `push` realiza el proceso contrario al publicar commits locales en el remoto. También se practicaron ramas de tracking y refspecs con la forma `origen:destino`, que permiten controlar con precisión qué referencia se descarga o publica y dónde debe colocarse.

Finalmente, los ejercicios avanzados mostraron que Git permite manipular historiales complejos con mucha flexibilidad, pero esa flexibilidad requiere comprender qué referencias están siendo modificadas. Herramientas como los tags permiten marcar versiones concretas, mientras que `git describe` ayuda a identificar commits con relación a esas versiones. En conjunto, los niveles permitieron pasar de una visión básica de Git como herramienta para guardar cambios a comprenderlo como un sistema de referencias y objetos que permite organizar historiales, colaborar con repositorios remotos y seleccionar conscientemente diferentes estrategias de integración.

# Análisis obligatorio de Git

## 1. ¿Cuál es la diferencia entre `merge` y `rebase`? ¿Qué ocurre con el historial en cada caso?

`merge` combina dos líneas de desarrollo conservando ambas y, cuando es necesario, crea un nuevo commit con dos padres. Esto se observó en M1.3, donde el trabajo de `main` y `bugFix` se integra mediante un commit de merge. `rebase`, en cambio, toma los commits de una rama y los reaplica sobre otra base. En M1.4, el commit de `bugFix` se recrea como `C2'` después del commit de `main`. Por ello, `merge` conserva de forma más visible la estructura de ramas, mientras que `rebase` puede producir un historial lineal pero reescribe los commits afectados.

## 2. ¿Cuándo conviene utilizar `reset` y cuándo `revert`?

`reset` resulta útil cuando se desea mover una rama a un estado anterior, especialmente en trabajo local que todavía no se ha compartido. En M2.4 se utilizó para mover `local` desde `C3` hasta `C1`. `revert` es más apropiado cuando el cambio ya forma parte de un historial que se quiere conservar, porque no elimina el commit original: crea otro que invierte sus cambios. En el mismo nivel, `revert C2` produjo un nuevo commit de reversión sobre la rama `pushed`.

## 3. ¿Qué significa tener `HEAD` separado o detached?

Normalmente `HEAD` está asociado a una rama, de modo que al crear un commit esa rama avanza automáticamente. Un detached HEAD ocurre cuando `HEAD` apunta directamente a un commit y no a una rama. En M2.1, `git checkout C4` dejó `HEAD` directamente sobre `C4` mientras `bugFix` continuó apuntando al mismo commit. Si se crean commits en este estado, ninguna rama los seguirá automáticamente hasta que se cree o mueva una referencia.

## 4. ¿Qué diferencia existe entre una rama local, una rama remota y una rama de seguimiento remoto?

Una rama local, como `main` o `bugFix`, es una referencia que se puede mover mientras se trabaja en el repositorio local. Una rama remota existe en el repositorio alojado en `origin`. La referencia de seguimiento remoto, representada en Learn Git Branching como `o/main`, registra el último estado conocido de la rama remota correspondiente. R1.2 muestra que hacer checkout sobre `o/main` no equivale a trabajar sobre una rama local normal. R2.3 muestra además que una rama local puede configurarse para seguir una rama remota incluso si sus nombres son distintos.

## 5. ¿Qué hacen individualmente `fetch`, `merge`, `pull` y `push`?

`fetch` descarga commits e información del remoto y actualiza las referencias de seguimiento sin modificar por sí mismo la rama local actual, como se observó en R1.3. `merge` combina otra línea de desarrollo con la rama actual. `pull` realiza primero una obtención de información remota y luego una integración, por lo que puede entenderse como `fetch` seguido de `merge` en el comportamiento practicado en R1.4. `push` publica commits o referencias locales en el repositorio remoto, como se trabajó en R1.6.

## 6. ¿Qué riesgos existen al reescribir un historial que ya fue compartido?

Operaciones como `rebase`, `commit --amend` o ciertos usos de `reset` pueden generar commits con identificadores diferentes o mover referencias hacia estados anteriores. Si otras personas ya basaron su trabajo en los commits originales, reescribir ese historial puede producir divergencias, conflictos o la necesidad de volver a sincronizar sus ramas. Por esta razón, las técnicas practicadas en M4.2, M4.3 y M5.1 son especialmente seguras cuando se aplican a trabajo todavía no compartido.

## 7. ¿Para qué resultan útiles `cherry-pick`, las referencias relativas y los tags?

`cherry-pick` permite aplicar solamente commits seleccionados sobre otra rama; M3.1 y M4.1 muestran cómo trasladar cambios específicos sin integrar toda la rama. Las referencias relativas, como `^` y `~N`, permiten navegar por el historial sin escribir identificadores completos, como se practicó en M2.2 y M2.3. Los tags sirven para marcar commits concretos con nombres estables, por ejemplo una versión del proyecto; M4.4 utilizó `v0` y `v1` para etiquetar puntos específicos del historial.

## 8. ¿Qué diferencias identificó entre el simulador y un repositorio Git real?

Learn Git Branching representa el historial de forma visual y utiliza identificadores pedagógicos simples como `C0`, `C1`, `C2`, etc., mientras que un repositorio Git real utiliza hashes mucho más largos. El simulador también abrevia referencias como `origin/main` mediante la forma `o/main`. Además, incluye comandos diseñados exclusivamente para enseñar, como `git fakeTeamwork`, que simula commits realizados por otras personas y no forma parte de Git real. El simulador permite concentrarse en el efecto de los comandos sobre commits y referencias sin requerir archivos reales, conflictos de contenido, autenticación, red o configuración de un servidor remoto. En un repositorio real también deben considerarse aspectos como el working directory, el staging area, mensajes de commit, conflictos reales, permisos y la coordinación con otras personas.
