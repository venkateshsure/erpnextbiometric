import time
import threading
from pathlib import Path
from SMWinservice import SMWinservice
from erpnext_sync import main as sync_main
import os

BASE_DIR = r"C:\biometric\biometric-attendance-sync-tool"
os.chdir(BASE_DIR)

class PythonCornerExample(SMWinservice):
    _svc_name_ = "ERPNextBiometricPushService"
    _svc_display_name_ = "ERPNext Biometric Push Service"
    _svc_description_ = "Service to push biometric data from device to ERPNext"

    def __init__(self, args):
        super().__init__(args)
        self.isrunning = False
        self.thread = None

    def start(self):
        self.isrunning = True
        # Start the main loop in a separate thread
        self.thread = threading.Thread(target=self.run)
        self.thread.daemon = True
        self.thread.start()
        # Return immediately so Windows knows service started
        # No long blocking operations here

    def stop(self):
        self.isrunning = False
        if self.thread:
            self.thread.join(timeout=5)

    def run(self):
        while self.isrunning:
            try:
                sync_main()
            except Exception as e:
                log_file = Path(__file__).parent / "biometric-sync.log"
                with open(log_file, "a") as f:
                    f.write(f"{time.ctime()} - Error in main loop: {e}\n")
            time.sleep(15)

if __name__ == '__main__':
    PythonCornerExample.parse_command_line()
