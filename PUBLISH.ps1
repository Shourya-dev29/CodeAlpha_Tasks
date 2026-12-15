$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
if (!(Get-Command git -ErrorAction SilentlyContinue)) { throw 'Install Git: https://git-scm.com/' }
if (!(Get-Command gh -ErrorAction SilentlyContinue)) { throw 'Install GitHub CLI: https://cli.github.com/' }
gh auth status
if ($LASTEXITCODE -ne 0) { gh auth login; if ($LASTEXITCODE -ne 0) { throw 'GitHub authentication failed' } }
$owner = gh api user --jq .login
if ($LASTEXITCODE -ne 0) { throw 'Unable to identify account' }
$repo = "$owner/CodeAlpha_AI_Tasks"
Write-Host "Target: https://github.com/$repo"
if ((Read-Host 'Publish this portfolio in a new PUBLIC repository? Type YES') -ne 'YES') { exit }
gh repo view $repo --json name 2>$null
if ($LASTEXITCODE -eq 0) { throw "Repository already exists. Stopping to avoid overwriting: $repo" }
if (Test-Path .git) { throw 'A local Git repository already exists. Inspect its remotes before publishing manually.' }
git init -b main
if ($LASTEXITCODE -ne 0) { throw 'git init failed' }
git add .
if ($LASTEXITCODE -ne 0) { throw 'git add failed' }
git commit -m 'Add four CodeAlpha artificial intelligence projects'
if ($LASTEXITCODE -ne 0) { throw 'git commit failed; configure Git user.name and user.email' }
gh repo create $repo --public --source=. --remote=origin --push
if ($LASTEXITCODE -ne 0) { throw 'GitHub publish failed; inspect local Git status before retrying' }
Write-Host "Published: https://github.com/$repo"
