' Copyright (c) 2026 Phil Hunt

' Create a new Shell Object
Set Shell = WScript.CreateObject("WScript.Shell")

Set fso = CreateObject("Scripting.FileSystemObject")
dp0 = fso.GetParentFolderName(WScript.ScriptFullName)
bat = fso.GetAbsolutePathName(dp0 & "\..\..\run.bat")

' Run the command
Shell.run """" & bat & """ Services.CPU_Balancer", 0, 0
