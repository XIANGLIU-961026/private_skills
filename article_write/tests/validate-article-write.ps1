$ErrorActionPreference = 'Stop'

$root = Split-Path -Parent $PSScriptRoot
$requiredFiles = @(
    (Join-Path $root 'SKILL.md'),
    (Join-Path $root 'agents/openai.yaml'),
    (Join-Path $root 'examples/01-mother-article.md'),
    (Join-Path $root 'tests/test-cases.md')
)

foreach ($file in $requiredFiles) {
    if (-not (Test-Path -LiteralPath $file)) {
        Write-Output "FAIL: missing file $file"
        exit 1
    }
}

$skillText = Get-Content -LiteralPath (Join-Path $root 'SKILL.md') -Raw
$patterns = @('article-write', '\.agents/account-context\.md', 'scan-score-topic', 'skill', 'agent', 'AI')

foreach ($pattern in $patterns) {
    if ($skillText -notmatch $pattern) {
        Write-Output "FAIL: missing pattern $pattern"
        exit 1
    }
}

Write-Output 'PASS: article_write structure verified'
