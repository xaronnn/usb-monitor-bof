import conquest
import os.path

ASYNC_DLL = conquest.resources_root() + "/async-bof-loader/dist/async-bof.dll"
EXPORT_FUNC = "Run"
SCRIPT_DIR = os.path.dirname(__file__)

if not os.path.exists(ASYNC_DLL):
    raise FileNotFoundError(f"Async BOF DLL not found: {ASYNC_DLL}")

ACTION_NONE = 0
ACTION_LIST_FILES = 1
ACTION_PUT_FILE = 2

def _usbMonitor(agentId, cmdline, args): 
    action = ACTION_NONE

    if action == ACTION_NONE and conquest.get_bool(args, 0): 
        action = ACTION_LIST_FILES

    bof = os.path.join(SCRIPT_DIR, "usb-monitor.x64.o")
    params = conquest.bof_pack("i", [
        action     # i: Action 
    ]) 

    if os.path.exists(bof):
        conquest.execute_alias(agentId, cmdline, f"dll {ASYNC_DLL} {EXPORT_FUNC} {conquest.async_bof_pack(bof, params)}")
    else:
        conquest.error(agentId, f"Failed to open object file: {bof}", cmdline)

cmd_usbMonitor = (
    conquest.createCommand(name="usb-monitor", description="Notify when a USB device is connected/disconnected (async).", example="usb-monitor",
                           message="Tasked agent to notify when a USB device is connected or disconnected.", mitre=["T1120"])
            .addFlagBool("--list-files", "list-files", "List files and directories on the connected USB drive.")
            .setHandler(_usbMonitor)
).registerToGroup("situational awareness")

