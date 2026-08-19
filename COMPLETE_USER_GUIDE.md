# 🎉 File Fetcher Pro - Complete User Guide

## ✨ Features

### ✅ What This App Does

1. **Connect** to servers through gateway (bastion host)
2. **Browse** files on remote server
3. **Download** files from server to your computer
4. **Upload** files from your computer to server
5. **Save Profiles** for quick access to different servers
6. **View Logs** of all activities

## 🚀 Quick Start

### First Time Setup

1. **Run the app**
   ```bash
   py final_file_fetcher.py
   ```
   Or double-click: `RUN_FINAL_APP.bat`

2. **Fill in connection details**
   
   **Left side - Gateway Server:**
   - Host: Your gateway IP (e.g., 52.89.10.241)
   - User: Your username (e.g., ec2-user)
   - Key File: Click 📁 to select .pem file

   **Left side - Private Server:**
   - Host: Your private server IP (e.g., 10.1.1.19)
   - User: Your username (e.g., ubuntu)
   - Key File: Click 📁 to select .pem file

3. **Save as profile**
   - Click "Save" button (top left)
   - Enter profile name (e.g., "Production")
   - Click OK

4. **Connect**
   - Click "🔗 Connect to Server"
   - Watch logs for connection progress
   - Status changes to "● Connected" (green)

5. **You're ready!**

### Daily Use

1. **Open app**
2. **Select profile** from dropdown
3. **Click "Load"**
4. **Click "🔗 Connect to Server"**
5. **Browse, download, or upload files**

## 📖 Detailed Guide

### Profile Management

#### Save a Profile
1. Fill in all connection details
2. Click "Save" button
3. Enter a name (e.g., "Server A", "Production", "Testing")
4. Profile saved! ✓

#### Load a Profile
1. Click dropdown at top
2. Select profile name
3. Click "Load" button
4. All fields auto-fill ✓

#### Delete a Profile
1. Select profile from dropdown
2. Click "Delete" button (red)
3. Confirm deletion
4. Profile removed ✓

### Connecting to Server

1. **Make sure profile is loaded** (or fields are filled)
2. **Click "🔗 Connect to Server"**
3. **Watch the logs:**
   ```
   🔄 Connecting to gateway...
   ✓ Connected to gateway
   🔄 Creating tunnel to 10.1.1.19...
   ✓ Tunnel created
   🔄 Connecting to private server...
   ✓ Connected to private server
   🔄 Opening SFTP session...
   ✓ SFTP session opened
   📂 Browsing /home/ubuntu...
   ✓ Found 5 items
   ```
4. **Status shows "● Connected" (green)**
5. **Files appear in the list**

### Browsing Files

#### Navigate Folders
- **Double-click** a folder (📁) to open it
- **Click "⬆️ Up"** to go to parent directory
- **Type path** in Path field and click "📁 Browse"
- **Click "🔄 Refresh"** to reload current directory

#### File List Shows
- **📁 Folders** - Listed first
- **📄 Files** - Listed after folders
- **Type** - DIR or FILE
- **Size** - File size (KB, MB, GB)
- **Modified** - Last modified date/time

### Downloading Files

1. **Click on a file** (single click to select)
2. **Click "⬇️ Download Selected File"** button
3. **Choose where to save** the file
4. **Watch progress** in logs:
   ```
   ⬇️ Downloading filename.csv...
   Progress: 10% (1.2 MB/12.0 MB)
   Progress: 50% (6.0 MB/12.0 MB)
   Progress: 100% (12.0 MB/12.0 MB)
   ✓ Downloaded to: D:/Downloads/filename.csv
   ```
5. **Success message** appears
6. **File is on your computer!** ✓

### Uploading Files

1. **Navigate** to the folder where you want to upload
2. **Click "⬆️ Upload File to Server"** button
3. **Select file** from your computer
4. **Confirm upload** (shows local and remote paths)
5. **Watch progress** in logs:
   ```
   ⬆️ Uploading document.pdf...
   Progress: 10% (500 KB/5.0 MB)
   Progress: 50% (2.5 MB/5.0 MB)
   Progress: 100% (5.0 MB/5.0 MB)
   ✓ Uploaded to: /home/ubuntu/document.pdf
   ```
6. **File list refreshes** automatically
7. **New file appears** in the list ✓

### Activity Logs

The log section at the bottom shows:
- **Timestamps** - When each action occurred
- **Connection status** - Connection progress
- **File operations** - Downloads and uploads
- **Progress** - Transfer progress
- **Errors** - If something goes wrong

**Clear logs:**
- Click "Clear" button in log section

### Disconnecting

1. **Click "🔌 Disconnect"** button
2. **Connection closes**
3. **Status shows "● Not Connected" (red)**
4. **File list clears**

## 🎯 Common Tasks

### Task 1: Download a File
```
1. Connect to server
2. Navigate to file location
3. Click on file
4. Click "Download" button
5. Choose save location
6. Done!
```

### Task 2: Upload a File
```
1. Connect to server
2. Navigate to destination folder
3. Click "Upload" button
4. Select file from computer
5. Confirm upload
6. Done!
```

### Task 3: Switch Between Servers
```
1. Disconnect from current server
2. Select different profile
3. Click "Load"
4. Click "Connect"
5. Now on different server!
```

