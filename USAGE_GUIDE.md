# Bastion File Fetcher - Usage Guide

## What This App Does

This application downloads files from a **private server** that is only accessible through a **gateway/bastion host**. It creates an SSH tunnel through the gateway to reach the private server.

## How It Works

```
Your Computer → Gateway Server → Private Server → Download Files
```

1. **Connects to Gateway** (bastion/jump host)
2. **Creates SSH Tunnel** through the gateway
3. **Connects to Private Server** via the tunnel
4. **Downloads files** from the private server to your local machine

## Fields Explanation

### Gateway Configuration
- **Gateway Host**: IP address of your bastion/jump server (e.g., `52.89.10.241`)
- **Gateway User**: Username for gateway server (e.g., `ec2-user`)
- **Gateway Key Path**: Path to your gateway's SSH private key file (`.pem` file)

### Private Server Configuration
- **Private Host**: IP address of the private server (e.g., `10.1.1.19`)
- **Private User**: Username for private server (e.g., `ubuntu`)
- **Private Key Path**: Path to your private server's SSH key file (`.pem` file)
- **Remote File Path(s)**: File(s) to download from private server
  - Single file: `latform_not_enrolled_20260106_190418.csv`
  - Multiple files: `file1.csv, file2.txt, file3.log` (comma-separated)
  - Full path: `/home/ubuntu/scripts/mongo/hertz/file.csv`

### Download Configuration
- **Local Download Folder**: Where to save downloaded files on your computer (e.g., `D:/`)

## Step-by-Step Usage

1. **Fill in Gateway details**
   - Enter gateway host IP
   - Enter gateway username
   - Browse and select gateway key file

2. **Fill in Private Server details**
   - Enter private server IP
   - Enter private server username
   - Browse and select private server key file
   - Enter the file path(s) you want to download

3. **Select Download Location**
   - Browse and select where to save files

4. **Click "Fetch File"**
   - Watch the log for progress
   - Files will be downloaded to your selected folder

## Example Configuration

Based on your screenshot:

```
Gateway Host: 52.89.10.241
Gateway User: ec2-user
Gateway Key: D:/reports Alpha Omiga/ncc-prod-key.pem

Private Host: 10.1.1.19
Private User: ubuntu
Private Key: D:/reports Alpha Omiga/ncc-prod-services.pem

Remote Files: latform_not_enrolled_20260106_190418.csv
Download To: D:/
```

## Log Messages Explained

- `Connecting to Gateway...` - Connecting to bastion host
- `Connected to Gateway.` - Successfully connected to bastion
- `Establishing tunnel to 10.1.1.19...` - Creating SSH tunnel
- `Connecting to Private Host...` - Connecting through tunnel
- `Connected to Private Host.` - Successfully connected to private server
- `Found 1 file(s) to download.` - Files detected
- `Downloading /home/ubuntu/...` - Download in progress
- `Successfully downloaded...` - File downloaded successfully
- `Batch download complete. 1/1 files downloaded.` - All done!

## Troubleshooting

### "Failed to connect to Gateway"
- Check gateway host IP is correct
- Verify gateway key file exists and is correct
- Check internet connection
- Ensure gateway server is running

### "Failed to establish tunnel"
- Gateway connection is OK but tunnel failed
- Check private host IP is correct
- Verify gateway can reach private server

### "Failed to connect to Private Host"
- Tunnel is OK but private server connection failed
- Check private server username
- Verify private key file is correct
- Ensure private server is running

### "File not found on server"
- Check the remote file path is correct
- File may have been moved or deleted
- Check file permissions

## Building EXE for Distribution

To create a standalone EXE file:

```bash
# Run the build script
build_exe.bat

# Or manually:
py -m pip install pyinstaller
py -m PyInstaller --onefile --windowed --name "BastionFileFetcher" bastion_file_fetcher.py
```

The EXE will be in the `dist` folder. You can share this single file with non-technical users.

## Requirements

- Windows 10 or later
- Python 3.8+ (for development)
- SSH key files (.pem) for both gateway and private server
- Network access to gateway server

## Security Notes

- Keep your `.pem` key files secure
- Don't share your key files
- The app doesn't store passwords or keys
- All connections use SSH encryption

## Support

If you encounter issues:
1. Check the log messages in the app
2. Verify all IP addresses and usernames
3. Ensure key files are accessible
4. Test gateway connection separately first
