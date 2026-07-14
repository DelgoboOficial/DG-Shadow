from menu import exibir_menu, obter_escolha
from modules.historico import verificar_historico, limpar_historico
from modules.temporarios import verificar_temporarios, limpar_temporarios
from modules.cache import verificar_cache, limpar_cache
from modules.logs import verificar_logs, limpar_logs
from modules.metadados import verificar_metadados, limpar_metadados
from modules.relatorio import gerar_relatorio

def confirmar(msg="  Deseja limpar agora? [s/N]: "):
    return input(msg).strip().lower() == "s"

def executar():
    # Guarda dados da sessão para o relatório
    sessao = {
        "historico": None,
        "temporarios": None,
        "cache": None,
        "logs": None,
        "metadados": None,
    }

    while True:
        exibir_menu()
        escolha = obter_escolha()

        if escolha == "1":
            dados = verificar_historico()
            if dados["encontrados"] and confirmar():
                limpar_historico(dados)
                sessao["historico"] = dados

        elif escolha == "2":
            dados = verificar_temporarios()
            if dados["encontrados"] and confirmar():
                limpar_temporarios(dados)
                sessao["temporarios"] = dados

        elif escolha == "3":
            dados = verificar_cache()
            if dados["encontrados"] and confirmar():
                limpar_cache(dados)
                sessao["cache"] = dados

        elif escolha == "4":
            dados = verificar_logs()
            if dados["encontrados"] and confirmar():
                limpar_logs(dados)
                sessao["logs"] = dados

        elif escolha == "5":
            dados = verificar_metadados()
            if (dados["arquivos_exif"] or dados["arquivos_mat2"]) and confirmar():
                limpar_metadados(dados)
                sessao["metadados"] = dados

        elif escolha == "6":
            print("\n  Iniciando limpeza completa...\n")
            d_hist  = verificar_historico()
            d_temp  = verificar_temporarios()
            d_cache = verificar_cache()
            d_logs  = verificar_logs()
            d_meta  = verificar_metadados()

            print("\n" + "─" * 40)
            print("  ⚠️  RESUMO DA LIMPEZA COMPLETA")
            print("─" * 40)

            if confirmar("\n  Confirma limpeza de tudo acima? [s/N]: "):
                limpar_historico(d_hist)
                limpar_temporarios(d_temp)
                limpar_cache(d_cache)
                limpar_logs(d_logs)
                limpar_metadados(d_meta)
                print("\n  ✅ Limpeza completa finalizada!")

                sessao["historico"]   = d_hist
                sessao["temporarios"] = d_temp
                sessao["cache"]       = d_cache
                sessao["logs"]        = d_logs
                sessao["metadados"]   = d_meta

        elif escolha == "7":
            print("\n  Gerando relatório da sessão...")
            gerar_relatorio(
                dados_historico=sessao["historico"],
                dados_temporarios=sessao["temporarios"],
                dados_cache=sessao["cache"],
                dados_logs=sessao["logs"],
                dados_metadados=sessao["metadados"],
            )

        elif escolha == "0":
            print("\n  Encerrando DG Privacy Cleaner. Até logo!\n")
            break

        input("\n  Pressione ENTER para voltar ao menu...")

executar()