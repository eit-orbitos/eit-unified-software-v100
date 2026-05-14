Set WshShell = CreateObject("WScript.Shell")
Set FSO = CreateObject("Scripting.FileSystemObject")
folder = FSO.GetParentFolderName(WScript.ScriptFullName)
WshShell.CurrentDirectory = folder
cmd = "pythonw.exe launcher\eit_launcher.py"
result = WshShell.Run(cmd, 1, False)
