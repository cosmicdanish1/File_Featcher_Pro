# Enhanced File Fetcher Pro

## Overview
An advanced SSH/SFTP client with a modern GUI, rebuilt and enhanced from the original FileFetcher application.

## Original App Analysis
The original `FileFetcher.exe` was a Python application built with:
- **CustomTkinter** - Modern UI framework
- **Paramiko** - SSH/SFTP library
- **PyInstaller** - Packaged as executable
- **Class name**: BastionFetcherApp

## New Features in Enhanced Version

### 🚀 Core Features
- ✅ SSH/SFTP connection management
- ✅ File upload and download
- ✅ Remote file browser with tree view
- ✅ Recursive folder download/upload
- ✅ Multiple file selection
- ✅ Progress tracking

### 💾 Connection Management
- Save/load connection profiles
- SSH key authentication support
- Password authentication
- Connection status indicator

### 📁 File Operations
- Browse remote directories
- Double-click to navigate folders
- Download single or multiple files
- Recursive folder download
- Upload files and folders
- Delete remote files
- File size and modification time display

### 🎨 User Interface
- Modern tabbed interface
- Dark/Light mode support
- Multiple color themes
- Real-time transfer log
- Progress bar for operations

## Installation

1. Install Python 3.8 or higher

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Run the basic reconstructed version:
```bash
python reconstructed_app.py
```

### Run the enhanced version:
```bash
python enhanced_file_fetcher.py
```

## Features Comparison

| Feature | Original | Reconstructed | Enhanced |
|---------|----------|---------------|----------|
| SSH Connection | ✅ | ✅ | ✅ |
| File Download | ✅ | ✅ | ✅ |
| File Upload | ❌ | ❌ | ✅ |
| File Browser | ❌ | ❌ | ✅ |
| Recursive Operations | ❌ | ❌ | ✅ |
| Connection Profiles | ❌ | ❌ | ✅ |
| SSH Key Auth | ❌ | ❌ | ✅ |
| Progress Tracking | ❌ | ❌ | ✅ |
| Multiple File Selection | ❌ | ❌ | ✅ |
| File Deletion | ❌ | ❌ | ✅ |
| Theme Customization | ❌ | ❌ | ✅ |

## Building Executable

To create a standalone executable:

```bash
pip install pyinstaller
pyinstaller --onefile --windowed --name "EnhancedFileFetcher" enhanced_file_fetcher.py
```

## Configuration

Connection profiles are saved in `connection_profiles.json` in the same directory as the application.

## Security Notes

- Passwords are not saved in profiles for security
- SSH keys are recommended for authentication
- Always use secure connections

## Screenshots

### Connection Tab
- Manage connection profiles
- Enter server credentials
- SSH key authentication option

### File Browser Tab
- Navigate remote directories
- View file details (size, modified date)
- Download/delete files

### Transfer Tab
- Upload files and folders
- Real-time progress tracking
- Transfer log

### Settings Tab
- Appearance customization
- Theme selection
- Application info

## Troubleshooting

### Connection Issues
- Verify host and port are correct
- Check firewall settings
- Ensure SSH service is running on remote server

### Authentication Issues
- Verify username and password
- For SSH keys, ensure correct permissions (chmod 600 on Linux/Mac)
- Check if key format is supported (RSA, ED25519, etc.)

## Future Enhancements

Potential features for future versions:
- [ ] File search functionality
- [ ] Batch operations
- [ ] Transfer queue management
- [ ] Bandwidth throttling
- [ ] File synchronization
- [ ] Bookmarks for frequently accessed paths
- [ ] Drag and drop support
- [ ] Multi-server connections
- [ ] Transfer resume capability
- [ ] File comparison tools

## License

This is a reconstructed and enhanced version of the original FileFetcher application.

## Credits

- Original app: BastionFetcherApp
- Enhanced by: [Your Name]
- Built with: CustomTkinter, Paramiko
