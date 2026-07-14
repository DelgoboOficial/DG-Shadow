import os
import subprocess

LOGS = [
    ("/var/log/syslog",         "Log geral do sistema",             True),
    ("/var/log/auth.log",       "Log de autenticações e logins",    True),
    ("/var/log/kern.log",       "Log do kernel",                    True),
    ("/var/log/dpkg.log",       "Log de instalações de pacotes",    True),
    ("/var/log/apt/history.log","Log de histórico do APT",          True),
    ("/var/log/apt/term.log",   "Log de terminal do APT",           True),
    ("~/.xsession-errors",      "Erros da sessão gráfica",          False),
]

def _tamanho_arquivo(caminho):
    try:
        return os.path.getsize(caminho)
    except:
        return 0

def _formatar_tamanho(b):
    if b < 1024:
        return f"{b} bytes"
    elif b < 1024 ** 2:
        return f"{b / 1024:.1f} KB"
    elif b < 1024 ** 3:
        return f"{b / 1024**2:.1f} MB"
    else:
        return f"{b / 1024**3:.1f} GB"

def verificar_logs():
    print("\n[📋 LOGS DO SISTEMA]")
    encontrados = []

    for caminho, descricao, precisa_sudo in LOGS:
        caminho_real = os.path.expanduser(caminho)
        if os.path.exists(caminho_real):
            tamanho = _tamanho_arquivo(caminho_real)
            encontrados.append((caminho_real, descricao, tamanho, precisa_sudo))
            sudo_tag = " [requer sudo]" if precisa_sudo else ""
            print(f"  📄 {descricao}{sudo_tag}")
            print(f"     Caminho: {caminho_real}")
            print(f"     Tamanho: {_formatar_tamanho(tamanho)}")
        else:
            print(f"  ✅ {descricao} — não encontrado")

    print("\n" + "─" * 40)
    print("  📋 ANÁLISE DOS LOGS")
    print("─" * 40)

    total = sum(t for _, _, t, _ in encontrados)

    if encontrados:
        print(f"\n  ⚠️  {len(encontrados)} log(s) encontrado(s).")
        print(f"  Total ocupado: {_formatar_tamanho(total)}")
        print("\n  💡 Logs registram tudo que acontece no seu sistema —")
        print("  quais programas você abriu, quando fez login, erros,")
        print("  instalações. São úteis para diagnóstico mas também")
        print("  são um registro detalhado da sua atividade.")
        print("  Limpar é seguro. O sistema cria novos logs automaticamente.")
    else:
        print("\n  ✅ Nenhum log encontrado.")

    return {"encontrados": encontrados, "total": total}

def limpar_logs(dados):
    encontrados = dados.get("encontrados", [])
    if not encontrados:
        print("\n  ✅ Nada para limpar.")
        return 0

    liberado = 0
    print()
    for caminho, descricao, tamanho, precisa_sudo in encontrados:
        try:
            if precisa_sudo:
                resultado = subprocess.run(
                    ["sudo", "truncate", "-s", "0", caminho],
                    capture_output=True, text=True
                )
                if resultado.returncode == 0:
                    print(f"  ✅ {descricao} limpo.")
                    liberado += tamanho
                else:
                    print(f"  ❌ Erro: {resultado.stderr.strip()}")
            else:
                open(caminho, "w").close()
                print(f"  ✅ {descricao} limpo.")
                liberado += tamanho
        except Exception as e:
            print(f"  ❌ Erro ao limpar {descricao}: {e}")

    print(f"\n  🧹 Espaço liberado: {_formatar_tamanho(liberado)}")
    return liberado