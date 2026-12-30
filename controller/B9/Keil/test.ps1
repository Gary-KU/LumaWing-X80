$ErrorActionPreference='Stop'
Push-Location $PSScriptRoot
try{
 New-Item -ItemType Directory -Force Objects|Out-Null
 foreach($test in 'test','test_motor'){
  gcc -std=c11 -Wall -Werror "$test.c" -o "./Objects/$test.exe"
  if($LASTEXITCODE){throw "$test compilation failed"}
  & "./Objects/$test.exe"
  if($LASTEXITCODE){throw "$test failed"}
 }
}finally{Pop-Location}
