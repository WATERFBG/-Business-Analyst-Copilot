# Security Guidelines 🔒

## 🚨 Critical - Never Commit These:

**DO NOT commit:**
- ❌ `.env` files (with real API keys)
- ❌ API keys or tokens
- ❌ Passwords or credentials
- ❌ Private data files
- ❌ `.streamlit/secrets.toml`
- ❌ Database credentials

**Already protected by `.gitignore`:**
- ✅ `.env` - Environment files
- ✅ `data/*.csv` - Data files
- ✅ `.streamlit/` - Streamlit secrets
- ✅ Virtual environments

---

## 🔑 API Key Management

### Setting Up Locally (Safe)

1. **Create `.env` file** (NOT committed):
   ```
   GROQ_API_KEY=your_real_key_here
   LLM_PROVIDER=groq
   ```

2. **Use `.env.example`** (Safe to commit):
   ```
   GROQ_API_KEY=your_groq_api_key_here
   LLM_PROVIDER=groq
   ```

3. **Load in code safely**:
   ```python
   from dotenv import load_dotenv
   load_dotenv()  # Loads .env automatically
   api_key = os.getenv('GROQ_API_KEY')
   ```

### Deploying to Streamlit Cloud

1. Go to your app settings
2. Click **Secrets** → Add your API keys there
3. **Never** paste keys in code or commits
4. Streamlit loads them as environment variables

---

## ✅ Pre-Deployment Checklist

Before pushing to GitHub:

- [ ] `.env` is in `.gitignore`
- [ ] Run `git status` and verify no `.env` file shows
- [ ] No API keys in Python files
- [ ] No hardcoded credentials anywhere
- [ ] `requirements.txt` has no secrets
- [ ] `README.md` has no keys or passwords
- [ ] `.env.example` is safe (placeholder keys only)
- [ ] Run `git check-ignore .env` (should return `.env`)

---

## 🔍 Verify No Secrets Are Committed

Before pushing:

```bash
# Check for common patterns
git grep -i "api[_-]?key\|password\|secret" -- '*.py' '*.json' '*.md'

# Verify .env is ignored
git check-ignore .env

# See what would be committed
git status
```

---

## 🚀 GitHub Setup Steps

### Step 1: Initialize Git
```bash
cd e:\analyst copilot
git init
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### Step 2: Verify No Secrets
```bash
# Make sure .env is NOT listed
git status

# If .env is listed, remove it from tracking:
git rm --cached .env
```

### Step 3: Create First Commit
```bash
git add .
git status  # Double-check before committing!
git commit -m "Initial commit: Business Analyst Copilot"
```

### Step 4: Push to GitHub
```bash
# Add remote
git remote add origin https://github.com/YOUR-USERNAME/analyst-copilot.git

# Create main branch and push
git branch -M main
git push -u origin main
```

---

## 🛡️ Code Security Review

### ✅ Safe Code Patterns Used

```python
# ✅ Good: Uses environment variables
api_key = os.getenv('GROQ_API_KEY')

# ✅ Good: .env file (not committed)
from dotenv import load_dotenv
load_dotenv()

# ✅ Good: Error handling
try:
    response = client.chat.completions.create(...)
except Exception as e:
    st.error(f"Error: {str(e)}")
```

### ❌ Avoid These Patterns

```python
# ❌ Bad: Hardcoded key
api_key = "gsk_1234567890abcdef"

# ❌ Bad: In code comments
# My Groq key is gsk_...

# ❌ Bad: In README or docs
GROQ_API_KEY=gsk_1234567890abcdef
```

---

## 🔐 Additional Security Measures

### Input Validation
- ✅ File uploads validated (type checking)
- ✅ CSV/Excel parsing with error handling
- ✅ User input sanitized

### Data Protection
- ✅ No data stored on servers
- ✅ Local processing only
- ✅ Session-based storage (cleared on refresh)

### Dependencies
- ✅ Use requirements.txt for version pinning
- ✅ Regularly update packages
- ✅ Check for vulnerabilities: `pip-audit` or `safety check`

---

## 📋 GitHub Repository Settings

### Recommended Settings

1. **Branch Protection Rules**
   - Require pull request reviews
   - Dismiss stale reviews
   - Require status checks

2. **Secret Scanning**
   - Enable GitHub secret scanning
   - Alerts if keys are detected

3. **Dependabot**
   - Enable automatic dependency updates
   - Get security alerts

---

## ⚠️ If You Accidentally Committed Secrets

**IMMEDIATELY:**

1. Revoke the API key in Groq/OpenAI console
2. Create a new API key
3. Rewrite git history (or use `git-filter-repo`):
   ```bash
   git filter-repo --invert-paths --path .env
   git push --force-with-lease origin main
   ```

---

## 📚 Security Resources

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [GitHub Secret Scanning](https://docs.github.com/en/code-security/secret-scanning)
- [Groq API Security](https://console.groq.com/docs/security)
- [Streamlit Secrets Management](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/secrets-management)

---

## ✨ Summary

| What | Where | Status |
|------|-------|--------|
| API Keys | `.env` | 🔒 Protected (gitignored) |
| Example Keys | `.env.example` | ✅ Safe to commit |
| Code | `src/*.py` | ✅ No secrets |
| Config | `requirements.txt` | ✅ Safe |
| Data | `data/*.csv` | 🔒 Protected (gitignored) |

---

**Remember:** Security is ongoing. Regularly audit your code and keep dependencies updated! 🔐

