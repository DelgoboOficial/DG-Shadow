import os
import shutil
import subprocess

CACHES = [
    ("~/.cache/mozilla",         "Cache do Firefox",            False),
    ("~/.cache/google-chrome",   "Cache do Google Chrome",      False),
    ("~/.cache/chromium",        "Cache do Chromium",           False),
    ("~/.cache/pip",             "Cache do pip (Python)",       False),
    ("~/.cache/thumbnails",      "Miniaturas de imagens",       False),
    ("/var/cache/apt/archives",  "Cache do APT",                True),
    ("~/.cache",                 "Cache geral de aplicativos",  False),
]

def _tamanho_pasta(caminho):
    total = 0
    try:
        for dirpath, dirnames, filenames in os.walk(caminho):
            for f in filenames:
                fp = os.path.join(dirpath, f)
                try:
                    total += os.path.getsize(fp)
                except:
                    pass
    except:
        pass
    return total

def _formatar_tamanho(b):
    if b < 1024:
        return f"{b} bytes"
    elif b < 1024 ** 2:
        return f"{b / 1024:.1f} KB"
    elif b < 1024 ** 3:
        return f"{b / 1024**2:.1f} MB"
    else:
        return f"{b / 1024**3:.1f} GB"

def verificar_cache():
    print("\n[⚡ CACHE DE APLICATIVOS]")
    encontrados = []

    for caminho, descricao, precisa_sudo in CACHES:
        caminho_real = os.path.expanduser(caminho)
        if os.path.exists(caminho_real):
            tamanho = _tamanho_pasta(caminho_real)
            if tamanho > 0:
                encontrados.append((caminho_real, descricao, tamanho, precisa_sudo))
                sudo_tag = " [requer sudo]" if precisa_sudo else ""
                print(f"  📁 {descricao}{sudo_tag}")
                print(f"     Caminho: {caminho_real}")
                print(f"     Tamanho: {_formatar_tamanho(tamanho)}")
        else:
            print(f"  ✅ {descricao} — não encontrado")

    print("\n" + "─" * 40)
    print("  📋 ANÁLISE DO CACHE")
    print("─" * 40)

    total = sum(t for _, _, t, _ in encontrados)

    if encontrados:
        print(f"\n  ⚠️  {len(encontrados)} cache(s) encontrado(s).")
        print(f"  Total ocupado: {_formatar_tamanho(total)}")
        print("\n  💡 Cache são arquivos temporários que apps guardam para")
        print("  carregar mais rápido. Podem revelar quais apps você usa")
        print("  e quais sites visitou. Limpar é seguro — apps recriam")
        print("  o cache quando necessário.")
    else:
        print("\n  ✅ Nenhum cache encontrado. Tudo limpo!")

    return {"encontrados": encontrados, "total": total}

def limpar_cache(dados):
    encontrados = dados.get("encontrados", [])
    if not encontrados:
        print("\n  ✅ Nada para limpar.")
        return 0

    liberado = 0
    ja_removidos = set()
    print()

    for caminho, descricao, tamanho, precisa_sudo in encontrados:
        # Ignora se pasta pai já foi removida
        if any(caminho.startswith(r) for r in ja_removidos):
            print(f"  ✅ {descricao} — já removido junto com cache geral.")
            liberado += tamanho
            continue

        try:
            if precisa_sudo:
                resultado = subprocess.run(
                    ["sudo", "rm", "-rf", caminho],
                    capture_output=True, text=True
                )
                if resultado.returncode == 0:
                    print(f"  ✅ {descricao} limpo.")
                    liberado += tamanho
                    ja_removidos.add(caminho)
                else:
                    print(f"  ❌ Erro: {resultado.stderr.strip()}")
            else:
                if os.path.exists(caminho):
                    for item in os.listdir(caminho):
                        item_path = os.path.join(caminho, item)
                        try:
                            if os.path.isfile(item_path) or os.path.islink(item_path):
                                os.remove(item_path)
                            elif os.path.isdir(item_path):
                                shutil.rmtree(item_path)
                        except:
                            pass
                    print(f"  ✅ {descricao} limpo.")
                    liberado += tamanho
                    ja_removidos.add(caminho)
        except Exception as e:
            print(f"  ❌ Erro ao limpar {descricao}: {e}")

    print(f"\n  🧹 Espaço liberado: {_formatar_tamanho(liberado)}")
    return liberado