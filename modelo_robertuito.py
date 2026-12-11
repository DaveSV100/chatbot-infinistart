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
