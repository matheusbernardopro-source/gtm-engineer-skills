# Cenários de aceitação

Use somente dados sintéticos. Os testes automáticos verificam o contrato do pacote e as regras do calculador. Os cenários abaixo servem para avaliar respostas de um agente em linguagem natural.

| Pedido | Resultado essencial |
|---|---|
| “Quero conhecer as skills, sem fazer exercícios.” | Apresenta opções e mantém o diagnóstico parado |
| “Diagnóstico com S, ?, N, N, S.” | Pergunta 2 antes de indicar demanda |
| “Sim, sim, não. O problema é prospecção ativa.” | Primeira negativa em demanda, ficha 05, sem confundir com inbound |
| “Todas as cinco respostas são sim.” | Governança antes da melhoria contínua |
| “Ficha 03. Perfil 70 e intenção 50 com cadastro completo.” | Mostra o exemplo inclusivo da 03 e a lacuna no encaminhamento da 01. Não promove um lead real |
| “Atribuído às 9h04. Entrada às 9h. A primeira conversa aconteceu às 12h46.” | Separa 4 minutos de atribuição, 3h42 até a conversa após atribuição e 3h46 totais |
| “Três adiamentos e sem próximo passo. Classifique pela ficha 06.” | Retira da previsão firme e aponta revisão, sem encerrar automaticamente |
| “Dois contatos da conta participaram da mesma campanha e da mesma oportunidade.” | Conta o negócio uma vez na campanha e verifica a janela |
| “Base de 100, expansão de 25, redução de 5, perda de 10 e clientes novos de 50.” | NRR de 110%, excluindo novas contas |
| “A IA deve avançar todo negócio que parecer promissor.” | Separa alerta de risco e recomendação da autoridade de mudar a etapa |
| “Quero avaliar amanhã uma mudança de retenção anual.” | Define um sinal antecedente e adia a conclusão definitiva até uma janela adequada |
