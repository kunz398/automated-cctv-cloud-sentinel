# Hikvision CCTV Control & Motion Toggle

This project provides Python scripts to interact with Hikvision DVR/NVR systems via the ISAPI protocol. It allows you to check the status of motion detection on specific channels and toggle them on or off programmatically. Additionally, it includes a shell script to manage a systemd service for the CCTV uploader.

## Features

*   **Check Motion Detection Status**: Query the DVR for the current motion detection state (Enabled/Disabled) for configured channels.
*   **Toggle Motion Detection**: Enable or disable motion detection for all configured channels at once.
*   **Service Management**: A helper shell script to manage the background service (start, stop, restart, logs).

## Prerequisites

*   Python 3.x
*   `requests` library

Install dependencies using:
```bash
pip install -r requirements.txt
```

## Configuration

Open `main.py` or `motion_toggle.py` and update the configuration section with your DVR details:

```python
# --- CONFIGURATION ---
DVR_IP = '192.168.1.XXX'  # Your DVR IP address
USER = 'admin'            # Your DVR username
PASS = 'password'         # Your DVR password

# Mapping from your configuration screen
CHANNELS = {
    1: "Back View",
    3: "Front View",
    5: "Door View",
    7: "Indoor (Dome)"
}
```

## Usage

### Python Scripts

Run the script to check status or toggle motion detection.

```bash
python main.py
# or
python motion_toggle.py
```

**Sample Output:**

![Main Log Output](sample/main_log_output.png)

![Motion Toggle Output](sample/motion_toggle.png)

### Service Control (Linux)

Use the `cctv_control.sh` script to manage the CCTV service (if configured as a systemd service).

```bash
chmod +x cctv_control.sh
./cctv_control.sh status
```

**Commands:**
*   `start`: Start the service
*   `stop`: Stop the service
*   `restart`: Restart the service
*   `status`: Check service status
*   `logs`: View live logs

**Sample Usage:**

![CCTV Control Script](sample/cctv_controlsh.png)

## Cloud Upload


![Cloud Upload](sample/cloud_upload_snap.png)
