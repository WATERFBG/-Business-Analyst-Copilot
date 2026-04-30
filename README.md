# Business Analyst Copilot 📊

## What is This? 🤔

**Business Analyst Copilot** is a smart app that analyzes your data for you using AI. You upload a spreadsheet (Excel or CSV), and the app automatically:

- 📊 Shows you a summary of your data
- 🔍 Finds interesting patterns and trends
- 💡 Suggests what to do with your data
- 📈 Creates beautiful charts and graphs
- 💬 Answers questions about your data
- 📑 Generates a complete report

**Think of it as having a data analyst working with you instantly!**

---

## What Can You Do With It? 🎯

### Scenario 1: Sales Manager
You have monthly sales data in a CSV file.
- Upload your file → See which products sell best
- Get insights → Understand seasonal trends
- Ask questions → "Which region has lowest sales?"
- Get recommendations → "Focus on region X in Q3"

### Scenario 2: HR Professional
You have employee performance data.
- Upload your file → See overall performance trends
- Visualize → Charts showing top performers
- Ask questions → "Who might need training?"
- Export insights → Share with leadership

### Scenario 3: Finance Analyst
You have quarterly financial data.
- Upload your file → Get financial health overview
- Find patterns → See profit trends
- Identify issues → Spot anomalies
- Make decisions → Data-backed recommendations

---

## Quick Start (5 Minutes) ⚡

### 1. Install (1 minute)
```bash
pip install -r requirements.txt
```

