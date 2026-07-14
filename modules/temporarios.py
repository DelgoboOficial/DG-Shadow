import os
import shutil

PASTAS_TEMP = [
    ("/tmp",                        "Arquivos temporários do sistema"),
    ("/var/tmp",                    "Arquivos temporários persistentes"),
    ("~/.cache/thumbnails",         "Miniaturas de imagens (thumbnails)"),
    ("~/.local/share/Trash/files",  "Lixeira — arquivos deletados"),
    ("~/.local/share/Trash/info",   "Lixeira — informações dos arquivos"),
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

def verificar_temporarios():
    print("\n[🗑️  ARQUIVOS TEMPORÁRIOS E LIXEIRA]")
    encontrados = []

    for caminho, descricao in PASTAS_TEMP:
        caminho_real = os.path.expanduser(caminho)
        if os.path.exists(caminho_real):
            tamanho = _tamanho_pasta(caminho_real)
            encontrados.append((caminho_real, descricao, tamanho))
            print(f"  📁 {descricao}")
            print(f"     Caminho: {caminho_real}")
            print(f"     Tamanho: {_formatar_tamanho(tamanho)}")
        else:
            print(f"  ✅ {descricao} — vazia ou não encontrada")

    print("\n" + "─" * 40)
    print("  📋 ANÁLISE DOS TEMPORÁRIOS")
    print("─" * 40)

    total = sum(t for _, _, t in encontrados)

    if encontrados:
        print(f"\n  ⚠️  {len(encontrados)} pasta(s) encontrada(s).")
        print(f"  Total ocupado: {_formatar_tamanho(total)}")
        print("\n  💡 Arquivos temporários e lixeira podem conter rastros")
        print("  de atividade e arquivos que você pensava ter apagado.")
        print("  Limpar é seguro — o sistema recria o que precisar.")
    else:
        print("\n  ✅ Nenhum arquivo temporário encontrado.")

    return {"encontrados": encontrados, "total": total}

def limpar_temporarios(dados):
    encontrados = dados.get("encontrados", [])
    if not encontrados:
        print("\n  ✅ Nada para limpar.")
        return 0

    liberado = 0
    print()
    for caminho, descricao, tamanho in encontrados:
        try:
            for item in os.listdir(caminho):
                item_path = os.path.join(caminho, item)
                try:
                    if os.path.isfile(item_path) or os.path.islink(item_path):
                        os.remove(item_path)
                    elif os.path.isdir(item_path):
                        shutil.rmtree(item_path)
                except:
                    pass
            liberado += tamanho
            print(f"  ✅ {descricao} limpa.")
        except Exception as e:
            print(f"  ❌ Erro ao limpar {descricao}: {e}")

    print(f"\n  🧹 Espaço liberado: {_formatar_tamanho(liberado)}")
    return liberado