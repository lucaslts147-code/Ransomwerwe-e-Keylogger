# Projeto acadêmico de Cibersegurança
## Estudo controlado sobre ransomware e keyloggers — foco defensivo

Este repositório apresenta um laboratório educacional em Python para estudar conceitos associados a ransomware e keyloggers, registrar demonstrações seguras e refletir sobre prevenção, detecção e resposta.

## Relação com o desafio

O enunciado permite implementar os exemplos ou **documentar em detalhes os estudos, reflexões e aprendizados**, adaptando as atividades para um cenário seguro. Este projeto segue a alternativa de demonstrações limitadas e documentação defensiva.

| Item solicitado | O que está neste repositório |
|---|---|
| README detalhado | Este arquivo, com objetivo, estrutura, execução e limites. |
| Ransomware simulado | `Ransomware/ransomware_simulado.py`: demonstra criptografia e recuperação de uma mensagem fictícia somente em memória. |
| Arquivos de teste e criptografia/descriptografia de arquivos | Não implementados nesta versão. A demonstração não acessa nem altera arquivos do computador; essa limitação está documentada. |
| Mensagem de resgate | `Ransomware/LEIA ISSO.txt`: exemplo textual fictício, sem endereço de pagamento ou instrução real. |
| Keylogger simulado | `Keylogger/entrada_voluntaria.py`: recebe uma frase digitada voluntariamente no terminal; não monitora o teclado do sistema. |
| Registro em TXT, furtividade e envio automático por e-mail | Não implementados. O projeto explica o risco e as defesas, mas não coleta teclas, não se oculta e não transmite informações. |
| Medidas de defesa | `docs/medidas_de_protecao.md`. |
| Metodologia e evidências | `docs/metodologia.md`, `evidencias/README.md` e pasta `images/`. |
| Instruções de execução | `docs/guia_execucao.md`. |

## Objetivos de aprendizagem
- Entender impactos sobre confidencialidade, integridade e disponibilidade.
- Reconhecer, em nível conceitual, como ransomware e keyloggers ameaçam dados.
- Observar demonstrações inofensivas em Python.
- Documentar limitações, resultados e medidas de proteção.
- Utilizar o GitHub como portfólio técnico.

## Estrutura
| Pasta/arquivo | Conteúdo |
|---|---|
| `Keylogger/` | Entrada voluntária de texto no terminal e explicação da alternativa segura. |
| `Ransomware/` | Demonstração conceitual em memória e mensagem fictícia ilustrativa. |
| `docs/` | Metodologia, guia de execução e medidas de proteção. |
| `images/` | Capturas de tela do laboratório. |
| `evidencias/` | Orientações para registrar as etapas. |

## Como executar
Consulte o [Guia de execução](docs/guia_execucao.md). As demonstrações usam apenas dados fictícios e não alteram arquivos do computador.

## Documentação
- [Metodologia](docs/metodologia.md)
- [Medidas de proteção](docs/medidas_de_protecao.md)
- [Guia de execução](docs/guia_execucao.md)
- [Avaliação dos requisitos do desafio](docs/avaliacao_desafio.md)
- [Evidências](evidencias/README.md)
- [Capturas de tela](images/README.md)

## Limites de segurança
Este repositório não distribui captura global/oculta de teclas, coleta de credenciais, persistência, exfiltração ou ransomware que criptografe arquivos reais. Não contém chaves, senhas ou dados pessoais intencionais. As demonstrações mantidas são transparentes, voluntárias e limitadas a dados fictícios em memória.

## Conclusão
O projeto demonstra compreensão conceitual das ameaças e das respectivas defesas por meio de atividades seguras e documentação. As funcionalidades de captura furtiva, envio de dados e alteração de arquivos foram deliberadamente substituídas por explicações e simulações inofensivas.
