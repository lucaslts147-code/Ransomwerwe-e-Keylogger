# Guia passo a passo das demonstrações seguras

## 1. Preparar o ambiente
1. Utilize uma máquina virtual de laboratório autorizada.
2. Faça um snapshot antes da atividade.
3. Não use arquivos pessoais, senhas ou contas reais.
4. Mantenha as demonstrações desconectadas de serviços externos.

## 2. Demonstração de entrada voluntária
Arquivo: `Keylogger/entrada_voluntaria.py`

1. Abra o terminal na pasta do projeto.
2. Execute:
   ```bash
   python Keylogger/entrada_voluntaria.py
   ```
3. Digite somente uma frase fictícia no próprio terminal.
4. Observe que o texto é exibido na mesma sessão e não é enviado nem gravado.

Esta atividade ilustra entrada voluntária de texto. Não é um keylogger e não monitora o teclado fora do terminal.

## 3. Demonstração conceitual de criptografia em memória
Arquivo: `Ransomware/ransomware_simulado.py`

1. Instale a dependência no ambiente de laboratório:
   ```bash
   python -m pip install cryptography
   ```
2. Execute:
   ```bash
   python Ransomware/ransomware_simulado.py
   ```
3. Compare o texto original com o texto recuperado.
4. Confirme que o resultado indica recuperação correta.

A demonstração usa apenas uma mensagem fictícia em memória. Não abre, altera, renomeia ou percorre arquivos e pastas.

## 4. Registrar evidências
1. Faça capturas somente da execução das demonstrações seguras e da documentação.
2. Não mostre credenciais, chaves, tokens, e-mails ou dados pessoais.
3. Salve as imagens em `images/`.
4. Acrescente no relatório uma legenda com objetivo, procedimento e resultado.

## 5. Conclusão sugerida
As atividades demonstram, de forma controlada, conceitos de entrada voluntária e criptografia/recuperação em memória. O laboratório reforça a importância de backups, atualizações, menor privilégio, proteção de endpoints e resposta a incidentes.

## Limitações e segurança
Não utilizar nem publicar ferramentas de captura oculta/global de teclas, coleta de credenciais, persistência, exfiltração ou criptografia destrutiva. Não testar em sistemas ou dados de terceiros.
