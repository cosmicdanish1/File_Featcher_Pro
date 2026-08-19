# 🚀 Quick Start Guide

## Get Started in 3 Minutes!

### Step 1: Install Dependencies (30 seconds)
```bash
pip install -r requirements_ultimate.txt
```

### Step 2: Run the App (10 seconds)
```bash
python ultimate_bastion_fetcher.py
```
Or double-click: `run_ultimate.bat`

### Step 3: Use the App (2 minutes)

#### A. Find Your PEM Files Automatically 🔍
1. Click **"🔍 Find PEM Files"** in sidebar
2. Click **"🔄 Scan System"** button
3. Wait for scan to complete (finds all .pem files)
4. See all your SSH keys listed!

#### B. Quick Connect 🚀
1. Click **"🔗 Quick Connect"** in sidebar
2. Fill in Gateway details:
   - Gateway Host: `52.89.10.241`
   - Gateway User: `ec2-user`
   - Click **"🔍 Auto-Find"** to select gateway key
3. Fill in Private Server details:
   - Private Host: `10.1.1.19`
   - Private User: `ubuntu`
   - Click **"🔍 Auto-Find"** to select private key
4. Enter remote file path: `file.csv`
5. Select download folder
6. Click **"🚀 Connect & Fetch Files"**
7. Watch the magic happen! ✨

## 🎯 Key Features to Try

### 1. Auto PEM Finder
- Scans your entire computer
- Finds all SSH keys automatically
- One-click selection

### 2. Save Profiles
- Save your connection settings
- Quick load next time
- No re-entering details

### 3. Download History
- See all past downloads
- Track success/failures
- Timestamps included

### 4. Multiple Files
- Use wildcards: `*.csv`
- Comma-separated: `file1.csv, file2.txt`
- Download folders recursively

## 🎨 UI Navigation

- **📊 Dashboard** - Overview and stats
- **🔗 Quick Connect** - Main connection interface
- **📁 File Browser** - Browse remote files
- **⬆️ Upload Files** - Upload to server
- **📥 Download Queue** - Manage downloads
- **💾 Profiles** - Saved connections
- **📜 History** - Download history
- **🔍 Find PEM Files** - Auto-discover keys
- **⚙️ Settings** - App preferences

## 🔥 Pro Tips

1. **Test Gateway First** - Use "Test Gateway Connection" button
2. **Save Profiles** - Save frequently used connections
3. **Use Auto-Find** - Let the app find your PEM files
4. **Check History** - Review past downloads
5. **Wildcards** - Download multiple files at once

## 🐛 Troubleshooting

### App Won't Start?
```bash
# Reinstall dependencies
pip install --upgrade -r requirements_ultimate.txt
```

### Can't Find PEM Files?
- Run app as administrator
- Or manually browse for .pem files

### Connection Failed?
- Check gateway host/IP
- Verify SSH key file exists
- Test gateway connection first

## 📦 Build EXE for Others

```bash
# Run the build script
build_ultimate_exe.bat

# Share the EXE
dist/UltimateBastionFetcher.exe
```

The EXE is standalone - no Python or dependencies needed!

## 🎉 That's It!

You're ready to use the Ultimate Bastion Fetcher Pro!

Enjoy the luxury UI and powerful features! ✨
