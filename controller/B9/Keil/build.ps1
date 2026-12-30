param([string]$Bin="D:\app\Keil_v5\ARM\ARMCLANG\bin")
$ErrorActionPreference='Stop'
Push-Location $PSScriptRoot
try {
 New-Item -ItemType Directory -Force Objects | Out-Null
 & "$Bin/armclang.exe" --target=arm-arm-none-eabi -mcpu=cortex-m0plus -mthumb -ffreestanding -std=c11 -Wall -Werror -Oz -g -c main.c -o Objects/main.o
 if($LASTEXITCODE){throw 'compile failed'}
 & "$Bin/armlink.exe" --entry=Reset_Handler --scatter=B8.sct --no_scanlib --info=sizes Objects/main.o -o Objects/B8.axf
 if($LASTEXITCODE){throw 'link failed'}
 & "$Bin/fromelf.exe" --i32combined --output=Objects/B8.hex Objects/B8.axf
 if($LASTEXITCODE){throw 'hex failed'}
} finally {Pop-Location}

