$ErrorActionPreference = 'Stop'
$script = Join-Path $PSScriptRoot 'run_monitor.ps1'
$action = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument ('-NoProfile -File "' + $script + '"')
$trigger = New-ScheduledTaskTrigger -Daily -At 9am
Register-ScheduledTask -TaskName 'CloudWatchBuddyDaily' -Action $action -Trigger $trigger -Description 'Daily local EC2 report'
