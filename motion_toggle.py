import requests
from requests.auth import HTTPDigestAuth
import time

# --- CONFIGURATION ---
DVR_IP = '******'
USER = 'xxxx'
PASS = 'yyyyyy'

# Your exact mapping from your configuration screen
CHANNELS = {
    1: "Back View",
    3: "Front View",
    5: "Door View",
    7: "Indoor (Dome)"
}

def get_all_statuses():
    """Fetches the current motion status for all mapped channels."""
    auth = HTTPDigestAuth(USER, PASS)
    status_map = {}
    
    print(f"\n{'ID':<5} | {'Location':<15} | {'Status'}")
    print("-" * 40)
    
    for ch_id, loc in CHANNELS.items():
        url = f"http://{DVR_IP}/ISAPI/System/Video/inputs/channels/{ch_id}/motionDetection"
        try:
            # Short sleep helps prevent the DVR from throwing a 503 error
            time.sleep(0.5) 
            r = requests.get(url, auth=auth, timeout=10)
            if r.status_code == 200:
                is_on = "ON" if "<enabled>true</enabled>" in r.text.lower() else "OFF"
                print(f"{ch_id:<5} | {loc:<15} | {is_on}")
                status_map[ch_id] = (loc, r.text)
            else:
                print(f"{ch_id:<5} | {loc:<15} | Error {r.status_code}")
        except Exception:
            print(f"{ch_id:<5} | {loc:<15} | Timeout")
    return status_map

def set_master_status(status_map, turn_on=True):
    """Loops through all cameras and sets them to the target state."""
    auth = HTTPDigestAuth(USER, PASS)
    target_state = "true" if turn_on else "false"
    action_text = "ENABLING" if turn_on else "DISABLING"
    
    print(f"\n>>> {action_text} ALL CAMERAS...")
    
    for ch_id, (loc, original_xml) in status_map.items():
        url = f"http://{DVR_IP}/ISAPI/System/Video/inputs/channels/{ch_id}/motionDetection"
        
        # Replace the current enabled tag with the new target state
        updated_xml = original_xml.replace("<enabled>true</enabled>", f"<enabled>{target_state}</enabled>")
        updated_xml = updated_xml.replace("<enabled>false</enabled>", f"<enabled>{target_state}</enabled>")
        
        try:
            r = requests.put(url, auth=auth, data=updated_xml, headers={'Content-Type': 'application/xml'}, timeout=10)
            if r.status_code == 200:
                print(f"[OK] {loc} ({ch_id})")
            else:
                print(f"[FAIL] {loc} ({ch_id}) - Status {r.status_code}")
            time.sleep(0.5) # Prevent DVR overload
        except Exception as e:
            print(f"[ERROR] {loc} ({ch_id}): {e}")

if __name__ == "__main__":
    print("=== CCTV MASTER MOTION CONTROL ===")
    
    # 1. SHOW CURRENT STATUS
    current_map = get_all_statuses()
    
    if not current_map:
        print("\nDVR is busy or unreachable. Please wait 30 seconds.")
        exit()

    # 2. GET USER CHOICE
    choice = input("\nEnter 'on' for ALL, 'off' for ALL, or 'q' to quit: ").strip().lower()
    
    if choice in ['on', 'off']:
        # 3. PERFORM MASTER SWITCH
        set_master_status(current_map, turn_on=(choice == 'on'))
        
        # 4. SHOW FINAL STATUS TO CONFIRM
        print("\n" + "="*40)
        print("VERIFYING FINAL SYSTEM STATUS...")
        get_all_statuses()
        print("="*40)
    else:
        print("Exiting without changes.")