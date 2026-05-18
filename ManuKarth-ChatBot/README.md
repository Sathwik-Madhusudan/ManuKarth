# ManuKarth ChatBot

This repository contains the `ManuKarth ChatBot` project developed as part of an HPE CTY project. The application uses Flask, transformers, PEFT, and quantized language models to provide a conversational chatbot interface.

## What is included
- `ChatBot-main/`: Flask web application code for chatbot UI and model serving
- `All-Models/`: Notebooks and files for training, preparing, and experimenting with models
- `HPE-Pdf.pdf` and `compressed_hpe_doc.pdf`: Project documentation and reports

## Key features
- Two model modes: sharded model and instruct model
- Model inference using `transformers`, `peft`, and 4-bit quantization
- Web UI powered by Flask

## Setup
1. Open a terminal inside `ChatBot-main/`
2. Create and activate a Python environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the app:

```bash
python app.py
```

5. Open the browser at `http://127.0.0.1:5000`

## Notes
- The `Aditi25/results_HPE` and `Aditi25/Instruct_copy_results_latest` directories contain the fine-tuned model weights used by the application.
- If these models are large, keep them in GitHub releases or use Git LFS.
- This is a unique custom chatbot project and should be published as a fresh repository rather than a direct fork.
