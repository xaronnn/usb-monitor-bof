import conquest
import os.path

ASYNC_DLL = conquest.resources_root() + "/async-bof-loader/dist/async-bof.dll"
EXPORT_FUNC = "Run"
SCRIPT_DIR = os.path.dirname(__file__)

if not os.path.exists(ASYNC_DLL):
    raise FileNotFoundError(f"Async BOF DLL not found: {ASYNC_DLL}")

cmd_usbMonitor = (
    conquest.createCommand(name="usb-monitor", description="Monitor for USB device notifications (async).", example="usb-monitor",
                           message="Tasked agent to monitor for USB device notifications.", mitre=["T1120"])
            .addFlagString("--class", "class-name", "Window class name for the hidden WM_DEVICECHANGE message sink (default: SysPnpEventHost).", False, "SysPnpEventHost")
            .setHandler(lambda agentId, cmdline, args: (
                className := conquest.get_string(args, 0),
                
                bof := os.path.join(SCRIPT_DIR, "usb-monitor.x64.o"),
                params := conquest.bof_pack("z", [
                    className,      # z: Class name
                ]),

                conquest.execute_alias(agentId, cmdline, f"dll {ASYNC_DLL} {EXPORT_FUNC} {conquest.async_bof_pack(bof, params)}") if os.path.exists(bof)
                else conquest.error(agentId, f"Failed to open object file: {bof}", cmdline)
            ))
).registerToGroup("situational awareness")

