# Tibia Screenshot Organizer

Script em Python para automatizar a organização e renomeação de screenshots do jogo Tibia, agrupando os arquivos por personagem e tipo de evento.

## Problema

O cliente do Tibia salva todas as capturas de tela em um único diretório plano seguindo o padrão `DATA_HORA_PERSONAGEM_EVENTO.png`. Conforme o volume de capturas cresce, localizar registros antigos de um personagem ou evento específico se torna trabalhoso.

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
- **Organização em diretórios:** cria automaticamente a estrutura de pastas `Personagem/Evento` quando ainda não existe.
- **Renomeação padronizada:** renomeia e move os arquivos em lote para o formato `Personagem_Evento_Data_Hora.png`.
- **Tratamento de exceções:** ignora arquivos fora do padrão esperado (`ValueError`) e trata falhas de movimentação ou permissão (`OSError`) sem interromper a execução.
- **Zero dependências externas:** utiliza apenas a biblioteca padrão do Python.

## Como executar

### Opção 1: Executável para Windows (Recomendado — sem instalar Python)

1. Acesse a aba **[Releases](https://github.com/sergiojr16/organizar-screeshots-tibia/releases)** deste repositório.
2. Na versão mais recente, baixe o arquivo `.zip` em **Assets** (ex: `tibia-screenshot-organizer-v1.0.0-win64.zip`).
3. Extraia todo o conteúdo do `.zip` para uma pasta de sua preferência.
4. Abra a pasta extraída e execute o arquivo `organizar_screenshots_tibia.exe`.
5. Aguarde a conclusão no terminal e pressione **Enter** para encerrar.

> **Nota:** Mantenha o arquivo `organizar_screenshots_tibia.exe` dentro da mesma pasta que a subpasta `_internal`, pois ela contém as bibliotecas necessárias para a execução.

### Opção 2: Executando o código-fonte (Python 3)

1. Clone o repositório:
```bash
git clone [https://github.com/sergiojr16/organizar-screeshots-tibia.git](https://github.com/sergiojr16/organizar-screeshots-tibia.git)
cd organizar-screeshots-tibia
```

2. Execute o script:
```bash
python organizar_screenshots_tibia.py
```

3. Ao finalizar, o terminal exibirá o total de screenshots movidas. Pressione **Enter** para encerrar.