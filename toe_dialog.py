"""Windows Explorer file/folder dialogs using the OS IFileOpenDialog.

No Tk, PowerShell, extra runtime, or terminal path input is required.
The dialog lives on its own STA thread; cancellation returns None.
"""
import ctypes as ct
from ctypes import wintypes as wt
import os
import threading
import uuid

class GUID(ct.Structure):
    _fields_=[('Data1',ct.c_ulong),('Data2',ct.c_ushort),('Data3',ct.c_ushort),('Data4',ct.c_ubyte*8)]
    @classmethod
    def parse(cls, value):
        return cls.from_buffer_copy(uuid.UUID(value).bytes_le)

class FilterSpec(ct.Structure):
    _fields_=[('name',wt.LPCWSTR),('spec',wt.LPCWSTR)]

CLSID=GUID.parse('DC1C5A9C-E88A-4DDE-A5A1-60F82A20AEF7')
IID=GUID.parse('D57C7288-D4AD-4768-BE02-9D969532D960')
HRESULT=ct.c_long
CANCELLED=0x800704C7
FOS_PICKFOLDERS=0x20
FOS_FORCEFILESYSTEM=0x40
FOS_PATHMUSTEXIST=0x800
FOS_FILEMUSTEXIST=0x1000
SIGDN_FILESYSPATH=0x80058000

def _check(hr):
    if hr<0: raise OSError('Windows file picker failed (HRESULT 0x%08X)'%(hr&0xffffffff))
    return hr

def _method(ptr,index,restype,*argtypes):
    vt=ct.cast(ptr,ct.POINTER(ct.POINTER(ct.c_void_p))).contents
    return ct.WINFUNCTYPE(restype,ct.c_void_p,*argtypes)(vt[index])

def _release(ptr):
    if ptr: _method(ptr,2,ct.c_ulong)(ptr)

def _pick(title,filters=(),folder=False):
    if os.name!='nt': raise OSError('Native Windows file picker requires Windows.')
    # OleDLL checks HRESULT automatically; use WinDLL for explicit cancel/error paths.
    ole=ct.WinDLL('ole32')
    ole.CoInitializeEx.argtypes=[ct.c_void_p,ct.c_ulong]
    ole.CoInitializeEx.restype=HRESULT
    ole.CoUninitialize.argtypes=[];ole.CoUninitialize.restype=None
    ole.CoCreateInstance.argtypes=[ct.POINTER(GUID),ct.c_void_p,ct.c_ulong,ct.POINTER(GUID),ct.POINTER(ct.c_void_p)]
    ole.CoCreateInstance.restype=HRESULT
    ole.CoTaskMemFree.argtypes=[ct.c_void_p];ole.CoTaskMemFree.restype=None
    init=ole.CoInitializeEx(None,2)
    _check(init)
    dialog=ct.c_void_p();item=ct.c_void_p();path=ct.c_void_p()
    try:
        _check(ole.CoCreateInstance(ct.byref(CLSID),None,1,ct.byref(IID),ct.byref(dialog)))
        options=ct.c_ulong()
        _check(_method(dialog,10,HRESULT,ct.POINTER(ct.c_ulong))(dialog,ct.byref(options)))
        flags=options.value|FOS_FORCEFILESYSTEM|FOS_PATHMUSTEXIST
        flags|=FOS_PICKFOLDERS if folder else FOS_FILEMUSTEXIST
        _check(_method(dialog,9,HRESULT,ct.c_ulong)(dialog,flags))
        _check(_method(dialog,17,HRESULT,wt.LPCWSTR)(dialog,title))
        if filters and not folder:
            specs=(FilterSpec*len(filters))(*(FilterSpec(label,pattern) for label,pattern in filters))
            _check(_method(dialog,4,HRESULT,ct.c_uint,ct.POINTER(FilterSpec))(dialog,len(filters),specs))
        # The console is not an owner when attached to a terminal host. Let
        # Windows own a top-level native dialog so it remains interactive.
        hr=_method(dialog,3,HRESULT,wt.HWND)(dialog,None)
        if hr&0xffffffff==CANCELLED:return None
        _check(hr)
        _check(_method(dialog,20,HRESULT,ct.POINTER(ct.c_void_p))(dialog,ct.byref(item)))
        _check(_method(item,5,HRESULT,ct.c_uint,ct.POINTER(ct.c_void_p))(item,SIGDN_FILESYSPATH,ct.byref(path)))
        return ct.wstring_at(path.value) if path.value else None
    finally:
        if path.value:ole.CoTaskMemFree(path)
        _release(item);_release(dialog);ole.CoUninitialize()

def choose(title,filters=(),folder=False):
    result=[]
    def run():
        try:result.append((_pick(title,filters,folder),None))
        except Exception as exc:result.append((None,exc))
    thread=threading.Thread(target=run,name='WindowsFilePicker')
    thread.start();thread.join()
    value,error=result[0]
    if error:raise error
    return value

def notice(message,title='ToePatcher'):
    if os.name!='nt':return
    user=ct.WinDLL('user32')
    user.MessageBoxW.argtypes=[wt.HWND,wt.LPCWSTR,wt.LPCWSTR,ct.c_uint]
    user.MessageBoxW.restype=ct.c_int
    user.MessageBoxW(None,message,title,0x40|0x10000)

def disc():
    return choose('Select your original European PSP disc image (ISO / CSO)',[('PSP disc images (*.iso; *.cso)','*.iso;*.cso')])

def ffmpeg():
    return choose('Select ffmpeg.exe (Cancel to skip)',[('FFmpeg executable','ffmpeg.exe')])

def game():
    return choose('Select the Tales of Eternia Remastered game folder',folder=True)
