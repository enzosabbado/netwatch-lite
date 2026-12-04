O NetWatch Lite é uma ferramenta de monitoramento automatizado de serviços online, desenvolvida em Python. Seu objetivo é verificar periodicamente a disponibilidade e o tempo de resposta de diferentes serviços da internet, identificando possíveis falhas ou lentidão.

A automação funciona realizando requisições HTTP aos serviços configurados. Durante cada verificação, o sistema analisa o código de resposta, mede a latência e valida os dados recebidos, classificando os resultados de acordo com o estado de cada serviço.

Os resultados são armazenados automaticamente em arquivos JSON e logs, permitindo consultar o relatório mais recente e acompanhar o histórico das verificações. Além disso, o projeto possui integração com o Telegram, que envia notificações ao usuário quando são identificadas mudanças relevantes no estado dos serviços monitorados.

Dessa forma, o NetWatch Lite reduz a necessidade de verificações manuais e facilita o acompanhamento da disponibilidade de serviços online.
