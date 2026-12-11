# Stage 2 guide: InfiniStart assistant (classic method + RoBERTuito transformer)

This guide takes you from zero to a **permanent public demo**. Anyone can type a message there and see
the answer of **both** models side by side:

- **Classic method:** TF-IDF + logistic regression. Linear SVM and Naive Bayes are also trained for comparison.
- **New method:** RoBERTuito, fine-tuned on the same data. It's a RoBERTa transformer pre-trained on more
  than 500 million Spanish tweets (`pysentimiento/robertuito-base-uncased`).

**Minimum for the Stage 2 grade:** Parts 0, 1, 3 and 7. Parts 2, 4, 5, 6 and 8 are optional but useful.

**Total time:** about **1 hour** the first time, most of it waiting for Colab and Hugging Face.

---

## Part 0. Create the accounts (10 min, all free)

| Account | What for | Link |
|---|---|---|
| GitHub (`DaveSV100`) | Store the code; Colab opens the notebooks from here | github.com |
| Google | Run the notebooks in Google Colab | colab.research.google.com |
| Hugging Face | Store RoBERTuito (~435 MB) and host the permanent demo | huggingface.co |

Then create a Hugging Face **token**:

1. On huggingface.co, click your photo (top right) → **Settings**.
2. Go to **Access Tokens** → **Create new token**.
3. Choose type **Write**, give it any name (for example `colab`) → **Create token**.
4. Copy the token (it starts with `hf_`) and keep it somewhere private. You'll paste it once, in Part 5.
   Never put it in a file, the report or GitHub.

---

## Part 1. Upload the project to GitHub (5 min)

1. On github.com click **+** (top right) → **New repository**.
2. Fill in the form:
   - Name: **`chatbot-infinistart`** (exactly this, because the notebooks and README use it).
   - **Public**.
   - Do *not* tick "Add a README".
3. Click **Create repository**.
4. Unzip `chatbot-infinistart.zip` on your computer.
5. In the new empty repo, click the link **uploading an existing file**.
6. Open the unzipped folder, select **everything inside it** (not the folder itself) and drag it onto the page.
   Wait until every file shows in the list.
7. Click **Commit changes**.
8. Check that the repo shows `proyecto_chatbot.ipynb`, `comparacion_transformer.ipynb`, `app.py`,
   `modelo_robertuito.py`, `data/` and `modelo/`.

What each file does:

| File | Purpose |
|---|---|
| `proyecto_chatbot.ipynb` | Classic method: data, EDA, cleaning, 3 models, evaluation, threshold |
| `comparacion_transformer.ipynb` | New method: fine-tunes RoBERTuito, compares, tests, saves, demo |
| `respuestas.py` | Reply templates (plans, prices, services) and the "pass to a person" rule |
| `modelo_robertuito.py` | Preprocesses the text the way RoBERTuito expects and loads it so it works like the classic model |
| `app.py` | Permanent demo: classic vs. RoBERTuito side by side |
| `data/frases_equipo.py` | Phrases written by the team (InfiniStart intents and off-topic) |
| `data/validacion_chat.csv`, `data/prueba_chat.csv` | 122 + 105 realistic chat messages |
| `data/division.csv` | The train/validation/test split, so both methods use exactly the same data |

If GitHub refuses a file because it's too big, upload that one separately with **Add file → Upload files**.

---

## Part 2. Run the classic method (optional, Colab, ~2 min)

The repo already includes its results (`resultados.json`, `modelo/`), so this is only to replicate it.

1. Open the repo's README on GitHub and click the first **Open in Colab** badge. Or go to
   `colab.research.google.com/github/DaveSV100/chatbot-infinistart/blob/main/proyecto_chatbot.ipynb`.
2. If Colab warns "This notebook was not authored by Google", click **Run anyway**.
3. Click **Runtime → Run all**. No GPU is needed.
4. Wait until the last cell finishes (about 2 minutes).
5. Check that the F1 macro on test is about **0.83** and the chat test shows about **95 %** correct automatic replies.

