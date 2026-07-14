# DG Shadow v1.0
**Linux Privacy Cleaner Tool**
Desenvolvido por **Delgobo** — Tecnologia, Privacidade e Segurança Digital.

---

## O que é o DG Privacy Cleaner?

DG Privacy Cleaner é uma ferramenta de limpeza e privacidade para Linux.
Remove rastros de atividade do sistema — histórico de comandos, arquivos
temporários, cache, logs e metadados de arquivos — tudo com explicações
simples e controle total nas suas mãos.

---

## Requisitos

- Linux (qualquer distribuição baseada em Debian/Ubuntu)
- Python 3.6 ou superior
- exiftool: `sudo apt install libimage-exiftool-perl`
- mat2: `sudo apt install mat2`
- Permissão sudo (para limpar logs do sistema)

---

## Como usar

```bash
git clone https://github.com/delgobo/dg-shadow.git
cd dg-privacy-cleaner
python3 main.py
```

---

## Menu principal

| Opção | Função |
|-------|--------|
| 1 | Limpar histórico do terminal |
| 2 | Limpar arquivos temporários e lixeira |
| 3 | Limpar cache de aplicativos |
| 4 | Limpar logs do sistema |
| 5 | Limpar metadados de arquivos |
| 6 | Limpeza completa (tudo de uma vez) |
| 7 | Gerar relatório da sessão |
| 0 | Sair |

---

## O que cada módulo faz

**Histórico do terminal** — apaga o registro de todos os comandos digitados
no Bash, Zsh, Python e outros. Qualquer pessoa com acesso ao sistema
poderia ler esse histórico.

**Arquivos temporários e lixeira** — remove arquivos em `/tmp`, `/var/tmp`,
miniaturas de imagens e esvazia a lixeira completamente. Esses locais
podem guardar rastros de atividade sem você perceber.

**Cache de aplicativos** — limpa o cache do Firefox, Chrome, pip e cache
geral. O cache pode revelar quais sites você visitou e quais programas
você usa. Os apps recriam o cache automaticamente quando necessário.

**Logs do sistema** — apaga os logs do sistema, autenticações, kernel e
instalações de pacotes. Logs registram tudo que acontece no seu Linux,
incluindo horários de uso e programas abertos.

**Metadados de arquivos** — remove informações ocultas de imagens, PDFs,
documentos e vídeos. Fotos podem ter GPS, modelo da câmera e data. PDFs
e documentos podem ter nome do autor e histórico de edições. Ao
compartilhar arquivos, esses dados vão junto sem você perceber.

---

## Ferramentas utilizadas

**exiftool** — remove metadados de imagens (JPG, PNG, GIF) e PDFs.

**mat2** — remove metadados de documentos (ODT, DOCX) e mídia (MP3, MP4).

Os dois trabalham juntos automaticamente. Se apenas um estiver instalado,
o programa usa o disponível.

---

## Relatórios

Ao escolher a opção 7, um relatório da sessão é gerado automaticamente
na pasta `relatorio/` com data e hora no nome.

Exemplo: `relatorio/limpeza_2026-07-13_21-55-39.txt`

O relatório mostra o que foi limpo, quanto espaço foi liberado e
quantos arquivos foram processados.

---

## Estrutura do projeto

dg-privacy-cleaner/
├── main.py
├── menu.py
├── README.md
├── modules/
│   ├── historico.py
│   ├── temporarios.py
│   ├── cache.py
│   ├── logs.py
│   ├── metadados.py
│   └── relatorio.py
└── relatorio/
└── (relatórios gerados aqui)

---

## Sobre a Delgobo

A Delgobo é uma empresa de tecnologia focada em segurança digital,
privacidade e controle total do seu sistema — tudo o que as grandes
empresas não oferecem.

---

## Licença

Projeto de código aberto. Uso livre para fins pessoais e educacionais.