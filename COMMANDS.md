# 🚀 Quick Command Reference

## ✅ Your System Uses: `py` command

## 🎯 Run the App

### Method 1: Batch File (Easiest)
```bash
run_ultimate.bat
```
Just double-click this file!

### Method 2: Command Line
```bash
py ultimate_bastion_fetcher.py
```

### Method 3: Test First
```bash
TEST_APP.bat
```
Checks everything before running

## 📦 Build EXE for Distribution

```bash
build_ultimate_exe.bat
```

This creates: `dist/UltimateBastionFetcher.exe`

## 🔧 Install/Update Dependencies

```bash
py -m pip install -r requirements_ultimate.txt
```

Or upgrade:
```bash
py -m pip install --upgrade -r requirements_ultimate.txt
```

## 🧪 Test Installation

```bash
py -c "import customtkinter; print('OK')"
py -c "import paramiko; print('OK')"
```

## 📊 Check Python Version

```bash
py --version
```

## 🎨 App Features to Try

1. **Launch App**: `py ultimate_bastion_fetcher.py`
2. **Click**: "🔍 Find PEM Files" in sidebar
3. **Click**: "🔄 Scan System" button
4. **Wait**: For scan to complete
5. **See**: All your SSH keys listed!
6. **Go to**: "🔗 Quick Connect"
7. **Click**: "🔍 Auto-Find" buttons
8. **Select**: Your PEM files
9. **Fill**: Server details
10. **Click**: "🚀 Connect & Fetch Files"

## 🐛 Troubleshooting

### Python Not Found?
```bash
# Check if py works
py --version

# If not, install Python from python.org
```

### Dependencies Missing?
```bash
py -m pip install customtkinter paramiko
```

### App Won't Start?
```bash
# Run test script
TEST_APP.bat

# Or reinstall
py -m pip uninstall customtkinter paramiko
py -m pip install customtkinter paramiko
```

### Build EXE Failed?
```bash
# Install PyInstaller
py -m pip install pyinstaller

# Try again
build_ultimate_exe.bat
```

## 📝 File Locations

- **App**: `ultimate_bastion_fetcher.py`
- **Config**: `~/.bastion_fetcher/`
- **Profiles**: `~/.bastion_fetcher/profiles.json`
- **History**: `~/.bastion_fetcher/history.json`
- **Settings**: `~/.bastion_fetcher/settings.json`

## 🎯 Quick Actions

| Action | Command |
|--------|---------|
| Run App | `py ultimate_bastion_fetcher.py` |
| Test | `TEST_APP.bat` |
| Build EXE | `build_ultimate_exe.bat` |
| Install Deps | `py -m pip install -r requirements_ultimate.txt` |
| Check Python | `py --version` |

## 🔥 Pro Tips

1. **Use Batch Files** - Just double-click!
2. **Test First** - Run `TEST_APP.bat` before anything
3. **Build Once** - Create EXE and share with others
4. **No Python Needed** - EXE works standalone

## ✨ That's It!

Your app is running and ready to use! 🎉

**Current Status**: ✅ WORKING PERFECTLY

Just run: `py ultimate_bastion_fetcher.py`
