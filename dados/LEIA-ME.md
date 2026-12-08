# Dicionário do recorte
Fotografia fictícia em 7/12/2026. Cada linha do CSV representa um protocolo distinto. O arquivo usa UTF-8, vírgula e aspas em títulos que contêm vírgula. Cruze `categoria` com `categorias[].codigo` do JSON para obter o nome e a equipe responsável.

| Campo | Significado |
|---|---|
| protocolo | Identificador único. Os protocolos da carga começam com A. Novos protocolos começam com N. |
| titulo | Descrição curta do pedido. |
| impacto | Alcance declarado por quem solicita, individual ou equipe. |
| prazo | Data desejada ISO (AAAA-MM-DD), vazia quando não há data combinada. |
| status | aberto ou concluido, com grafia de máquina. |
| resolucao | Resposta de encerramento. Uma célula vazia em pedido aberto é esperada. |

No exercício, a presença de texto após remover espaços é um indicador aproximado de registro de resolução. Avaliar a utilidade real exigiria leitura humana. Os registros históricos preservam lacunas anteriores ao piloto.
