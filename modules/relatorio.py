import os
from datetime import datetime

def gerar_relatorio(dados_historico=None, dados_temporarios=None,
                    dados_cache=None, dados_logs=None, dados_metadados=None):

    os.makedirs("relatorio", exist_ok=True)
    agora = datetime.now()
    nome_arquivo = f"relatorio/limpeza_{agora.strftime('%Y-%m-%d_%H-%M-%S')}.txt"

    linhas = []
    total_liberado = 0
    total_arquivos = 0

    linhas.append("=" * 50)
    linhas.append("  DG Shadow v1.0")
    linhas.append("  Linux Privacy Cleaner Tool")
    linhas.append(f"  Relatório gerado em: {agora.strftime('%d/%m/%Y às %H:%M:%S')}")
    linhas.append("=" * 50)

    def formatar(b):
        if b < 1024:
            return f"{b} bytes"
        elif b < 1024 ** 2:
            return f"{b / 1024:.1f} KB"
        elif b < 1024 ** 3:
            return f"{b / 1024**2:.1f} MB"
        else:
            return f"{b / 1024**3:.1f} GB"

    # HISTÓRICO
    linhas.append("\n[🔍 HISTÓRICO DO TERMINAL]")
    if dados_historico and dados_historico.get("encontrados"):
        qtd = len(dados_historico["encontrados"])
        linhas.append(f"  ✅ {qtd} arquivo(s) de histórico limpo(s).")
        for caminho, descricao, tamanho in dados_historico["encontrados"]:
            linhas.append(f"     → {descricao}: {formatar(tamanho)}")
        total_arquivos += qtd
    else:
        linhas.append("  ℹ️  Nenhum histórico encontrado ou limpeza não executada.")

    # TEMPORÁRIOS
    linhas.append("\n[🗑️  ARQUIVOS TEMPORÁRIOS E LIXEIRA]")
    if dados_temporarios and dados_temporarios.get("encontrados"):
        total = dados_temporarios.get("total", 0)
        qtd = len(dados_temporarios["encontrados"])
        linhas.append(f"  ✅ {qtd} pasta(s) limpas. Espaço liberado: {formatar(total)}")
        for caminho, descricao, tamanho in dados_temporarios["encontrados"]:
            linhas.append(f"     → {descricao}: {formatar(tamanho)}")
        total_liberado += total
    else:
        linhas.append("  ℹ️  Nenhum temporário encontrado ou limpeza não executada.")

    # CACHE
    linhas.append("\n[⚡ CACHE DE APLICATIVOS]")
    if dados_cache and dados_cache.get("encontrados"):
        total = dados_cache.get("total", 0)
        qtd = len(dados_cache["encontrados"])
        linhas.append(f"  ✅ {qtd} cache(s) limpo(s). Espaço liberado: {formatar(total)}")
        for caminho, descricao, tamanho, _ in dados_cache["encontrados"]:
            linhas.append(f"     → {descricao}: {formatar(tamanho)}")
        total_liberado += total
    else:
        linhas.append("  ℹ️  Nenhum cache encontrado ou limpeza não executada.")

    # LOGS
    linhas.append("\n[📋 LOGS DO SISTEMA]")
    if dados_logs and dados_logs.get("encontrados"):
        total = dados_logs.get("total", 0)
        qtd = len(dados_logs["encontrados"])
        linhas.append(f"  ✅ {qtd} log(s) limpo(s). Espaço liberado: {formatar(total)}")
        for caminho, descricao, tamanho, _ in dados_logs["encontrados"]:
            linhas.append(f"     → {descricao}: {formatar(tamanho)}")
        total_liberado += total
    else:
        linhas.append("  ℹ️  Nenhum log encontrado ou limpeza não executada.")

    # METADADOS
    linhas.append("\n[🔍 METADADOS DE ARQUIVOS]")
    if dados_metadados:
        exif = len(dados_metadados.get("arquivos_exif", []))
        mat = len(dados_metadados.get("arquivos_mat2", []))
        pasta = dados_metadados.get("pasta", "—")
        total_meta = exif + mat
        if total_meta > 0:
            linhas.append(f"  ✅ {total_meta} arquivo(s) com metadados limpos.")
            linhas.append(f"     Pasta escaneada: {pasta}")
            if exif:
                linhas.append(f"     → Imagens/PDFs (exiftool): {exif} arquivo(s)")
            if mat:
                linhas.append(f"     → Documentos/Mídia (mat2): {mat} arquivo(s)")
            total_arquivos += total_meta
        else:
            linhas.append("  ℹ️  Nenhum metadado encontrado ou limpeza não executada.")
    else:
        linhas.append("  ℹ️  Módulo de metadados não executado.")

    # RESUMO
    linhas.append("\n" + "=" * 50)
    linhas.append("  RESUMO GERAL")
    linhas.append("=" * 50)
    linhas.append(f"  🧹 Espaço total liberado: {formatar(total_liberado)}")
    linhas.append(f"  📄 Arquivos processados: {total_arquivos}")

    if total_liberado > 0 or total_arquivos > 0:
        linhas.append("\n  ✅ Limpeza concluída com sucesso!")
        linhas.append("  Seu sistema está mais limpo e privado.")
    else:
        linhas.append("\n  ℹ️  Nenhuma limpeza foi executada nesta sessão.")

    linhas.append(f"\n  Relatório salvo em: {nome_arquivo}")
    linhas.append("=" * 50)

    conteudo = "\n".join(linhas)

    with open(nome_arquivo, "w") as f:
        f.write(conteudo)

    print("\n" + conteudo)
    print(f"\n  📄 Arquivo salvo em: {nome_arquivo}")

    return nome_arquivo