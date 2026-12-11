# Asistente de atención a clientes para InfiniStart

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DaveSV100/chatbot-infinistart/blob/main/proyecto_chatbot.ipynb)

Proyecto integrador de **Aprendizaje Automático** (UVM en línea).
Equipo: Adrián de Jesús Delgadillo Puentes, David Saavedra Vázquez y Saulo Uribe Cisneros.

InfiniStart desarrolla e implementa software para negocios (inteligencia artificial, apps móviles, CRM,
nube y punto de venta) y tiene una app con un plan gratis y planes de pago. Este asistente responde
las dudas de las personas interesadas en WhatsApp, el sitio web y dentro de la app:
planes y precios, qué hace la app, cómo usarla, servicios y diagnóstico gratuito.

Un modelo de *machine learning* lee el mensaje, detecta qué quiere la persona (su **intención**) y el
bot contesta con una plantilla revisada por el equipo. Si el mensaje no es de InfiniStart o el modelo
no está seguro, el chat pasa a una persona. No usa ChatGPT ni Claude: todo corre con scikit-learn,
sin costo por mensaje.

## Cómo correrlo

**Opción 1, Google Colab (recomendada):** da clic en *Abrir en Colab* y luego en
*Entorno de ejecución → Ejecutar todas*. Tarda unos 3 minutos. El notebook descarga este repositorio
y el dataset automáticamente.

**Opción 2, en tu computadora:**

```bash
git clone https://github.com/DaveSV100/chatbot-infinistart.git
cd chatbot-infinistart
pip install -r requirements.txt
jupyter notebook proyecto_chatbot.ipynb   # entrenamiento y evaluación
python app.py                             # demo del chat en http://127.0.0.1:7860
```

## Método clásico vs. transformador (RoBERTuito)

[![Abrir en Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/DaveSV100/chatbot-infinistart/blob/main/comparacion_transformer.ipynb)

`comparacion_transformer.ipynb` ajusta **RoBERTuito** (RoBERTa preentrenado con tuits en español,
`pysentimiento/robertuito-base-uncased`; Pérez et al., 2022)
con exactamente los mismos datos y pruebas que el modelo clásico, y compara exactitud, F1, respuestas
automáticas correctas, tamaño y velocidad. **Necesita GPU:** en Colab, *Entorno de ejecución → Cambiar
tipo de entorno → GPU T4*, y después *Ejecutar todas* (unos 10 a 15 minutos). Primero se debe haber corrido
el notebook principal (el repositorio ya incluye sus resultados).

## Resultados principales

| Prueba | Métrica | Resultado |
|---|---|---|
| Conjunto de prueba (15%, 2,483 frases) | Exactitud / F1 macro | 0.931 / 0.827 |
| Validación cruzada agrupada (5 pliegues) | F1 macro | 0.804 ± 0.013 |
| 105 mensajes nuevos tipo chat | Exactitud de la intención | 0.900 (versión 1: 0.722) |
| 105 mensajes nuevos tipo chat | Respuestas automáticas correctas | 94.8% (versión 1: 72.2%) |
| 105 mensajes nuevos tipo chat | Mensajes fuera de tema que pasan a una persona | 86.7% (versión 1: 60.0%) |

Comparación con RoBERTuito (mismos datos y pruebas; detalle en `resultados_transformer.json`):

| Métrica | Clásico (TF-IDF + regresión logística) | RoBERTuito |
|---|---|---|
| Exactitud / F1 macro en prueba | 0.931 / 0.827 | 0.960 / 0.912 |
| F1 de las 13 intenciones de InfiniStart | 0.652 | 0.833 |
| Chat: respuestas automáticas correctas | 94.8% | 95.9% |
| Chat: mensajes fuera de tema que pasan a una persona | 86.7% | 100% |
| Tamaño / milisegundos por mensaje (CPU) | 2.9 MB / 2.1 ms | ~435 MB / 110 ms |

RoBERTuito entiende mejor, pero con mensajes tipo chat solo mejoró 1.1 puntos (la regla pedía al menos 3),
así que el modelo que usa el bot es el clásico.

## Estructura

```
proyecto_chatbot.ipynb        notebook completo: datos, EDA, entrenamiento, evaluación y respuestas
comparacion_transformer.ipynb ajuste fino de RoBERTuito y comparación con el modelo clásico (requiere GPU)
respuestas.py                 plantillas de respuesta (planes, precios, servicios, ayuda) y regla de asesor
app.py                        demo con Gradio: clásico vs. RoBERTuito (sirve para Hugging Face Spaces)
modelo_robertuito.py          preprocesa el texto, carga RoBERTuito y lo usa igual que el modelo clásico
data/
  bitext_customer_support_es_train.jsonl   dataset público base (Bitext en español, CDLA-Sharing-1.0)
  frases_equipo.py            frases escritas por el equipo (intenciones de InfiniStart y fuera de alcance)
  validacion_chat.csv         122 mensajes para elegir el umbral de confianza
  prueba_chat.csv             105 mensajes para la prueba final
figs/                         gráficas que genera el notebook
modelo/modelo_intenciones.joblib   modelo entrenado + umbral
resultados.json               métricas del método clásico
resultados_transformer.json   métricas de RoBERTuito y la comparación
```

## Demo permanente en Hugging Face Spaces (clásico vs. RoBERTuito)

`app.py` muestra lado a lado la respuesta del método clásico y la de RoBERTuito para el mismo mensaje.

1. Corre `comparacion_transformer.ipynb` con `SUBIR_A_HUGGINGFACE = True` para subir RoBERTuito a
   `huggingface.co/DaveSV100/robertuito-infinistart`.
2. Crea un Space nuevo en huggingface.co con SDK **Gradio** y hardware **CPU basic** (gratis).
3. Sube `app.py`, `respuestas.py`, `modelo_robertuito.py`, `requirements.txt` y la carpeta `modelo/` con el `.joblib`.
4. Si tu modelo está en otro repositorio, en *Settings → Variables* agrega `MODELO_ROBERTUITO` con su nombre.

Si RoBERTuito no se puede cargar, la demo sigue funcionando solo con el método clásico.

## Datos y licencia

- Dataset base: *Bitext Customer Support LLM Chatbot Training Dataset* de Bitext, versión en español
  publicada en Hugging Face por Faramir. Se usan 19 de sus 27 intenciones (cuentas, pagos, facturas,
  reembolsos, contacto y quejas). Licencia **CDLA-Sharing-1.0** (texto en `data/LICENCIA_DATOS_CDLA-Sharing-1.0.txt`).
- Las frases de InfiniStart y los mensajes de validación y prueba los escribió el equipo.
  No contienen datos de usuarios reales.
- Los planes y precios de `respuestas.py` son los de la app al momento del proyecto; si cambian, solo
  se actualiza la plantilla, no hay que reentrenar.

## Privacidad y límites

- El bot se presenta como asistente automático y siempre permite hablar con una persona.
- Si en el futuro se entrena con chats reales, se anonimizan antes y nunca se suben a este repositorio.
- Solo entiende español y todavía confunde intenciones muy parecidas (por ejemplo, ver una factura y pedir una).
