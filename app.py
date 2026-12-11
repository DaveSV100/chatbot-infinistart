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

from sklearn.linear_model import LogisticRegression
if "multi_class" in LogisticRegression().get_params():   # compatibilidad con scikit-learn anterior a 1.8
    LogisticRegression.multi_class = "auto"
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
