# Guía para terminar la Etapa 2 (Actividad 4)

**Entrega:** `A4_DSV.pdf` en Blackboard **antes del lunes 14 de diciembre, 2:59 a. m.** (o sea, a más tardar el domingo 13 en la noche). Solo hay **un intento**.

**Lo que ya está hecho:**
- El reporte `A4_DSV.docx` con las 9 secciones de las instrucciones, las tablas, las figuras y las referencias.
- El código completo y comentado en los dos notebooks del repositorio.
- Los resultados del método clásico.

**Lo que falta (unas 2 horas en total):**
1. Revisar la retroalimentación de la Etapa 1.
2. Subir el repositorio a GitHub.
3. Correr RoBERTuito en Colab (~15 min).
4. Llenar los datos resaltados en amarillo del reporte.
5. Revisar, exportar y entregar.

En el reporte, todo lo que está **resaltado en amarillo** es un dato que falta. Al final no debe quedar nada amarillo.

---

## Cómo cubre el reporte la rúbrica

| Criterio de la rúbrica | Puntos | Dónde se cumple |
|---|---|---|
| Se sigue el cronograma | 2.25 | Sección 3.3, Tabla 1 (planeado contra realizado, semanas 16, 17 y 18) |
| Documentación clara, código comentado, visualizaciones y tablas | 2.25 | Notebooks con comentarios en cada paso; Códigos 1 y 2; 4 figuras y 6 tablas en el reporte |
| Los ocho puntos solicitados | 2.25 | Secciones 2 a 9, en el mismo orden que las instrucciones; los 4 modelos con A–D |
| Comparación con los objetivos y sus implicaciones | 2.25 | Sección 8.1, Tabla 5 (con columna “Implicación”) y Tabla 6 |
| Citas y referencias APA | 0.5 | Sección 9; incluye dos lecturas de la unidad (IBM: tokenización; stemming y lematización) |
| Redacción y ortografía | 0.5 | Revisar con el corrector de Word en español antes de exportar |

---

## Paso 0. Revisar la retroalimentación de la Etapa 1 (5 min)

Las instrucciones (Paso 1) piden incorporar la retroalimentación.

1. En Blackboard, entra a **Calificaciones (Gradebook)** → *Actividad 2. Proyecto integrador etapa 1*.
2. Lee los comentarios de la docente y la rúbrica calificada.
3. Escribe en la sección **3.2** del reporte qué pidió y qué cambiaron por eso (primer párrafo, en amarillo).
   - Si no pidió cambios, escribe: *“La retroalimentación de la Etapa 1 no pidió cambios al diseño.”*
   - Si todavía no hay calificación, escribe: *“Al momento de esta entrega no habíamos recibido retroalimentación de la Etapa 1.”*

---

## Paso 1. Subir el repositorio a GitHub (10 min)

1. Descomprime `chatbot-infinistart.zip`.
2. Entra a github.com con tu usuario **DaveSV100**.
3. **Si el repositorio `chatbot-infinistart` todavía no existe:**
   1. Da clic en **+** (arriba a la derecha) → **New repository**.
   2. Llena el formulario:
      - Nombre: `chatbot-infinistart` (exactamente así).
      - **Public**.
      - No marques “Add a README”.
   3. Da clic en **Create repository**.
   4. Da clic en el enlace **uploading an existing file**.
4. **Si ya existe** (por ejemplo, con una versión anterior): entra al repositorio → **Add file → Upload files**. Los archivos con el mismo nombre se reemplazan. Si ves `modelo_beto.py`, ábrelo y bórralo (ícono de basura).
5. Arrastra **todo lo que está dentro** de la carpeta descomprimida (no la carpeta misma).
6. Espera a que suban todos los archivos. El dataset pesa 18 MB.
7. Da clic en **Commit changes**.
8. Revisa que se vean:
   - `proyecto_chatbot.ipynb`, `comparacion_transformer.ipynb`, `app.py` y `modelo_robertuito.py`;
   - las carpetas `data/`, `figs/` y `modelo/`.

---

## Paso 2 (opcional). Correr el método clásico en Colab (5 min)

Ya está corrido y sus resultados vienen en el repositorio (`resultados.json`, `figs/`, `modelo/`). Córrelo solo para comprobarlo o para entenderlo; el código completo está en el **Anexo A**.

1. Abre `https://colab.research.google.com/github/DaveSV100/chatbot-infinistart/blob/main/proyecto_chatbot.ipynb`.
2. Si dice “Este notebook no fue creado por Google”, da clic en **Ejecutar de todos modos**.
3. Da clic en **Entorno de ejecución → Ejecutar todo**. No necesita GPU; tarda unos 2 minutos.
4. Revisa que en la sección 8 salga **F1 macro 0.8272** y en la sección 11 **acc_respondidos 0.9481**. Son los números del reporte.

---

## Paso 3. Correr RoBERTuito en Colab con GPU (15–20 min) — OBLIGATORIO

El código completo está en el **Anexo B**.

1. Abre `https://colab.research.google.com/github/DaveSV100/chatbot-infinistart/blob/main/comparacion_transformer.ipynb`.
2. **Activa la GPU:**
   1. Da clic en **Entorno de ejecución → Cambiar tipo de entorno de ejecución**.
   2. Elige **GPU T4**.
   3. Da clic en **Guardar**.
3. Da clic en **Entorno de ejecución → Ejecutar todo** (y en **Ejecutar de todos modos** si aparece el aviso).
4. La primera celda debe imprimir `Dispositivo: cuda`. Si dice `cpu`, la GPU no está activa: repite el punto 2.
5. Espera:
   - Descargar RoBERTuito tarda ~1 min.
   - El entrenamiento tarda ~10 min y imprime una línea por época, por ejemplo `{'epoca': 1, 'perdida': 1.23, 'f1_val': 0.80}`.
   - Un aviso de pesos “newly initialized” es normal: es la capa nueva de 33 salidas.
6. Al final, la sección 10 abre una liga `https://….gradio.live` para probar los dos modelos lado a lado. Puedes mandársela a tu equipo; funciona mientras Colab siga abierto.

**Si algo falla:**

| Problema | Solución |
|---|---|
| Sale `Dispositivo: cpu` | La GPU no está activa: punto 2 y *Ejecutar todo* otra vez |
| “No se puede conectar con un backend de GPU” | Las GPU gratis están ocupadas; intenta en una hora o al día siguiente |
| `CUDA out of memory` | En la sección 3 cambia `LOTE` de 32 a 16 y ejecuta todo otra vez |
| `FileNotFoundError: data/division.csv` | El repositorio no se llama `chatbot-infinistart` o no es público |
| Se desconectó a la mitad | *Ejecutar todo* otra vez (empieza de cero) |

---

## Paso 4. Descargar los resultados (2 min)

1. En Colab, da clic en el **ícono de carpeta** a la izquierda → abre `chatbot-infinistart/`.
2. Descarga estos 3 archivos (clic derecho → **Descargar**):
   - `resultados_transformer.json`
   - `figs/comparacion_transformer.png`
   - `figs/evaluacion_robertuito.png`
3. **Mándamelos** y yo lleno todos los datos amarillos del reporte en unos minutos. O llénalos tú con el Paso 5.

---

## Paso 5. Llenar los datos amarillos del reporte

Abre `resultados_transformer.json` con cualquier editor de texto. Cada dato amarillo sale de una clave del archivo:

| En el reporte (amarillo) | Sección | Clave en `resultados_transformer.json` |
|---|---|---|
| F1 RoBERTuito | 2 | `test.f1_macro` |
| % chat RoBERTuito | 2 | `chat.acc_respondidos` × 100 |
| ms RoBERTuito (y cambia “1.5” del clásico) | 2 y Tabla 4 | `ms_por_mensaje` (y `ms_clasico`) |
| N millones de parámetros | 6.5 | `parametros_millones` |
| F1 época 1 / F1 por época / mejor época | 6.5 | `historial` (cada `f1_val`) y `validacion.mejor_epoca` |
| mejor F1 validación | 6.5 | `validacion.f1_macro` |
| segundos | 6.5 | `seg_entrenamiento` |
| Fila RoBERTuito de la Tabla 3 | 6.6 | `validacion` (`accuracy`, `precision_macro`, `recall_macro`, `f1_macro`) y `seg_entrenamiento` |
| Columna RoBERTuito de la Tabla 4 | 7.2 | `test` (`accuracy`, `precision_macro`, `recall_macro`, `f1_macro`, `auc_macro`, `f1_propias`, `f1_fuera_de_alcance`) y `ms_por_mensaje` |
| Columna RoBERTuito de la Tabla 6 | 8.1 | `chat` (`acc_intencion_dentro`, `pct_dentro_respondidos`, `acc_respondidos`, `respuestas_incorrectas`, `pct_fuera_a_asesor`) |
| Imagen de la Figura 2 | 7.2 | `figs/comparacion_transformer.png` (*Insertar → Imágenes*, ancho 16 cm) |
| Errores de RoBERTuito | 7.5 | `test.pares_error` y `chat.fallos` |

**Regla para elegir el modelo final (7.1)**, fijada en el reporte antes de ver los resultados:
- RoBERTuito se elige **solo** si sus respuestas automáticas correctas con mensajes tipo chat (`chat.acc_respondidos`) superan al clásico (0.948) en **al menos 3 puntos** (≥ 0.978) **sin** tener más respuestas equivocadas (`chat.respuestas_incorrectas` ≤ 4).
- Si no, se queda la **regresión logística**: es igual de buena para este uso y pesa ~150 veces menos.

Con esa decisión se escriben los textos amarillos de las secciones 2 (conclusión), 7.1, 7.2, 8.1 y 8.2. Si me mandas el JSON, los redacto yo.

Cuando termines, busca en Word con *Edición → Buscar* el resaltado amarillo, o revisa página por página: no debe quedar nada.

---

## Paso 6. Revisar y entregar (30 min)

1. **Ortografía:** en Word, *Herramientas → Ortografía y gramática*, con el idioma en Español (México).
2. **Formato:** Arial 12, interlineado 1.5, portada con el título “Proyecto Integrador - Etapa 2: Implementación y evaluación del modelo de IA” y la fecha de entrega.
3. **Referencias:** cada cita del texto tiene su referencia y cada referencia está citada.
4. **Liga:** revisa que la liga del repositorio (sección 6.1) abra bien en una ventana privada.
5. **Exportar:** *Archivo → Guardar como → PDF*, con el nombre **`A4_DSV.pdf`**.
6. **Revisa el PDF:** figuras, tablas y que no quede nada amarillo.
7. **Sube el PDF** en Blackboard (Actividad 4). En el cuadro de texto puedes poner:

> Buenas noches, maestra Laura. En el proyecto trabajamos los tres integrantes: Adrián de Jesús Delgadillo Puentes, David Saavedra Vázquez y Saulo Uribe Cisneros. El código completo y comentado, con los notebooks para abrir en Google Colab, está en el repositorio: https://github.com/DaveSV100/chatbot-infinistart

**Recomendación honesta:** el código lo generó un asistente de IA y el equipo lo revisó y lo ejecutó. Si la materia pide declarar el uso de IA, agrega al final del reporte una línea como: *“Se utilizó un asistente de IA como apoyo en la programación y la redacción; el equipo revisó, ejecutó y validó el código y los resultados.”* Además, cada integrante debe poder explicar su parte:
- **Adrián (semana 16):** Anexo A, celdas 1 a 8 (carga, limpieza, EDA, outliers y división de datos).
- **Saulo (semana 17):** Anexo A, celdas 9 a 16 (modelos, evaluación, errores, validación cruzada y umbral), y el Anexo B (RoBERTuito).
- **David (semana 18):** Anexo A, celda 17, `respuestas.py`, la demo y el análisis de resultados.

---

## Resumen

| # | Paso | Tiempo | Resultado |
|---|---|---|---|
| 0 | Retroalimentación de la Etapa 1 | 5 min | Sección 3.2 completa |
| 1 | Subir el repositorio a GitHub | 10 min | `github.com/DaveSV100/chatbot-infinistart` |
| 2 | (Opcional) Correr el clásico | 5 min | Confirmar F1 0.827 |
| 3 | **Correr RoBERTuito con GPU T4** | 15–20 min | `resultados_transformer.json` y 2 figuras |
| 4 | Descargar y mandar resultados | 2 min | — |
| 5 | Llenar lo amarillo | 30 min (o me lo mandas) | Reporte completo |
| 6 | Revisar, exportar y entregar | 30 min | `A4_DSV.pdf` antes del lunes 14, 2:59 a. m. |

Los anexos tienen el **código completo** de los dos notebooks, celda por celda, con comentarios en cada paso. Es el mismo código que se abre en Colab.


---

## Anexo A. Código completo del método clásico (`proyecto_chatbot.ipynb`)

Pega cada celda en Colab en el mismo orden (o abre el notebook del repositorio, que ya las trae). Necesita los archivos del repositorio; la Celda 1 los descarga sola.

### Proyecto integrador: asistente de atención a clientes para InfiniStart
**Clasificación de intenciones en español + respuestas con plantillas (método clásico)**

Equipo: Adrián de Jesús Delgadillo Puentes, David Saavedra Vázquez, Saulo Uribe Cisneros.
Materia: Aprendizaje Automático (UVM en línea).

**¿Qué hace este notebook?** Enseña a la computadora a reconocer qué quiere una persona cuando escribe
a InfiniStart (su **intención**: preguntar precios, recuperar su contraseña, pedir un reembolso...).
Es **aprendizaje supervisado**: le damos miles de frases que ya traen su intención correcta y el modelo
aprende a ponerle la intención a frases nuevas. Después el bot contesta con una plantilla escrita por
el equipo o pasa el chat a una persona si no está seguro.

