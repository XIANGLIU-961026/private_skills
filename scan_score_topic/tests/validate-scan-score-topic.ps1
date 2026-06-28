$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$skillFile = Join-Path $root 'SKILL.md'
$agentFile = Join-Path $root 'agents/openai.yaml'
$example1 = Join-Path $root 'examples/01-pass-wechat-workplace-topic.md'
$example2 = Join-Path $root 'examples/02-reject-xhs-topic.md'
$testCases = Join-Path $root 'tests/test-cases.md'

$requiredFiles = @($skillFile, $agentFile, $example1, $example2, $testCases)
$missingFiles = @()

foreach ($file in $requiredFiles) {
    if (-not (Test-Path -LiteralPath $file)) {
        $missingFiles += $file
    }
}

if ($missingFiles.Count -gt 0) {
    Write-Output 'FAIL: missing required files'
    $missingFiles
    exit 1
}

$skillText = Get-Content -LiteralPath $skillFile -Raw

$requiredPatterns = @(
    'name:\s*scan-score-topic',
    '## ',
    '```dot',
    'agent',
    'AI',
    '92',
    'social-media-context-sms',
    'scan_score_topic',
    'skill',
    'topic'
)

$missingPatterns = @()
foreach ($pattern in $requiredPatterns) {
    if ($skillText -notmatch $pattern) {
        $missingPatterns += $pattern
    }
}

if ($missingPatterns.Count -gt 0) {
    Write-Output 'FAIL: missing required patterns'
    $missingPatterns
    exit 1
}

Write-Output 'PASS: structure and package verified'
exit 0
