# AI Slop Cleaner — Self-Hosted RAG & LLM Dataset Engine

High-speed, **On-Premise / Self-Hosted** engine designed to purge low-quality, repetitive, and AI-generated filler text (**AI Slop**) from LLM training datasets (Fine-Tuning / Pre-Training) and RAG knowledge bases — with **zero data leaving your server**.

> 🚀 **Need Full Production Accuracy?** While our open-source Lite scripts catch basic surface clichés, the **Self-Hosted Enterprise Docker Engine ($40)** combines **Perplexity (PPL)** + **Goh-Barabási Burstiness** + **ROI Analytics** for zero-leakage production pipelines.  
> 👉 **[Get the Full Self-Hosted Enterprise Docker Engine ($40) on Gumroad](https://gumroad.com)**

Includes built-in **ROI & Token Savings Analytics**, **LRU Perplexity Caching**, and **Gumroad License Key Verification**.

---

## ⚡ Quick Test: Free Open-Source Lite Version

Want to test heuristic AI slop filtering on your own data before deploying the full Enterprise API? Run our zero-dependency open-source script (`slop_cleaner_lite.py`) right now:

```bash
# 1. Clean your own .txt dataset file (outputs cleaned_dataset.txt)
python slop_cleaner_lite.py dataset.txt

# 2. Test directly on a custom text string
python slop_cleaner_lite.py "In today's fast-paced digital landscape, AI plays a pivotal role. Valve #4 was replaced at 08:45."

# 3. Run the built-in sample demo
python slop_cleaner_lite.py
```

---

## 🚀 Lite vs. Enterprise API Comparison

While the free **Lite** script catches obvious surface clichés, production RAG pipelines and LLM pre-training datasets require mathematical perplexity and variance scoring to avoid false positives.

| Feature | Open-Source Lite (`slop_cleaner_lite.py`) | Enterprise API ($40 On-Premise) |
| :--- | :---: | :---: |
| **Heuristic & Cliché Filter** | Basic (12 patterns) | Full Multilingual Engine (EN/TR) |
| **Perplexity (PPL) Scoring** | ❌ | ✅ (`Qwen2.5-7B` / Custom LLM) |
| **Goh-Barabási Burstiness** | ❌ | ✅ Sliding-Window Variance |
| **LRU Perplexity Cache** | ❌ | ✅ High-Throughput / Low-Latency |
| **ROI & USD Token Analytics** | ❌ | ✅ Real-Time Savings Telemetry |
| **Production Docker + FastAPI** | ❌ | ✅ Ready for RAG & Fine-Tuning |
| **License & Access Control** | Open-Source (MIT) | ✅ Gumroad License Key Auth |

👉 **[Get the Full Self-Hosted Enterprise Docker Engine ($40) on Gumroad](https://coreraglabs.gumroad.com/l/ai-slop-cleaner)**

---<img width="1109" height="610" alt="Screenshot 2026-12-09 201705" src="https://github.com/user-attachments/assets/5709daac-2fbf-4706-ae6c-d7c1e0070a88" />
<img width="1919" height="813" alt="Screenshot 2026-12-03 204431" src="https://github.com/user-attachments/assets/3309b766-6525-4809-a8be-2e04a1bf0678" />


### Optional Module: Cliché Wrapper Trimmer with Hedge Guard (`wrapper_trimmer.py`)
Want to keep factual sentences intact while only stripping boilerplate AI introductions (e.g., *"It is important to note that the API limit is 100 requests"* → *"The API limit is 100 requests"*)—while automatically protecting epistemic hedges (`may`, `might`, `likely`, `reportedly`, `in some cases`)? Run `wrapper_trimmer.py` first, then pass the output to `slop_cleaner_lite.py`:

```bash
# Step 1: Trim safe cliché wrappers while preserving hedged statements (Hedges Lost: 0)
python wrapper_trimmer.py input_dataset.txt -o trimmed.txt

# Step 2: Strip remaining pure AI slop sentences (outputs cleaned_trimmed.txt)
python slop_cleaner_lite.py trimmed.txt
```

### False-Positive & Fact Retention Benchmarks
Tested against pre-2022 human-written technical prose (zero AI slop) alongside noisy web-scraped RAG corpora:

| Benchmark Suite | Token / Word Reduction | False Positives / Fact Loss |
| :--- | :---: | :---: |
| **Pre-2022 Clean Technical Prose** *(zero AI filler baseline)* | 0.0% *(preserved intact)* | **0 / 10 dropped (0% false positives)** |
| **Mixed Web-Scraped RAG Corpus + Wrapped Facts** | **76 → 33 tokens (56.6% savings)** | **0% factual loss (Hedges Lost: 0)** |

---

## Enterprise 3-Layer Hybrid Detection Architecture

1. **Perplexity (PPL):** Computes token-level negative log-likelihood via external OpenAI-compatible inference endpoints (`Qwen/Qwen2.5-7B-Instruct` or custom models) to detect high-predictability AI phrasing.
2. **Burstiness:** Uses a sliding-window Goh-Barabási coefficient $B = \frac{\sigma - \mu}{\sigma + \mu}$ to measure natural sentence-length variance found in human writing.
3. **Heuristic & Cliché Engine:** Detects multilingual (EN/TR) AI transition clichés and repetitive sentence starters with zero external latency.

---

## Enterprise Quick Start (Docker Compose)

1. Copy the example environment file and add your Gumroad license & API keys:
   ```bash
   cp .env.example .env
   ```

2. Build and launch the container:
   ```bash
   docker compose up -d --build
   ```

3. Verify service health:
   ```bash
   curl http://localhost:8000/readyz
   ```

---

## Enterprise API Endpoints

### `POST /v1/clean-data`
Cleans documents using `balanced`, `strict`, or `flag_only` modes and returns exact token and USD cost savings.

```bash
curl -X POST http://localhost:8000/v1/clean-data \
  -H "Content-Type: application/json" \
  -H "X-API-Key: change-me-master-key-1" \
  -d '{
    "documents": [
      {
        "id": "doc-101",
        "text": "In todays fast-paced digital landscape, AI plays a pivotal role. Yesterday at 08:45, the field engineer replaced valve #4."
      }
    ],
    "options": {
      "cleaning_mode": "balanced",
      "include_sentence_details": true
    }
  }'
```

### `GET /v1/usage`
Returns real-time usage telemetry, cache hit ratio, saved tokens, and estimated USD savings per API key.

