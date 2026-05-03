from colorama import Fore, Style, init

# Inicializa o colorama
init(autoreset=True)

# Lista com os níveis do reservatório
niveis = [
    "Muito baixo (crítico)",
    "Baixo",
    "Médio",
    "Alto",
    "Muito alto (alerta)"
]

# Função para definir a cor de acordo com o nível
def definir_cor(nivel):
    if nivel == 1:
        return Fore.RED
    elif nivel == 2:
        return Fore.YELLOW
    elif nivel == 3:
        return Fore.GREEN
    elif nivel == 4:
        return Fore.CYAN
    elif nivel == 5:
        return Fore.BLUE

# Título do sistema
print("=== Sistema de Monitoramento de Água ===\n")

# Simulação dos níveis
for i in range(5):
    cor = definir_cor(i + 1)
    print(cor + f"Nível {i+1}: {niveis[i]}")

# Reset final (boa prática)
print(Style.RESET_ALL) 