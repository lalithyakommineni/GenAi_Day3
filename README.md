# 🚀 AI Content Engine

An AI-powered marketing campaign generator that transforms a simple product brief into a complete marketing campaign in seconds.

The application generates:

- 🏷️ Campaign Tagline
- 📖 Blog Introduction
- 📱 Social Media Posts
- 🎨 AI Hero Image
- 🎬 Promotional Video

Built with **Streamlit**, **OpenRouter (Gemini Models)**, and **RunwayML**, the application demonstrates prompt engineering, multimodal AI, and sequential AI workflow automation. :contentReference[oaicite:0]{index=0}

---

# ✨ Features

- One-click campaign generation
- AI-generated product tagline
- 200-word marketing blog introduction
- Social media content for:
  - Twitter/X
  - Instagram
  - LinkedIn
- AI-generated hero image
- AI-generated promotional video
- Clean Streamlit dashboard
- Automatic retry mechanism with exponential backoff
- Prompt-engineering based generation pipeline

---

# 🛠 Tech Stack

### Frontend

- Streamlit

### Language

- Python

### AI Models

- Google Gemini (via OpenRouter)
- Gemini Image Model
- Runway Gen-4 Turbo

### APIs

- OpenRouter API
- RunwayML API

---

# 📂 Project Structure

```
AI-Content-Engine/
│
├── app.py                # Streamlit application
├── config.py             # Configuration and API settings
├── prompts.py            # Prompt templates
├── text_gen.py           # Text generation
├── image_gen.py          # Hero image generation
├── video_gen.py          # Promotional video generation
├── utils.py              # Retry & JSON utilities
├── requirements.txt
├── .env
└── README.md
```

---

# ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/yourusername/ai-content-engine.git
```

Move into the project

```bash
cd ai-content-engine
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 Environment Variables

Create a `.env` file in the project root.

```env
OPENROUTER_API_KEY=your_openrouter_api_key

RUNWAY_API_KEY=your_runway_api_key
```

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

The application will launch in your browser.

---

# 🖥️ How It Works

### Step 1

Enter:

- Product Name
- Target Audience
- Brand Tone

### Step 2

Click **Generate Campaign Suite**

### Step 3

The application performs five AI calls sequentially:

1. Generate campaign tagline
2. Generate blog introduction
3. Generate social media posts
4. Generate hero image
5. Generate promotional video

### Step 4

All generated assets are displayed on the dashboard for easy viewing and copying.

---

# 🧠 Prompt Engineering Techniques

The project uses multiple prompting strategies:

- Few-shot prompting for tagline generation
- Role-based prompting for blog writing
- Structured JSON prompting for social media outputs
- Style-guided image prompting
- Motion-guided video prompting

---

# 📸 Outputs

The generated campaign includes:

- Creative Tagline
- Blog Introduction
- Twitter/X Post
- Instagram Caption
- LinkedIn Post
- Hero Product Image

---

# 🎯 Brand Tones Supported

- Eco-friendly & Warm
- Premium
- Playful
- Luxury
- Professional

---

# 📦 Dependencies

- Streamlit
- OpenAI Python SDK
- RunwayML SDK

Install using

```bash
pip install -r requirements.txt
```

---

# 🚀 Future Improvements

- Multi-language campaign generation
- Campaign export as PDF
- Email marketing generation
- Promotional Video
- Facebook and YouTube content
- Image editing support
- Campaign history
- User authentication
- Analytics dashboard

---

# 👩‍💻 Author

**Lalithya Kommineni**

B.Tech CSE (AI & ML)

Interested in AI, Generative AI, Machine Learning, and Full Stack Development.

---

# 📜 License

This project is intended for educational, research, and portfolio purposes.

```

This README reflects the application's sequential AI pipeline (tagline → blog → social posts → image → video), configurable brand tones, and use of OpenRouter/Gemini and RunwayML as implemented in your project. :contentReference[oaicite:1]{index=1} :contentReference[oaicite:2]{index=2} :contentReference[oaicite:3]{index=3}
