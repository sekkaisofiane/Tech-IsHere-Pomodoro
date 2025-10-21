Set WshShell = CreateObject("WScript.Shell")
WshShell.Run chr(34) & "pythonw.exe" & chr(34) & " " & chr(34) & "app.py" & chr(34), 0
Set WshShell = Nothing