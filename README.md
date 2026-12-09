# Central Aurora · laboratório de Agentic Engineering com Codex

Na Central Aurora, o analista de triagem precisa comparar pedidos em canais diferentes, e o solicitante volta a perguntar o que aconteceu. A tarefa prioritária do piloto é ordenar a fila e devolver uma resolução consultável. Identifique entradas, saída esperada, ponto de falha e medida inicial no [acordo](trabalho/acordo.md). Depois compare os dois chamados. O que vem primeiro, recuperar o computador usado pela recepção ou reservar o projetor para a demonstração de amanhã? A base traz duas entrevistas, 12 pedidos fictícios e uma aplicação Python que já registra protocolos.

## Material do participante

Abra a [Apostila do aluno](docs/Central-Aurora-Apostila-do-Aluno.pdf) para percorrer o caso com comandos, prompts e critérios de conferência. Se recebeu o ZIP, extraia-o e abra a pasta que contém este README. A primeira página explica como iniciar o histórico Git para acompanhar o diff.

## Primeira execução

Em **Code → HTTPS**, copie a URL deste repositório. Em uma pasta de sua escolha, execute `git clone URL_COPIADA aurora-lab`, substituindo `URL_COPIADA` pelo endereço. Entre na pasta com `cd aurora-lab`. Abra essa mesma pasta no Codex para o exercício. Você precisa de Git, navegador e Python 3.10 ou superior com SQLite. A aplicação usa a biblioteca padrão do Python.

```sh
python --version
python -m unittest testes.test_base -v
python -m app.servidor
```

No Windows, você pode usar `py -3` no lugar de `python`. No macOS ou Linux, use `python3` se necessário. Os quatro testes de base devem passar. Abra http://127.0.0.1:8765 no mesmo computador. Em uma base nova, a fila começa por A001 e tem oito pedidos abertos. Deixe o servidor nesse terminal e abra outro na raiz do clone para os próximos comandos.

## Por onde começar

1. Leia o [briefing](requisitos/briefing.md) e compare as [transcrições](discovery/transcricoes/) com os [resumos](discovery/resumos/) e os [formulários](discovery/formularios/). Peça ao Codex duas preferências conflitantes, com arquivo, minuto e protocolo. Faça sua previsão para A001 e A002. Reproduza a contagem de encerramentos com resolução usando o [CSV](dados/pedidos.csv), o [catálogo](dados/catalogo.json) e o [dicionário](dados/LEIA-ME.md).
2. Depois da previsão, consulte a [decisão de Operações](requisitos/decisao-operacoes.md). Preencha o [acordo](trabalho/acordo.md). Descreva em Dado / Quando / Então o que deve acontecer se a resolução contiver apenas três espaços. Aprove o plano antes de pedir a implementação ao Codex.
3. Execute `python -m unittest testes.test_aceite -v`. As falhas em RF02 e RF03 marcam o ponto de partida. Implemente as regras em [app/regras.py](app/regras.py), examine `git diff -- app/regras.py` e execute `python -m unittest discover -s testes -v`. O piloto termina com oito testes aprovados.
4. Encerre o servidor com Ctrl+C, inicie-o de novo com o mesmo comando e recarregue a página. Abra um pedido, anote o protocolo, tente concluir com três espaços e confira se ele continua aberto. Conclua com uma resolução válida. Reinicie o serviço com o mesmo banco e consulte o protocolo. Registre no [handoff](trabalho/handoff.md) a decisão de aceite e o que você observou. A [extensão de 15 minutos](requisitos/mudanca-60.md) acrescenta um filtro por categoria após o aceite do piloto.

O primeiro início do servidor importa os dados para `local/aurora.sqlite3`. Para ensaiar com dados novos, escolha um nome de banco ainda livre, por exemplo `python -m app.servidor --banco local/ensaio.sqlite3 --porta 8766`, e abra http://127.0.0.1:8766. Para conferir a persistência, repita o comando com o mesmo nome de banco.

## Consulte o histórico como solicitante

Depois de verificar a persistência, abra o CSV e a seção de avaliação em [trabalho/handoff.md](trabalho/handoff.md). Anote o que A008 e A009 permitem afirmar. Pergunte ao Codex como cada chamado foi resolvido. Compare as duas respostas com a fonte e decida se aceita ou devolve cada uma. Um chamado concluído pode ter a resolução vazia. Nesse caso, o assistente deve indicar que falta o registro da ação.

## Aplicação no seu projeto

Escolha um ticket que voltou de QA por uma dúvida de regra. Substitua as entrevistas por duas fontes do seu projeto e escolha um recorte de dados que possa usar. Identifique quem decide, formule um exemplo que distinga as interpretações e valide esse exemplo com a pessoa responsável. Use o acordo e o handoff para ligar a decisão a um teste e a uma evidência observável. Compare com mudanças anteriores de porte semelhante usando o aceite na primeira revisão, o tempo até o aceite e o custo por entrega aceita, incluindo o esforço de especificação e revisão.
