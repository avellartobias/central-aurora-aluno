# Piloto da Central Aurora
**Patrocinadora:** Coordenadora de Operações da unidade. **Usuários:** solicitante e analista de triagem. A unidade fictícia Aurora recebe pedidos de apoio técnico, salas e materiais em canais dispersos. A coordenadora quer decidir se uma fila compartilhada merece um piloto de um turno.

| ID | Necessidade acordada | Como observar |
|---|---|---|
| RF01 | Registrar título, categoria do catálogo, impacto e prazo opcional. | O envio devolve protocolo único. A fila mostra a equipe responsável. |
| RF02 | Exibir apenas abertos na ordem que a coordenadora aprovar. | Comparar protocolos de impactos diferentes, empate de prazo e prazo vazio. |
| RF03 | Encerrar um pedido e consultar o resultado pelo protocolo. | Conferir a condição de encerramento com a coordenadora de Operações. Reabrir a consulta após reiniciar. |
| RNF01 | Rodar localmente com a biblioteca padrão Python e SQLite. | Reiniciar com o mesmo banco mantém registro e resolução. |

A base inicial já oferece formulário, consulta, fila e armazenamento. A oficina muda a regra da fila e do encerramento. Preservar o histórico, inclusive os registros antigos sem resolução. Login corporativo, notificações, deduplicação automática e hospedagem ficam para outro ciclo.

**Antes de implementar.** Use entrevistas, memórias, formulários e dados para registrar sua hipótese. No refinamento, use a decisão que Tobias apresentar na chamada ou consulte o [registro de Operações](decisao-operacoes.md) para repetir a prática individualmente. Complete o [acordo](../trabalho/acordo.md). Registre no [handoff](../trabalho/handoff.md) quais comportamentos você realmente observou.
