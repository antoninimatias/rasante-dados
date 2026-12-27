# rasante-dados

Dados públicos usados pelo app pessoal Rasante, atualizados uma vez por dia. Uso não comercial.

A branch `dados` guarda só a versão mais recente:

| Arquivo | Conteúdo | Fonte |
| --- | --- | --- |
| `voos.txt` | Voos registrados para os próximos 45 dias, horários em UTC | [ANAC, SIROS](https://sistemas.anac.gov.br/sas/registros/registros/registros.csv) |
| `rotas/XXX.json` | Rota por código de voo, um arquivo por companhia | [VRS Standing Data](https://github.com/vradarserver/standing-data) (CC0) |
| `status.json` | Data da última atualização de cada um | |

Cada linha de `voos.txt`: voo, dias da semana (1 = segunda), início, fim, origem, destino, partida, chegada.

São horários previstos. Não informam atrasos, cancelamentos nem portões.
