# Quick Start Guide 🚀

Get your Business Analyst Copilot up and running in 5 minutes!

## Step 1: Install Dependencies (1 min)

```bash
pip install -r requirements.txt
```

## Step 2: Get an API Key (2 min)

### Option A: Groq (Recommended - Free & Fast ⚡)
1. Go to [console.groq.com](https://console.groq.com)
2. Sign up for free
3. Create API key
4. Copy the key

### Option B: OpenAI (Paid ⭐)
1. Go to [platform.openai.com/api-keys](https://platform.openai.com/api-keys)
2. Create API key
3. Copy the key (requires credits)

## Step 3: Configure API Key (1 min)

1. Create `.env` file in the root directory (copy from `.env.example`)
2. Add your API key:

**For Groq:**
```
GROQ_API_KEY=your_api_key_here
LLM_PROVIDER=groq
```

**For OpenAI:**
```
OPENAI_API_KEY=your_api_key_here
LLM_PROVIDER=openai
```

## Step 4: Run the App (1 min)

```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

## Step 5: Upload & Analyze (Immediate)

1. Use the sidebar to upload your CSV or Excel file
2. Select an analysis type from the sidebar
3. Get instant insights!

---

## Example Analysis Workflow

1. **Upload** → Click upload button and select file
2. **Review Overview** → See data statistics
3. **View Dashboard** → Get executive summary
4. **Explore Insights** → See AI analysis
5. **Ask Questions** → Use Q&A feature
6. **View Visualizations** → Explore charts

## Sample Test Data

Create a test CSV file with this content:

```csv
Date,Product,Revenue,Units,Region
2024-01-01,ProductA,10000,50,North
2024-01-02,ProductB,15000,75,South
2024-01-03,ProductA,12000,60,East
2024-01-04,ProductC,8000,40,West
2024-01-05,ProductB,18000,90,North
```

## Common Questions

**Q: Which LLM should I use?**
A: Start with Groq - it's free, fast, and powerful!

**Q: Do I need credit card for Groq?**
A: No! Groq offers a free tier with generous limits.

**Q: Can I use my own LLM?**
A: Currently Groq and OpenAI are supported. You can modify `llm_handler.py` to add others.

**Q: What file sizes work best?**
A: 1MB - 50MB files work great. Larger files may be slower.

**Q: Can I process multiple files?**
A: Yes! Upload a new file anytime to start a new analysis.

---

Need help? Check the [README.md](README.md) for detailed documentation!
