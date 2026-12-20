# Projeto acadêmico de Cibersegurança
## Estudo controlado sobre ransomware e keyloggers — foco defensivo

Este repositório documenta um laboratório educacional para compreender riscos, observar demonstrações inofensivas e apresentar medidas de prevenção e resposta a incidentes.

## Objetivos
- Entender impactos sobre confidencialidade, integridade e disponibilidade.
- Documentar metodologia, evidências e resultados.
- Demonstrar conceitos sem monitoramento oculto nem alteração de arquivos reais.
- Apresentar recomendações de prevenção, detecção e recuperação.

## Estrutura
| Pasta/arquivo | Conteúdo |
|---|---|
| `Keylogger/` | Entrada de texto voluntária no terminal; não monitora o sistema. |
| `Ransomware/` | Simulação de criptografia e recuperação somente em memória. |
| `docs/` | Metodologia e medidas de proteção. |
| `images/` | Capturas de tela do laboratório. |
| `evidencias/` | Orientações para documentar as etapas. |

## Como reproduzir as demonstrações seguras
Consulte [Guia de execução](docs/guia_execucao.md).

## Documentação
- [Metodologia](docs/metodologia.md)
- [Medidas de proteção](docs/medidas_de_protecao.md)
- [Guia de execução](docs/guia_execucao.md)
- [Evidências](evidencias/README.md)
- [Capturas de tela](images/README.md)

## Limites de segurança
O projeto não deve conter nem distribuir captura global/oculta de teclas, coleta de credenciais, persistência, exfiltração, ransomware funcional, chaves, senhas ou dados pessoais. As demonstrações mantidas neste repositório são transparentes, voluntárias e limitadas a dados fictícios em memória.

Não execute arquivos desconhecidos. Use apenas ambiente de laboratório autorizado e não teste em dispositivos, contas ou arquivos de terceiros.

## Conclusão
O objetivo é demonstrar compreensão dos riscos e das defesas, não desenvolver ou disponibilizar malware.
