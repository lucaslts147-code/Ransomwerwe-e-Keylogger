# Conferência dos requisitos do desafio

## Modalidade escolhida
O enunciado permite implementar os exemplos ou documentar em detalhes os estudos, reflexões e aprendizados. Este repositório utiliza uma adaptação segura: demonstrações limitadas, análise conceitual e documentação defensiva.

## Checklist

| Requisito do enunciado | Situação | Evidência |
|---|---|---|
| Repositório público no GitHub | Atendido | Repositório público. |
| README detalhado | Atendido | `README.md`. |
| Projeto em Python | Parcial/seguro | Scripts demonstrativos em `Keylogger/` e `Ransomware/`. |
| Estudo de ransomware | Atendido em nível conceitual | `Ransomware/README.md` e `ransomware_simulado.py`. |
| Criar arquivos de teste e criptografar/descriptografar arquivos | Não implementado | A simulação trabalha somente com uma mensagem fictícia em memória e não toca no disco. |
| Mensagem de resgate | Atendido como texto fictício | `Ransomware/LEIA ISSO.txt`. |
| Estudo de keylogger | Atendido em nível conceitual | `Keylogger/README.md` e `entrada_voluntaria.py`. |
| Captura de teclas do sistema e gravação em TXT | Não implementado | O exemplo recebe entrada voluntária no terminal e não registra teclas globais. |
| Furtividade e envio automático por e-mail | Não implementados | O risco é discutido sem criar coleta oculta ou transmissão de dados. |
| Prevenção e defesa | Atendido | `docs/medidas_de_protecao.md`. |
| Metodologia e resultados | Atendido como documentação | `docs/metodologia.md` e `docs/guia_execucao.md`. |
| Capturas de tela | Incluídas; revisar antes da entrega | Pasta `images/`. |

## Como explicar as adaptações
As funções de captura furtiva, envio automático de informações e criptografia de arquivos foram substituídas por alternativas transparentes e inofensivas. Isso preserva o objetivo didático de compreender os conceitos e as defesas sem disponibilizar ferramentas que possam prejudicar pessoas ou sistemas.

## Revisão final antes de entregar
- [ ] Confirmar que as capturas em `images/` não exibem e-mails, tokens, senhas, chaves ou dados pessoais.
- [ ] Confirmar que todas as imagens correspondem às atividades documentadas.
- [ ] Executar somente os dois scripts seguros descritos no guia e registrar o resultado observado.
- [ ] Conferir se o README e os links internos abrem corretamente.
- [ ] Colar o link do repositório e uma breve descrição no botão de entrega da plataforma.

## Descrição curta sugerida para a entrega
Laboratório acadêmico em Python sobre ransomware e keyloggers, com simulações seguras, documentação da metodologia, análise de riscos e medidas de prevenção e defesa.
