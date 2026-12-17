# SOP 01 · Del video ganador al video terminado

Procedimiento paso a paso con los prompts para copiar y pegar en Claude.
Antes de empezar: Claude abierto en la carpeta de tu canal, **NexLev conectado** y `CANAL.md` lleno (`/mi-canal`, una sola vez).

> **Regla para gastar pocos créditos:** un video = una conversación nueva. Cuando termines un video, cierra y abre otra para el siguiente. Claude vuelve a leer `CANAL.md` y ya sabe todo de tu canal, sin arrastrar una conversación larguísima.

---

## Paso 1 · Buscar canales pequeños que explotaron
**Por qué:** un canal con pocos suscriptores y muchas visitas te dice que ahí hay un mercado grande que YouTube está mostrando, y que no hacen falta muchos suscriptores para llegar a esas visitas.

```
Con NexLev, búscame canales pequeños en inglés de mi nicho (míralo en CANAL.md): pocos suscriptores, de menos de 6 meses, pero con videos de más de 1 millón de visitas. Solo videos largos, de más de 10 minutos. Muéstrame los 3 mejores en una tabla: nombre, suscriptores, edad del canal y su video más visto.
```

Si no te convence ninguno:
```
Búscame 3 canales similares a [el número 1] que también tengan videos ganadores.
```

## Paso 2 · Encontrar la idea ganadora
**Por qué:** no inventamos el tema. Buscamos lo que ya funcionó y que todavía no existe en español.

```
Del canal [número], dame los 5 videos que más superaron el promedio de su canal. Dime cuáles todavía no existen en español y recomiéndame uno.
```

## Paso 3 · El guion (un solo mensaje)
**Por qué:** se toma la **idea y la estructura**, nunca se traduce el texto. Todo en **un mensaje** para que Claude escriba el guion una sola vez (pedirlo en 4 mensajes son 4 guiones = 4 veces más créditos).

```
Esta es la ganadora. Inspírate en esa idea, no la traduzcas, y hazme el guion en español con /guion-ganador:
- de 20 minutos, con gancho en los primeros 20 segundos;
- abre una pregunta en cada bloque y resuélvela más adelante;
- invitación a suscribirse entre el 15 y el 20 % del video, y otra al final;
- quita todo lo que suene a inteligencia artificial («sumérgete», «en resumen»), que suene natural;
- prepáralo para mi herramienta de voz: frases cortas y números en letra.
```

Si quieres cambiar algo, pide solo ese bloque:
```
Cambia solo el bloque [número]: [qué quieres]. No toques el resto.
```

## Paso 4 · La voz (fuera de Claude)
Abre `02-guion-para-voz.txt`, cópialo en tu herramienta de voz y descarga el MP3. *(La herramienta y cómo configurarla para que suene natural está en el módulo de voz.)*

## Paso 5 · El video (Masters Editor)
Abre una conversación nueva, sube tu MP3 y escribe:
```
Con Masters Editor, hazme el video con mi audio y el guion de [carpeta del guion]. Estilo: [el de tu canal].
```
Tarda un rato: déjalo trabajando y haz otra cosa.

## Paso 6 · Miniatura (ChatGPT) y título
```
Mira las miniaturas de los videos que más funcionan en mi nicho y dame 3 prompts para ChatGPT: un solo elemento y 3 palabras como máximo. Que se inspiren en lo que funciona, sin copiar ninguna.
```
```
Dame 5 títulos de menos de 60 caracteres que den curiosidad, y la descripción con capítulos y las 3 búsquedas principales.
```

## Paso 7 · Repite
Desde el segundo video ya no configuras nada: abres una conversación nueva y empiezas en el paso 1 (o en el 2, si ya tienes canales de referencia guardados en `CANAL.md`).
