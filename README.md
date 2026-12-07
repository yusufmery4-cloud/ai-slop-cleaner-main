## ⚡ Try the Free Open-Source Lite Version (Zero Dependencies)

Want to test basic heuristic filtering locally before deploying the full Enterprise API? Run our standalone open-source Lite script right now:

```bash
python slop_cleaner_lite.py
```

### Lite vs. Enterprise API Comparison

| Feature | Open-Source Lite (`slop_cleaner_lite.py`) | Enterprise API ($49 On-Premise) |
| :--- | :---: | :---: |
| **Heuristic & Cliché Filter** | Basic (12 patterns) | Full Multilingual Engine (EN/TR) |
| **Perplexity (PPL) Scoring** | ❌ | ✅ (`Qwen2.5-7B` / Custom LLM) |
| **Goh-Barabási Burstiness** | ❌ | ✅ Sliding-Window Variance |
| **LRU Perplexity Cache** | ❌ | ✅ High-Throughput / Zero-Latency |
| **ROI & USD Token Analytics** | ❌ | ✅ Real-Time Savings Telemetry |
| **Production Docker + FastAPI** | ❌ | ✅ Ready for RAG & Fine-Tuning |


# AI Slop Cleaner Enterprise API

**A lightweight, 100% self-hosted Python/FastAPI engine designed to strip repetitive LLM filler ("AI Slop") from scraped datasets and slash RAG token costs.**

[![Deploy with Docker](https://shields.io)](https://gumroad.com)
[![Python 3.12+](https://shields.io)](https://gumroad.com)
[![Privacy](https://shields.io)](https://gumroad.com)

---

### Why Use AI Slop Cleaner?
Modern web scraping and RAG ingestion pipelines are flooded with low-signal AI-generated filler (*"In today's fast-paced digital landscape..."*, *"It is important to note..."*, *"game-changer"*). Indexing this noise bloats vector databases, degrades semantic search accuracy, and wastes LLM context tokens.

**AI Slop Cleaner** runs entirely on your own infrastructure—**zero data ever leaves your server.**

### Core Architecture
* **3-Layer Hybrid Detection:** Combines **Perplexity** scoring (via any OpenAI-compatible/Together endpoint), **Goh-Barabási Burstiness** variance analysis across sliding sentence windows, and a zero-latency offline **Multilingual Heuristic Engine (EN/TR)**.
* **Built-in ROI & Token Analytics:** Real-time `/v1/usage` endpoint calculates exact tokens saved, cache hit ratios, and estimated USD savings per request.
* **60-Second Docker Deployment:** Drop directly into existing LangChain, LlamaIndex, or custom Python ingestion pipelines.

---

### Real Benchmark Example

**Input Document:**
> *"In todays fast-paced digital landscape, artificial intelligence plays a pivotal role in transforming modern businesses. It is important to note that this paradigm shift is a game-changer. At 09:15 AM, turbine pressure dropped from 4.8 bar to 3.1 bar due to a cracked valve."*

**Cleaned Output:**
> *"At 09:15 AM, turbine pressure dropped from 4.8 bar to 3.1 bar due to a cracked valve."*

**Telemetry Result:**
* **AI Probability Score:** `0.8624` (`ai_dominant`)
* **Token Reduction:** `66 → 27 tokens` (**59% token savings**)
* **Factual Data Preserved:** `100%`

---

### Get the Production Bundle
The compiled, ready-to-deploy production Docker & FastAPI package (including single-server commercial license and lifetime updates) is available here:

👉 **[Download AI Slop Cleaner Enterprise API on Gumroad](https://coreraglabs.gumroad.com/l/ai-slop-cleaner)**
<img width="1919" height="813" alt="Screenshot 2026-12-03 204431" src="https://github.com/user-attachments/assets/00882f79-018a-436a-bc8f-8e1d318a975b" />

