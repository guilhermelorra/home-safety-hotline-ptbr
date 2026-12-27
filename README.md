# Home Safety Hotline em português do Brasil

Tradução não oficial, feita por um fã, da versão Steam do jogo. Não tem ligação com o criador nem com a publicadora do jogo.

É preciso ter o jogo na Steam. Este repositório não inclui nenhum arquivo do jogo: só o texto traduzido e os scripts que montam a tradução a partir da sua própria cópia.

## Situação

- Texto traduzido e conferido por script (todos os trechos presentes, marcações preservadas, nomes de criaturas sem repetição).
- Áudios e vídeos não foram alterados.
- Ainda não foi testada por completo dentro do jogo. Podem aparecer problemas de layout ou de contexto.

## Requisitos

- Windows com PowerShell
- Python 3.11 ou parecido
- `pip install UnityPy TypeTreeGeneratorAPI fonttools`
- [Mono.Cecil](https://www.nuget.org/packages/Mono.Cecil) (pacote NuGet): baixe o `.nupkg`, trate como `.zip` e extraia em `tools/cecil/pkg/`, de modo que exista `tools/cecil/pkg/lib/net40/Mono.Cecil.dll`

## Como montar e instalar

1. Com o jogo em inglês, copie a pasta `Home Safety Hotline_Data` da instalação para `original/` dentro deste repositório.
2. Na pasta do repositório, rode:

```
python extract.py "original\Home Safety Hotline_Data" en
python make_ui.py
python build.py
powershell -NoProfile -ExecutionPolicy Bypass -File patch_dll.ps1
```

3. Feche o jogo e rode `Aplicar traducao.bat`.

A ordem importa: `build.py` recria a pasta `build/`, então `patch_dll.ps1` vem depois dele. `make_ui.py` reescreve `pt/ui_1.txt` e acrescenta os blocos de créditos a partir da sua cópia do jogo (eles não ficam no repositório). Alterações de texto da interface devem ser feitas em `make_ui.py`.

Se o jogo não estiver em `C:\Program Files (x86)\Steam`, informe a pasta:

```
"Aplicar traducao.bat" -Jogo "D:\SteamLibrary\steamapps\common\Home Safety Hotline"
```

## Como voltar para o inglês

Rode `Voltar para ingles.bat` (aceita o mesmo `-Jogo`), com o jogo fechado.

Uma atualização do jogo ou a opção "Verificar integridade dos arquivos" da Steam também desfazem a tradução. Depois de uma atualização, apague `original/`, `en/` e `build/` e monte de novo. O instalador não sobrescreve arquivos que não reconhece.

## Organização

| Caminho | Conteúdo |
|---|---|
| `pt/` | texto traduzido por categoria (ligações, fichas, e-mails, livro de arte, interface), em blocos `@@ número` |
| `extract.py` | extrai os textos da sua cópia do jogo para `en/` |
| `dump.py` | gera uma versão legível do inglês (`python dump.py en en_txt`) |
| `make_ui.py` | escreve o texto da interface |
| `build.py` | confere a tradução e gera os arquivos em `build/` |
| `patch_dll.ps1` | traduz as frases fixas que ficam no código do jogo |
| `common.py` | leitura dos arquivos do Unity |
| `aplicar.ps1` | copia a tradução para o jogo ou restaura o original |

Não há um glossário separado neste projeto; a referência dos nomes de criaturas é `pt/names_1.txt`.
