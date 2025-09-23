# run-per-test.ps1  — generate per-test spectra files under target\spectra
$ErrorActionPreference = "Stop"

# 1) Where mvn.cmd lives (yours from IntelliJ):
$mvn = 'C:\Program Files\JetBrains\IntelliJ IDEA 2025.2\plugins\maven\lib\maven3\bin\mvn.cmd'

# 2) Test class and the specific test methods you want to run:
$testClass  = 'org.apache.commons.validator.routines.UrlValidatorTest'
$methodNames = @(
  'testIsValid',
  'testValidator276'
  # add more test method names here if you want them run individually
)

# Keep artifacts under target so RAT doesn't complain
New-Item -ItemType Directory -Force -Path 'target\spectra' | Out-Null

$i = 1
foreach ($m in $methodNames) {
  Write-Host "=== Running T$($i): $testClass#$m ==="

  # Clean previous coverage log
  Remove-Item -Force -ErrorAction SilentlyContinue 'target\method-coverage.log'

  # Run just this test method
  & $mvn "-Drat.skip=true" "-Dtest=$testClass#$m" test | Out-Host

  $pass = $LASTEXITCODE -eq 0
  if ($pass) { $status = 'PASS' } else { $status = 'FAIL' }

  # Create per-test spectrum file
  $outfile = "target\spectra\T$($i).txt"
  if (Test-Path 'target\method-coverage.log') {
    Copy-Item 'target\method-coverage.log' $outfile -Force
  } else {
    # No methods hit? create an empty file so we still record status
    '' | Out-File $outfile -Encoding ascii
  }
  Add-Content -Path $outfile -Value $status

  Write-Host "Saved $outfile [$status]"
  $i++
}
