# 🎬 YouTube Best Video Picker

Let an LLM decide which YouTube video is worth your time — so you don't have to!

This project searches YouTube for a given query, extracts metadata from the top results, and sends that metadata to an LLM (local or cloud-based) to recommend the single best video to watch.

---

## 🚀 How It Works

1. **Search** — Uses the YouTube Data API v3 to find the top N videos for your query
2. **Extract** — Uses `yt-dlp` to pull metadata (title, channel, duration, views, likes, description) from each video
3. **Decide** — Sends the metadata to an LLM (Claude via OpenRouter, or a local model via Ollama) which picks the best one and explains why

---

## 🗂 Project Structure

```
├── Best_Video_Picker.ipynb   # Main notebook — run this
└── YtExtract.py              # YouTube search + metadata extraction helpers
```

---

## ⚙️ Setup

### 1. Clone the repo

```bash
git clone https://github.com/your-username/youtube-best-video-picker.git
cd youtube-best-video-picker
```

### 2. Install dependencies

```bash
pip install yt-dlp openai python-dotenv requests
```

### 3. Set up environment variables

Create a `.env` file in the project root:

```env
YOUTUBE_API_KEY=your_youtube_data_api_v3_key
OPENROUTER_API_KEY=your_openrouter_api_key
```

- **YouTube API key** → [Google Cloud Console](https://console.cloud.google.com/)
- **OpenRouter API key** → [openrouter.ai](https://openrouter.ai/)

---

## 🧠 LLM Options

The notebook supports two backends — pick whichever suits you:

| Option | Model | Cost | Requires |
|---|---|---|---|
| **OpenRouter** | `anthropic/claude-sonnet-4.6`(for other models visit:https://openrouter.ai/models) | Pay-per-use | OpenRouter API key |
| **Ollama (local)** | `gpt-oss:120b-cloud` (or any local model) | Free | [Ollama](https://ollama.com/) running locally |

---

## 📓 Usage

Open `Best_Video_Picker.ipynb` and update the search query:

```python
search_query = "Best luxury SUV 2025"  # ← change this to anything you want
```

Then run all cells. The LLM will output a markdown recommendation with the winning video URL and reasoning.

---

## 🔧 Configuration

You can tweak a few things in `YtExtract.py`:

- **Number of videos to compare** — change `max_results` in `youtube_search()` (default: `3`)
- **Metadata fields sent to the LLM** — edit the `fields` list in `ExtractMetaData()`. For all available fields, see the [yt-dlp docs](https://github.com/yt-dlp/yt-dlp#extractor-options)

---

## 📦 Dependencies

- [`yt-dlp`](https://github.com/yt-dlp/yt-dlp) — metadata extraction
- [`openai`](https://pypi.org/project/openai/) — unified client for OpenRouter & Ollama
- [`python-dotenv`](https://pypi.org/project/python-dotenv/) — environment variable management
- [`requests`](https://pypi.org/project/requests/) — YouTube API calls

---

## 💡 Example Output

> **🎯 Best Video: "These Are the Best Luxury SUVs of 2025 and 2026"**
> 
> Recommended by the LLM because it's from a trusted source (Edmunds), covers 10+ vehicles across all size categories, and is detailed enough (~15 min) to actually help you make a decision — unlike the 14-second and 57-second alternatives.

---

## 📄 License

MIT
