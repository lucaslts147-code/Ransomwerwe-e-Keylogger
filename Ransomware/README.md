# Ransomware — estudo acadêmico e demonstração segura

## Código-fonte
O código desta atividade está nesta pasta: [ransomware_simulado.py](ransomware_simulado.py).

## Objetivo
Apresentar o conceito de criptografia e recuperação de dados em uma demonstração isolada, usando somente uma mensagem fictícia mantida na memória do programa.

## Preparação
A demonstração utiliza a biblioteca `cryptography`. Instale-a, se necessário:

```bash
python -m pip install cryptography
```

## Como executar
Na raiz do repositório, execute:

```bash
python Ransomware/ransomware_simulado.py
```

O programa mostra o texto fictício, o resultado temporário da criptografia e a recuperação do texto original.

## Limites da demonstração
Este exemplo **não é um ransomware funcional**: não percorre pastas, não procura arquivos, não abre, altera, renomeia ou apaga arquivos, não modifica o sistema, não solicita pagamento e não transmite dados pela rede.

A chave e os dados são usados somente durante a execução e permanecem em memória.

## Conclusão
A atividade permite compreender, em ambiente controlado, a ideia de criptografia e recuperação, além de apoiar o estudo de backups, atualizações, menor privilégio e outras medidas de prevenção.