Pasos (cada sección del notebook corresponde a una sección del reporte):
1. Carga de datos (Bitext en español + intenciones propias de InfiniStart).
2. Limpieza.
3. Ingeniería de variables para el EDA.
4. Análisis exploratorio (EDA) con las 4 visualizaciones obligatorias y outliers.
5. División de datos (70 % / 15 % / 15 %).
6. Entrenamiento y ajuste de 3 modelos.
7. Selección del modelo final.
8. Evaluación en prueba (matriz de confusión y curva ROC).
9. Análisis de errores.
10. Validación cruzada.
11. Umbral de confianza y prueba con mensajes tipo chat.
12. Sistema de respuestas.

**Cómo correrlo:** en Google Colab, *Entorno de ejecución → Ejecutar todo*. No necesita GPU; tarda
unos 2 minutos.

**Celda 1**

```python
# --- Librerías y configuración general ---
# "import" carga herramientas que ya existen para no programarlas desde cero.
import os, sys, re, json, time, random, unicodedata, warnings

# Si el notebook se abre en Google Colab, primero se descarga el repositorio de GitHub,
# que trae los datos (carpeta data/) y los módulos del proyecto (respuestas.py, etc.).
REPO = "https://github.com/DaveSV100/chatbot-infinistart.git"
if not os.path.exists("respuestas.py"):          # si todavía no tenemos los archivos...
    os.system(f"git clone -q {REPO} chatbot-infinistart")   # ...los descargamos de GitHub
    os.chdir("chatbot-infinistart")              # y nos movemos a esa carpeta
sys.path.insert(0, os.getcwd())                  # para poder importar nuestros propios archivos .py

import numpy as np                    # cálculos con números y tablas de números
import pandas as pd                   # tablas de datos (como Excel, pero en Python)
import matplotlib.pyplot as plt       # gráficas
# scikit-learn: la librería de aprendizaje automático que usamos para el método clásico
from sklearn.pipeline import Pipeline, FeatureUnion                 # encadenar pasos (texto → números → modelo)
from sklearn.feature_extraction.text import TfidfVectorizer         # convierte texto en números (TF-IDF)
from sklearn.linear_model import LogisticRegression                 # modelo 1: regresión logística
from sklearn.svm import LinearSVC                                   # modelo 2: SVM lineal
from sklearn.naive_bayes import ComplementNB                        # modelo 3: Naive Bayes complementario
from sklearn.calibration import CalibratedClassifierCV              # da probabilidades a la SVM si ganara
from sklearn.model_selection import train_test_split, StratifiedGroupKFold, GridSearchCV, cross_validate
from sklearn.metrics import (accuracy_score, f1_score, precision_score, recall_score,
                             classification_report, confusion_matrix, roc_auc_score, roc_curve)
from sklearn.preprocessing import label_binarize
import joblib                         # guardar el modelo entrenado en un archivo

warnings.filterwarnings("ignore")     # oculta avisos técnicos que no afectan el resultado
SEMILLA = 42                          # número fijo para que lo "aleatorio" salga igual cada vez
random.seed(SEMILLA); np.random.seed(SEMILLA)
os.makedirs("figs", exist_ok=True); os.makedirs("modelo", exist_ok=True)   # carpetas para gráficas y modelo
RESULTADOS = {}  # aquí guardamos todas las métricas; al final se escriben en resultados.json para el reporte
```

#### 1. Carga de datos
Dataset base: *Bitext Customer Support* traducido al español (Hugging Face, licencia CDLA-Sharing-1.0).
Cada registro es una frase de un cliente (`instruction`) con su intención (`intent`) y su categoría.
Si el archivo no está en la carpeta `data/`, se descarga automáticamente (útil en Google Colab).

**Celda 2**

```python
RUTA_BITEXT = "data/bitext_customer_support_es_train.jsonl"     # dónde debe estar el archivo
URL_BITEXT = ("https://huggingface.co/datasets/Faramir/Bitext-customer-support-llm-chatbot-"
              "training-dataset-spanish/resolve/main/bitext_customer_support_es_train.jsonl")
if not os.path.exists(RUTA_BITEXT):              # si no está, lo bajamos de Hugging Face (18.2 MB)
    import urllib.request
    os.makedirs("data", exist_ok=True)
    urllib.request.urlretrieve(URL_BITEXT, RUTA_BITEXT)

# JSONL = un registro por línea; lines=True le dice a pandas que lea cada línea como una fila
bitext = pd.read_json(RUTA_BITEXT, lines=True)
print("Bitext en español:", bitext.shape)        # (filas, columnas)
print("Intenciones:", bitext.intent.nunique(), "| Categorías:", bitext.category.nunique())
RESULTADOS["bitext_original"] = {"filas": int(len(bitext)), "intenciones": int(bitext.intent.nunique()),
                                 "categorias": int(bitext.category.nunique())}
```

##### Intenciones propias de InfiniStart
InfiniStart es una empresa de software (IA, apps móviles, CRM, nube y punto de venta) con una app
para negocios que tiene un plan gratis y planes de pago. El asistente contesta en WhatsApp, el sitio
web y dentro de la app.

De Bitext usamos solo las 19 intenciones que aplican a una app con suscripciones (cuentas, pagos,
facturas, reembolsos, contacto, quejas); las de pedidos y envíos de productos físicos no aplican.
Las 13 intenciones propias (planes, precios, servicios, uso de la app...) las redactó el equipo
en `data/frases_equipo.py`. Cada frase base genera variantes tipo chat (sin acentos, abreviaturas,
saludo al inicio, "porfa", un error de dedo). También hay una clase `fuera_de_alcance` para que el bot
pase esos mensajes a una persona, y frases tipo chat para las intenciones de Bitext, porque el texto
traducido es formal.

**Celda 3**

```python
# BASE: diccionario {(intención, categoría): [frases base]} escrito por el equipo
from data.frases_equipo import BASE, EXTRA_V2, PROPIAS, BITEXT_USADAS
bitext_sel = bitext[bitext.intent.isin(BITEXT_USADAS)]   # nos quedamos solo con las 19 intenciones útiles
print("Intenciones de Bitext usadas:", len(BITEXT_USADAS), "| filas:", len(bitext_sel))

def quitar_acentos(t):
    """'cuánto' -> 'cuanto'. Separa cada letra de su acento y descarta el acento."""
    return "".join(c for c in unicodedata.normalize("NFD", t) if unicodedata.category(c) != "Mn")

# Abreviaturas comunes en chats: (palabra completa, abreviatura). \b significa "límite de palabra".
ABREV = [(r"\bque\b", "q"), (r"\bpor favor\b", "porfa"), (r"\bpor qué\b", "xq"),
         (r"\btambién\b", "tmb"), (r"\bpara\b", "pa")]

def variantes(frase, rng):
    """Genera de 3 a 6 versiones tipo chat de una frase base (como escribe la gente en WhatsApp)."""
    v = {frase, quitar_acentos(frase)}                                       # original y sin acentos
    v.add(rng.choice(["hola ", "buenas ", "buenas tardes ", "oiga "]) + frase)    # con saludo al inicio
    v.add(frase + rng.choice([" porfa", " por favor", " gracias", "?"]))          # con cortesía al final
    t = frase
    for patron, rep in ABREV:                                                # con abreviaturas
        t = re.sub(patron, rep, t)
    v.add(quitar_acentos(t))
    if len(frase) > 6:  # error de dedo: se borra una letra al azar ("suscripcion" -> "suscrpcion")
        i = rng.randrange(1, len(frase) - 1)
        v.add(frase[:i] + frase[i + 1:])
    return sorted(v)    # usamos un conjunto (set), así que las variantes repetidas se eliminan solas

rng = random.Random(SEMILLA)
filas = []
for (intent, categoria), frases in BASE.items():          # recorremos cada intención del equipo
    for j, f in enumerate(frases):                         # y cada una de sus frases base
        nueva = f in EXTRA_V2.get((intent, categoria), [])  # ¿la frase se agregó en la versión 2?
        for var in variantes(f, rng):                      # cada variante es una fila nueva
            # "grupo" junta todas las variantes de una misma frase base (sirve para dividir los datos sin trampa)
            filas.append({"instruction": var, "intent": intent, "category": categoria, "grupo": f"{intent}_{j}",
                          "flags": "", "nueva_v2": nueva,
                          "fuente": "Equipo" if intent in PROPIAS + ["fuera_de_alcance"] else "Equipo (chat)"})
propias_df = pd.DataFrame(filas).drop_duplicates(subset=["instruction", "intent"])   # tabla con las frases del equipo
print("Frases base del equipo:", sum(len(v) for v in BASE.values()), "| ejemplos con variantes:", len(propias_df))
print(propias_df.groupby("fuente").agg(intenciones=("intent", "nunique"), ejemplos=("intent", "size")))
RESULTADOS["equipo"] = {"frases_base": int(sum(len(v) for v in BASE.values())),
                         "frases_base_v1": int(sum(len(v) for v in BASE.values()) - sum(len(v) for v in EXTRA_V2.values())),
                         "frases_base_propias": int(sum(len(v) for k, v in BASE.items() if k[0] in PROPIAS)),
                         "frases_base_fuera": int(len(BASE[("fuera_de_alcance", "OTROS")])),
                         "frases_base_chat_bitext": int(sum(len(v) for k, v in BASE.items()
                                                                if k[0] not in PROPIAS + ["fuera_de_alcance"])),
                         "ejemplos": int(len(propias_df)),
                         "por_fuente": propias_df.fuente.value_counts().to_dict()}
```

#### 2. Limpieza
* Entidades como `{{Order Number}}` se reemplazan por una palabra fija (p. ej. `numpedido`).
* Se eliminan las frases que quedaron en inglés (la traducción automática no las tradujo).
* Se eliminan duplicados exactos (misma frase e intención) y frases con etiquetas contradictorias.
* Aumento de datos: "artículo/producto" se cambia por "plan/servicio" para parecerse a InfiniStart.

**Celda 4**

```python
# Cada marcador de Bitext se cambia por una palabra fija; así el modelo no aprende el texto entre llaves
ENTIDADES = {"Order Number": "numpedido", "Account Type": "tipocuenta", "Account Category": "tipocuenta",
             "Currency Symbol": "moneda", "Delivery City": "ciudad", "Delivery Country": "pais",
             "Invoice Number": "numfactura", "Person Name": "nombrepersona", "Refund Amount": "monto"}

def reemplazar_entidades(t):
    """'ver la factura {{Invoice Number}}' -> 'ver la factura numfactura'."""
    return re.sub(r"\{\{\s*([^}]+?)\s*\}\}", lambda m: " " + ENTIDADES.get(m.group(1), "entidad") + " ", t)

b = bitext_sel.copy()      # trabajamos sobre una copia para no modificar los datos originales
RESULTADOS["bitext_usado"] = {"filas": int(len(b)), "intenciones": int(b.intent.nunique()), "categorias": int(b.category.nunique())}
# Frases en inglés: no tienen ninguna palabra común del español (lista ES) y sí alguna del inglés (lista EN)
ES = (r"\b(a|de|la|el|los|las|que|qué|mi|mis|un|una|para|por|con|en|quiero|necesito|cómo|como|puedo|puede|"
      r"ayuda|ayudar|ayudarme|pedido|cuenta|dónde|donde|es|se|me|no|tengo|hay|al|del|lo|le|su|sus|y|o|cancelar|"
      r"ver|hacer|saber|compra|artículo|cuál|cual|cuánto|quisiera|podría|podrías|ayúdame|envían|enviado|usted|ha|hace)\b")
EN = (r"\b(the|my|you|your|how|what|want|need|please|with|for|and|can|is|to|i|order|account|refund|invoice|"
      r"delivery|shipping|cancel|help|password|newsletter|could|would|do|an|of|on|where|see|check|get|purchase|"
      r"item|items|wanna|status|info|edit|modify|cant|can't|im|i'm|use|another|shipments|editing|checking|acquiring)\b")
sin_llaves = b.instruction.str.replace(r"\{\{[^}]+\}\}", " ", regex=True).str.lower()   # texto sin marcadores
en_ingles = (sin_llaves.str.count(ES) == 0) & (sin_llaves.str.count(EN) >= 1)          # True = frase en inglés
n_ingles = int(en_ingles.sum())
b = b[~en_ingles].copy()                                   # "~" significa "NO": nos quedamos con las que no son inglés
b["tiene_entidad"] = b.instruction.str.contains(r"\{\{").astype(int)   # 1 si la frase tenía un marcador
b["instruction"] = b.instruction.map(reemplazar_entidades).str.replace(r"\s+", " ", regex=True).str.strip()
b["clave"] = b.instruction.str.lower()                     # versión en minúsculas para comparar frases
dups = int(b.duplicated(subset=["clave", "intent"]).sum())
b = b.drop_duplicates(subset=["clave", "intent"])          # quitamos frases repetidas con la misma intención
conflicto = b.groupby("clave").intent.nunique()            # ¿alguna frase aparece con dos intenciones distintas?
claves_conflicto = conflicto[conflicto > 1].index
n_conf = int(b.clave.isin(claves_conflicto).sum())
b = b[~b.clave.isin(claves_conflicto)].copy()              # si las hay, se quitan (confundirían al modelo)
b["grupo"] = "bitext_" + b.index.astype(str)               # en Bitext cada frase es su propio grupo
b["fuente"] = "Bitext"
# Aumento de datos: en Bitext se habla de "artículos" y "productos" de una tienda, pero a InfiniStart
# le pagan planes y servicios. Cambiamos esas palabras por "plan", "suscripción", "servicio"... para que
# las frases de Bitext se parezcan a lo que preguntarán sus clientes. Cada copia conserva su grupo.
SING = ["plan", "plan Pro", "plan Estándar", "servicio", "paquete de créditos", "pago del plan"]
PLUR = ["planes", "servicios", "pagos del plan"]
rng_aum = random.Random(SEMILLA)
def cambiar_producto(t):
    """'devolver un artículo' -> 'devolver un plan' (elige un reemplazo al azar)."""
    t = re.sub(r"\b(art[ií]culos|productos)\b", lambda m: rng_aum.choice(PLUR), t, flags=re.I)
    return re.sub(r"\b(art[ií]culo|producto)\b", lambda m: rng_aum.choice(SING), t, flags=re.I)
con_prod = b[b.instruction.str.contains(r"\b(?:art[ií]culos?|productos?)\b", case=False)]   # frases a cambiar
aum = con_prod.assign(instruction=con_prod.instruction.map(cambiar_producto), flags="", fuente="Bitext (aumento)")
aum = aum[~aum.instruction.str.lower().isin(b.clave)]      # no agregamos copias que ya existían
b = pd.concat([b, aum], ignore_index=True)                 # juntamos las originales con las nuevas
print(f"Frases en inglés eliminadas: {n_ingles} | duplicados eliminados: {dups} | "
      f"filas con etiqueta contradictoria eliminadas: {n_conf}")
print("Frases nuevas por aumento de productos:", len(aum))
print("Valores faltantes:", int(bitext_sel.isna().sum().sum()))    # celdas vacías en el dataset
RESULTADOS["limpieza"] = {"ingles": n_ingles, "duplicados": dups, "conflictos": n_conf, "faltantes": int(bitext_sel.isna().sum().sum()),
                          "con_entidad": int(bitext_sel.instruction.str.contains(r"\{\{").sum()),
                          "aumento_productos": int(len(aum))}

# Unimos Bitext (limpio y aumentado) con las frases del equipo en una sola tabla: "datos"
propias_df["tiene_entidad"] = 0
b["nueva_v2"] = b.fuente == "Bitext (aumento)"
datos = pd.concat([b[["instruction", "intent", "category", "flags", "grupo", "fuente", "tiene_entidad", "nueva_v2"]],
                   propias_df], ignore_index=True)
print("Dataset final:", datos.shape, "| intenciones:", datos.intent.nunique(), "| categorías:", datos.category.nunique())
```

