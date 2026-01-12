# How to Upload to GitHub

## Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `alitata`
3. Description: `AI-powered personal assistant with multi-LLM support`
4. Choose: **Public**
5. Check: ✅ "Add a README file"
6. Click: "Create repository"

## Step 2: Upload Files

### Method A: Web Upload (Easiest)

1. You're now on your repository page
2. Click "Add file" → "Upload files"
3. Open the `alitata_complete` folder on your computer
4. Select ALL files and folders
5. Drag them to GitHub page
6. Wait for upload
7. Click "Commit changes"

### Method B: Git Command Line
```bash
cd alitata_complete
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/yourusername/alitata.git
git push -u origin main
```

## Step 3: Add Your API Key

1. On GitHub, click "Add file" → "Create new file"
2. Name: `.env`
3. Content:
```
LLM_PROVIDER=groq
GROQ_API_KEY=your-groq-key-here
```
4. Click "Commit"

⚠️ **Note:** For production, use GitHub Secrets instead!

## Step 4: Launch Codespace

1. Click green "Code" button
2. Click "Codespaces" tab  
3. Click "Create codespace on main"
4. Wait 30 seconds

## Step 5: Run Application

In Codespace terminal:
```bash
pip install -r requirements.txt
python api/main.py
```

Click "Open in Browser" when popup appears!

## Done!

Your app is now running online at:
`https://your-username-alitata-xxxxx.github.dev`

Add `/docs` to see API documentation!
