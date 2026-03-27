# 🚀 How to Push to GitHub

Your project is ready! Follow these simple steps to push to GitHub:

## Step 1: Create a GitHub Repository

1. Go to [github.com](https://github.com) and sign in (create account if needed)
2. Click **"+"** icon in top right → **"New repository"**
3. Name it: `voice-clone-demo` (or your preferred name)
4. Add description: `Lightweight voice cloning with Pocket TTS - 2.3x real-time speed`
5. Choose **Public** (so others can see it)
6. **DO NOT** initialize with README (we already have one!)
7. Click **"Create repository"**

## Step 2: Add GitHub Remote

Copy the HTTPS URL from your new GitHub repo, then run:

```bash
# Replace with YOUR username and repo URL
git remote add origin https://github.com/YOUR_USERNAME/voice-clone-demo.git

# Verify it worked
git remote -v
```

## Step 3: Push to GitHub

```bash
# Push the code to main branch
git branch -M main
git push -u origin main
```

**Done!** 🎉 Your repo is now on GitHub!

## Step 4 (Optional): Add More Description

After pushing, go to your GitHub repo and:
- Click ⚙️ **Settings**
- Add URL to your website (if you have one)
- Add topics: `voice-cloning`, `tts`, `pocket-tts`, `speech-synthesis`
- Enable GitHub Pages (optional, for documentation site)

## Verify Your Push

Check that everything is there:
```bash
# View your GitHub repo URL
git remote -v

# See commit history
git log --oneline
```

## Next Time You Make Changes

```bash
# After modifying files
git add .
git commit -m "Describe your changes here"
git push origin main
```

## Common Commands

```bash
# Check git status
git status

# View commit history
git log --oneline

# See what changed
git diff

# View files that will be committed
git diff --staged

# Edit last commit message (before pushing!)
git commit --amend -m "New message"

# Undo last commit (keeps changes)
git reset --soft HEAD~1

# Undo everything to last push
git reset --hard origin/main
```

---

**Troubleshooting:**

❌ **Authentication failed?**
- Make sure you have git installed: `git --version`
- Configure your credentials: `git config --global user.name "Your Name"`
- Use a Personal Access Token instead of password (GitHub now requires this)

❌ **Wrong repository URL?**
```bash
# Fix the remote URL
git remote rm origin
git remote add origin https://github.com/YOUR_USERNAME/voice-clone-demo.git
```

❌ **Pushed to wrong branch?**
```bash
# Create main branch and push
git branch -M main
git push -u origin main
```

✅ **All good!**
Your voice cloning project is now on GitHub ready for sharing! 🎙️