#### 3. Ingeniería de variables (para el EDA)
El modelo usa el texto (TF-IDF), pero creamos variables numéricas para entender los datos:
número de palabras, número de caracteres, si es pregunta y las etiquetas de estilo de Bitext.

**Celda 5**

```python
# Palabras con las que suele empezar una pregunta ("cómo", "cuánto", "puedo"...)
INTERROG = r"^(c[oó]mo|qu[eé]|cu[aá]nto|cu[aá]ndo|d[oó]nde|cu[aá]l|qui[eé]n|puedo|pueden|me puede|tienen|hay)\b"
datos["n_palabras"] = datos.instruction.str.split().str.len()       # cuántas palabras tiene cada mensaje
datos["n_caracteres"] = datos.instruction.str.len()                 # cuántas letras y signos
datos["es_pregunta"] = (datos.instruction.str.contains(r"\?") |     # 1 si tiene "?" o empieza como pregunta
                        datos.instruction.str.lower().str.contains(INTERROG)).astype(int)
# Bitext marca el estilo de cada frase con letras en la columna "flags" (Q = coloquial, Z = con errores...)
for letra, nombre in [("Q", "coloquial"), ("Z", "errores"), ("P", "cortesia"), ("I", "interrogativa"),
                      ("N", "negacion"), ("K", "palabras_clave"), ("E", "abreviaturas")]:
    datos[nombre] = datos["flags"].fillna("").str.contains(letra).astype(int)

desc = datos[["n_palabras", "n_caracteres"]].describe().T.round(2)   # media, desviación, mínimo, cuartiles, máximo
print(desc)
RESULTADOS["descriptivas"] = desc.to_dict(orient="index")
RESULTADOS["antes_outliers"] = {"filas": int(len(datos)), "intenciones": int(datos.intent.nunique()),
                       "categorias": int(datos.category.nunique()),
                       "pct_pregunta": round(100 * datos.es_pregunta.mean(), 1)}
```

#### 4. Análisis exploratorio (4 visualizaciones obligatorias)
a) distribución de la variable objetivo, b) matriz de correlación, c) boxplot de una variable numérica
para ver outliers y d) variables categóricas. Se guardan juntas en `figs/eda.png` (Figura 1 del reporte).

**Celda 6**

```python
plt.rcParams.update({"font.size": 8, "axes.titlesize": 9})
fig, ax = plt.subplots(2, 2, figsize=(11, 8.2))     # una figura con 4 gráficas (2 filas x 2 columnas)

# a) Distribución de la variable objetivo: cuántos ejemplos tiene cada intención
conteo = datos.intent.value_counts()
equipo = datos[datos.fuente.isin(["Equipo", "Equipo (chat)"])].intent.value_counts().reindex(conteo.index, fill_value=0)
ax[0, 0].bar(range(len(conteo)), conteo.values - equipo.values, color="#2E5E8C", label="Bitext (y aumento)")
ax[0, 0].bar(range(len(conteo)), equipo.values, bottom=conteo.values - equipo.values, color="#C0392B", label="Escritas por el equipo")
ax[0, 0].set_xticks(range(len(conteo))); ax[0, 0].set_xticklabels(conteo.index, rotation=90, fontsize=6)
ax[0, 0].legend(fontsize=7); ax[0, 0].set_title("a) Ejemplos por intención (variable objetivo)"); ax[0, 0].set_ylabel("Ejemplos")

# b) Correlación entre variables numéricas y categorías (la variable objetivo agrupada en 13 categorías).
#    get_dummies crea una columna 0/1 por categoría; corr() calcula la correlación de Pearson (-1 a 1).
num = ["n_palabras", "n_caracteres", "es_pregunta", "tiene_entidad", "coloquial", "errores", "cortesia", "negacion"]
dummies = pd.get_dummies(datos.category).astype(int)
corr = pd.concat([datos[num], dummies], axis=1).corr().loc[num, dummies.columns]
im = ax[0, 1].imshow(corr.values, cmap="RdBu_r", vmin=-0.5, vmax=0.5, aspect="auto")   # heatmap: rojo +, azul -
ax[0, 1].set_yticks(range(len(num))); ax[0, 1].set_yticklabels(num)
ax[0, 1].set_xticks(range(len(dummies.columns))); ax[0, 1].set_xticklabels(dummies.columns, rotation=90, fontsize=6)
for i in range(corr.shape[0]):                     # escribimos el valor dentro de cada cuadro
    for j in range(corr.shape[1]):
        ax[0, 1].text(j, i, f"{corr.values[i, j]:.2f}", ha="center", va="center", fontsize=5)
fig.colorbar(im, ax=ax[0, 1], fraction=0.04)
ax[0, 1].set_title("b) Correlación: variables numéricas vs. categoría")

# c) Distribución de la longitud de los mensajes (boxplot por categoría). Los puntos sueltos son outliers.
cats = datos.groupby("category").n_palabras.median().sort_values().index
ax[1, 0].boxplot([datos[datos.category == c].n_palabras for c in cats], flierprops={"markersize": 2})
ax[1, 0].set_xticks(range(1, len(cats) + 1)); ax[1, 0].set_xticklabels(cats, rotation=90, fontsize=6); ax[1, 0].set_ylabel("Palabras por mensaje")
ax[1, 0].set_title("c) Longitud de los mensajes por categoría (outliers)")

# d) Variables categóricas: % de mensajes con cada variación de lenguaje (solo Bitext trae estas etiquetas)
flags_nom = ["coloquial", "errores", "cortesia", "interrogativa", "negacion", "palabras_clave", "abreviaturas"]
pct = (datos[datos.fuente == "Bitext"][flags_nom].mean() * 100).sort_values()
ax[1, 1].barh(pct.index, pct.values, color="#2E5E8C")
for y, v in enumerate(pct.values):
    ax[1, 1].text(v + 0.5, y, f"{v:.1f}%", va="center", fontsize=7)
ax[1, 1].set_xlabel("% de mensajes"); ax[1, 1].set_title("d) Variaciones de lenguaje en los mensajes")
plt.tight_layout(); plt.savefig("figs/eda.png", dpi=200); plt.show()

# Relación de las variaciones de lenguaje con la categoría (tabla de apoyo para el reporte)
rel = datos[datos.fuente == "Bitext"].groupby("category")[["coloquial", "errores"]].mean().mul(100).round(1)
print(rel)
RESULTADOS["eda"] = {"min_ej": int(conteo.min()), "max_ej": int(conteo.max()),
                     "intencion_min": conteo.idxmin(), "pct_flags": pct.round(1).to_dict(),
                     "corr_max": {k: round(float(v), 2) for k, v in corr.abs().max(axis=1).items()},
                     "corr_par_max": str(corr.abs().stack().idxmax()), "corr_valor_max": round(float(corr.abs().stack().max()), 2)}
```

##### Outliers
El boxplot muestra mensajes de hasta 100 palabras. Al revisarlos, todos son la misma frase repetida
varias veces (un error de generación del dataset), así que se eliminan los de más de 25 palabras.

**Celda 7**

```python
largos = datos.n_palabras > 25                      # True para los mensajes de más de 25 palabras
print("Mensajes con más de 25 palabras:", int(largos.sum()))
print(datos[largos].instruction.str[:90].head(3).tolist())    # mostramos 3 para revisarlos a mano
RESULTADOS["outliers"] = {"eliminados": int(largos.sum()), "max_palabras_antes": int(datos.n_palabras.max())}
datos = datos[~largos].reset_index(drop=True)       # los quitamos
RESULTADOS["outliers"]["max_palabras_despues"] = int(datos.n_palabras.max())
RESULTADOS["final"] = {"filas": int(len(datos)), "intenciones": int(datos.intent.nunique()),
                       "categorias": int(datos.category.nunique()),
                       "pct_pregunta": round(100 * datos.es_pregunta.mean(), 1),
                       "por_fuente": datos.fuente.value_counts().to_dict()}
print("Dataset final:", datos.shape)
```

#### 5. División de datos: 70 % entrenamiento, 15 % validación, 15 % prueba
* **Entrenamiento:** el modelo aprende con estas frases.
* **Validación:** sirve para comparar modelos y elegir el mejor.
* **Prueba:** solo se usa al final, para medir qué tan bien funciona con frases que nunca vio.

Es estratificada (cada intención conserva su proporción en los tres conjuntos) y por grupos: las variantes
de una misma frase del equipo se quedan juntas, para que el modelo no "vea" en prueba una frase casi
igual a una que ya estudió (eso inflaría las métricas).

**Celda 8**

```python
def dividir(df, rng_seed=SEMILLA):
    grupos = df.groupby("grupo").intent.first().reset_index()     # una fila por grupo (frase base)
    # Primero separamos 70 % de grupos para entrenar y 30 % para el resto...
    g_train, g_tmp = train_test_split(grupos, test_size=0.30, stratify=grupos.intent, random_state=rng_seed)
    # ...y ese 30 % lo partimos a la mitad: 15 % validación y 15 % prueba
    g_val, g_test = train_test_split(g_tmp, test_size=0.50, stratify=g_tmp.intent, random_state=rng_seed)
    m = lambda g: df[df.grupo.isin(g.grupo)]                     # todas las filas de esos grupos
    return m(g_train), m(g_val), m(g_test)

train, val, test = dividir(datos)
for n, d in [("train", train), ("val", val), ("test", test)]:
    print(n, len(d), f"{100*len(d)/len(datos):.1f}%")
RESULTADOS["division"] = {n: int(len(d)) for n, d in [("train", train), ("val", val), ("test", test)]}
# Guardamos la división para que el notebook del transformador (RoBERTuito) use exactamente los mismos datos
pd.concat([d.assign(split=n) for n, d in [("train", train), ("val", val), ("test", test)]])[
    ["instruction", "intent", "category", "grupo", "split"]].to_csv("data/division.csv", index=False)
# X = el texto (lo que entra al modelo); y = la intención correcta (lo que debe aprender a predecir)
Xtr, ytr, Xva, yva, Xte, yte = train.instruction, train.intent, val.instruction, val.intent, test.instruction, test.intent
CLASES = sorted(datos.intent.unique())
```

#### 6. Entrenamiento de modelos
Representación del texto: TF-IDF de palabras (palabras sueltas y pares de palabras) + TF-IDF de
fragmentos de 3 a 5 letras, que tolera faltas de ortografía y abreviaturas.
TF-IDF da más peso a las palabras que aparecen en el mensaje y son raras en el resto
("contraseña" pesa mucho; "quiero" casi nada).

Para cada modelo: **A)** configuración inicial, **B)** hiperparámetros a probar, **C)** evaluación
inicial en validación y **D)** ajuste con GridSearchCV (prueba todas las combinaciones con validación
cruzada de 5 pliegues y se queda con la de mejor F1 macro).

**Celda 9**

