# 🚀 Push to GitHub - Quick Guide

## ✅ Local Git Setup Complete!

Your project is already committed locally:
```
✅ Git initialized
✅ All files added
✅ Committed: "Initial commit: Project Zero-Cost AI Call Center"
✅ 10 files ready to push
```

---

## Next Steps: Create GitHub Repository & Push

### Option 1: Via GitHub Website (Recommended)

**Step 1: Create Repository**

1. **Log in to GitHub:** https://github.com/login
2. **Create new repo:** https://github.com/new
3. **Fill in details:**
   - **Repository name:** `callcentre` (or `project-zero-cost`)
   - **Description:** "Zero-cost AI call center with Gemini 2.5 Flash + LiveKit"
   - **Visibility:** ✅ **Public** (required for free GitHub Container Registry)
   - ❌ **Do NOT** check "Add README" (we already have one!)
   - ❌ **Do NOT** check "Add .gitignore" (we already have one!)
   - ❌ **Do NOT** choose a license yet
4. **Click:** "Create repository"

**Step 2: Push Your Code**

After creating the repo, GitHub will show you a "Quick setup" page. Run these commands in your terminal:

```bash
# Navigate to project directory (if not already there)
cd d:\antigravity-projects\callcentre

# Add GitHub remote (replace YOUR_USERNAME with your GitHub username)
git remote add origin https://github.com/YOUR_USERNAME/callcentre.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

**Example** (if your GitHub username is `johndoe`):
```bash
git remote add origin https://github.com/johndoe/callcentre.git
git branch -M main
git push -u origin main
```

---

### Option 2: Via GitHub CLI (if installed)

```bash
# Create repo and push in one go
gh repo create callcentre --public --source=. --remote=origin --push
```

---

## What Gets Pushed

✅ **Safe files:**
- `agent.py` - Your AI agent code
- `mock_database.json` - Test data
- `requirements.txt` - Dependencies
- `Dockerfile` - Container configuration
- `azure_deploy.sh` - Deployment script
- `.github/workflows/deploy.yml` - CI/CD pipeline
- `README.md` - Documentation
- `TESTING.md` - Testing guide
- `.env.example` - Environment template
- `.gitignore` - Git exclusions

❌ **Excluded** (via `.gitignore`):
- `.env` - Your actual credentials (kept secret!)
- `.venv/` - Virtual environment
- `__pycache__/` - Python bytecode

---

## After Pushing: Setup GitHub Secrets

To enable CI/CD deployment, add these secrets to your GitHub repository:

1. **Go to:** `Settings` → `Secrets and variables` → `Actions`
2. **Click:** "New repository secret"
3. **Add these secrets:**

| Secret Name | Value |
|-------------|-------|
| `GEMINI_API_KEY` | `AIzaSyDhrGDUyg3RWAcI5DxexVfTEMVpNxd_QKU` |
| `LIVEKIT_URL` | `wss://callcentre-xlv6nsee.livekit.cloud` |
| `LIVEKIT_API_KEY` | `APIYYFrijAdhXxr` |
| `LIVEKIT_API_SECRET` | `oEeHawuv1ySuv6peJ0WQ50BqAm2pbobTxkHaeINJBA6A` |
| `AZURE_CREDENTIALS` | *(Create Azure service principal - see README.md)* |

---

## Troubleshooting

### "remote origin already exists"
```bash
git remote remove origin
git remote add origin https://github.com/YOUR_USERNAME/callcentre.git
```

### "Permission denied" when pushing
- Use HTTPS URL (as shown above), OR
- Setup SSH keys: https://docs.github.com/en/authentication/connecting-to-github-with-ssh

### "Updates were rejected"
```bash
git pull origin main --rebase
git push -u origin main
```

---

## What Happens Next?

Once pushed to GitHub:
1. ✅ Your code is backed up and version controlled
2. ✅ Others can see your project (if public)
3. ✅ GitHub Actions CI/CD will run on push to `main`
4. ✅ Docker image will be built and pushed to GitHub Container Registry
5. ✅ (Optional) Auto-deploy to Azure Container Apps if secrets are configured

---

**Ready to push?** Just replace `YOUR_USERNAME` in the commands above and run them!
