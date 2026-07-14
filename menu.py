def exibir_menu():
    print("\n" + "=" * 40)
    print("  DG Shadow v1.0")
    print("  Linux Privacy Cleaner Tool")
    print("=" * 40)
    print("\n  O que deseja limpar?\n")
    print("  [1] Histórico do terminal")
    print("  [2] Arquivos temporários e lixeira")
    print("  [3] Cache de aplicativos")
    print("  [4] Logs do sistema")
    print("  [5] Metadados de arquivos")
    print("  [6] Limpeza completa")
    print("  [7] Gerar relatório da sessão")
    print("  [0] Sair")
    print()

def obter_escolha():
    while True:
        escolha = input("  Escolha uma opção: ").strip()
        if escolha in ["0", "1", "2", "3", "4", "5", "6", "7"]:
            return escolha
        print("  Opção inválida. Tente novamente.")