What happens, in order (the key code of each step):

**2.1 Load the public dataset (Bitext in Spanish) and keep the 19 useful intents**
```python
bitext = pd.read_json("data/bitext_customer_support_es_train.jsonl", lines=True)
bitext_sel = bitext[bitext.intent.isin(BITEXT_USADAS)]          # 19 of 27 intents
```

**2.2 Create chat-style variants of every team phrase** (no accents, greeting, "porfa", abbreviations, a typo)
```python
def variantes(frase, rng):
    v = {frase, quitar_acentos(frase)}
    v.add(rng.choice(["hola ", "buenas ", "buenas tardes ", "oiga "]) + frase)
    v.add(frase + rng.choice([" porfa", " por favor", " gracias", "?"]))
    ...
    return sorted(v)
```

**2.3 Clean:** remove English phrases, duplicates and outliers (more than 25 words), and replace markers like `{{Order Number}}`.

**2.4 Split 70/15/15**, keeping all variants of a phrase in the same set so the test is fair. The split is
saved to `data/division.csv` so RoBERTuito uses exactly the same data.

**2.5 Turn text into numbers (TF-IDF) and train/tune 3 models with 5-fold cross-validation**
```python
def vectorizador():
    return FeatureUnion([
        ("palabras", TfidfVectorizer(ngram_range=(1, 2), min_df=2, sublinear_tf=True, strip_accents="unicode")),
        ("caracteres", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), min_df=3,
                                       sublinear_tf=True, strip_accents="unicode"))])

modelo = Pipeline([("vec", vectorizador()), ("clf", LogisticRegression(max_iter=3000, class_weight="balanced"))])
gs = GridSearchCV(modelo, {"clf__C": [1, 5, 10, 30]}, scoring="f1_macro",
                  cv=StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42))
gs.fit(train.instruction, train.intent, groups=train.grupo)
```

**2.6 Evaluate:** accuracy, F1, confusion matrix, ROC/AUC and error analysis.

**2.7 Choose the confidence threshold** with the 122 validation chat messages, then test with the 105 new messages.
A wrong automatic answer costs 2 and an unnecessary hand-off to a person costs 1.

**2.8 Save** `modelo/modelo_intenciones.joblib` and `resultados.json`.

---

## Part 3. Run the new method: RoBERTuito (required, Colab with GPU, ~10–15 min)

### 3.0 Start it

1. Open `comparacion_transformer.ipynb` with the second **Open in Colab** badge in the README. Or go to
   `colab.research.google.com/github/DaveSV100/chatbot-infinistart/blob/main/comparacion_transformer.ipynb`.
2. **Turn on the GPU (very important):**
   1. Click **Runtime → Change runtime type**.
   2. Under *Hardware accelerator*, choose **T4 GPU**.
   3. Click **Save**.
3. Click **Runtime → Run all**. If it warns "not authored by Google", click **Run anyway**.
4. The first cell should print `Dispositivo: cuda`. If it says `cpu`, the GPU isn't on: repeat step 2 and run again.
5. Wait. Downloading RoBERTuito takes about 1 minute and training takes about 10. You'll see one line per
   epoch, for example `{'epoca': 1, 'perdida': ..., 'f1_val': ...}`, three times.
6. When it ends, scroll to section 7. You'll see the comparison table and the bar chart.

Section 9 has the Hugging Face upload switched off; you turn it on in Part 5.
Section 10 opens a temporary demo link at the end; that's normal.

### What happens in each section

**3.1 Same data as the classic method**
```python
div = pd.read_csv("data/division.csv")                # same train / validation / test split
train, val, test = (div[div.split == s] for s in ["train", "val", "test"])
```

**3.2 Preprocess each message the way RoBERTuito was trained**

