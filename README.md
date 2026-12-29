# proposito

Es una app que ayuda a determinar el propósito, basada en el libro *Life on Purpose* de Victor Strecher.

**Mi Propósito** es un cuaderno interactivo en español basado en *Life on Purpose: How Living for What Matters Most Changes Everything* (HarperOne, 2016) y en las diapositivas «Basic steps to becoming PURPOSEFUL» de su curso. Es una app local: nada sale de tu computadora.

## Cómo abrirla

- **Doble clic en `iniciar.bat`**. Se abre tu navegador con la app.
- O desde esta carpeta, en una terminal (Anaconda Prompt):

  ```
  streamlit run app.py
  ```

Para cerrarla, vuelve a la ventana negra y pulsa `Ctrl+C`.

## Qué tiene

| Pantalla | Para qué sirve |
|---|---|
| **Inicio** | Tu propósito a la vista, el avance de los pasos y el estado de tu día. |
| **Pasos** | El formato guiado. Los seis pasos del libro (valores → personas a emular → lápida → metas → propósito → vestirlo) y un séptimo con las metas de ser, hacer y acción del curso. |
| **Hoy** | Registro diario: energía (1–7), los cinco hábitos SPACE (1–5), «¿viví mi propósito?», acciones, revisión nocturna y tormentas. |
| **Progreso** | Gráficas de energía, SPACE y propósito; racha; tabla; descarga en Excel o CSV. |
| **Guía del libro** | El marco del libro, los consejos de cada letra de SPACE, meditaciones guiadas con temporizador y ejercicios. |

En **Inicio** y en el paso 6 puedes descargar un **cuadernillo en Word**: con tus respuestas o en blanco para imprimir.

## Dónde se guarda todo

En `datos/datos.json`, dentro de esta carpeta. Copia ese archivo para hacer respaldo. Para empezar de cero, cámbialo de nombre.

## Pruebas

Desde esta carpeta:

```
python -m pytest
```

## Créditos

Los textos son traducciones libres y resumidas del libro y del curso del autor. El libro original dice todo esto mucho mejor: vale la pena leerlo completo.
