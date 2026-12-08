# Organizar Screenshots Tibia

Script em Python para automatizar a organização e renomeação de screenshots do jogo Tibia, agrupando os arquivos por personagem e tipo de evento.

## Problema

O cliente do Tibia salva todas as screenshots em um único diretório seguindo o padrão `DATA_HORA_PERSONAGEM_EVENTO.png`. Conforme o volume de screenshots aumenta, localizar registros antigos de um personagem ou evento específico se torna muito trabalhoso.

## Solução (Antes e Depois)

**Antes:**
```text
screenshots/
├── 2026-10-15_14-30-00_NomePersonagem_LevelUp.png
└── 2026-10-15_15-10-22_NomePersonagem_BossDefeated.png
```

**Depois:**
```text
screenshots/
└── NomePersonagem/
    ├── LevelUp/
    │   └── NomePersonagem_LevelUp_2026-10-15_14-30-00.png
    └── BossDefeated/
        └── NomePersonagem_BossDefeated_2026-10-15_15-10-22.png
```

## Funcionalidades

- **Localização automática:** identifica o diretório padrão de screenshots do Tibia no Windows usando `pathlib.Path`.
- **Extração de metadados:** filtra arquivos `.png` e extrai data, hora, nome do personagem e origem (evento) diretamente do nome do arquivo.
- **Organização em diretórios:** cria automaticamente a estrutura de pastas `Personagem/Evento`.
- **Renomeação padronizada:** renomeia e move os arquivos para o formato `Personagem_Evento_Data_Hora.png`.
- **Tratamento de exceções:** ignora arquivos fora do padrão esperado (`ValueError`) e trata falhas de movimentação ou permissão (`OSError`) sem interromper a execução.
- **Zero dependências externas:** utiliza apenas a biblioteca padrão do Python.

## Pré-requisitos

- Python 3 instalado.
- Sistema operacional Windows (diretório padrão: `%USERPROFILE%\AppData\Local\Tibia\packages\Tibia\screenshots`).

## Como executar

1. Clone o repositório:
```bash
git clone https://github.com/sergiojr16/organizar-screenshots-tibia.git
cd organizar-screenshots-tibia
```

2. Execute o script:
```bash
python organizar_screenshots_tibia.py
```

3. Ao finalizar, o terminal exibirá o total de screenshots movidas. Pressione **Enter** para encerrar.
