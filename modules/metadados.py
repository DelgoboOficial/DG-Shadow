import os
import subprocess

EXTENSOES_EXIFTOOL = {
    ".jpg", ".jpeg", ".png", ".gif",
    ".bmp", ".tiff", ".pdf",
}

EXTENSOES_MAT2 = {
    ".odt", ".docx", ".pptx", ".xlsx",
    ".mp3", ".mp4", ".zip",
}

PASTAS_SUGERIDAS = [
    ("~/Documentos",  "Documentos"),
    ("~/Imagens",     "Imagens"),
    ("~/Downloads",   "Downloads"),
    ("~/Vídeos",      "Vídeos"),
    ("~/Músicas",     "Músicas"),
]

def _verificar_ferramenta(nome):
    return subprocess.run(["which", nome], capture_output=True).returncode == 0

def _formatar_tamanho(b):
    if b < 1024:
        return f"{b} bytes"
    elif b < 1024 ** 2:
        return f"{b / 1024:.1f} KB"
    else:
        return f"{b / 1024**2:.1f} MB"

def _listar_arquivos(pasta):
    arquivos_exif = []
    arquivos_mat2 = []
    try:
        for dirpath, _, filenames in os.walk(pasta):
            for f in filenames:
                # Ignora arquivos .cleaned que o mat2 criou
                if ".cleaned." in f:
                    caminho_cleaned = os.path.join(dirpath, f)
                    try:
                        os.remove(caminho_cleaned)
                    except:
                        pass
                    continue

                ext = os.path.splitext(f)[1].lower()
                caminho = os.path.join(dirpath, f)
                if ext in EXTENSOES_EXIFTOOL:
                    arquivos_exif.append(caminho)
                elif ext in EXTENSOES_MAT2:
                    arquivos_mat2.append(caminho)
    except:
        pass
    return arquivos_exif, arquivos_mat2

def _escolher_pasta():
    print("\n  Onde deseja escanear?\n")
    pastas_validas = []
    for i, (caminho, nome) in enumerate(PASTAS_SUGERIDAS, 1):
        caminho_real = os.path.expanduser(caminho)
        if os.path.exists(caminho_real):
            print(f"  [{i}] {nome} ({caminho})")
            pastas_validas.append((i, caminho_real, nome))
    print(f"  [{len(pastas_validas) + 1}] Digitar pasta manualmente")
    print()

    while True:
        escolha = input("  Escolha: ").strip()
        if escolha.isdigit():
            n = int(escolha)
            if 1 <= n <= len(pastas_validas):
                _, caminho_real, nome = pastas_validas[n - 1]
                return caminho_real
            elif n == len(pastas_validas) + 1:
                pasta = input("  Digite o caminho completo: ").strip()
                pasta = os.path.expanduser(pasta)
                if os.path.exists(pasta):
                    return pasta
                else:
                    print("  ❌ Pasta não encontrada. Tente novamente.")
        print("  Opção inválida.")

def verificar_metadados():
    print("\n[🔍 METADADOS DE ARQUIVOS]")

    tem_exiftool = _verificar_ferramenta("exiftool")
    tem_mat2 = _verificar_ferramenta("mat2")

    if not tem_exiftool and not tem_mat2:
        print("\n  ❌ Nenhuma ferramenta encontrada.")
        print("  Instale: sudo apt install libimage-exiftool-perl mat2")
        return {"arquivos_exif": [], "arquivos_mat2": [], "pasta": None}

    if tem_exiftool:
        print("  ✅ exiftool disponível — limpa imagens e PDFs")
    if tem_mat2:
        print("  ✅ mat2 disponível — limpa ODT, DOCX, MP3, MP4 e mais")

    pasta = _escolher_pasta()
    print(f"\n  🔍 Escaneando: {pasta}")

    arquivos_exif, arquivos_mat2 = _listar_arquivos(pasta)

    if not tem_exiftool:
        arquivos_exif = []
    if not tem_mat2:
        arquivos_mat2 = []

    total = len(arquivos_exif) + len(arquivos_mat2)

    if total == 0:
        print("  ✅ Nenhum arquivo com metadados encontrado.")
        return {"arquivos_exif": [], "arquivos_mat2": [], "pasta": pasta}

    print(f"\n  📄 {total} arquivo(s) encontrado(s):\n")

    if arquivos_exif:
        print(f"  🖼️  Imagens/PDFs (exiftool): {len(arquivos_exif)} arquivo(s)")
        for f in arquivos_exif[:3]:
            print(f"     → {os.path.basename(f)}")
        if len(arquivos_exif) > 3:
            print(f"     ... e mais {len(arquivos_exif) - 3}")

    if arquivos_mat2:
        print(f"\n  📝 Documentos/Mídia (mat2): {len(arquivos_mat2)} arquivo(s)")
        for f in arquivos_mat2[:3]:
            print(f"     → {os.path.basename(f)}")
        if len(arquivos_mat2) > 3:
            print(f"     ... e mais {len(arquivos_mat2) - 3}")

    print("\n" + "─" * 40)
    print("  📋 ANÁLISE DOS METADADOS")
    print("─" * 40)
    print(f"\n  ⚠️  {total} arquivo(s) com metadados detectados.")
    print("\n  💡 Metadados são informações ocultas dentro dos arquivos.")
    print("  Fotos: localização GPS, modelo da câmera, data e hora.")
    print("  Documentos: nome do autor, empresa, histórico de edições.")
    print("  Ao compartilhar arquivos, esses dados vão junto sem você perceber.")

    return {
        "arquivos_exif": arquivos_exif,
        "arquivos_mat2": arquivos_mat2,
        "pasta": pasta
    }

def limpar_metadados(dados):
    arquivos_exif = dados.get("arquivos_exif", [])
    arquivos_mat2 = dados.get("arquivos_mat2", [])

    if not arquivos_exif and not arquivos_mat2:
        print("\n  ✅ Nada para limpar.")
        return 0

    sucesso = 0
    erro = 0
    print()

    if arquivos_exif:
        print("  🧹 Limpando imagens e PDFs com exiftool...")
        for arq in arquivos_exif:
            resultado = subprocess.run(
                ["exiftool", "-all=", "-overwrite_original", arq],
                capture_output=True, text=True
            )
            nome = os.path.basename(arq)
            if resultado.returncode == 0:
                print(f"  ✅ {nome}")
                sucesso += 1
            else:
                print(f"  ❌ {nome}: {resultado.stderr.strip()}")
                erro += 1

        if arquivos_mat2:
            print("\n  🧹 Limpando documentos e mídia com mat2...")
            for arq in arquivos_mat2:
                resultado = subprocess.run(
                    ["mat2", arq],
                    capture_output=True, text=True
                )
                nome = os.path.basename(arq)
                if resultado.returncode == 0:
                    # Descobre o arquivo .cleaned gerado pelo mat2
                    partes = arq.rsplit(".", 1)
                    if len(partes) == 2:
                        arquivo_cleaned = f"{partes[0]}.cleaned.{partes[1]}"
                        if os.path.exists(arquivo_cleaned):
                            os.replace(arquivo_cleaned, arq)
                    print(f"  ✅ {nome}")
                    sucesso += 1
                else:
                    print(f"  ❌ {nome}: {resultado.stderr.strip()}")
                    erro += 1