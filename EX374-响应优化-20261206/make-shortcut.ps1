$ws = New-Object -ComObject WScript.Shell
$sc = $ws.CreateShortcut('C:\Users\83773\Desktop\EX374控制台.lnk')
$sc.TargetPath = 'C:\Users\83773\AppData\Local\Programs\Python\Python314\pythonw.exe'
$sc.Arguments = '"D:\C_Moved\Users\83773\Standard\Downloads\Compressed\闲鱼在售-个人RHCA笔记-20261007\374\EX374-响应优化-20261206\ex374_console.py"'
$sc.WorkingDirectory = 'D:\C_Moved\Users\83773\Standard\Downloads\Compressed\闲鱼在售-个人RHCA笔记-20261007\374\EX374-响应优化-20261206'
$sc.Description = 'EX374 实验环境图形控制台'
$sc.Save()
Test-Path 'C:\Users\83773\Desktop\EX374控制台.lnk'
