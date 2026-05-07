#include <windows.h>
#include <cfgmgr32.h>

DECLSPEC_IMPORT DWORD     WINAPI KERNEL32$GetLastError();
DECLSPEC_IMPORT BOOL      WINAPI KERNEL32$GetVolumeInformationA(LPCSTR, LPSTR, DWORD, LPDWORD, LPDWORD, LPDWORD, LPSTR, DWORD);
DECLSPEC_IMPORT DWORD     WINAPI KERNEL32$QueryDosDeviceW(LPCWSTR, LPWSTR, DWORD);
DECLSPEC_IMPORT DWORD     WINAPI KERNEL32$WaitForMultipleObjects(DWORD, CONST HANDLE*, BOOL, DWORD);

DECLSPEC_IMPORT CONFIGRET WINAPI CFGMGR32$CM_Register_Notification(PCM_NOTIFY_FILTER, PVOID, PCM_NOTIFY_CALLBACK, PHCMNOTIFICATION);
DECLSPEC_IMPORT CONFIGRET WINAPI CFGMGR32$CM_Unregister_Notification(HCMNOTIFICATION);

DECLSPEC_IMPORT wchar_t*  WINAPI MSVCRT$wcsstr(const wchar_t*, const wchar_t*);
DECLSPEC_IMPORT int       WINAPI MSVCRT$wcsncmp(const wchar_t*, const wchar_t*, size_t);
DECLSPEC_IMPORT void*     WINAPI MSVCRT$memset(void*, int, size_t);

// https://learn.microsoft.com/en-us/windows-hardware/drivers/install/guid-devinterface-usb-device
static const GUID USB_DEVICE_GUID = {
    0xA5DCBF10, 0x6530, 0x11D2, { 0x90, 0x1F, 0x00, 0xC0, 0x4F, 0xB9, 0x51, 0xED }
};

// https://learn.microsoft.com/en-us/windows-hardware/drivers/install/guid-devinterface-volume
static const GUID VOLUME_GUID = {
    0x53F5630D, 0xB6BF, 0x11D0, { 0x94, 0xF2, 0x00, 0xA0, 0xC9, 0x1E, 0xFB, 0x8B }
};