```python
def vectorizador():
    """Convierte cada mensaje en un vector de números (13 mil columnas aprox.)."""
    return FeatureUnion([      # FeatureUnion pone lado a lado los dos tipos de variables
        # palabras y pares de palabras que aparezcan al menos en 2 frases; tf sublineal = 1 + log(frecuencia)
        ("palabras", TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True, strip_accents="unicode")),
        # fragmentos de 3 a 5 letras dentro de cada palabra (char_wb): "suscripcion" -> "sus", "usc", "scr"...
        ("caracteres", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=3, sublinear_tf=True,
                                       strip_accents="unicode")),
    ])

# Los 3 modelos y los valores que probamos de su hiperparámetro principal:
# - C (regresión logística y SVM): qué tanto se ajusta a los datos; más alto = menos regularización
# - alpha (Naive Bayes): suavizado para palabras que casi no aparecen
# class_weight="balanced" da más peso a las intenciones con menos ejemplos (hay desbalance)
MODELOS = {
    "Regresión logística": (LogisticRegression(max_iter=3000, class_weight="balanced"), {"clf__C": [1, 5, 10, 30]}),
    "SVM lineal": (LinearSVC(class_weight="balanced"), {"clf__C": [0.1, 0.3, 1, 3]}),
    "Naive Bayes (Complement)": (ComplementNB(), {"clf__alpha": [0.01, 0.05, 0.1, 0.3, 1.0]}),
}
# Validación cruzada: 5 pliegues, estratificados y respetando los grupos de variantes
cv = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=SEMILLA)

def metricas(y, p):
    """Calcula exactitud, precisión, recall y F1 (macro = promedio con el mismo peso para cada intención)."""
    return {"accuracy": accuracy_score(y, p), "precision_macro": precision_score(y, p, average="macro", zero_division=0),
            "recall_macro": recall_score(y, p, average="macro", zero_division=0), "f1_macro": f1_score(y, p, average="macro")}

tabla, mejores = [], {}
for nombre, (clf, grid) in MODELOS.items():
    # A-C. Configuración inicial (hiperparámetros por defecto): se entrena y se evalúa en validación
    base = Pipeline([("vec", vectorizador()), ("clf", clf)])     # Pipeline = texto -> TF-IDF -> modelo
    t0 = time.time(); base.fit(Xtr, ytr); t_base = time.time() - t0   # fit = entrenar; medimos el tiempo
    m_ini = metricas(yva, base.predict(Xva))                     # predict = predecir la intención
    # D. Ajuste de hiperparámetros con validación cruzada agrupada (5 pliegues) en el conjunto de entrenamiento
    gs = GridSearchCV(Pipeline([("vec", vectorizador()), ("clf", clf)]), grid, scoring="f1_macro",
                      cv=cv, n_jobs=-1, refit=True)              # n_jobs=-1 usa todos los núcleos del procesador
    t0 = time.time(); gs.fit(Xtr, ytr, groups=train.grupo); t_gs = time.time() - t0
    m_fin = metricas(yva, gs.predict(Xva))                       # el modelo ya ajustado, evaluado en validación
    mejores[nombre] = gs.best_estimator_                         # guardamos la mejor versión de cada modelo
    fila = {"modelo": nombre, "f1_val_inicial": m_ini["f1_macro"], "acc_val_inicial": m_ini["accuracy"],
            "mejores_hiperparametros": gs.best_params_, "f1_cv_media": gs.best_score_,
            "f1_cv_std": float(gs.cv_results_["std_test_score"][gs.best_index_]),
            "acc_val": m_fin["accuracy"], "precision_val": m_fin["precision_macro"],
            "recall_val": m_fin["recall_macro"], "f1_val": m_fin["f1_macro"],
            "seg_entrenamiento": round(t_base, 1), "seg_busqueda": round(t_gs, 1),
            "grid": {k: v for k, v in grid.items()},
            "grid_scores": [round(float(s), 4) for s in gs.cv_results_["mean_test_score"]]}
    tabla.append(fila)
    print(f"{nombre}: F1 val inicial={m_ini['f1_macro']:.4f} -> ajustado={m_fin['f1_macro']:.4f} {gs.best_params_}")

comp = pd.DataFrame(tabla)       # tabla comparativa de los 3 modelos (Tabla de la sección 6.5 del reporte)
print(comp[["modelo", "f1_val_inicial", "f1_cv_media", "f1_cv_std", "acc_val", "f1_val", "seg_entrenamiento"]])
RESULTADOS["modelos"] = tabla
```

#### 7. Selección del modelo final
Elegimos por F1 macro en validación. Si el mejor es la SVM, se calibra para obtener probabilidades
(las necesitamos para el umbral de confianza que pasa el chat a un asesor).

**Celda 10**

```python
ganador = comp.sort_values("f1_val", ascending=False).iloc[0].modelo    # el de mayor F1 en validación
final = mejores[ganador]
if ganador == "SVM lineal":      # la SVM no da probabilidades; CalibratedClassifierCV se las agrega
    final = Pipeline([("vec", final.named_steps["vec"]),
                      ("clf", CalibratedClassifierCV(final.named_steps["clf"], cv=3))])
    final.fit(Xtr, ytr)
print("Modelo final:", ganador)
RESULTADOS["ganador"] = ganador
```

#### 8. Evaluación en el conjunto de prueba
Primera y única vez que el modelo ve el conjunto de prueba. Calculamos las mismas métricas, el AUC
(área bajo la curva ROC), la matriz de confusión y las curvas ROC.

**Celda 11**

```python
p_te = final.predict(Xte)                    # intención predicha para cada frase de prueba
proba = final.predict_proba(Xte)             # probabilidad de cada una de las 33 intenciones
m_te = metricas(yte, p_te)
Yb = label_binarize(yte, classes=final.classes_)     # convierte la respuesta correcta en columnas 0/1
auc_macro = roc_auc_score(Yb, proba, average="macro")   # AUC promedio de las 33 intenciones (uno contra el resto)
auc_micro = roc_auc_score(Yb, proba, average="micro")   # AUC juntando todas las decisiones
print({k: round(v, 4) for k, v in m_te.items()}, "AUC macro", round(auc_macro, 4), "micro", round(auc_micro, 4))
rep = classification_report(yte, p_te, output_dict=True, zero_division=0)   # métricas por intención
peores = sorted([(k, v["f1-score"]) for k, v in rep.items() if k in CLASES], key=lambda x: x[1])[:6]
RESULTADOS["test"] = {**{k: round(v, 4) for k, v in m_te.items()}, "auc_macro": round(auc_macro, 4),
                      "auc_micro": round(auc_micro, 4), "n": int(len(yte)),
                      "peores_f1": [(k, round(v, 3)) for k, v in peores],
                      "f1_propias": round(float(np.mean([rep[i]["f1-score"] for i in PROPIAS])), 4),
                      "f1_fuera_de_alcance": round(float(rep["fuera_de_alcance"]["f1-score"]), 4)}

# Matriz de confusión (agrupada por categoría, porque 33 x 33 no se lee) + curvas ROC
cat_de = datos.groupby("intent").category.first().to_dict()        # intención -> categoría
cat_true, cat_pred = yte.map(cat_de), pd.Series(p_te).map(cat_de)
cats_o = sorted(datos.category.unique())
cm = confusion_matrix(cat_true, cat_pred, labels=cats_o, normalize="true")   # cada fila suma 1 (proporciones)
fig, ax = plt.subplots(1, 2, figsize=(11, 4.6))
im = ax[0].imshow(cm, cmap="Blues", vmin=0, vmax=1)
ax[0].set_xticks(range(len(cats_o))); ax[0].set_xticklabels(cats_o, rotation=90, fontsize=6)
ax[0].set_yticks(range(len(cats_o))); ax[0].set_yticklabels(cats_o, fontsize=6)
for i in range(len(cats_o)):
    for j in range(len(cats_o)):
        if cm[i, j] >= 0.005:
            ax[0].text(j, i, f"{cm[i, j]:.2f}", ha="center", va="center", fontsize=5,
                       color="white" if cm[i, j] > 0.6 else "black")
ax[0].set_xlabel("Predicción"); ax[0].set_ylabel("Real"); ax[0].set_title("a) Matriz de confusión normalizada (por categoría)")
# Curva ROC: tasa de verdaderos positivos contra tasa de falsos positivos al mover el corte de probabilidad
fpr, tpr, _ = roc_curve(Yb.ravel(), proba.ravel())
ax[1].plot(fpr, tpr, color="#2E5E8C", lw=2, label=f"Micro-promedio (AUC = {auc_micro:.4f})")
for intent in dict.fromkeys([peores[0][0], peores[1][0], "planes_precios", "servicios"]):   # algunas intenciones
    k = list(final.classes_).index(intent)
    f, t, _ = roc_curve(Yb[:, k], proba[:, k])
    ax[1].plot(f, t, lw=1, label=f"{intent} (AUC = {roc_auc_score(Yb[:, k], proba[:, k]):.4f})")
ax[1].plot([0, 1], [0, 1], "k--", lw=0.8)        # la diagonal = adivinar al azar
ax[1].set_xlim(-0.01, 0.3); ax[1].set_ylim(0.7, 1.01)
ax[1].set_xlabel("Tasa de falsos positivos"); ax[1].set_ylabel("Tasa de verdaderos positivos")
ax[1].set_title("b) Curvas ROC (uno contra el resto, zoom)"); ax[1].legend(fontsize=6, loc="lower right")
plt.tight_layout(); plt.savefig("figs/evaluacion.png", dpi=200); plt.show()
```

#### 9. Análisis de errores
Revisamos en qué frases se equivocó, qué intenciones confunde más y con cuánta confianza.

**Celda 12**

```python
err = test.assign(pred=p_te, conf=proba.max(axis=1))     # agregamos la predicción y la confianza
err = err[err.intent != err.pred]                        # nos quedamos solo con los errores
pares = err.groupby(["intent", "pred"]).size().sort_values(ascending=False).head(6)   # confusiones más comunes
ejemplos = []
for (real, pred), n in pares.items():
    ej = err[(err.intent == real) & (err.pred == pred)].iloc[0]      # un ejemplo de cada confusión
    ejemplos.append({"real": real, "pred": pred, "n": int(n), "ejemplo": ej.instruction, "conf": round(float(ej.conf), 2)})
print(pd.DataFrame(ejemplos))
RESULTADOS["errores"] = {"total": int(len(err)), "pares": ejemplos,
                         "conf_media_errores": round(float(err.conf.mean()), 3),
                         "conf_media_aciertos": round(float(proba.max(axis=1)[p_te == yte.values].mean()), 3)}
```

#### 10. Validación cruzada del modelo final (5 pliegues agrupados) sobre entrenamiento + validación
Repetimos el entrenamiento 5 veces con particiones distintas para ver si el resultado es estable.

**Celda 13**

```python
trv = pd.concat([train, val])
cvr = cross_validate(mejores[ganador], trv.instruction, trv.intent, groups=trv.grupo, cv=cv,
                     scoring=["accuracy", "f1_macro"], n_jobs=-1)
RESULTADOS["cv_final"] = {"acc_media": round(float(cvr["test_accuracy"].mean()), 4),
                          "acc_std": round(float(cvr["test_accuracy"].std()), 4),     # std = qué tanto varía
                          "f1_media": round(float(cvr["test_f1_macro"].mean()), 4),
                          "f1_std": round(float(cvr["test_f1_macro"].std()), 4),
                          "f1_pliegues": [round(float(x), 4) for x in cvr["test_f1_macro"]]}
print(RESULTADOS["cv_final"])
```

#### 11. Umbral de confianza con mensajes reales tipo chat
El conjunto de validación sintético es demasiado fácil (en la versión 1 nos dio un umbral de 0.20
que en mensajes reales dejaba pasar casi todo). Por eso el umbral se elige con
`data/validacion_chat.csv`: 122 mensajes escritos por el equipo como los manda la gente.

Regla del bot: **pasa el chat a un asesor si la intención es `fuera_de_alcance` o si la confianza
es menor al umbral**. Para elegir el umbral usamos un costo de negocio: una respuesta automática
equivocada cuesta 2 (molesta al cliente y además termina con un asesor) y pasar a un asesor un mensaje
que el bot sí habría contestado bien cuesta 1. Elegimos el umbral con el menor costo; si hay empate,
el más alto (el más prudente).

**Celda 14**

```python
def decidir(modelo, mensajes, umbral):
    """Para cada mensaje: intención predicha, confianza (probabilidad más alta) y si pasa a un asesor."""
    p = modelo.predict_proba(mensajes)
    pred, conf = modelo.classes_[p.argmax(axis=1)], p.max(axis=1)
    asesor = (pred == "fuera_de_alcance") | (conf < umbral)    # "|" significa "o"
    return pred, conf, asesor

def evaluar_chat(modelo, df, umbral):
    """Mide qué tan bien decide el bot con un conjunto de mensajes tipo chat y un umbral dado."""
    pred, conf, asesor = decidir(modelo, df.mensaje, umbral)
    real = df.intent.values
    fuera = real == "fuera_de_alcance"                        # mensajes que no son de InfiniStart
    bien_resp = ~asesor & (pred == real) & ~fuera             # contestó solo y acertó
    bien_asesor = asesor & (fuera | (pred != real))           # pasó a asesor y era lo correcto
    dentro = ~fuera
    return {
        "n": int(len(df)), "n_dentro": int(dentro.sum()), "n_fuera": int(fuera.sum()), "umbral": round(float(umbral), 2),
        "acc_intencion_dentro": round(float((pred[dentro] == real[dentro]).mean()), 4),
        "decisiones_correctas": round(float((bien_resp | bien_asesor).mean()), 4),
        "pct_dentro_respondidos": round(100 * float((~asesor[dentro]).mean()), 1),
        "acc_respondidos": round(float((pred[~asesor] == real[~asesor]).mean()), 4) if (~asesor).any() else None,
        "pct_fuera_a_asesor": round(100 * float(asesor[fuera].mean()), 1),
        "respuestas_incorrectas": int((~asesor & (pred != real)).sum()),
        "asesor_innecesario": int((asesor & (pred == real) & ~fuera).sum()),
        "costo": int(2 * (~asesor & (pred != real)).sum() + (asesor & (pred == real) & ~fuera).sum()),
    }, pred, conf, asesor

val_wa = pd.read_csv("data/validacion_chat.csv")        # 122 mensajes para elegir el umbral
US = np.round(np.arange(0.10, 0.91, 0.05), 2)           # umbrales a probar: 0.10, 0.15, ..., 0.90
curva = [evaluar_chat(final, val_wa, u)[0] for u in US]
menor = min(r["costo"] for r in curva)
UMBRAL = float(max(u for u, r in zip(US, curva) if r["costo"] == menor))  # empate: el más prudente
print("Umbral elegido:", UMBRAL)
RESULTADOS["umbral"] = {"valor": UMBRAL, "validacion": evaluar_chat(final, val_wa, UMBRAL)[0],
                        "curva": [{"u": float(u), "costo": r["costo"], "decisiones": r["decisiones_correctas"],
                                   "acc_respondidos": r["acc_respondidos"], "respondidos": r["pct_dentro_respondidos"],
                                   "fuera_asesor": r["pct_fuera_a_asesor"]} for u, r in zip(US, curva)]}

# Gráfica de cómo cambian los resultados al mover el umbral (Figura del reporte)
fig, ax = plt.subplots(figsize=(6, 3))
ax.plot(US, [r["acc_respondidos"] for r in curva], label="Exactitud de las respuestas automáticas", lw=2)
ax.plot(US, [r["pct_dentro_respondidos"] / 100 for r in curva], label="Mensajes de InfiniStart que responde solo")
ax.plot(US, [r["pct_fuera_a_asesor"] / 100 for r in curva], label="Mensajes fuera de tema que pasa a asesor")
ax.plot(US, [r["costo"] / len(val_wa) for r in curva], "k--", lw=1, label="Costo por mensaje (error = 2, pase innecesario = 1)")
ax.axvline(UMBRAL, color="gray", ls="--", lw=0.8); ax.text(UMBRAL + 0.01, 0.05, f"umbral = {UMBRAL}", fontsize=7)
ax.set_xlabel("Umbral de confianza"); ax.set_ylim(0, 1.02); ax.legend(fontsize=6.5, loc="center left", bbox_to_anchor=(0.0, 0.42))
ax.set_title("Elección del umbral (validación con mensajes tipo chat)")
plt.tight_layout(); plt.savefig("figs/umbral.png", dpi=200); plt.show()
```

