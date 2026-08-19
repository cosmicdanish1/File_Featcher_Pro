# 🚀 Ultimate Bastion Fetcher Pro

## Premium SSH/SFTP Client with Luxury UI

A professional-grade file transfer application for accessing private servers through bastion/gateway hosts.

## ✨ Features

### 🎯 Core Features
- ✅ **Bastion/Gateway Tunneling** - Connect to private servers through jump hosts
- ✅ **Auto PEM Finder** - Automatically discovers SSH keys on your system
- ✅ **Connection Profiles** - Save and manage multiple server configurations
- ✅ **Download History** - Track all file transfers with timestamps
- ✅ **Progress Tracking** - Real-time progress bars with speed/ETA
- ✅ **Multiple File Download** - Download multiple files with wildcards
- ✅ **Recursive Downloads** - Download entire directories
- ✅ **Auto-Retry** - Automatically retry failed downloads

### 🎨 Premium UI
- 🌈 **Luxury Color Scheme** - Indigo/Purple gradient design
- 🎭 **Dark Mode** - Easy on the eyes
- ✨ **Smooth Animations** - Hover effects and transitions
- 📊 **Dashboard** - Overview of stats and quick actions
- 🔍 **Smart Search** - Find PEM files and remote files quickly
- 📱 **Modern Layout** - Sidebar navigation with cards

### 🔐 Security
- 🔑 **SSH Key Authentication** - Secure key-based auth
- 🛡️ **No Password Storage** - Keys never saved in profiles
- 🔒 **Encrypted Connections** - All transfers over SSH

## 📦 Installation

```bash
# Install dependencies
pip install -r requirements_ultimate.txt

# Run the app
python ultimate_bastion_fetcher.py
```

## 🎯 Quick Start

1. **Launch the app** - Run `python ultimate_bastion_fetcher.py`
2. **Find PEM Files** - Click "Find PEM Files" to auto-discover SSH keys
3. **Quick Connect** - Go to Quick Connect and fill in server details
4. **Auto-Find Keys** - Click "🔍 Auto-Find" buttons to use discovered keys
5. **Connect & Fetch** - Click the big button to download files!

## 📖 User Guide

### Dashboard
- View statistics and recent activity
- Quick access to all features
- Connection status indicator

### Quick Connect
- **Load Profile** - Select saved connection profile
- **Gateway Config** - Enter bastion host details
- **Private Server** - Enter target server details
- **Auto-Find PEM** - Automatically find and select SSH keys
- **Test Connection** - Test gateway before full connection
- **Progress Log** - Real-time connection and download progress

### PEM Finder
- **Auto-Scan** - Scans your entire system for .pem files
- **Search** - Filter results by filename
- **Copy Path** - Copy file path to clipboard
- **Use for Connection** - Directly use in Quick Connect

### Profiles
- **Save Profiles** - Store connection configurations
- **Quick Load** - One-click profile loading
- **Manage** - Edit or delete saved profiles

### History
- **View All Downloads** - Complete download history
- **Timestamps** - When each file was downloaded
- **Status** - Success/failure for each transfer

### Settings
- **Theme** - Dark/Light/System mode
- **Preferences** - Customize app behavior

## 🔧 Building EXE

```bash
# Install PyInstaller
pip install pyinstaller

# Build executable
pyinstaller --onefile --windowed --name "UltimateBastionFetcher" ultimate_bastion_fetcher.py

# EXE will be in dist/ folder
```

## 🎨 Color Scheme

- **Primary**: Indigo (#6366f1)
- **Secondary**: Purple (#8b5cf6)
- **Accent**: Pink (#ec4899)
- **Success**: Green (#10b981)
- **Warning**: Amber (#f59e0b)
- **Error**: Red (#ef4444)

## 📁 File Structure

```
ultimate_bastion_fetcher.py    # Main application
ssh_manager.py                  # SSH/SFTP connection handler
file_operations.py              # File transfer operations
pem_finder.py                   # Auto PEM file discovery
config_manager.py               # Profiles & settings
ui_components.py                # Reusable UI components
ui_dashboard.py                 # Dashboard view
ui_quick_connect.py             # Connection interface
ui_pem_finder.py                # PEM finder interface
ui_profiles.py                  # Profile management
ui_history.py                   # Download history
ui_settings.py                  # Settings panel
ui_file_browser.py              # Remote file browser
ui_upload.py                    # File upload
ui_download_queue.py            # Download queue
```

## 🚀 Advanced Features

### Auto PEM Finder
The app automatically scans common locations for SSH keys:
- Home directory
- Documents folder
- Downloads folder
- .ssh directory
- C:/ and D:/ drives

### Connection Profiles
Save complete connection configurations including:
- Gateway host, user, and key
- Private server host, user, and key
- Last used timestamp

### Smart Progress Tracking
- Real-time progress bars
- File-by-file status
- Success/failure indicators
- Detailed logs

## 🎯 Use Cases

- **DevOps** - Access production servers through bastion hosts
- **Data Engineers** - Download data files from private databases
- **System Admins** - Manage files across multiple servers
- **Security Teams** - Secure file transfers through jump hosts

## 🔒 Security Best Practices

1. **Use SSH Keys** - Always prefer key-based authentication
2. **Protect Keys** - Keep .pem files secure (chmod 600 on Linux/Mac)
3. **Regular Rotation** - Rotate SSH keys periodically
4. **Audit Logs** - Review download history regularly

## 💡 Tips & Tricks

- **Wildcards** - Use `*.csv` to download all CSV files
- **Multiple Files** - Separate paths with commas
- **Test First** - Use "Test Gateway Connection" before full connect
- **Save Profiles** - Save frequently used connections
- **Auto-Find** - Let the app find your PEM files automatically

## 🐛 Troubleshooting

### Connection Issues
- Verify gateway host and port
- Check SSH key file permissions
- Ensure gateway can reach private server
- Test gateway connection first

### PEM Finder Issues
- Run as administrator for full system scan
- Manually browse if auto-find doesn't work
- Check file extensions (.pem, .key)

### Download Issues
- Verify remote file paths
- Check disk space
- Ensure write permissions in download folder

## 📝 License

This is a premium version of the Bastion File Fetcher.

## 🙏 Credits

Built with:
- **CustomTkinter** - Modern UI framework
- **Paramiko** - SSH/SFTP library
- **Python** - Programming language

---

**Made with ❤️ for DevOps and System Administrators**
