<#
.SYNOPSIS
PowerShell runner for standalone skill repository res-system-dynamics-feedback-loops.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/res-system-dynamics-feedback-loops'
)

$ErrorActionPreference = 'Stop'
$SkillId = '466'
$SkillSlug = 'res-system-dynamics-feedback-loops'
$RepoUrl = 'https://github.com/vbc-official/res-system-dynamics-feedback-loops.git'

$RequiredInputs = @(
    @{ Field = 'System & Problem Behavior'; Detail = 'Description of the system and the observed trend (e.g., growth stalling, backlog oscillating, churn accelerating).' },
    @{ Field = 'Key Variables'; Detail = 'Primary stocks (users, cash, inventory, tech debt) and flows (signups, churn, hiring, bug rate).' },
    @{ Field = 'Known Delays'; Detail = 'Lag times between action and effect (e.g., hiring ramp time, enterprise sales cycle, infrastructure scaling).' },
    @{ Field = 'Intervention Constraints'; Detail = 'Levers the team can realistically pull versus external constraints.' }
)
$Checklist = @(
    'Structured causal loop diagram (text/Mermaid) with explicit + / - polarities.',
    'Inventory of Reinforcing (R) and Balancing (B) loops with delay markers.',
    'System archetype diagnosis explaining current behavior.',
    'Prioritized high-leverage interventions and monitoring metrics.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Modeling Reinforcing and Balancing Feedback Loops in Complex Systems'
            Category = 'Research, Learning & Critical Thinking'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