### 2. Get Free API Key (2 minutes)
Go to: **[console.groq.com](https://console.groq.com)**
1. Click "Sign Up"
2. Complete registration
3. Click "API Keys" on left menu
4. Click "Create API Key"
5. Copy the key

### 3. Set Up Configuration (1 minute)
Create a file called `.env` in this folder with:
```
GROQ_API_KEY=paste_your_key_here
LLM_PROVIDER=groq
```

### 4. Run the App (1 minute)
```bash
streamlit run app.py
```
Opens at: **http://localhost:8501**

### 5. Upload & Analyze
1. Click "Upload" button in the sidebar
2. Pick your CSV or Excel file
3. Choose what you want (Dashboard, Insights, etc.)
4. Get instant analysis! ✨

---

## Features Explained 🎁

### 📊 Dashboard
See a summary of your data at a glance:
- Total rows & columns
- Missing data info
- Quality score
- Key statistics

**Best for:** Quick overview in meetings

### 🔍 Insights & Trends
AI analyzes your data and tells you:
- Important patterns it found
- Trends over time
- Things that look unusual
- Business recommendations

**Best for:** Understanding your data deeply

### 📈 Visualizations
Pretty charts and graphs showing:
- Distribution (how data spreads)
- Correlation (what's related)
- Trends (going up or down?)
- Missing data patterns

**Best for:** Presenting to others

### 💬 Ask Questions
Ask anything about your data in plain English:
- "What's the highest value?"
- "Which region performs best?"
- "Show me the trend"
- "Why is this important?"

Get answers instantly with relevant data!

**Best for:** Specific questions you want answered

### 📑 Full Report
Everything in one place:
- Dashboard + Insights + Visualizations
- Professional layout
- All analysis in one view

**Best for:** Sharing comprehensive analysis

---

## File Types You Can Use 📁

| Format | Example | Works? |
|--------|---------|--------|
| CSV | `sales.csv` | ✅ Yes |
| Excel | `report.xlsx` | ✅ Yes |
| Excel (old) | `data.xls` | ✅ Yes |
| Text | `data.txt` | ❌ No |
| JSON | `data.json` | ❌ No |

**CSV/Excel must have columns with data names in the first row!**

Example of what works:
```
Name,Age,Salary,Department
John,35,50000,Sales
Jane,28,60000,Engineering
```

---

## How Does the AI Work? 🤖

This app uses **Groq** or **OpenAI** to analyze your data:

### Groq (Recommended)
- 💰 **Free** - No credit card needed
- ⚡ **Fast** - Results in seconds
- 🎯 **Smart** - Latest AI model
- 🔑 **Easy** - Simple setup

### OpenAI
- 💳 **Paid** - Uses credits
- 🧠 **Powerful** - Very advanced
- ⏱️ **Slower** - But very accurate
- 🔑 **Alternative** - If Groq is down

**Recommendation:** Start with Groq (it's free!)

---

## Setting Up API Keys 🔐

### For Groq (Free & Recommended)

1. Go to https://console.groq.com
2. Click "Sign Up" (takes 2 minutes)
3. Once logged in, click "API Keys" on the left
4. Click "Create API Key"
5. Copy the key (looks like: `gsk_abc123...`)
6. Create `.env` file in this folder:
   ```
   GROQ_API_KEY=gsk_abc123...
   LLM_PROVIDER=groq
   ```

### For OpenAI (Paid)

1. Go to https://platform.openai.com/api-keys
2. Log in with your account
3. Click "Create new secret key"
4. Copy the key
5. Create `.env` file:
   ```
   OPENAI_API_KEY=sk_abc123...
   LLM_PROVIDER=openai
   ```

**⚠️ IMPORTANT:** Never share these keys! Keep them secret!

---

## Common Questions ❓

### Q: Do I need Python knowledge?
**A:** No! Just upload a file and click buttons.

### Q: How much does it cost?
**A:** Groq is completely FREE. OpenAI charges for usage.

### Q: What file size works best?
**A:** 100 KB to 50 MB works great. Very large files might be slow.

### Q: Can I use my own data?
**A:** Yes! Any CSV or Excel file works.

### Q: Is my data private?
**A:** Yes! Data stays on your computer. Nothing is saved.

### Q: Can I share this with others?
**A:** Yes! It's open source on GitHub.

### Q: What if I get an error?
**A:** Check the TROUBLESHOOTING section below.

---

## Troubleshooting 🆘

### Error: "Unsupported file format"
**Solution:** Make sure you have:
- A `.csv` or `.xlsx` file (not `.txt` or `.pdf`)
- Column names in the first row
- At least 2 rows of data

**Test it:** Use the sample data generator:
```bash
python generate_sample_data.py
```

### Error: "API Key not found"
**Solution:**
1. Create `.env` file in the same folder as `app.py`
2. Add your API key to the file
3. Restart the app (close browser & run `streamlit run app.py` again)

### Error: "Connection timeout"
**Solution:**
- Check your internet connection
- Verify API key is valid
- Try refreshing the page (press R in Streamlit)

### App loads but data won't upload
**Solution:**
1. Try a smaller file first
2. Ensure file is CSV or Excel
3. Check file doesn't have special characters in name

### Visualizations don't show
**Solution:**
- Not all data types work for all charts
- Try a different visualization type
- Use Q&A feature to analyze the data

---

## Sample Datasets 📚

Want to test before using real data? Generate samples:

```bash
python generate_sample_data.py
```

Creates 4 test files in `data/` folder:
1. **sales_sample.csv** - Sales transactions
2. **customers_sample.csv** - Customer info
3. **financials_sample.csv** - Financial metrics
4. **performance_sample.csv** - Employee performance

Perfect for trying all features!

---

## What Each Tool Does 🛠️

| File | What It Does |
|------|-------------|
| `app.py` | The main app (run this!) |
| `data_processor.py` | Loads and analyzes your data |
| `llm_handler.py` | Talks to AI (Groq/OpenAI) |
| `visualizer.py` | Creates charts and graphs |
| `.env.example` | Template for settings |
| `requirements.txt` | List of tools needed |

---

## Tips for Best Results 💡

### When Uploading Data:
- ✅ Use clean data (fix obvious errors first)
- ✅ Include column names
- ✅ Keep file size reasonable
- ❌ Don't upload personal information

### When Using Features:
- ✅ Start with Dashboard for overview
- ✅ Then try Insights for details
- ✅ Ask specific questions in Q&A
- ✅ Use Visualizations for presentations

### When Asking Questions:
- ✅ Be specific: "Which region has highest sales?"
- ✅ Ask about numbers: "What's the average?"
- ❌ Don't ask vague: "Tell me stuff"

---

## Next Steps 🚀

1. **First time?** → Follow "Quick Start" above
2. **Have questions?** → Check "Common Questions"
3. **Got errors?** → Check "Troubleshooting"
4. **Want to help?** → See CONTRIBUTING section
5. **Want to deploy?** → Check GITHUB_PUSH.md
6. **Want details?** → Check DEVELOPMENT.md

---

## Security & Privacy 🔒

- ✅ Your data stays on your computer
- ✅ Nothing is saved to servers
- ✅ API keys never exposed
- ✅ No tracking or analytics
- ✅ Open source code (you can review it)

See [SECURITY.md](SECURITY.md) for more details.

---

## Contributing 🤝

Found a bug? Have an idea? We'd love your help!

1. Go to GitHub and click "Issues"
2. Click "New Issue"
3. Describe what's wrong or your idea
4. We'll respond soon!

---

## License 📄

This project is **free to use and modify** under the MIT License.

You can:
- ✅ Use for personal projects
- ✅ Use for business
- ✅ Modify the code
- ✅ Share with others

Just keep the license notice!

---

## Need Help? 💬

**Getting started?**
→ Read [QUICKSTART.md](QUICKSTART.md)

**Want all details?**
→ Read this README

**Setting up API keys?**
→ Check section above or [QUICKSTART.md](QUICKSTART.md)

**Want to push to GitHub?**
→ Check [GITHUB_PUSH.md](GITHUB_PUSH.md)

**For developers:**
→ Check [DEVELOPMENT.md](DEVELOPMENT.md)

---

## Made With ❤️

Built by developers for business analysts, managers, and anyone who wants instant data insights without being a data scientist.

**Start analyzing your data today!** 🚀

---

**Last Updated:** April 2026  
**Version:** 1.0.0  
**Status:** Production Ready ✨

## Changelog 📝

### Version 1.0.0
- Initial release
- Dashboard, Insights, Visualizations, Q&A features
- Groq and OpenAI support
- CSV and Excel file support

---

**Made with ❤️ for Data Analysts and Business Intelligence Professionals**