##### Prueba final con mensajes nuevos tipo chat
`data/prueba_chat.csv` tiene 105 mensajes que el modelo nunca vio y que no usamos para
ajustar nada. Es la medida más honesta de cómo funcionaría con clientes reales.

**Celda 15**

```python
prueba_wa = pd.read_csv("data/prueba_chat.csv")
r_prueba, pred_w, conf_w, asesor_w = evaluar_chat(final, prueba_wa, UMBRAL)
pw = prueba_wa.assign(pred=pred_w, conf=conf_w.round(2), asesor=asesor_w)
dentro_h = pw.intent.isin(PROPIAS)                      # solo las 13 intenciones de InfiniStart
r_prueba["acc_propias"] = round(float((pw[dentro_h].pred == pw[dentro_h].intent).mean()), 4)
r_prueba["fallos"] = pw[(pw.pred != pw.intent)][["mensaje", "intent", "pred", "conf", "asesor"]].values.tolist()
RESULTADOS["chat"] = r_prueba
print({k: v for k, v in r_prueba.items() if k != "fallos"})
print(pd.DataFrame(r_prueba["fallos"], columns=["mensaje", "real", "pred", "conf", "asesor"]).to_string())
```

##### Comparación con la versión 1
La versión 1 no tenía la clase `fuera_de_alcance`, ni el aumento de productos, ni las frases
tipo chat extra, y elegía el umbral con el conjunto sintético (al menos 97 % de aciertos).
La reentrenamos con el mismo modelo y la medimos en la misma prueba tipo chat.

**Celda 16**

```python
v1 = Pipeline([("vec", vectorizador()), ("clf", LogisticRegression(max_iter=3000, class_weight="balanced", C=5))])
tr1, va1 = train[~train.nueva_v2], val[~val.nueva_v2]  # sin aumento, sin frases nuevas ni fuera_de_alcance
v1.fit(tr1.instruction, tr1.intent)
pv1 = v1.predict_proba(va1.instruction); c1 = pv1.max(axis=1); ok1 = v1.classes_[pv1.argmax(axis=1)] == va1.intent.values
UMBRAL_V1 = 0.5
for u in np.arange(0.20, 0.91, 0.05):          # el umbral más bajo con al menos 97 % de aciertos (regla de la v1)
    if ok1[c1 >= u].mean() >= 0.97:
        UMBRAL_V1 = round(float(u), 2); break
r_v1 = evaluar_chat(v1, prueba_wa, UMBRAL_V1)[0]
RESULTADOS["v1_validacion"] = evaluar_chat(v1, val_wa, UMBRAL_V1)[0]  # lo que vimos al probar la versión 1
pv = v1.predict(val_wa.mensaje)
RESULTADOS["v1_validacion"]["fallos"] = val_wa.assign(pred=pv)[pv != val_wa.intent.values].values.tolist()
RESULTADOS["comparacion_v1"] = {"v1": r_v1, "v2": {k: v for k, v in r_prueba.items() if k != "fallos"}}
RESULTADOS["comparacion_v1"]["v1"]["filas_entrenamiento"] = int(len(tr1))
RESULTADOS["comparacion_v1"]["v2"]["filas_entrenamiento"] = int(len(train))
print(pd.DataFrame(RESULTADOS["comparacion_v1"]).T)
```

#### 12. Sistema de respuestas
El modelo detecta la intención y el bot responde con una plantilla revisada por el equipo
(planes, precios, servicios, ayuda de la app). Si la confianza es baja, pasa el chat a un asesor.

**Celda 17**

```python
from respuestas import responder, PLANTILLAS
faltan = [c for c in CLASES if c not in PLANTILLAS]
assert not faltan, f"Faltan plantillas para: {faltan}"     # revisa que cada intención tenga su respuesta
# Guardamos el modelo y su umbral en un archivo para usarlo en la demo (app.py) sin volver a entrenar
joblib.dump({"modelo": final, "umbral": UMBRAL}, "modelo/modelo_intenciones.joblib", compress=3)
demo = ["hola buenas tardes", "cuanto cuesta la app?", "que trae el plan gratis", "cual me conviene, estandar o pro?",
        "hacen apps para empresas?", "olvide mi contraseña", "venden tamales?"]
RESULTADOS["demo"] = []
for msg in demo:                                   # probamos el bot completo con algunos mensajes
    r = responder(msg, final, UMBRAL)
    RESULTADOS["demo"].append({"mensaje": msg, **r})
    print(f"> {msg}\n  [{r['intencion']} {r['confianza']:.2f}] {r['respuesta']}\n")

with open("resultados.json", "w", encoding="utf-8") as f:    # todas las métricas para el reporte
    json.dump(RESULTADOS, f, ensure_ascii=False, indent=1, default=str)
print("Listo. Resultados guardados en resultados.json")
```

---

## Anexo B. Código completo de RoBERTuito (`comparacion_transformer.ipynb`)

Necesita GPU T4 y que el método clásico ya esté en el repositorio (`data/division.csv`, `resultados.json` y `modelo/`).

### Asistente de InfiniStart: método clásico vs. transformador (RoBERTuito)

Este notebook compara el modelo clásico del proyecto (TF-IDF + regresión logística, en
`proyecto_chatbot.ipynb`) con un **transformador**: RoBERTuito, un modelo tipo RoBERTa preentrenado con
unos 500 millones de tuits en español (Pérez et al., 2022), ajustado (*fine-tuning*) para clasificar las
mismas 33 intenciones. Lo elegimos porque aprendió de texto informal (sin acentos, con abreviaturas y
emojis), que se parece más a los mensajes de WhatsApp que el texto formal.

**¿Qué es un transformador?** Una red neuronal profunda (RoBERTuito tiene 12 capas y unos 110 millones de
parámetros) que usa *atención*: cada palabra "mira" a las demás para entender el contexto. RoBERTuito ya
aprendió español con tuits sin etiquetar (preentrenamiento autosupervisado, hecho por sus autores);
nosotros solo lo **ajustamos** con nuestras frases etiquetadas (aprendizaje supervisado).

Para que la comparación sea justa usamos **exactamente los mismos datos**: la división
entrenamiento/validación/prueba que guarda el notebook principal (`data/division.csv`), los mismos
122 mensajes de validación tipo chat para elegir el umbral y los mismos 105 de prueba.

**Antes de correrlo:** en Colab, *Entorno de ejecución → Cambiar tipo de entorno → GPU T4 → Guardar*.
Con GPU tarda unos 10 a 15 minutos; sin GPU puede tardar horas.

**Celda 1**

```python
# --- Preparación: descargar el proyecto, instalar librerías y elegir dónde se entrena ---
import os, sys, json, time, copy, random, subprocess

# Si el notebook se abre en Colab, primero descargamos el repositorio (datos, modelo clásico y módulos)
REPO = "https://github.com/DaveSV100/chatbot-infinistart.git"
if not os.path.exists("data/division.csv"):
    os.system(f"git clone -q {REPO} chatbot-infinistart")
    os.chdir("chatbot-infinistart")
sys.path.insert(0, os.getcwd())

try:
    import transformers  # noqa: F401   (librería de Hugging Face para usar modelos como RoBERTuito)
except ImportError:  # en Colab ya viene instalado; en otra computadora se instala aquí
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "transformers", "torch"], check=True)
try:
    import emoji  # noqa: F401  (lo usa el preprocesamiento de RoBERTuito para convertir emojis en texto)
except ImportError:
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "emoji"], check=True)

import numpy as np
import pandas as pd
import torch                                   # PyTorch: la librería que entrena redes neuronales
import matplotlib.pyplot as plt
from torch.utils.data import DataLoader        # reparte los datos en lotes (grupos de 32 frases)
from transformers import AutoTokenizer, AutoModelForSequenceClassification, get_linear_schedule_with_warmup
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, roc_auc_score
from sklearn.utils.class_weight import compute_class_weight
from data.frases_equipo import PROPIAS
from modelo_robertuito import preprocesar, RobertuitoClasificador   # nuestro módulo (limpieza + uso del modelo)

SEMILLA = 42      # para que los resultados se puedan repetir
random.seed(SEMILLA); np.random.seed(SEMILLA); torch.manual_seed(SEMILLA)

# MODO_PRUEBA=1 sirve solo para revisar que el código corre sin descargar RoBERTuito (modelo pequeño al azar)
MODO_PRUEBA = os.environ.get("MODO_PRUEBA") == "1"
MODELO_BASE = "pysentimiento/robertuito-base-uncased"   # versión sin mayúsculas (los chats casi no las usan)

# Elegimos el procesador: GPU de NVIDIA (cuda, en Colab), GPU de Mac (mps) o el procesador normal (cpu)
if torch.cuda.is_available():
    DEVICE = "cuda"
elif torch.backends.mps.is_available():   # Mac con chip M1/M2/M3
    DEVICE = "mps"
else:
    DEVICE = "cpu"
print("Dispositivo:", DEVICE, "| modo prueba:", MODO_PRUEBA)
if DEVICE == "cpu" and not MODO_PRUEBA:
    print("AVISO: sin GPU el entrenamiento es muy lento. En Colab activa la GPU T4.")
```

#### 1. Datos (los mismos del modelo clásico)

**Celda 2**

```python
div = pd.read_csv("data/division.csv")                  # frases con su conjunto: train, val o test
val_chat = pd.read_csv("data/validacion_chat.csv")      # 122 mensajes tipo chat (para el umbral)
prueba_chat = pd.read_csv("data/prueba_chat.csv")       # 105 mensajes tipo chat (prueba final)
if MODO_PRUEBA:  # submuestra para que la prueba rápida tarde segundos
    div = div.groupby(["split", "intent"]).head(25)

# La red neuronal trabaja con números: cada intención recibe un número del 0 al 32
CLASES = sorted(div.intent.unique())
id2label = dict(enumerate(CLASES))                      # 0 -> "agradecimiento_despedida", ...
label2id = {c: i for i, c in id2label.items()}          # "agradecimiento_despedida" -> 0, ...
train, val, test = (div[div.split == s].reset_index(drop=True) for s in ["train", "val", "test"])
print({s: len(d) for s, d in [("train", train), ("val", val), ("test", test)]}, "| intenciones:", len(CLASES))
```

#### 2. Preprocesamiento, tokenizador y modelo
Primero cada mensaje pasa por el mismo preprocesamiento que RoBERTuito usó al preentrenarse: minúsculas,
"holaaaaa" → "holaaa", "jajajaja" → "jaja", emojis a texto (👍 → "emoji pulgar hacia arriba emoji"),
ligas → "url" y usuarios → "@usuario". Luego el **tokenizador** divide el texto en sub-palabras
("suscrpcion" → "_sus", "cr", "p", "cion"), por eso entiende palabras nuevas o con errores, y el modelo
genera una representación que depende del contexto de cada palabra. Encima se agrega una capa de
clasificación (feedforward) con 33 salidas, una por intención.

**Celda 3**

```python
if MODO_PRUEBA:
    # Solo para probar el código: un tokenizador y un modelo diminutos, creados aquí mismo y sin entrenar
    from tokenizers import Tokenizer, models, normalizers, pre_tokenizers, trainers
    from transformers import RobertaConfig, RobertaForSequenceClassification, PreTrainedTokenizerFast
    tk = Tokenizer(models.WordPiece(unk_token="[UNK]"))
    tk.normalizer = normalizers.BertNormalizer(lowercase=True)
    tk.pre_tokenizer = pre_tokenizers.BertPreTokenizer()
    tk.train_from_iterator(div.instruction.tolist(), trainers.WordPieceTrainer(
        vocab_size=2000, special_tokens=["[PAD]", "[UNK]", "[CLS]", "[SEP]", "[MASK]"]))
    from tokenizers.processors import TemplateProcessing
    tk.post_processor = TemplateProcessing(single="[CLS] $A [SEP]",
                                           special_tokens=[("[CLS]", tk.token_to_id("[CLS]")), ("[SEP]", tk.token_to_id("[SEP]"))])
    tokenizer = PreTrainedTokenizerFast(tokenizer_object=tk, pad_token="[PAD]", unk_token="[UNK]",
                                        cls_token="[CLS]", sep_token="[SEP]", mask_token="[MASK]")
    config = RobertaConfig(vocab_size=tokenizer.vocab_size, hidden_size=64, num_hidden_layers=2, num_attention_heads=2,
                           intermediate_size=128, max_position_embeddings=130, type_vocab_size=1,
                           pad_token_id=tokenizer.pad_token_id, num_labels=len(CLASES),
                           id2label=id2label, label2id=label2id)
    model = RobertaForSequenceClassification(config)
else:
    # El de verdad: se descarga RoBERTuito de Hugging Face (unos 435 MB) y se le agrega la capa de 33 salidas.
    # Saldrá un aviso de que algunos pesos son "newly initialized": es esa capa nueva, que vamos a entrenar.
    tokenizer = AutoTokenizer.from_pretrained(MODELO_BASE)
    model = AutoModelForSequenceClassification.from_pretrained(
        MODELO_BASE, num_labels=len(CLASES), id2label=id2label, label2id=label2id)
model.to(DEVICE)                                        # pasamos el modelo a la GPU
n_param = sum(p.numel() for p in model.parameters())    # cuántos números (pesos) tiene la red
print(f"Parámetros: {n_param/1e6:.1f} millones | tamaño aproximado: {n_param*4/1e6:.0f} MB")
```