### Task 4: Save New Server Profile
```
1. Fill in connection details
2. Test connection (click Connect)
3. If successful, click "Save"
4. Enter profile name
5. Profile saved for future use!
```

## 💡 Tips & Tricks

### Profiles
- **Save multiple profiles** for different servers
- **Use descriptive names** (e.g., "Production DB", "Test Server")
- **Load before connecting** to auto-fill all fields

### Navigation
- **Double-click folders** - Fastest way to navigate
- **Use "Up" button** - Quick way to go back
- **Type full paths** - Direct navigation to any folder

### Downloads
- **Select file first** - Single click to highlight
- **Then click download** - Separate action
- **Watch logs** - See progress and confirm success

### Uploads
- **Navigate first** - Go to destination folder
- **Then upload** - File goes to current directory
- **Confirm dialog** - Shows exactly where file will go

### Logs
- **Check logs** - See what's happening
- **Timestamps** - Track when things occurred
- **Clear regularly** - Keep logs clean

## 🐛 Troubleshooting

### Connection Issues

**Problem:** Can't connect to gateway
- ✓ Check gateway host IP is correct
- ✓ Verify username is correct
- ✓ Ensure .pem file path is correct
- ✓ Check network connection
- ✓ Verify gateway server is running

**Problem:** Can't connect to private server
- ✓ Check private host IP is correct
- ✓ Verify username is correct
- ✓ Ensure .pem file path is correct
- ✓ Check gateway can reach private server

**Problem:** "Key file not found"
- ✓ Click 📁 button to browse for file
- ✓ Make sure file exists at that location
- ✓ Check file permissions

### File Operations

**Problem:** Can't see files
- ✓ Make sure you're connected (green status)
- ✓ Click "Refresh" button
- ✓ Try different path (e.g., /home/ubuntu)

**Problem:** Download button disabled
- ✓ Connect to server first
- ✓ Status must show "Connected"

**Problem:** Can't download file
- ✓ Select a FILE (not folder)
- ✓ Check you have write permissions locally
- ✓ Verify enough disk space

**Problem:** Upload fails
- ✓ Check you have write permissions on server
- ✓ Verify destination folder exists
- ✓ Check file isn't too large

### Profile Issues

**Problem:** Profile not loading
- ✓ Select profile from dropdown
- ✓ Click "Load" button
- ✓ Check profile was saved correctly

**Problem:** Can't save profile
- ✓ Fill in all required fields
- ✓ Enter a unique profile name
- ✓ Check you have write permissions

## 📦 Building EXE

### For Distribution

Want to share with others who don't have Python?

```bash
# Run the build script
BUILD_FINAL_EXE.bat
```

This creates: `dist/FileFetcherPro.exe`

**EXE Features:**
- ✅ Single file (~25-30 MB)
- ✅ No Python needed
- ✅ No installation required
- ✅ Just double-click and run
- ✅ All features included

**Share the EXE:**
1. Copy `dist/FileFetcherPro.exe`
2. Send to users
3. They double-click to run
4. That's it!

## 🎨 UI Overview

```
┌──────────────────────────────────────────────────────────┐
│  LEFT SIDE                │  RIGHT SIDE                   │
│  (Connection & Profiles)  │  (Files & Logs)               │
├───────────────────────────┼───────────────────────────────┤
│  🚀 File Fetcher Pro      │  📂 Remote Files              │
│                           │                               │
│  📁 Connection Profile    │  Path: /home/ubuntu           │
│  [Dropdown ▼] [Load]      │  [📁 Browse] [⬆️ Up] [🔄]     │
│  [Save] [Delete]          │                               │
│                           │  ┌─────────────────────────┐  │
│  🌐 Gateway Server        │  │ 📁 folder1              │  │
│  Host: [____________]     │  │ 📁 folder2              │  │
│  User: [____________]     │  │ 📄 file1.csv  1.2 MB    │  │
│  Key:  [____________] 📁  │  │ 📄 file2.txt  500 KB    │  │
│                           │  └─────────────────────────┘  │
│  🖥️ Private Server        │                               │
│  Host: [____________]     │  [⬇️ Download] [⬆️ Upload]    │
│  User: [____________]     │                               │
│  Key:  [____________] 📁  │  📋 Activity Log              │
│                           │  ┌─────────────────────────┐  │
│  [🔗 Connect to Server]   │  │ [10:30] ✓ Connected     │  │
│  ● Connected              │  │ [10:31] 📂 Browsing...  │  │
│                           │  │ [10:32] ⬇️ Downloading  │  │
│                           │  └─────────────────────────┘  │
└───────────────────────────┴───────────────────────────────┘
```

## 🎉 Summary

**File Fetcher Pro includes:**
- ✅ Save/Load connection profiles
- ✅ Connect through gateway to private servers
- ✅ Browse remote files and folders
- ✅ Download files from server
- ✅ Upload files to server
- ✅ Activity logs with timestamps
- ✅ Modern, easy-to-use interface
- ✅ Build as standalone EXE

**Perfect for:**
- DevOps engineers
- System administrators
- Data engineers
- Anyone needing secure file transfers

**Ready to use!** 🚀
