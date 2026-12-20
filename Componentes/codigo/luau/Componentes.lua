-- DesignSchool — Roblox Luau: janela classica (Old) e painel atual (Actual).
-- Coloque num LocalScript dentro de StarterGui. Sem asset de terceiros.

local Players = game:GetService("Players")
local jogador = Players.LocalPlayer
local gui = Instance.new("ScreenGui")
gui.Name = "DesignSchool"
gui.Parent = jogador:WaitForChild("PlayerGui")

local function canto(instancia, raio)
	local c = Instance.new("UICorner")
	c.CornerRadius = UDim.new(0, raio)
	c.Parent = instancia
end

local function borda(instancia, cor, espessura)
	local s = Instance.new("UIStroke")
	s.Color = cor
	s.Thickness = espessura
	s.Parent = instancia
end

-- OLD ROBLOX: cinza, bevel, gradiente vertical, fonte grossa com contorno.
local janela = Instance.new("Frame")
janela.Size = UDim2.fromOffset(320, 220)
janela.Position = UDim2.new(0, 24, 0, 24)
janela.BackgroundColor3 = Color3.fromRGB(163, 162, 165)
janela.Parent = gui
canto(janela, 4)
borda(janela, Color3.fromRGB(40, 40, 40), 2)

local titulo = Instance.new("TextLabel")
titulo.Size = UDim2.new(1, 0, 0, 36)
titulo.BackgroundColor3 = Color3.fromRGB(13, 105, 172)
titulo.Text = "Menu classico"
titulo.Font = Enum.Font.ArialBold
titulo.TextSize = 20
titulo.TextColor3 = Color3.new(1, 1, 1)
titulo.TextStrokeTransparency = 0.4
titulo.Parent = janela

local botaoClassico = Instance.new("TextButton")
botaoClassico.Size = UDim2.fromOffset(180, 48)
botaoClassico.Position = UDim2.new(0.5, -90, 0, 120)
botaoClassico.BackgroundColor3 = Color3.fromRGB(2, 183, 87)
botaoClassico.Text = "Jogar"
botaoClassico.Font = Enum.Font.ArialBold
botaoClassico.TextSize = 24
botaoClassico.TextColor3 = Color3.new(1, 1, 1)
botaoClassico.TextStrokeTransparency = 0.4
botaoClassico.Parent = janela
canto(botaoClassico, 4)
borda(botaoClassico, Color3.fromRGB(30, 30, 30), 1)
local gradiente = Instance.new("UIGradient")
gradiente.Color = ColorSequence.new(
	Color3.fromRGB(120, 230, 170), Color3.fromRGB(2, 150, 70))
gradiente.Rotation = 90
gradiente.Parent = botaoClassico

-- ACTUAL ROBLOX: escuro, card, botao Jogar verde grande.
local painel = Instance.new("Frame")
painel.Size = UDim2.fromOffset(320, 220)
painel.Position = UDim2.new(0, 24, 0, 270)
painel.BackgroundColor3 = Color3.fromRGB(35, 35, 43)
painel.Parent = gui
canto(painel, 18)

local nomeJogo = Instance.new("TextLabel")
nomeJogo.Size = UDim2.new(1, -40, 0, 60)
nomeJogo.Position = UDim2.fromOffset(20, 16)
nomeJogo.BackgroundTransparency = 1
nomeJogo.Text = "Minha experiencia"
nomeJogo.Font = Enum.Font.MontserratBold
nomeJogo.TextSize = 24
nomeJogo.TextColor3 = Color3.new(1, 1, 1)
nomeJogo.TextXAlignment = Enum.TextXAlignment.Left
nomeJogo.Parent = painel

local botaoJogar = Instance.new("TextButton")
botaoJogar.Size = UDim2.new(1, -40, 0, 56)
botaoJogar.Position = UDim2.new(0, 20, 1, -76)
botaoJogar.BackgroundColor3 = Color3.fromRGB(0, 176, 111)
botaoJogar.Text = "Jogar"
botaoJogar.Font = Enum.Font.MontserratBold
botaoJogar.TextSize = 22
botaoJogar.TextColor3 = Color3.new(1, 1, 1)
botaoJogar.Parent = painel
canto(botaoJogar, 12)
