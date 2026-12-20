-- DesignSchool - exemplo de UI Roblox (trecho ilustrativo, LocalScript)
local Players = game:GetService("Players")
local playerGui = Players.LocalPlayer:WaitForChild("PlayerGui")

local gui = Instance.new("ScreenGui")
gui.Name = "DesignSchoolExemplo"
gui.Parent = playerGui

local function canto(instancia, raio)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, raio)
	c.Parent = instancia
end

-- ===== Clima clássico: OldRoblox =====
local janelaClassica = Instance.new("Frame")
janelaClassica.Size = UDim2.fromOffset(320, 200)
janelaClassica.Position = UDim2.new(0, 24, 0, 24)
janelaClassica.BackgroundColor3 = Color3.fromRGB(163, 162, 165)
janelaClassica.BorderSizePixel = 2
janelaClassica.BorderColor3 = Color3.fromRGB(40, 40, 40)
janelaClassica.Parent = gui
canto(janelaClassica, 6)

local tituloClassico = Instance.new("TextLabel")
tituloClassico.Size = UDim2.new(1, 0, 0, 36)
tituloClassico.BackgroundColor3 = Color3.fromRGB(13, 105, 172)
tituloClassico.Text = "LOJA CLÁSSICA"
tituloClassico.Font = Enum.Font.GothamBlack
tituloClassico.TextColor3 = Color3.fromRGB(255, 255, 255)
tituloClassico.TextStrokeTransparency = 0.4
tituloClassico.Parent = janelaClassica
canto(tituloClassico, 6)

local botaoClassico = Instance.new("TextButton")
botaoClassico.Size = UDim2.fromOffset(160, 44)
botaoClassico.Position = UDim2.new(0.5, -80, 1, -64)
botaoClassico.BackgroundColor3 = Color3.fromRGB(75, 151, 75)
botaoClassico.BorderSizePixel = 2
botaoClassico.BorderColor3 = Color3.fromRGB(30, 60, 30)
botaoClassico.Text = "JOGAR"
botaoClassico.Font = Enum.Font.GothamBlack
botaoClassico.TextColor3 = Color3.fromRGB(255, 255, 255)
botaoClassico.TextStrokeTransparency = 0.4
botaoClassico.Parent = janelaClassica
canto(botaoClassico, 6)

-- ===== Clima atual: ActualRoblox =====
local painelAtual = Instance.new("Frame")
painelAtual.Size = UDim2.fromOffset(320, 200)
painelAtual.Position = UDim2.new(0, 24, 0, 248)
painelAtual.BackgroundColor3 = Color3.fromRGB(25, 25, 30)
painelAtual.BackgroundTransparency = 0.08
painelAtual.BorderSizePixel = 0
painelAtual.Parent = gui
canto(painelAtual, 20)

local tituloAtual = Instance.new("TextLabel")
tituloAtual.Size = UDim2.new(1, -32, 0, 32)
tituloAtual.Position = UDim2.fromOffset(16, 14)
tituloAtual.BackgroundTransparency = 1
tituloAtual.Text = "Descobrir"
tituloAtual.Font = Enum.Font.GothamBold
tituloAtual.TextSize = 22
tituloAtual.TextColor3 = Color3.fromRGB(255, 255, 255)
tituloAtual.TextXAlignment = Enum.TextXAlignment.Left
tituloAtual.Parent = painelAtual

local botaoAtual = Instance.new("TextButton")
botaoAtual.Size = UDim2.new(1, -32, 0, 48)
botaoAtual.Position = UDim2.new(0, 16, 1, -64)
botaoAtual.BackgroundColor3 = Color3.fromRGB(0, 176, 111)
botaoAtual.BorderSizePixel = 0
botaoAtual.Text = "Jogar"
botaoAtual.Font = Enum.Font.GothamBold
botaoAtual.TextSize = 18
botaoAtual.TextColor3 = Color3.fromRGB(255, 255, 255)
botaoAtual.Parent = painelAtual
canto(botaoAtual, 14)