#### 3. Ajuste fino (fine-tuning)
* **Arquitectura:** RoBERTuito (12 bloques de atención) + capa de clasificación de 33 salidas.
* **Función de pérdida:** entropía cruzada con pesos por clase (como `class_weight="balanced"` del modelo
  clásico): mide qué tan lejos está la predicción de la intención correcta.
* **Optimizador:** AdamW con tasa de aprendizaje 3e-5 y calentamiento del 10 % (empieza despacio).
* **Hiperparámetros:** máximo 64 sub-palabras por mensaje, lotes de 32 frases, 3 épocas
  (una época = el modelo ve todas las frases de entrenamiento una vez).
* **Control de sobreajuste:** después de cada época medimos el F1 macro en validación y nos quedamos
  con la mejor época, no necesariamente con la última.

**Celda 4**

```python
MAX_LEN, LOTE, LR, EPOCAS = 64, 32, 3e-5, (1 if MODO_PRUEBA else 3)

def lotes(df, barajar):
    """Prepara los datos de entrenamiento en lotes de 32 frases ya convertidas a números."""
    textos, etiquetas = [preprocesar(t) for t in df.instruction], [label2id[i] for i in df.intent]
    datos = list(zip(textos, etiquetas))
    def juntar(b):
        # el tokenizador convierte cada frase en una lista de números (ids de sub-palabras);
        # padding rellena las frases cortas para que todas midan lo mismo dentro del lote
        enc = tokenizer([t for t, _ in b], padding=True, truncation=True, max_length=MAX_LEN, return_tensors="pt")
        enc.pop("token_type_ids", None)  # RoBERTa no usa tipos de segmento
        enc["labels"] = torch.tensor([e for _, e in b])        # la intención correcta de cada frase
        return enc
    return DataLoader(datos, batch_size=LOTE, shuffle=barajar, collate_fn=juntar)   # shuffle = revolver

@torch.no_grad()   # al predecir no se aprende nada, así que no hace falta calcular gradientes (más rápido)
def probabilidades(textos, lote=128):
    """Devuelve, para cada texto, la probabilidad de cada una de las 33 intenciones."""
    model.eval()                                       # modo evaluación (apaga el dropout)
    salida = []
    textos = [preprocesar(t) for t in textos]
    for i in range(0, len(textos), lote):
        enc = tokenizer(textos[i:i + lote], padding=True, truncation=True, max_length=MAX_LEN,
                        return_tensors="pt")
        enc.pop("token_type_ids", None)
        enc = enc.to(DEVICE)
        # logits = puntajes crudos; softmax los convierte en probabilidades que suman 1
        salida.append(torch.softmax(model(**enc).logits, dim=-1).cpu().numpy())
    return np.vstack(salida)

# Pesos por clase: las intenciones con menos ejemplos pesan más en la pérdida
pesos = compute_class_weight("balanced", classes=np.arange(len(CLASES)), y=train.intent.map(label2id))
perdida = torch.nn.CrossEntropyLoss(weight=torch.tensor(pesos, dtype=torch.float).to(DEVICE))
dl_train = lotes(train, True)
optim = torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=0.01)    # el optimizador ajusta los pesos
pasos = len(dl_train) * EPOCAS
sched = get_linear_schedule_with_warmup(optim, int(0.1 * pasos), pasos)    # sube y luego baja la tasa de aprendizaje

historial, mejor_f1, mejor_estado = [], -1, None
t0 = time.time()
for epoca in range(1, EPOCAS + 1):
    model.train()                                      # modo entrenamiento
    total = 0.0
    for enc in dl_train:                               # para cada lote de 32 frases...
        enc = {k: v.to(DEVICE) for k, v in enc.items()}
        etiquetas = enc.pop("labels")
        loss = perdida(model(**enc).logits, etiquetas)  # 1) predice y mide el error (pérdida)
        loss.backward()                                 # 2) calcula cómo corregir cada peso (gradientes)
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)   # evita correcciones demasiado grandes
        optim.step(); sched.step(); optim.zero_grad()   # 3) corrige los pesos y limpia para el siguiente lote
        total += loss.item()
    # Al final de cada época: F1 macro en validación para saber si va mejorando o si se sobreajusta
    p_val = probabilidades(val.instruction.tolist())
    f1_val = precision_recall_fscore_support(val.intent, [id2label[i] for i in p_val.argmax(1)],
                                             average="macro", zero_division=0)[2]
    historial.append({"epoca": epoca, "perdida": round(total / len(dl_train), 4), "f1_val": round(float(f1_val), 4)})
    print(historial[-1])
    if f1_val > mejor_f1:                              # guardamos una copia de la mejor época
        mejor_f1, mejor_estado = f1_val, copy.deepcopy({k: v.cpu() for k, v in model.state_dict().items()})
seg_entrenamiento = round(time.time() - t0, 1)
model.load_state_dict(mejor_estado)                   # nos quedamos con la mejor época
print(f"Entrenamiento: {seg_entrenamiento} s | mejor F1 en validación: {mejor_f1:.4f}")

# Métricas de la mejor época en validación (para la tabla comparativa de los 4 modelos)
pred_val = [id2label[i] for i in probabilidades(val.instruction.tolist()).argmax(1)]
pv, rv, fv, _ = precision_recall_fscore_support(val.intent, pred_val, average="macro", zero_division=0)
res_val = {"accuracy": round(accuracy_score(val.intent, pred_val), 4), "precision_macro": round(pv, 4),
           "recall_macro": round(rv, 4), "f1_macro": round(fv, 4),
           "mejor_epoca": max(historial, key=lambda h: h["f1_val"])["epoca"]}
print("Validación (mejor época):", res_val)
```

#### 4. Evaluación en el conjunto de prueba (mismas métricas que el modelo clásico)

**Celda 5**

```python
p_test = probabilidades(test.instruction.tolist())
pred = [id2label[i] for i in p_test.argmax(1)]                    # la intención más probable
prec, rec, f1, _ = precision_recall_fscore_support(test.intent, pred, average="macro", zero_division=0)
y_bin = pd.get_dummies(pd.Categorical(test.intent, categories=CLASES)).values   # respuesta correcta en columnas 0/1
presentes = y_bin.sum(0) > 0
f1_clase = precision_recall_fscore_support(test.intent, pred, labels=CLASES, zero_division=0)[2]
res_test = {
    "accuracy": round(accuracy_score(test.intent, pred), 4), "precision_macro": round(prec, 4),
    "recall_macro": round(rec, 4), "f1_macro": round(f1, 4),
    "auc_macro": round(roc_auc_score(y_bin[:, presentes], p_test[:, presentes], average="macro"), 4),
    "auc_micro": round(roc_auc_score(y_bin[:, presentes], p_test[:, presentes], average="micro"), 4),
    "f1_propias": round(float(np.mean([f for c, f in zip(CLASES, f1_clase) if c in PROPIAS])), 4),
    "f1_fuera_de_alcance": round(float(dict(zip(CLASES, f1_clase)).get("fuera_de_alcance", 0)), 4),
}
# Las confusiones más comunes de RoBERTuito (para el análisis de errores del reporte)
errores = pd.DataFrame({"real": test.intent, "pred": pred, "frase": test.instruction})
errores = errores[errores.real != errores.pred]
res_test["errores_total"] = int(len(errores))
res_test["pares_error"] = [[r, p_, int(n), errores[(errores.real == r) & (errores.pred == p_)].frase.iloc[0]]
                           for (r, p_), n in errores.groupby(["real", "pred"]).size().sort_values(ascending=False).head(6).items()]
print(res_test)

# Matriz de confusión por categoría y curva ROC de RoBERTuito (mismo formato que la Figura del modelo clásico)
from sklearn.metrics import confusion_matrix, roc_curve
cat_de = div.groupby("intent").category.first().to_dict()          # intención -> categoría
cats_o = sorted(div.category.unique())
cm = confusion_matrix(test.intent.map(cat_de), pd.Series(pred).map(cat_de), labels=cats_o, normalize="true")
fig, ax = plt.subplots(1, 2, figsize=(11, 4.6))
ax[0].imshow(cm, cmap="Blues", vmin=0, vmax=1)
ax[0].set_xticks(range(len(cats_o))); ax[0].set_xticklabels(cats_o, rotation=90, fontsize=6)
ax[0].set_yticks(range(len(cats_o))); ax[0].set_yticklabels(cats_o, fontsize=6)
for i in range(len(cats_o)):
    for j in range(len(cats_o)):
        if cm[i, j] >= 0.005:
            ax[0].text(j, i, f"{cm[i, j]:.2f}", ha="center", va="center", fontsize=5,
                       color="white" if cm[i, j] > 0.6 else "black")
ax[0].set_xlabel("Predicción"); ax[0].set_ylabel("Real"); ax[0].set_title("a) RoBERTuito: matriz de confusión (por categoría)")
fpr, tpr, _ = roc_curve(y_bin[:, presentes].ravel(), p_test[:, presentes].ravel())
ax[1].plot(fpr, tpr, color="#B3261E", lw=2, label=f"Micro-promedio (AUC = {res_test['auc_micro']:.4f})")
ax[1].plot([0, 1], [0, 1], "k--", lw=0.8)
ax[1].set_xlabel("Tasa de falsos positivos"); ax[1].set_ylabel("Tasa de verdaderos positivos")
ax[1].set_title("b) RoBERTuito: curva ROC"); ax[1].legend(fontsize=7, loc="lower right")
os.makedirs("figs", exist_ok=True)
plt.tight_layout(); plt.savefig("figs/evaluacion_robertuito.png", dpi=200); plt.show()
```

#### 5. Umbral y prueba con mensajes tipo chat
Misma regla que el modelo clásico: el chat pasa a un asesor si la intención es `fuera_de_alcance` o
si la confianza es menor al umbral. El umbral se elige con los 122 mensajes de validación usando el
mismo costo (respuesta equivocada = 2, pase innecesario = 1).

**Celda 6**

```python
def evaluar_chat(probs, df, umbral):
    """Mide cómo decide el bot con mensajes tipo chat para un umbral dado (igual que en el modelo clásico)."""
    pred = np.array([id2label[i] for i in probs.argmax(1)]); conf = probs.max(1)
    real = df.intent.values; fuera = real == "fuera_de_alcance"; dentro = ~fuera
    asesor = (pred == "fuera_de_alcance") | (conf < umbral)
    return {
        "umbral": round(float(umbral), 2),
        "acc_intencion_dentro": round(float((pred[dentro] == real[dentro]).mean()), 4),
        "pct_dentro_respondidos": round(100 * float((~asesor[dentro]).mean()), 1),
        "acc_respondidos": round(float((pred[~asesor] == real[~asesor]).mean()), 4) if (~asesor).any() else None,
        "pct_fuera_a_asesor": round(100 * float(asesor[fuera].mean()), 1),
        "respuestas_incorrectas": int((~asesor & (pred != real)).sum()),
        "costo": int(2 * (~asesor & (pred != real)).sum() + (asesor & (pred == real) & dentro).sum()),
    }

p_valchat = probabilidades(val_chat.mensaje.tolist())
US = np.round(np.arange(0.10, 0.91, 0.05), 2)            # umbrales a probar
curva = [evaluar_chat(p_valchat, val_chat, u) for u in US]
menor = min(r["costo"] for r in curva)
UMBRAL = float(max(u for u, r in zip(US, curva) if r["costo"] == menor))   # menor costo; empate = el más prudente
p_prueba = probabilidades(prueba_chat.mensaje.tolist())
res_chat = evaluar_chat(p_prueba, prueba_chat, UMBRAL)
# Mensajes de la prueba tipo chat en los que RoBERTuito se equivocó de intención (para el análisis de errores)
pred_chat = np.array([id2label[i] for i in p_prueba.argmax(1)])
conf_chat = p_prueba.max(1)
asesor_chat = (pred_chat == "fuera_de_alcance") | (conf_chat < UMBRAL)
res_chat["fallos"] = [[m, r, p, round(float(c), 2), bool(a)] for m, r, p, c, a in
                      zip(prueba_chat.mensaje, prueba_chat.intent, pred_chat, conf_chat, asesor_chat) if p != r]
print("Umbral:", UMBRAL, "|", {k: v for k, v in res_chat.items() if k != "fallos"})
print(pd.DataFrame(res_chat["fallos"], columns=["mensaje", "real", "pred", "conf", "asesor"]).to_string())
```

#### 6. Tamaño y velocidad para usarlo en línea (en CPU, como en un servidor sin GPU)

**Celda 7**

```python
DISPOSITIVO_ENTRENO = DEVICE
model.to("cpu"); DEVICE = "cpu"                # simulamos un servidor normal, sin GPU
muestra = prueba_chat.mensaje.tolist()
t0 = time.time()
for m in muestra:                              # contestamos los 105 mensajes uno por uno
    probabilidades([m])
ms_rob = 1000 * (time.time() - t0) / len(muestra)     # milisegundos por mensaje

import joblib
clasico = joblib.load("modelo/modelo_intenciones.joblib")["modelo"]   # el modelo clásico ya entrenado
t0 = time.time()
for m in muestra:
    clasico.predict_proba([m])
ms_clasico = 1000 * (time.time() - t0) / len(muestra)
mb_clasico = os.path.getsize("modelo/modelo_intenciones.joblib") / 1e6
print(f"RoBERTuito: {ms_rob:.1f} ms por mensaje, ~{n_param*4/1e6:.0f} MB | Clásico: {ms_clasico:.1f} ms, {mb_clasico:.1f} MB")
```

