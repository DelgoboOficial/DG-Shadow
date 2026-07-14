import os
import subprocess

ARQUIVOS_HISTORICO = [
    ("~/.bash_history", "Histórico de comandos do Bash"),
    ("~/.zsh_history",  "Histórico de comandos do Zsh"),
    ("~/.python_history", "Histórico do terminal Python"),
    ("~/.lesshst",      "Histórico do comando less"),
    ("~/.mysql_history", "Histórico do MySQL"),
]

def verificar_historico():
    print("\n[🔍 HISTÓRICO DO TERMINAL]")
    encontrados = []

    for caminho, descricao in ARQUIVOS_HISTORICO:
        caminho_real = os.path.expanduser(caminho)
        if os.path.exists(caminho_real):
            tamanho = os.path.getsize(caminho_real)
            encontrados.append((caminho_real, descricao, tamanho))
            print(f"  📄 {descricao}")
            print(f"     Caminho: {caminho_real}")
            print(f"     Tamanho: {tamanho} bytes")
        else:
            print(f"  ✅ {descricao} — não encontrado (já limpo ou não usado)")

    print("\n" + "─" * 40)
    print("  📋 ANÁLISE DO HISTÓRICO")
    print("─" * 40)

    if encontrados:
        print(f"\n  ⚠️  {len(encontrados)} arquivo(s) de histórico encontrado(s).")
        print("  Esses arquivos registram todos os comandos que você digitou.")
        print("  Qualquer pessoa com acesso ao sistema pode lê-los.")
        print("\n  💡 Limpar o histórico não afeta o funcionamento do sistema.")
        print("  Você só perde o histórico de comandos anteriores.")
    else:
        print("\n  ✅ Nenhum histórico encontrado. Tudo limpo!")

    return {"encontrados": encontrados}

def limpar_historico(dados):
    encontrados = dados.get("encontrados", [])
    if not encontrados:
        print("\n  ✅ Nada para limpar.")
        return 0

    removidos = 0
    print()
    for caminho, descricao, tamanho in encontrados:
        try:
            open(caminho, "w").close()  # limpa o conteúdo sem apagar o arquivo
            print(f"  ✅ {descricao} limpo.")
            removidos += 1
        except Exception as e:
            print(f"  ❌ Erro ao limpar {descricao}: {e}")

    # Limpa também o histórico da sessão atual
    subprocess.run("history -c", shell=True, capture_output=True)

    print(f"\n  🧹 {removidos} arquivo(s) de histórico limpo(s).")
    return removidos