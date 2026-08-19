"""
Final File Fetcher - Complete Solution
Features: Profiles, Multiple Servers, Better UI, Logs
"""

import customtkinter as ctk
from tkinter import filedialog, messagebox, ttk
import paramiko
import os
import threading
import json
from pathlib import Path
from datetime import datetime
import fnmatch
import stat

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# Colors
COLORS = {
    "primary": "#1f6aa5",
    "success": "#2fa572",
    "error": "#d32f2f",
    "bg_dark": "#1a1a1a",
    "bg_card": "#2b2b2b",
    "text": "#ffffff",
    "text_dim": "#888888"
}


class FinalFileFetcher(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("File Fetcher Pro - by Md Danish Qureshi")
        self.geometry("1200x800")
        
        # Connection objects
        self.gateway_client = None
        self.private_client = None
        self.sftp_client = None
        self.connected = False
        
        # Profiles
        self.profiles_file = Path.home() / ".file_fetcher_profiles.json"
        self.profiles = self.load_profiles()
        
        self.create_ui()
        
        # Show about on first run
        self.after(500, self.show_about_once)
        
    def create_ui(self):
        # Main container - 2 columns
        self.grid_columnconfigure(0, weight=2)  # Left side
        self.grid_columnconfigure(1, weight=3)  # Right side
        self.grid_rowconfigure(0, weight=1)
        
        # LEFT SIDE - Connection & Profiles
        left_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"])
        left_frame.grid(row=0, column=0, sticky="nsew", padx=(10, 5), pady=10)
        
        self.create_left_panel(left_frame)
        
        # RIGHT SIDE - File Browser & Health
        right_frame = ctk.CTkFrame(self, fg_color=COLORS["bg_dark"])
        right_frame.grid(row=0, column=1, sticky="nsew", padx=(5, 10), pady=10)
        
        self.right_tabs = ctk.CTkTabview(right_frame, fg_color="transparent")
        self.right_tabs.pack(fill="both", expand=True)
        
        self.tab_files = self.right_tabs.add("File Browser & Logs")
        self.tab_health = self.right_tabs.add("Server Health")
        
        self.create_right_panel(self.tab_files)
        self.create_health_panel(self.tab_health)
    
    def create_left_panel(self, parent):
        # Title
        title_frame = ctk.CTkFrame(parent, fg_color=COLORS["primary"], height=80)
        title_frame.pack(fill="x", padx=0, pady=0)
        title_frame.pack_propagate(False)
        
        ctk.CTkLabel(title_frame, text="🚀 File Fetcher Pro", 
                    font=("Arial", 22, "bold")).pack(pady=(10, 0))
        
        ctk.CTkLabel(title_frame, text="Created by Md Danish Qureshi", 
                    font=("Arial", 10), text_color="#e0e0e0").pack(pady=(0, 5))
        
        # Scrollable content
        scroll = ctk.CTkScrollableFrame(parent, fg_color="transparent")
        scroll.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Profile Management
        profile_frame = ctk.CTkFrame(scroll, fg_color=COLORS["bg_card"])
        profile_frame.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(profile_frame, text="📁 Connection Profile", 
                    font=("Arial", 16, "bold")).pack(anchor="w", padx=15, pady=(15, 10))
        
        # Profile selector
        prof_select = ctk.CTkFrame(profile_frame, fg_color="transparent")
        prof_select.pack(fill="x", padx=15, pady=(0, 10))
        
        profile_names = list(self.profiles.keys()) if self.profiles else ["No profiles"]
        self.profile_combo = ctk.CTkComboBox(prof_select, 
                                            values=profile_names,
                                            command=self.load_profile,
                                            width=200)
        self.profile_combo.pack(side="left", padx=(0, 10))
        
        ctk.CTkButton(prof_select, text="Load", command=self.load_selected_profile,
                     width=70).pack(side="left", padx=2)
        
        ctk.CTkButton(prof_select, text="Save", command=self.save_current_profile,
                     width=70).pack(side="left", padx=2)
        
        ctk.CTkButton(prof_select, text="Delete", command=self.delete_profile,
                     width=70, fg_color=COLORS["error"]).pack(side="left", padx=2)
        
        # About/Help button
        ctk.CTkButton(profile_frame, text="ℹ️ About", command=self.show_about,
                     width=100, height=30).pack(pady=(10, 15))
        
        # Gateway Configuration
        self.gateway_header = ctk.CTkFrame(scroll, fg_color="transparent")
        self.gateway_header.pack(fill="x", pady=(0, 5))
        
        ctk.CTkLabel(self.gateway_header, text="🌐 Gateway Server", 
                    font=("Arial", 16, "bold")).pack(side="left", padx=15)
        
        self.use_gateway_var = ctk.BooleanVar(value=True)
        ctk.CTkSwitch(self.gateway_header, text="Use Gateway", variable=self.use_gateway_var, command=self.toggle_gateway).pack(side="right", padx=15)

        self.gateway_frame = ctk.CTkFrame(scroll, fg_color=COLORS["bg_card"])
        self.gateway_frame.pack(fill="x", pady=(0, 15))
        
        self.gateway_host = self.create_field(self.gateway_frame, "Host:", "52.89.10.241")
        self.gateway_user = self.create_field(self.gateway_frame, "User:", "ec2-user")
        self.gateway_key = self.create_file_field(self.gateway_frame, "Key File:", 
                                                  "D:/reports Alpha Omiga/ncc-prod-key.pem")
        
        # Private Server Configuration
        private_frame = ctk.CTkFrame(scroll, fg_color=COLORS["bg_card"])
        private_frame.pack(fill="x", pady=(0, 15))
        
        ctk.CTkLabel(private_frame, text="🖥️ Private Server", 
                    font=("Arial", 16, "bold")).pack(anchor="w", padx=15, pady=(15, 10))
        
        self.private_host = self.create_field(private_frame, "Host:", "10.1.1.19")
        self.private_user = self.create_field(private_frame, "User:", "ubuntu")
        self.private_key = self.create_file_field(private_frame, "Key File:",
                                                  "D:/reports Alpha Omiga/ncc-prod-services.pem")
        
        # Connection Controls
        control_frame = ctk.CTkFrame(scroll, fg_color=COLORS["bg_card"])
        control_frame.pack(fill="x", pady=(0, 15))
        
        self.connect_btn = ctk.CTkButton(control_frame, text="🔗 Connect to Server",
                                        command=self.connect,
                                        height=45, font=("Arial", 15, "bold"),
                                        fg_color=COLORS["primary"])
        self.connect_btn.pack(padx=15, pady=15)
        
        # Status
        self.status_label = ctk.CTkLabel(control_frame, text="● Not Connected",
                                        text_color=COLORS["error"], 
                                        font=("Arial", 13, "bold"))
        self.status_label.pack(pady=(0, 15))
    
    def create_right_panel(self, parent):
        # Title
        title_frame = ctk.CTkFrame(parent, fg_color=COLORS["primary"], height=80)
        title_frame.pack(fill="x", padx=0, pady=0)
        title_frame.pack_propagate(False)
        
        ctk.CTkLabel(title_frame, text="📂 Remote Files", 
                    font=("Arial", 22, "bold")).pack(pady=(10, 0))
        
        ctk.CTkLabel(title_frame, text="Contact: +91 7692829866", 
                    font=("Arial", 9), text_color="#e0e0e0").pack(pady=(0, 5))
        
        # File Browser Section
        browser_frame = ctk.CTkFrame(parent, fg_color=COLORS["bg_card"])
        browser_frame.pack(fill="both", expand=True, padx=10, pady=(10, 5))
        
        # Path navigation
        nav_frame = ctk.CTkFrame(browser_frame, fg_color="transparent")
        nav_frame.pack(fill="x", padx=15, pady=(15, 10))
        
        ctk.CTkLabel(nav_frame, text="Path:", font=("Arial", 12, "bold")).pack(side="left", padx=(0, 10))
        
        self.path_entry = ctk.CTkEntry(nav_frame, height=35)
        self.path_entry.insert(0, "/home/ubuntu")
        self.path_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        ctk.CTkButton(nav_frame, text="📁 Browse", command=self.browse_remote,
                     width=90, height=35).pack(side="left", padx=2)
        
        ctk.CTkButton(nav_frame, text="⬆️ Up", command=self.go_up,
                     width=70, height=35).pack(side="left", padx=2)
        
        ctk.CTkButton(nav_frame, text="🔄 Refresh", command=self.browse_remote,
                     width=90, height=35).pack(side="left", padx=2)
                     
        # Search frame
        search_frame = ctk.CTkFrame(browser_frame, fg_color="transparent")
        search_frame.pack(fill="x", padx=15, pady=(0, 10))
        
        ctk.CTkLabel(search_frame, text="Search:", font=("Arial", 12, "bold")).pack(side="left", padx=(0, 10))
        
        self.search_entry = ctk.CTkEntry(search_frame, height=35, placeholder_text="e.g. *.txt or app.log")
        self.search_entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        ctk.CTkButton(search_frame, text="🔍 Search", command=self.search_files,
                     width=90, height=35).pack(side="left", padx=2)
        
        # File list
        list_frame = ctk.CTkFrame(browser_frame, fg_color="transparent")
        list_frame.pack(fill="both", expand=True, padx=15, pady=(0, 10))
        
        # Treeview
        self.file_tree = ttk.Treeview(list_frame, 
                                     columns=("Type", "Size", "Modified"),
                                     show="tree headings", height=12)
        
        self.file_tree.heading("#0", text="Name")
        self.file_tree.heading("Type", text="Type")
        self.file_tree.heading("Size", text="Size")
        self.file_tree.heading("Modified", text="Modified")
        
        self.file_tree.column("#0", width=350)
        self.file_tree.column("Type", width=80)
        self.file_tree.column("Size", width=100)
        self.file_tree.column("Modified", width=150)
        
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical", 
                                 command=self.file_tree.yview)
        self.file_tree.configure(yscrollcommand=scrollbar.set)
        
        self.file_tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        self.file_tree.bind("<Double-1>", self.on_double_click)
        
        # Download and Upload buttons
        btn_frame = ctk.CTkFrame(browser_frame, fg_color="transparent")
        btn_frame.pack(fill="x", padx=15, pady=(0, 15))
        
        self.download_btn = ctk.CTkButton(btn_frame, 
                                         text="⬇️ Download Selected",
                                         command=self.download_selected,
                                         height=45, font=("Arial", 15, "bold"),
                                         fg_color=COLORS["success"],
                                         state="disabled")
        self.download_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        self.upload_btn = ctk.CTkButton(btn_frame, 
                                       text="⬆️ Upload File",
                                       command=self.upload_file,
                                       height=45, font=("Arial", 15, "bold"),
                                       fg_color="#ff6b35",
                                       state="disabled")
        self.upload_btn.pack(side="left", fill="x", expand=True, padx=(5, 0))
        
        # File Action Buttons
        action_frame = ctk.CTkFrame(browser_frame, fg_color="transparent")
        action_frame.pack(fill="x", padx=15, pady=(0, 15))
        
        self.new_folder_btn = ctk.CTkButton(action_frame, text="📁 New Folder", command=self.create_folder, state="disabled")
        self.new_folder_btn.pack(side="left", fill="x", expand=True, padx=(0, 5))
        
        self.new_file_btn = ctk.CTkButton(action_frame, text="📄 New File", command=self.create_file, state="disabled")
        self.new_file_btn.pack(side="left", fill="x", expand=True, padx=5)
        
        self.rename_btn = ctk.CTkButton(action_frame, text="✏️ Rename", command=self.rename_item, state="disabled")
        self.rename_btn.pack(side="left", fill="x", expand=True, padx=5)
        
        self.delete_btn = ctk.CTkButton(action_frame, text="🗑️ Delete", command=self.delete_selected, fg_color=COLORS["error"], hover_color="#b91c1c", state="disabled")
        self.delete_btn.pack(side="left", fill="x", expand=True, padx=(5, 0))
        
        # Log Section
        log_frame = ctk.CTkFrame(parent, fg_color=COLORS["bg_card"])
        log_frame.pack(fill="x", padx=10, pady=(5, 10))
        
        log_header = ctk.CTkFrame(log_frame, fg_color="transparent")
        log_header.pack(fill="x", padx=15, pady=(15, 5))
        
        ctk.CTkLabel(log_header, text="📋 Activity Log", 
                    font=("Arial", 14, "bold")).pack(side="left")
        
        ctk.CTkButton(log_header, text="Clear", command=self.clear_log,
                     width=70, height=25).pack(side="right")
        
        self.log_text = ctk.CTkTextbox(log_frame, height=120, 
                                      font=("Consolas", 10))
        self.log_text.pack(fill="x", padx=15, pady=(0, 15))
    
    def create_field(self, parent, label, default=""):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", padx=15, pady=5)
        
        ctk.CTkLabel(frame, text=label, width=80, anchor="w",
                    font=("Arial", 11)).pack(side="left", padx=(0, 10))
        
        entry = ctk.CTkEntry(frame, height=32)
        entry.insert(0, default)
        entry.pack(side="left", fill="x", expand=True)
        
        return entry
    
    def create_file_field(self, parent, label, default=""):
        frame = ctk.CTkFrame(parent, fg_color="transparent")
        frame.pack(fill="x", padx=15, pady=5)
        
        ctk.CTkLabel(frame, text=label, width=80, anchor="w",
                    font=("Arial", 11)).pack(side="left", padx=(0, 10))
        
        entry = ctk.CTkEntry(frame, height=32)
        entry.insert(0, default)
        entry.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        ctk.CTkButton(frame, text="📁", width=40, height=32,
                     command=lambda: self.browse_file(entry)).pack(side="left")
        
        return entry
    
    def toggle_gateway(self):
        if self.use_gateway_var.get():
            self.gateway_frame.pack(fill="x", pady=(0, 15), after=self.gateway_header)
        else:
            self.gateway_frame.pack_forget()

    def browse_file(self, entry):
        path = filedialog.askopenfilename(
            title="Select Key File",
            filetypes=[("PEM files", "*.pem"), ("All files", "*.*")]
        )
        if path:
            entry.delete(0, "end")
            entry.insert(0, path)
    
    def log(self, message, color=None):
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert("end", f"[{timestamp}] {message}\n")
        self.log_text.see("end")
        self.update()
    
    def clear_log(self):
        self.log_text.delete("1.0", "end")
    
    # Profile Management
    def load_profiles(self):
        if self.profiles_file.exists():
            try:
                with open(self.profiles_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_profiles(self):
        with open(self.profiles_file, 'w') as f:
            json.dump(self.profiles, f, indent=2)
    
    def save_current_profile(self):
        name = ctk.CTkInputDialog(text="Enter profile name:", 
                                  title="Save Profile").get_input()
        if not name:
            return
        
        self.profiles[name] = {
            "gateway_host": self.gateway_host.get(),
            "gateway_user": self.gateway_user.get(),
            "gateway_key": self.gateway_key.get(),
            "private_host": self.private_host.get(),
            "private_user": self.private_user.get(),
            "private_key": self.private_key.get()
        }
        
        self.save_profiles()
        
        # Update combo box
        self.profile_combo.configure(values=list(self.profiles.keys()))
        self.profile_combo.set(name)
        
        self.log(f"✓ Profile '{name}' saved")
        messagebox.showinfo("Success", f"Profile '{name}' saved successfully!")
    
    def load_selected_profile(self):
        name = self.profile_combo.get()
        if name in self.profiles:
            self.load_profile(name)
    
    def load_profile(self, name):
        if name not in self.profiles:
            return
        
        profile = self.profiles[name]
        
        self.gateway_host.delete(0, "end")
        self.gateway_host.insert(0, profile.get("gateway_host", ""))
        
        self.gateway_user.delete(0, "end")
        self.gateway_user.insert(0, profile.get("gateway_user", ""))
        
        self.gateway_key.delete(0, "end")
        self.gateway_key.insert(0, profile.get("gateway_key", ""))
        
        self.private_host.delete(0, "end")
        self.private_host.insert(0, profile.get("private_host", ""))
        
        self.private_user.delete(0, "end")
        self.private_user.insert(0, profile.get("private_user", ""))
        
        self.private_key.delete(0, "end")
        self.private_key.insert(0, profile.get("private_key", ""))
        
        self.log(f"✓ Loaded profile '{name}'")
    
    def delete_profile(self):
        name = self.profile_combo.get()
        if name not in self.profiles:
            messagebox.showwarning("Warning", "Please select a profile to delete")
            return
        
        if messagebox.askyesno("Confirm", f"Delete profile '{name}'?"):
            del self.profiles[name]
            self.save_profiles()
            
            # Update combo box
            remaining = list(self.profiles.keys())
            self.profile_combo.configure(values=remaining if remaining else ["No profiles"])
            if remaining:
                self.profile_combo.set(remaining[0])
            
            self.log(f"✓ Profile '{name}' deleted")
            messagebox.showinfo("Success", f"Profile '{name}' deleted")

    # Connection Methods
    def connect(self):
        if self.connected:
            self.disconnect()
            return
        
        # Get values
        gateway_host = self.gateway_host.get().strip()
        gateway_user = self.gateway_user.get().strip()
        gateway_key = self.gateway_key.get().strip()
        
        private_host = self.private_host.get().strip()
        private_user = self.private_user.get().strip()
        private_key = self.private_key.get().strip()

        use_gw = self.use_gateway_var.get()
        
        # Validate
        if use_gw:
            if not all([gateway_host, gateway_user, gateway_key, private_host, private_user, private_key]):
                messagebox.showerror("Error", "Please fill in all fields")
                return
            if not os.path.exists(gateway_key):
                messagebox.showerror("Error", f"Gateway key not found:\n{gateway_key}")
                return
        else:
            if not all([private_host, private_user, private_key]):
                messagebox.showerror("Error", "Please fill in all private server fields")
                return
        
        if not os.path.exists(private_key):
            messagebox.showerror("Error", f"Private key not found:\n{private_key}")
            return
        
        # Disable button
        self.connect_btn.configure(state="disabled", text="Connecting...")
        
        # Connect in thread
        thread = threading.Thread(
            target=self._connect_thread,
            args=(gateway_host, gateway_user, gateway_key,
                 private_host, private_user, private_key, use_gw),
            daemon=True
        )
        thread.start()
    
    def _connect_thread(self, gateway_host, gateway_user, gateway_key,
                       private_host, private_user, private_key, use_gw):
        try:
            if use_gw:
                self.log("🔄 Connecting to gateway...")
                self.gateway_client = paramiko.SSHClient()
                self.gateway_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                
                self.gateway_client.connect(
                    hostname=gateway_host,
                    username=gateway_user,
                    key_filename=gateway_key,
                    timeout=30
                )
                self.log("✓ Connected to gateway")
                
                self.log(f"🔄 Creating tunnel to {private_host}...")
                gateway_transport = self.gateway_client.get_transport()
                dest_addr = (private_host, 22)
                local_addr = (gateway_host, 22)
                
                tunnel = gateway_transport.open_channel("direct-tcpip", dest_addr, local_addr)
                self.log("✓ Tunnel created")
                
                self.log("🔄 Connecting to private server...")
                self.private_client = paramiko.SSHClient()
                self.private_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                
                self.private_client.connect(
                    hostname=private_host,
                    username=private_user,
                    key_filename=private_key,
                    sock=tunnel,
                    timeout=30
                )
            else:
                self.log(f"🔄 Connecting directly to {private_host}...")
                self.private_client = paramiko.SSHClient()
                self.private_client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
                self.private_client.connect(
                    hostname=private_host,
                    username=private_user,
                    key_filename=private_key,
                    timeout=30
                )
            self.log("✓ Connected to private server")
            
            self.log("🔄 Opening SFTP session...")
            self.sftp_client = self.private_client.open_sftp()
            
            # Speed optimizations
            self.sftp_client.get_channel().settimeout(None)
            self.log("✓ SFTP session opened")
            
            self.connected = True
            
            self.after(0, self._update_connected_ui)
            self.after(0, self.browse_remote)
            
        except Exception as e:
            self.log(f"✗ Connection failed: {str(e)}")
            self.after(0, lambda: messagebox.showerror("Connection Error", str(e)))
            self.after(0, self._update_disconnected_ui)
    
    def _update_connected_ui(self):
        self.status_label.configure(text="● Connected", text_color=COLORS["success"])
        self.connect_btn.configure(state="normal", text="🔌 Disconnect")
        self.download_btn.configure(state="normal")
        self.upload_btn.configure(state="normal")
        self.new_folder_btn.configure(state="normal")
        self.new_file_btn.configure(state="normal")
        self.rename_btn.configure(state="normal")
        self.delete_btn.configure(state="normal")
    
    def _update_disconnected_ui(self):
        self.status_label.configure(text="● Not Connected", text_color=COLORS["error"])
        self.connect_btn.configure(state="normal", text="🔗 Connect to Server")
        self.download_btn.configure(state="disabled")
        self.upload_btn.configure(state="disabled")
        self.new_folder_btn.configure(state="disabled")
        self.new_file_btn.configure(state="disabled")
        self.rename_btn.configure(state="disabled")
        self.delete_btn.configure(state="disabled")
    
    def disconnect(self):
        if self.sftp_client:
            self.sftp_client.close()
        if self.private_client:
            self.private_client.close()
        if self.gateway_client:
            self.gateway_client.close()
        
        self.gateway_client = None
        self.private_client = None
        self.sftp_client = None
        self.connected = False
        
        self.log("🔌 Disconnected")
        self._update_disconnected_ui()
        
        for item in self.file_tree.get_children():
            self.file_tree.delete(item)
    
    # File Browser Methods
    def browse_remote(self):
        if not self.connected:
            messagebox.showwarning("Warning", "Please connect first")
            return
        
        path = self.path_entry.get().strip()
        
        def browse():
            try:
                for item in self.file_tree.get_children():
                    self.file_tree.delete(item)
                
                self.log(f"📂 Browsing {path}...")
                
                items = self.sftp_client.listdir_attr(path)
                
                items.sort(key=lambda x: (not stat.S_ISDIR(x.st_mode), x.filename))
                
                for item in items:
                    is_dir = stat.S_ISDIR(item.st_mode)
                    file_type = "DIR" if is_dir else "FILE"
                    
                    if is_dir:
                        size = ""
                        icon = "📁"
                    else:
                        size = self.format_size(item.st_size)
                        icon = "📄"
                    
                    modified = datetime.fromtimestamp(item.st_mtime).strftime("%Y-%m-%d %H:%M")
                    
                    self.file_tree.insert("", "end", text=f"{icon} {item.filename}",
                                        values=(file_type, size, modified))
                
                self.log(f"✓ Found {len(items)} items")
                
            except Exception as e:
                self.log(f"✗ Browse failed: {str(e)}")
                self.after(0, lambda: messagebox.showerror("Browse Error", str(e)))
        
        threading.Thread(target=browse, daemon=True).start()
    
    def go_up(self):
        current = self.path_entry.get().strip()
        parent = os.path.dirname(current)
        if parent:
            self.path_entry.delete(0, "end")
            self.path_entry.insert(0, parent)
            self.browse_remote()
    
    def on_double_click(self, event):
        selection = self.file_tree.selection()
        if not selection:
            return
        
        item = self.file_tree.item(selection[0])
        file_type = item["values"][0]
        
        if file_type == "DIR":
            filename = item["text"].replace("📁 ", "").replace("📄 ", "")
            current_path = self.path_entry.get().strip()
            new_path = os.path.join(current_path, filename).replace("\\", "/")
            
            self.path_entry.delete(0, "end")
            self.path_entry.insert(0, new_path)
            self.browse_remote()
    
    def download_selected(self):
        selection = self.file_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a file or folder to download")
            return
        
        item = self.file_tree.item(selection[0])
        file_type = item["values"][0]
        filename = item["text"].replace("📁 ", "").replace("📄 ", "")
        remote_path = os.path.join(self.path_entry.get(), filename).replace("\\", "/")
        
        if file_type == "DIR":
            local_dir = filedialog.askdirectory(title="Select Destination Folder")
            if not local_dir: return
            local_path = os.path.join(local_dir, filename)
            
            def download_dir(sftp, remote_dir, local_dest):
                os.makedirs(local_dest, exist_ok=True)
                for i in sftp.listdir_attr(remote_dir):
                    r_path = remote_dir + "/" + i.filename
                    l_path = os.path.join(local_dest, i.filename)
                    if stat.S_ISDIR(i.st_mode):
                        download_dir(sftp, r_path, l_path)
                    else:
                        self.log(f"   Downloading {i.filename}...")
                        sftp.get(r_path, l_path, prefetch=True)
            
            self.download_btn.configure(state="disabled", text="⏳ Downloading Folder...")
            
            def download_folder_task():
                try:
                    self.log(f"⬇️ Downloading folder: {filename}...")
                    import stat
                    download_dir(self.sftp_client, remote_path, local_path)
                    
                    self.log(f"✓ Downloaded folder to: {local_path}")
                    self.after(0, lambda: messagebox.showinfo("Success", f"Folder downloaded successfully!\n\n{local_path}"))
                except Exception as e:
                    self.log(f"✗ Download failed: {str(e)}")
                    self.after(0, lambda: messagebox.showerror("Download Error", str(e)))
                finally:
                    self.after(0, lambda: self.download_btn.configure(state="normal", text="⬇️ Download Selected"))
            
            threading.Thread(target=download_folder_task, daemon=True).start()
            
        else:
            local_path = filedialog.asksaveasfilename(
                title="Save File As",
                initialfile=filename,
                defaultextension=".*"
            )
            
            if not local_path:
                return
            
            self.download_btn.configure(state="disabled", text="⏳ Downloading...")
            
            def download_file_task():
                try:
                    self.log(f"⬇️ Downloading file: {filename}...")
                    
                    file_size = self.sftp_client.stat(remote_path).st_size
                    
                    def progress(transferred, total):
                        percent = int((transferred / total) * 100)
                        if percent % 10 == 0:  # Log every 10%
                            self.log(f"   Progress: {percent}% ({self.format_size(transferred)}/{self.format_size(total)})")
                    
                    self.sftp_client.get(remote_path, local_path, callback=progress, prefetch=True)
                    
                    self.log(f"✓ Downloaded file to: {local_path}")
                    self.after(0, lambda: messagebox.showinfo("Success", 
                              f"File downloaded successfully!\n\n{local_path}"))
                    
                except Exception as e:
                    self.log(f"✗ Download failed: {str(e)}")
                    self.after(0, lambda: messagebox.showerror("Download Error", str(e)))
                
                finally:
                    self.after(0, lambda: self.download_btn.configure(
                        state="normal", text="⬇️ Download Selected"))
            
            threading.Thread(target=download_file_task, daemon=True).start()
    
    def format_size(self, size):
        for unit in ['B', 'KB', 'MB', 'GB']:
            if size < 1024:
                return f"{size:.1f} {unit}"
            size /= 1024
        return f"{size:.1f} TB"
    
    def upload_file(self):
        """Upload file to current remote directory"""
        if not self.connected:
            messagebox.showwarning("Warning", "Please connect first")
            return
        
        # Select local file to upload
        local_path = filedialog.askopenfilename(
            title="Select File to Upload",
            filetypes=[("All files", "*.*")]
        )
        
        if not local_path:
            return
        
        filename = os.path.basename(local_path)
        remote_dir = self.path_entry.get().strip()
        remote_path = os.path.join(remote_dir, filename).replace("\\", "/")
        
        # Confirm upload
        if not messagebox.askyesno("Confirm Upload", 
                                   f"Upload file to server?\n\n"
                                   f"Local: {local_path}\n"
                                   f"Remote: {remote_path}"):
            return
        
        self.upload_btn.configure(state="disabled", text="⏳ Uploading...")
        
        def upload():
            try:
                self.log(f"⬆️ Uploading {filename}...")
                
                file_size = os.path.getsize(local_path)
                
                def progress(transferred, total):
                    percent = int((transferred / total) * 100)
                    if percent % 10 == 0:  # Log every 10%
                        self.log(f"   Progress: {percent}% ({self.format_size(transferred)}/{self.format_size(total)})")
                
                self.sftp_client.put(local_path, remote_path, callback=progress)
                
                self.log(f"✓ Uploaded to: {remote_path}")
                self.after(0, lambda: messagebox.showinfo("Success", 
                          f"File uploaded successfully!\n\n{remote_path}"))
                
                # Refresh file list to show new file
                self.after(0, self.browse_remote)
                
            except Exception as e:
                self.log(f"✗ Upload failed: {str(e)}")
                self.after(0, lambda: messagebox.showerror("Upload Error", str(e)))
            
            finally:
                self.after(0, lambda: self.upload_btn.configure(
                    state="normal", text="⬆️ Upload File to Server"))
        
        threading.Thread(target=upload, daemon=True).start()
    
    def show_about_once(self):
        """Show about dialog on first run"""
        about_shown_file = Path.home() / ".file_fetcher_about_shown"
        if not about_shown_file.exists():
            self.show_about()
            about_shown_file.touch()
    
    def show_about(self):
        """Show about dialog"""
        about_window = ctk.CTkToplevel(self)
        about_window.title("About File Fetcher Pro")
        about_window.geometry("500x400")
        about_window.resizable(False, False)
        
        # Center the window
        about_window.transient(self)
        about_window.grab_set()
        
        # Content
        content = ctk.CTkFrame(about_window, fg_color=COLORS["bg_card"])
        content.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Icon/Title
        ctk.CTkLabel(content, text="🚀", font=("Arial", 48)).pack(pady=(20, 10))
        
        ctk.CTkLabel(content, text="File Fetcher Pro", 
                    font=("Arial", 24, "bold")).pack(pady=5)
        
        ctk.CTkLabel(content, text="Version 2.0", 
                    font=("Arial", 12), text_color=COLORS["text_dim"]).pack(pady=5)
        
        # Separator
        separator = ctk.CTkFrame(content, height=2, fg_color=COLORS["primary"])
        separator.pack(fill="x", padx=40, pady=15)
        
        # Creator info
        ctk.CTkLabel(content, text="Created by", 
                    font=("Arial", 11), text_color=COLORS["text_dim"]).pack(pady=(10, 5))
        
        ctk.CTkLabel(content, text="Md Danish Qureshi", 
                    font=("Arial", 18, "bold"), text_color=COLORS["primary"]).pack(pady=5)
        
        # Contact
        contact_frame = ctk.CTkFrame(content, fg_color="transparent")
        contact_frame.pack(pady=10)
        
        ctk.CTkLabel(contact_frame, text="📞", font=("Arial", 16)).pack(side="left", padx=5)
        ctk.CTkLabel(contact_frame, text="+91 7692829866", 
                    font=("Arial", 14, "bold")).pack(side="left", padx=5)
        
        # Description
        desc_frame = ctk.CTkFrame(content, fg_color=COLORS["bg_dark"])
        desc_frame.pack(fill="x", padx=20, pady=15)
        
        ctk.CTkLabel(desc_frame, 
                    text="Professional SSH/SFTP File Transfer Tool\n"
                         "Connect • Browse • Download • Upload",
                    font=("Arial", 11), justify="center").pack(pady=15)
        
        ctk.CTkButton(content, text="Close", command=about_window.destroy,
                     width=120, height=35, fg_color=COLORS["primary"]).pack(pady=(10, 20))

    def create_health_panel(self, parent):
        title = ctk.CTkLabel(parent, text="🩺 Server Health", 
                             font=("Arial", 24, "bold"), text_color=COLORS["text"])
        title.pack(pady=20)
        
        self.health_stats_box = ctk.CTkTextbox(parent, height=400, 
                                        font=("Consolas", 14), 
                                        fg_color=COLORS["bg_dark"], 
                                        text_color=COLORS["success"])
        self.health_stats_box.pack(fill="both", expand=True, padx=20, pady=10)
        self.health_stats_box.insert("0.0", "Connect to a server to view health metrics...\n")
        
        btn_frame = ctk.CTkFrame(parent, fg_color="transparent")
        btn_frame.pack(pady=20)
        
        ctk.CTkButton(btn_frame, text="Check Health", command=self.check_health,
                     fg_color=COLORS["primary"], height=40).pack(side="left", padx=10)
                     
    def check_health(self):
        if not self.connected:
            messagebox.showerror("Error", "Please connect to a server first.")
            return
            
        self.health_stats_box.delete("0.0", "end")
        self.health_stats_box.insert("end", "Gathering server health data...\n\n")
        
        commands = {
            "CPU & RAM (top)": "top -b -n 1 | head -n 5",
            "Memory (free)": "free -h",
            "Disk Space (df)": "df -h",
            "Uptime": "uptime"
        }
        
        def run_checks():
            for name, cmd in commands.items():
                try:
                    stdin, stdout, stderr = self.private_client.exec_command(cmd)
                    output = stdout.read().decode()
                    self.health_stats_box.insert("end", f"=== {name} ===\n{output}\n\n")
                except Exception as e:
                    self.health_stats_box.insert("end", f"=== {name} ===\nError: {e}\n\n")
            
        threading.Thread(target=run_checks, daemon=True).start()

    def search_files(self):
        if not self.connected: return
        pattern = self.search_entry.get().strip()
        if not pattern:
            self.browse_remote()
            return
            
        current_path = self.path_entry.get().strip()
        
        def search():
            try:
                for item in self.file_tree.get_children():
                    self.file_tree.delete(item)
                
                self.log(f"🔍 Searching for '{pattern}' in {current_path}...")
                
                # Fetch all and filter locally using fnmatch
                items = self.sftp_client.listdir_attr(current_path)
                
                matches = [item for item in items if fnmatch.fnmatch(item.filename, pattern)]
                matches.sort(key=lambda x: (not stat.S_ISDIR(x.st_mode), x.filename))
                
                for item in matches:
                    is_dir = stat.S_ISDIR(item.st_mode)
                    file_type = "DIR" if is_dir else "FILE"
                    size = "" if is_dir else self.format_size(item.st_size)
                    icon = "📁" if is_dir else "📄"
                    modified = datetime.fromtimestamp(item.st_mtime).strftime("%Y-%m-%d %H:%M")
                    self.file_tree.insert("", "end", text=f"{icon} {item.filename}", values=(file_type, size, modified))
                
                self.log(f"✓ Found {len(matches)} matching items")
            except Exception as e:
                self.log(f"✗ Search failed: {str(e)}")
                self.after(0, lambda: messagebox.showerror("Search Error", str(e)))
                
        threading.Thread(target=search, daemon=True).start()

    def create_folder(self):
        if not self.connected: return
        name = ctk.CTkInputDialog(text="Enter new folder name:", title="New Folder").get_input()
        if not name: return
        try:
            path = os.path.join(self.path_entry.get().strip(), name).replace("\\", "/")
            self.sftp_client.mkdir(path)
            self.log(f"📁 Created folder: {name}")
            self.browse_remote()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create folder:\n{e}")

    def create_file(self):
        if not self.connected: return
        name = ctk.CTkInputDialog(text="Enter new file name:", title="New File").get_input()
        if not name: return
        try:
            path = os.path.join(self.path_entry.get().strip(), name).replace("\\", "/")
            # Create empty file via touch
            self.private_client.exec_command(f"touch \"{path}\"")
            self.log(f"📄 Created file: {name}")
            self.browse_remote()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create file:\n{e}")

    def rename_item(self):
        selection = self.file_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an item to rename")
            return
        item = self.file_tree.item(selection[0])
        old_name = item["text"].replace("📁 ", "").replace("📄 ", "")
        
        new_name = ctk.CTkInputDialog(text=f"Rename '{old_name}' to:", title="Rename").get_input()
        if not new_name or new_name == old_name: return
        
        try:
            old_path = os.path.join(self.path_entry.get().strip(), old_name).replace("\\", "/")
            new_path = os.path.join(self.path_entry.get().strip(), new_name).replace("\\", "/")
            self.sftp_client.rename(old_path, new_path)
            self.log(f"✏️ Renamed '{old_name}' to '{new_name}'")
            self.browse_remote()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to rename:\n{e}")

    def delete_selected(self):
        selection = self.file_tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select an item to delete")
            return
        item = self.file_tree.item(selection[0])
        name = item["text"].replace("📁 ", "").replace("📄 ", "")
        is_dir = item["values"][0] == "DIR"
        
        path = os.path.join(self.path_entry.get().strip(), name).replace("\\", "/")
        
        msg = f"Are you REALLY sure you want to permanently delete this {'folder' if is_dir else 'file'}?\n\n{path}\n\nThis action cannot be undone!"
        if messagebox.askyesno("CRITICAL WARNING", msg, icon='warning'):
            try:
                if is_dir:
                    # using rm -rf for folder to be safe from non-empty dir error
                    self.private_client.exec_command(f"rm -rf \"{path}\"")
                else:
                    self.sftp_client.remove(path)
                self.log(f"🗑️ Deleted: {name}")
                self.browse_remote()
            except Exception as e:
                messagebox.showerror("Error", f"Failed to delete:\n{e}")

if __name__ == "__main__":
    app = FinalFileFetcher()
    app.mainloop()