#### 7. Comparación final: clásico vs. transformador
Tabla con todas las métricas lado a lado, gráfica de barras y curva de entrenamiento por época.
Todo se guarda en `resultados_transformer.json` y `figs/comparacion_transformer.png`.

**Celda 8**

```python
base = json.load(open("resultados.json", encoding="utf-8"))    # resultados del modelo clásico
filas = [
    ("Exactitud (prueba)", base["test"]["accuracy"], res_test["accuracy"]),
    ("F1 macro (prueba)", base["test"]["f1_macro"], res_test["f1_macro"]),
    ("AUC macro (prueba)", base["test"]["auc_macro"], res_test["auc_macro"]),
    ("F1 intenciones de InfiniStart", base["test"].get("f1_propias"), res_test["f1_propias"]),
    ("F1 fuera_de_alcance", base["test"]["f1_fuera_de_alcance"], res_test["f1_fuera_de_alcance"]),
    ("Chat: intención correcta", base["chat"]["acc_intencion_dentro"], res_chat["acc_intencion_dentro"]),
    ("Chat: % que contesta solo", base["chat"]["pct_dentro_respondidos"], res_chat["pct_dentro_respondidos"]),
    ("Chat: respuestas automáticas correctas", base["chat"]["acc_respondidos"], res_chat["acc_respondidos"]),
    ("Chat: % fuera de tema a una persona", base["chat"]["pct_fuera_a_asesor"], res_chat["pct_fuera_a_asesor"]),
    ("Chat: respuestas equivocadas", base["chat"]["respuestas_incorrectas"], res_chat["respuestas_incorrectas"]),
    ("Tamaño del modelo (MB)", round(mb_clasico, 1), round(n_param * 4 / 1e6)),
    ("Milisegundos por mensaje (CPU)", round(ms_clasico, 1), round(ms_rob, 1)),
    ("Tiempo de entrenamiento (s)", base["modelos"][0]["seg_entrenamiento"], seg_entrenamiento),
]
tabla = pd.DataFrame(filas, columns=["Métrica", "Clásico (TF-IDF + RL)", "Transformador (RoBERTuito)"])
print(tabla.to_string(index=False))

fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
# a) barras: las métricas principales de los dos métodos
nombres = ["Exactitud", "F1 macro", "Chat:\nintención", "Chat: respuestas\ncorrectas"]
v1 = [base["test"]["accuracy"], base["test"]["f1_macro"], base["chat"]["acc_intencion_dentro"], base["chat"]["acc_respondidos"]]
v2 = [res_test["accuracy"], res_test["f1_macro"], res_chat["acc_intencion_dentro"], res_chat["acc_respondidos"] or 0]
x = np.arange(len(nombres))
ax[0].bar(x - 0.2, v1, 0.4, label="Clásico (TF-IDF + RL)", color="#2E5E8C")
ax[0].bar(x + 0.2, v2, 0.4, label="Transformador (RoBERTuito)", color="#B3261E")
for xi, (a, b_) in enumerate(zip(v1, v2)):           # escribimos el valor arriba de cada barra
    ax[0].text(xi - 0.2, a + 0.01, f"{a:.2f}", ha="center", fontsize=7)
    ax[0].text(xi + 0.2, b_ + 0.01, f"{b_:.2f}", ha="center", fontsize=7)
ax[0].set_xticks(x); ax[0].set_xticklabels(nombres, fontsize=8); ax[0].set_ylim(0, 1.1)
ax[0].legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2)   # leyenda abajo
ax[0].set_title("a) Método clásico vs. transformador")
# b) curva de entrenamiento de RoBERTuito: pérdida y F1 en validación por época
ep = [h["epoca"] for h in historial]
ax[1].plot(ep, [h["perdida"] for h in historial], "o-", color="#5F6B76", label="Pérdida en entrenamiento")
ax2 = ax[1].twinx()
ax2.plot(ep, [h["f1_val"] for h in historial], "s-", color="#B3261E", label="F1 macro en validación")
ax[1].set_xlabel("Época"); ax[1].set_ylabel("Pérdida"); ax2.set_ylabel("F1 macro"); ax[1].set_xticks(ep)
ax[1].set_title("b) Entrenamiento de RoBERTuito por época")
l1, n1 = ax[1].get_legend_handles_labels(); l2, n2 = ax2.get_legend_handles_labels()
ax[1].legend(l1 + l2, n1 + n2, fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.22), ncol=2)
plt.tight_layout(); os.makedirs("figs", exist_ok=True); plt.savefig("figs/comparacion_transformer.png", dpi=200); plt.show()

json.dump({"modelo_base": "prueba" if MODO_PRUEBA else MODELO_BASE, "dispositivo_entrenamiento": DISPOSITIVO_ENTRENO,
           "config": {"max_len": MAX_LEN, "lote": LOTE, "lr": LR, "epocas": EPOCAS},
           "historial": historial, "seg_entrenamiento": seg_entrenamiento, "parametros_millones": round(n_param / 1e6, 1),
           "validacion": res_val, "test": res_test, "chat": res_chat, "ms_por_mensaje": round(ms_rob, 1), "ms_clasico": round(ms_clasico, 1),
           "tabla": filas},
          open("resultados_transformer.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("Guardado en resultados_transformer.json")
```

#### 8. Probar los dos modelos con tus propios mensajes
Escribe cualquier mensaje y compara qué entiende cada modelo y qué contestaría el bot.
Ejemplo: en una celda nueva escribe `probar_ambos("cuanto cuesta el plan pro?")`.

**Celda 9**

```python
from respuestas import responder

rob = RobertuitoClasificador(model, tokenizer, umbral=UMBRAL)    # RoBERTuito listo para usarse como el clásico
umbral_clasico = joblib.load("modelo/modelo_intenciones.joblib")["umbral"]

def probar_ambos(mensaje):
    """Muestra la intención, la confianza y si pasa a asesor, según cada modelo."""
    c = responder(mensaje, clasico, umbral_clasico)
    b = responder(mensaje, rob, rob.umbral)
    return pd.DataFrame([
        {"modelo": "Clásico", "intención": c["intencion"], "confianza": round(c["confianza"], 2), "pasa a asesor": c["a_asesor"]},
        {"modelo": "RoBERTuito", "intención": b["intencion"], "confianza": round(b["confianza"], 2), "pasa a asesor": b["a_asesor"]},
    ])

for m in ["cuanto cuesta el plan pro?", "q trae el plan gratis", "como agrego un producto",
          "hacen apps para empresas?", "venden tamales?"]:
    print(m); print(probar_ambos(m).to_string(index=False)); print()
```

#### 9. Guardar RoBERTuito y subirlo a Hugging Face (opcional, para la demo permanente)
RoBERTuito pesa unos 435 MB, demasiado para GitHub, así que se guarda en Hugging Face (gratis).
1. Crea una cuenta en huggingface.co y un token: *Settings → Access Tokens → Create new token* (tipo **Write**).
2. Cambia `SUBIR_A_HUGGINGFACE` a `True`, revisa `USUARIO_HF` y corre la celda; te pedirá pegar el token.

**Celda 10**

```python
rob.guardar("modelo_robertuito")          # copia local (en Colab se puede descargar desde el panel de archivos)
print("Guardado en la carpeta modelo_robertuito/")

SUBIR_A_HUGGINGFACE = False          # cámbialo a True para subirlo
USUARIO_HF = "DaveSV100"             # cámbialo si tu usuario de Hugging Face es otro
REPO_HF = f"{USUARIO_HF}/robertuito-infinistart"

if SUBIR_A_HUGGINGFACE and not MODO_PRUEBA:
    from huggingface_hub import login, upload_folder, create_repo
    login()                                           # pega aquí tu token de tipo Write
    create_repo(REPO_HF, exist_ok=True)
    upload_folder(folder_path="modelo_robertuito", repo_id=REPO_HF)
    print(f"Listo: https://huggingface.co/{REPO_HF}")
```

#### 10. Demo temporal con liga pública (los dos modelos lado a lado)
Abre una página con una caja de texto: escribes un mensaje y ves la respuesta del método clásico y la
de RoBERTuito. La liga `https://....gradio.live` funciona mientras este notebook siga abierto (máximo unos
días). Para una liga permanente usa el Space de Hugging Face (ver la guía del repositorio).

**Celda 11**

```python
def comparar_respuestas(mensaje):
    """Devuelve el texto que contestaría el bot con cada modelo."""
    salidas = []
    for nombre, modelo_x, umbral_x in [("Clásico", clasico, umbral_clasico), ("RoBERTuito", rob, rob.umbral)]:
        r = responder(mensaje, modelo_x, umbral_x)
        destino = " · pasa a un asesor" if r["a_asesor"] else ""
        salidas.append(f"{r['respuesta']}\n\n({nombre}: {r['intencion']} · confianza {r['confianza']:.2f}{destino})")
    return salidas

if not MODO_PRUEBA:
    try:
        import gradio as gr                     # librería para hacer páginas web sencillas
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "gradio"], check=True)
        import gradio as gr
    with gr.Blocks(title="InfiniStart: clásico vs. RoBERTuito") as demo:
        gr.Markdown("## Asistente de InfiniStart: método clásico vs. transformador (RoBERTuito)")
        entrada = gr.Textbox(label="Escribe un mensaje como cliente")
        with gr.Row():
            sal_c = gr.Textbox(label="Método clásico (TF-IDF + regresión logística)", lines=6)
            sal_b = gr.Textbox(label="Transformador (RoBERTuito)", lines=6)
        gr.Button("Enviar").click(comparar_respuestas, entrada, [sal_c, sal_b])
        entrada.submit(comparar_respuestas, entrada, [sal_c, sal_b])
    demo.launch(share=True)                     # share=True crea la liga pública temporal
else:
    print(comparar_respuestas("cuanto cuesta el plan pro?"))
```

---

## Anexo C. Módulos del proyecto

Estos archivos ya están en el repositorio; los notebooks los importan. Se incluyen para que el código quede completo.

### `respuestas.py`

Plantillas de respuesta (planes, precios, servicios) y la regla para pasar el chat a un asesor.