RoBERTuito's authors ask to clean the text the same way they did when pre-training it. `modelo_robertuito.py`
does it in `preprocesar()`, and the same function is used when training and when answering:
```python
preprocesar("Holaaaaa q tal 👍 jajajaja")
# 'holaaa q tal emoji pulgar hacia arriba emoji jaja'
preprocesar("Vi su #PlanPro en https://infinistart.com @InfiniStart")
# 'vi su hashtag plan pro en url @usuario'
```
It lowercases the text, cuts repeated letters to 3, turns emojis into words, normalizes laughs, and replaces
links with `url` and user names with `@usuario`.

**3.3 Load RoBERTuito and add a 33-class output layer**
```python
MODELO_BASE = "pysentimiento/robertuito-base-uncased"
tokenizer = AutoTokenizer.from_pretrained(MODELO_BASE)
model = AutoModelForSequenceClassification.from_pretrained(
    MODELO_BASE, num_labels=len(CLASES), id2label=id2label, label2id=label2id)
```
A warning saying some weights are "newly initialized" is normal: it's the new 33-class layer that we train.

**3.4 Fine-tune: 3 passes (epochs) over the data**, keeping the epoch with the best validation F1
```python
for epoca in range(1, EPOCAS + 1):
    model.train()
    for enc in dl_train:                                   # batches of 32 messages
        enc = {k: v.to(DEVICE) for k, v in enc.items()}
        etiquetas = enc.pop("labels")
        loss = perdida(model(**enc).logits, etiquetas)     # error of this batch
        loss.backward()                                    # how to correct each weight
        optim.step(); sched.step(); optim.zero_grad()      # correct them
    # ...measure F1 on validation and keep the best epoch
```
Settings: at most 64 sub-words per message, batches of 32, learning rate 3e-5, 3 epochs with 10 % warm-up,
and class weights (like `class_weight="balanced"` in the classic model).

**3.5 Evaluate with the same tests and threshold rule** as the classic method.

**3.6 Measure size and speed** (milliseconds per message on CPU) of both models.

**3.7 Comparison table and chart.** It saves `figs/comparacion_transformer.png` and `resultados_transformer.json`.

### If something fails

| Problem | Fix |
|---|---|
| `Dispositivo: cpu` | GPU not on: step 3.0.2, then *Runtime → Run all* again |
| "Cannot connect to GPU backend" / no GPUs available | Colab's free GPUs are busy; try again in an hour or the next day |
| `CUDA out of memory` | In section 3 change `LOTE` from 32 to 16 and run all again |
| `FileNotFoundError: data/division.csv` | The repo name or user in the first cell (`REPO = ...`) doesn't match yours |
| The session disconnected halfway | *Runtime → Run all* again; it starts from zero (~15 min) |

---

## Part 4. Test both models yourself (optional, same notebook)

Section 8 has a function to try any message. Add a new cell at the end and run, for example:
```python
probar_ambos("cuanto cuesta el plan pro?")
probar_ambos("q onda, me pasas info del plan gratis? 🙏")
```
For each model it shows the detected intent, its confidence, and whether the chat goes to a person.

Section 10 opens a **temporary public link** (`https://....gradio.live`) with a text box and both answers
side by side. You can send it to your classmates. It works while the Colab tab stays open (up to a few days).

---

## Part 5. Save RoBERTuito on Hugging Face (optional, 5 min)

RoBERTuito weighs ~435 MB, too big for GitHub, so it goes to Hugging Face.

1. In `comparacion_transformer.ipynb`, go to section 9 ("Guardar RoBERTuito...") and change:
   ```python
   SUBIR_A_HUGGINGFACE = True
   USUARIO_HF = "DaveSV100"        # put your Hugging Face username if it's different
   ```
2. Run **only that cell** (click ▶ next to it). The model is still in memory from Part 3.
   If the session closed, run Part 3 again first.
3. When asked, paste your **Write** token and press Enter.
4. When it finishes you'll see `Listo: https://huggingface.co/DaveSV100/robertuito-infinistart`.

What the cell does:
```python
rob.guardar("modelo_robertuito")                   # model + tokenizer + threshold
login()                                            # asks for your token
create_repo(REPO_HF, exist_ok=True)
upload_folder(folder_path="modelo_robertuito", repo_id=REPO_HF)
```

