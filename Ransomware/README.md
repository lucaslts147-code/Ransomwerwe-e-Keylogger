# Ransomware — demonstração segura

O script `ransomware_simulado.py` demonstra o conceito de criptografia e recuperação usando apenas uma mensagem de exemplo mantida em memória. Ele não percorre diretórios, não abre arquivos pessoais e não modifica o sistema.

## Executar
```bash
python -m pip install cryptography
python Ransomware/ransomware_simulado.py
```

A chave é criada e usada somente durante a execução; a demonstração não grava dados no disco.