```python
"""Sistema de respuestas del asistente de InfiniStart.

El modelo detecta la intención del mensaje y aquí se elige la respuesta. Todas las respuestas son
plantillas revisadas por el equipo: el bot nunca inventa precios ni condiciones. Si el mensaje no es
de InfiniStart o el modelo no está seguro, el chat pasa a una persona.
"""

SITIO = "infinistart.com"

PLANES = (
    "Tenemos 3 planes mensuales:\n"
    "• Gratis ($0): 1 negocio, hasta 10 productos, 1 usuario, catálogo con botón de WhatsApp y ventas, crédito y cobranza.\n"
    "• Estándar ($299/mes): 1 negocio, hasta 100 productos, 2 usuarios con roles, pagos en línea con tarjeta, OXXO y "
    "meses sin intereses (2% por venta en línea), WhatsApp con IA (paquetes de créditos) y resumen mensual con IA.\n"
    "• Pro ($499/mes, recomendado): hasta 2 negocios, hasta 2,000 productos y 5 usuarios por negocio, pagos en línea "
    "(1% por venta en línea), $100 MXN de créditos de IA al mes, punto de venta con impresora y cajón y resumen mensual con IA.\n"
    "Puedes empezar gratis y cambiar de plan cuando quieras."
)

ASESOR = "Te comunico con una persona de nuestro equipo para ayudarte mejor. En un momento te contestan. 🙌"

PLANTILLAS = {
    # --- Intenciones propias de InfiniStart ---
    "que_es_infinistart": "InfiniStart es una app para negocios: registras productos y ventas, vendes a crédito y "
                          "llevas la cobranza, compartes tu catálogo con botón de WhatsApp y, en los planes de pago, "
                          "cobras en línea y respondes WhatsApp con IA. Puedes empezar gratis.",
    "descargar_app": "Descarga InfiniStart en el App Store para iPhone. La versión para Android está en revisión en "
                     "Google Play y saldrá muy pronto. Más información en " + SITIO + ".",
    "ayuda_app": "¡Te ayudo! Dime qué quieres hacer (agregar productos, registrar una venta o un abono, compartir tu "
                 "catálogo, agregar usuarios) y te digo el paso a paso. Si algo no funciona, te paso con soporte.",
    "planes_precios": PLANES,
    "plan_gratis": "Sí, el plan Gratis cuesta $0 e incluye 1 negocio, hasta 10 productos, 1 usuario, catálogo con "
                   "botón de WhatsApp y ventas, crédito y cobranza. Puedes cambiar a un plan de pago cuando quieras.",
    "comparar_planes": "Estándar ($299/mes) es para 1 negocio con hasta 100 productos y 2 usuarios; cobra 2% por venta "
                       "en línea. Pro ($499/mes) es para hasta 2 negocios con 2,000 productos y 5 usuarios cada uno, cobra "
                       "1% por venta en línea, incluye $100 MXN de créditos de IA al mes y punto de venta con impresora y "
                       "cajón. ¿Cuántos negocios, productos y usuarios tienes? Así te recomiendo uno.",
    "contratar_plan": "Puedes contratar desde la app en Mi plan: elige Estándar o Pro y confirma con tu cuenta de Apple. "
                      "Los planes de pago estarán disponibles muy pronto en el App Store; mientras tanto puedes empezar gratis.",
    "administrar_suscripcion": "La suscripción se cobra a tu cuenta de Apple y se renueva cada mes, salvo que la canceles al "
                               "menos 24 horas antes de que termine el periodo. Puedes administrarla o cancelarla en Ajustes → "
                               "tu nombre → Suscripciones. Si cambiaste de celular, usa Restaurar compras en Mi plan.",
    "creditos_ia": "Los créditos de IA pagan las respuestas automáticas de WhatsApp de tu negocio. Cuando se terminan, la IA "
                   "deja de responder hasta que agregues más. El plan Pro incluye $100 MXN de créditos al mes, repartidos "
                   "entre tus negocios. Los paquetes de créditos estarán disponibles muy pronto.",
    "servicios": "Además de la app, en InfiniStart desarrollamos e implementamos software para tiendas, pymes, "
                 "corporativos y gobierno: inteligencia artificial, apps móviles, CRM, sistemas en la nube, punto de venta "
                 "y servicios de TI. Conoce más en " + SITIO + ".",
    "diagnostico_gratis": "¡Con gusto! Ofrecemos un diagnóstico gratuito para revisar tu negocio y proponerte una solución. "
                          "Compárteme tu nombre, tu negocio y qué te gustaría resolver, y un asesor te contacta para agendarlo.",
    "saludo": "¡Hola! Soy el asistente de InfiniStart 🤖. Puedo contarte sobre la app, los planes y precios, nuestros "
              "servicios o el diagnóstico gratuito. ¿En qué te ayudo?",
    "agradecimiento_despedida": "¡Con gusto! Gracias por escribir a InfiniStart. Aquí estamos para lo que necesites.",
    "fuera_de_alcance": ASESOR,
    # --- Intenciones de Bitext (cuentas, pagos, facturas, reembolsos, contacto) ---
    "check_cancellation_fee": "Cancelar no tiene costo. La suscripción se renueva cada mes; si la cancelas al menos 24 horas "
                              "antes de que termine el periodo, ya no se cobra el siguiente mes.",
    "check_invoice": "Puedes ver el historial de cobros de tu suscripción en tu cuenta de Apple. Si necesitas una factura, "
                     "dime y te paso con un asesor.",
    "get_invoice": "Para tu factura, envíanos tu RFC, razón social y correo, y un asesor te la hace llegar.",
    "check_payment_methods": "Los planes se pagan con tu cuenta de Apple (tarjeta o el método que tengas registrado). Para "
                             "tus clientes, los planes de pago aceptan tarjeta, OXXO y meses sin intereses.",
    "payment_issue": "Lamento el problema con tu pago. Revisa que tu método de pago en tu cuenta de Apple esté vigente. Si te "
                     "cobraron doble o no se activó tu plan, te paso con un asesor para revisarlo.",
    "check_refund_policy": "Las suscripciones se cobran a través de Apple, así que los reembolsos los revisa Apple en "
                           "reportaproblem.apple.com. Si tienes dudas, te ayudamos con el proceso.",
    "get_refund": "Puedes pedir el reembolso de tu suscripción en reportaproblem.apple.com. Si quieres, un asesor te guía.",
    "track_refund": "El estado de tu reembolso lo puedes ver en reportaproblem.apple.com; Apple suele avisar por correo.",
    "complaint": "Lamento mucho la experiencia. Te comunico con una persona de nuestro equipo para resolverlo. 🙏",
    "review": "¡Gracias! Tu opinión nos ayuda mucho. Puedes calificarnos en el App Store.",
    "contact_customer_service": "Puedes escribirnos aquí mismo, por WhatsApp o desde " + SITIO + ". Si lo prefieres, te paso con un asesor.",
    "contact_human_agent": ASESOR,
    "create_account": "Descarga InfiniStart, toca Crear cuenta y registra tu negocio. Empiezas con el plan Gratis.",
    "delete_account": "Puedes pedir que eliminemos tu cuenta y tus datos. Te paso con un asesor para confirmarlo; si tienes "
                      "un plan de pago, primero cancélalo en Ajustes → tu nombre → Suscripciones.",
    "edit_account": "Puedes cambiar tus datos y los de tu negocio desde el perfil en la app.",
    "recover_password": "En la pantalla de inicio de sesión toca ¿Olvidaste tu contraseña? y sigue las instrucciones de tu correo.",
    "registration_problems": "Lamento el problema. Revisa tu conexión y que el correo o número esté bien escrito. Si sigue "
                             "fallando, te paso con soporte.",
    "switch_account": "Cierra sesión desde el perfil de la app y entra con la otra cuenta.",
    "newsletter_subscription": "Listo, tomamos nota de tu preferencia sobre nuestras novedades y promociones.",
}


def responder(mensaje, modelo, umbral):
    """Clasifica el mensaje y regresa la respuesta del bot."""
    probas = modelo.predict_proba([mensaje])[0]
    i = probas.argmax()
    intencion, confianza = modelo.classes_[i], float(probas[i])
    # Pasa a un asesor si el tema no es de InfiniStart o si el modelo no está seguro
    if intencion == "fuera_de_alcance" or confianza < umbral:
        return {"intencion": intencion, "confianza": confianza, "respuesta": ASESOR, "a_asesor": True}
    a_asesor = intencion in ("contact_human_agent", "complaint")
    return {"intencion": intencion, "confianza": confianza, "respuesta": PLANTILLAS[intencion], "a_asesor": a_asesor}
```

### `modelo_robertuito.py`

Preprocesamiento del texto para RoBERTuito y clase para usarlo igual que el modelo clásico.

```python
"""Envoltura del transformador (RoBERTuito ajustado) para usarlo igual que el modelo clásico de scikit-learn.

RoBERTuito (Pérez et al., 2022) es un modelo tipo RoBERTa preentrenado con unos 500 millones de tuits en
español. Sus autores piden preprocesar el texto igual que en su preentrenamiento (función
`preprocess_tweet` de la librería pysentimiento). Aquí la replicamos en `preprocesar()` para no instalar
pysentimiento completo (trae spaCy y otras dependencias pesadas); se usa igual al entrenar y al responder.

La clase tiene `classes_` y `predict_proba(lista_de_mensajes)`, así `respuestas.responder()` funciona con
los dos modelos sin cambios. Se puede cargar desde una carpeta local o desde Hugging Face Hub.
"""
import json
import os
import re

import numpy as np

try:
    import emoji
except ImportError:  # sin la librería emoji los emojis se dejan como vienen
    emoji = None

_USUARIO = re.compile(r"@[a-zA-Z0-9_]{0,15}")
_URL = re.compile(
    r"((?<=[^a-zA-Z0-9])(?:https?\:\/\/|[a-zA-Z0-9]{1,}\.{1}|\b)(?:\w{1,}\.{1}){1,5}"
    r"(?:com|co|org|edu|gov|uk|net|ca|de|jp|fr|au|us|ru|ch|it|nl|se|no|es|mil|iq|io|ac|ly|sm|mx){1}"
    r"(?:\/[a-zA-Z0-9]{1,})*)")
_HASHTAG = re.compile(r"\B#(\w*[a-zA-Z]+\w*)")
_REPETIDAS = re.compile(r"(.)\1\1+")          # "holaaaaa" -> "holaaa"
_EMOJI = re.compile(r"\|([^\|]+)\|")
_RISA = re.compile(r"[ja][ja]+aj[ja]+")       # "jajajaja" -> "jaja"
_QUITAR = {"~", "£", "¥", "©", "°", "´", "¶", "·", "º", "×", "–", "—"}
_COMILLAS = {"«": '"', "»": '"', "¨": '"'}


def preprocesar(texto):
    """Mismo preprocesamiento que RoBERTuito usó en su preentrenamiento, más minúsculas (versión uncased)."""
    t = str(texto)
    t = _HASHTAG.sub(lambda m: "hashtag " + re.sub(r"([A-Z]+)", r" \1", m.group(1)).strip().lower(), t)
    t = "".join(_COMILLAS.get(c, c) for c in t if c not in _QUITAR)
    t = _USUARIO.sub("@usuario", t)
    t = _URL.sub("url", t)
    t = _REPETIDAS.sub(r"\1\1\1", t)
    if emoji is not None:
        t = emoji.demojize(t, language="es", delimiters=("|", "|"))
        t = _EMOJI.sub(lambda m: " emoji " + " ".join(m.group(1).split("_")) + " emoji ", t)
    t = t.lower()
    t = _RISA.sub("jaja", t)
    return re.sub(r"\s+", " ", t).strip()


class RobertuitoClasificador:
    def __init__(self, model, tokenizer, umbral=0.5, max_len=64):
        import torch
        self.torch = torch
        self.model = model.to("cpu").eval()      # para responder basta la CPU
        self.tokenizer = tokenizer
        self.umbral = umbral
        self.max_len = max_len
        n = model.config.num_labels
        self.classes_ = np.array([model.config.id2label[i] for i in range(n)])

    @classmethod
    def cargar(cls, ruta_o_repo):
        """Carga el modelo desde una carpeta (p. ej. 'modelo_robertuito') o un repo de Hugging Face."""
        from transformers import AutoModelForSequenceClassification, AutoTokenizer
        model = AutoModelForSequenceClassification.from_pretrained(ruta_o_repo)
        tokenizer = AutoTokenizer.from_pretrained(ruta_o_repo)
        umbral = 0.5
        local = os.path.join(ruta_o_repo, "umbral_infinistart.json")
        try:
            if os.path.exists(local):
                umbral = json.load(open(local))["umbral"]
            else:
                from huggingface_hub import hf_hub_download
                umbral = json.load(open(hf_hub_download(ruta_o_repo, "umbral_infinistart.json")))["umbral"]
        except Exception:
            pass  # si no hay archivo de umbral se usa 0.5
        return cls(model, tokenizer, umbral)

    def predict_proba(self, mensajes):
        textos = [preprocesar(m) for m in mensajes]
        with self.torch.no_grad():
            enc = self.tokenizer(textos, padding=True, truncation=True, max_length=self.max_len,
                                 return_tensors="pt")
            enc.pop("token_type_ids", None)      # RoBERTa no usa tipos de segmento
            return self.torch.softmax(self.model(**enc).logits, dim=-1).numpy()

    def guardar(self, carpeta):
        """Guarda modelo, tokenizador y umbral en una carpeta."""
        os.makedirs(carpeta, exist_ok=True)
        self.model.save_pretrained(carpeta)
        self.tokenizer.save_pretrained(carpeta)
        json.dump({"umbral": self.umbral}, open(os.path.join(carpeta, "umbral_infinistart.json"), "w"))
```

### `app.py`

Demo permanente (Hugging Face Spaces): los dos modelos lado a lado.

```python
"""Demo permanente del asistente de InfiniStart: método clásico vs. transformador (RoBERTuito).

Sirve para Hugging Face Spaces (liga permanente) o para correrlo en tu computadora:
    pip install -r requirements.txt
    python app.py                     -> abre http://127.0.0.1:7860

- El modelo clásico se carga de modelo/modelo_intenciones.joblib (lo genera proyecto_chatbot.ipynb).
- RoBERTuito se carga de Hugging Face (lo sube comparacion_transformer.ipynb) o de una carpeta local.
  Se elige con la variable MODELO_ROBERTUITO; si no se puede cargar, la demo funciona solo con el clásico.
"""
import os

import gradio as gr
import joblib

from respuestas import responder

paquete = joblib.load("modelo/modelo_intenciones.joblib")
CLASICO, UMBRAL_CLASICO = paquete["modelo"], paquete["umbral"]

MODELO_ROB = os.environ.get("MODELO_ROBERTUITO", "DaveSV100/robertuito-infinistart")
try:
    from modelo_robertuito import RobertuitoClasificador
    ROB = RobertuitoClasificador.cargar(MODELO_ROB)
    AVISO = f"RoBERTuito cargado de `{MODELO_ROB}`."
except Exception as e:  # sin internet, sin el modelo subido o sin torch instalado
    ROB = None
    AVISO = f"RoBERTuito no está disponible ({type(e).__name__}); la demo usa solo el método clásico."
print(AVISO)


def formatear(nombre, r):
    destino = " · pasa a un asesor" if r["a_asesor"] else ""
    # Para la demostración mostramos qué detectó el modelo; en WhatsApp esto no se ve
    return f"{r['respuesta']}\n\n({nombre}: {r['intencion']} · confianza {r['confianza']:.2f}{destino})"


def comparar(mensaje):
    """Regresa la respuesta de cada modelo para el mismo mensaje."""
    if not mensaje or not mensaje.strip():
        return "", ""
    clasico = formatear("Clásico", responder(mensaje, CLASICO, UMBRAL_CLASICO))
    rob = formatear("RoBERTuito", responder(mensaje, ROB, ROB.umbral)) if ROB else AVISO
    return clasico, rob


with gr.Blocks(title="Asistente de InfiniStart") as demo:
    gr.Markdown("## Asistente de InfiniStart: método clásico vs. transformador (RoBERTuito)\n"
                "Escribe un mensaje como lo mandaría un cliente (planes, precios, la app, servicios...). "
                "Si el modelo no está seguro o el tema no es de InfiniStart, el chat pasa a una persona.\n\n"
                f"_{AVISO}_")
    entrada = gr.Textbox(label="Mensaje del cliente", placeholder="ej. cuanto cuesta el plan pro?")
    with gr.Row():
        salida_clasico = gr.Textbox(label="Método clásico (TF-IDF + regresión logística)", lines=7)
        salida_rob = gr.Textbox(label="Transformador (RoBERTuito)", lines=7)
    boton = gr.Button("Enviar", variant="primary")
    boton.click(comparar, entrada, [salida_clasico, salida_rob])
    entrada.submit(comparar, entrada, [salida_clasico, salida_rob])
    gr.Examples(["cuanto cuesta la app?", "q trae el plan gratis", "cual me conviene, estandar o pro?",
                 "como agrego un producto", "hacen apps para empresas?", "quiero el diagnostico gratis",
                 "venden tamales?"], inputs=entrada)

if __name__ == "__main__":
    demo.launch()
```

Las frases que escribió el equipo están en `data/frases_equipo.py` (listas de texto por intención; para agregar una frase, se escribe entre comillas dentro de la lista de su intención).
