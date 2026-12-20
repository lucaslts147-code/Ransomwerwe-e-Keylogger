# Simulação de Ransomware e Keylogger — Laboratório Defensivo

Projeto educacional do desafio da DIO sobre malware e proteção. O objetivo é compreender conceitos e praticar medidas defensivas em um ambiente controlado.

## Estrutura
- `Ransomware/`: demonstração didática de criptografia em memória, sem alterar arquivos do computador.
- `Keylogger/`: exemplo de entrada voluntária no terminal; não monitora teclado globalmente.
- `docs/`: análise dos riscos e recomendações de proteção.
- `images/`: espaço reservado para capturas de tela próprias do laboratório.

## Como executar
Requer Python 3.10+ e a biblioteca `cryptography`.

```bash
python -m pip install cryptography
python Ransomware/ransomware_simulado.py
python Keylogger/entrada_voluntaria.py
```

## Segurança
Este repositório não implementa execução oculta, persistência, captura global de teclas, envio remoto de dados, extorsão ou criptografia em massa. Não use malware real nem teste em dispositivos ou arquivos de terceiros.

Consulte os READMEs de cada pasta e `docs/medidas_de_protecao.md`.
