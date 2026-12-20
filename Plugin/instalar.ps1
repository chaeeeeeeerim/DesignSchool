# Instala os adaptadores do DesignSchool num projeto (Windows).
param([string]$Destino = ".")
$Raiz = Split-Path -Parent $PSScriptRoot
python "$Raiz/Plugin/cli/designschool.py" instalar $Destino