---

## Part 6. Permanent demo: Hugging Face Space (optional, 10 min + ~5 min build)

1. On huggingface.co: **New → Space**.
   - Space name: `infinistart-asistente`.
   - SDK: **Gradio**.
   - Hardware: **CPU basic (free)**.
   - **Public** → *Create Space*.
2. In the Space, go to **Files → Add file → Upload files** and upload these from the repo:
   - `app.py`, `respuestas.py`, `modelo_robertuito.py`, `requirements.txt`
   - the folder `modelo/` with `modelo_intenciones.joblib`. Drag the whole folder, or upload the file and
     type `modelo/modelo_intenciones.joblib` as its path.
3. Click **Commit changes to main**. The Space installs everything and starts (first build ~5 min).
   The status at the top changes from *Building* to *Running*.
4. If your RoBERTuito repo has another name, go to *Settings → Variables and secrets → New variable*,
   add `MODELO_ROBERTUITO` = `your-user/robertuito-infinistart`, then click *Restart*.
5. Your permanent link: `https://huggingface.co/spaces/DaveSV100/infinistart-asistente`.

How `app.py` uses both models (the same reply rules for each):
```python
CLASICO = joblib.load("modelo/modelo_intenciones.joblib")["modelo"]
ROB = RobertuitoClasificador.cargar("DaveSV100/robertuito-infinistart")   # downloads from Hugging Face

def comparar(mensaje):
    clasico = formatear("Clásico", responder(mensaje, CLASICO, UMBRAL_CLASICO))
    rob = formatear("RoBERTuito", responder(mensaje, ROB, ROB.umbral))
    return clasico, rob
```
If RoBERTuito can't be loaded, the demo still works with the classic model only and shows a notice.

Free CPU is enough: answering doesn't need a GPU (only training does).

---

## Part 7. Put the comparison in the Stage 2 report (required)

1. In the Colab session of Part 3, open the **folder icon** on the left.
2. Find `resultados_transformer.json` (inside `chatbot-infinistart/`). Right-click it → **Download**.
3. Also download `figs/comparacion_transformer.png`.
4. Send me both files, or at least a screenshot of the section 7 table.

The Stage 2 report then adds RoBERTuito as the 4th model with its real numbers: accuracy, F1, correct
automatic replies, size and milliseconds per message.

---

## Part 8 (optional). Run everything on your MacBook M1

```bash
git clone https://github.com/DaveSV100/chatbot-infinistart.git
cd chatbot-infinistart
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt jupyter
jupyter notebook          # open and run proyecto_chatbot.ipynb, then comparacion_transformer.ipynb
python app.py             # demo at http://127.0.0.1:7860
```
The RoBERTuito notebook detects the M1 GPU automatically (`mps`); training takes ~30–60 min instead of ~10.

---

## Summary

| Part | What you do | Where | Time | Result |
|---|---|---|---|---|
| 0 | Create accounts and a Hugging Face Write token | Web | 10 min | Ready to work |
| 1 | Upload the repo | GitHub | 5 min | `github.com/DaveSV100/chatbot-infinistart` |
| 2 | Run the classic notebook (optional) | Colab (CPU) | 2 min | Classic model + results |
| 3 | **Run the RoBERTuito notebook** | Colab (**T4 GPU**) | 10–15 min | RoBERTuito + comparison table |
| 4 | Test with your own messages / temporary link | Colab | 2 min | `probar_ambos()` and a `gradio.live` link |
| 5 | Upload RoBERTuito | Colab → Hugging Face | 5 min | `huggingface.co/DaveSV100/robertuito-infinistart` |
| 6 | Create the Space | Hugging Face | 15 min | **Permanent link** with both models |
| 7 | **Send the results** | — | 1 min | Stage 2 updated with the comparison |

The classic method is always included. It's the main model of the project, it runs on any computer, and it's
the baseline RoBERTuito has to beat.
