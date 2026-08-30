# Testes de Caixa Branca — Engenharia de Software III

## Sobre o projeto

Este repositório foi desenvolvido para a atividade prática de **Testes de Caixa Branca** da disciplina de **Engenharia de Software III**.

A proposta dá continuidade aos estudos realizados em **Engenharia de Software II**, utilizando como referência temática um sistema de **reservas de laboratório**. Para facilitar a análise estrutural, a regra de negócio foi reescrita de forma simples e didática, permitindo a construção do Grafo de Fluxo de Controle (GFC), o cálculo da complexidade ciclomática, a definição de caminhos independentes e a implementação de testes automatizados.

---

## Função analisada

A unidade escolhida foi a função:

```python
def pode_reservar(reservas, data, hora_inicio, hora_fim):
    if hora_inicio >= hora_fim:
        return False

    for reserva in reservas:
        if reserva["data"] != data:
            continue

        if reserva["status"] != "APROVADA":
            continue

        if (
            hora_inicio < reserva["hora_fim"]
            and hora_fim > reserva["hora_inicio"]
        ):
            return False

    return True
```

### Regra de negócio

A função verifica se uma nova reserva pode ser realizada.

Ela:

1. rejeita horários inválidos, quando o horário inicial é maior ou igual ao horário final;
2. percorre as reservas existentes;
3. ignora reservas de outras datas;
4. ignora reservas que não estejam aprovadas;
5. verifica se existe sobreposição de horários;
6. retorna `False` quando encontra conflito;
7. retorna `True` quando todas as verificações são concluídas sem conflito.

---

## Estrutura do projeto

```text
teste-caixa-branca-ESIII/
├── src/
│   ├── __init__.py
│   └── reserva.py
├── tests/
│   └── test_reserva.py
├── evidencias/
│   ├── cobertura_linhas_ramos.png
│   ├── coverage_report.png
│   ├── teste_final.png
│   └── tests_individuais.png
├── requirements.txt
└── README.md
```

---

# Ferramentas utilizadas

- Python 3.12
- pytest
- pytest-cov
- coverage.py
- Radon

Instalação das dependências:

```powershell
python -m pip install pytest pytest-cov radon
```

Ou, utilizando o `requirements.txt`:

```powershell
python -m pip install -r requirements.txt
```

---

# Comandos rápidos

## Executar os testes

```powershell
python -m pytest
```

## Executar os testes com nomes detalhados

```powershell
python -m pytest -v
```

## Executar os testes com saída de erro reduzida

```powershell
python -m pytest -v --tb=short
```

## Executar os testes com cobertura de linhas e ramos

```powershell
python -m pytest -v --tb=short --cov=src --cov-branch --cov-report=term-missing
```

## Gerar relatório HTML de cobertura

```powershell
python -m pytest -v --cov=src --cov-branch --cov-report=html
```

Depois, abra o relatório no navegador:

```powershell
start htmlcov\index.html
```

## Calcular a complexidade ciclomática

```powershell
python -m radon cc src\reserva.py -s
```

Resultado obtido:

```text
F 1:0 pode_reservar - B (7)
```

O valor `(7)` corresponde à complexidade ciclomática calculada pelo Radon.

---

# Complexidade ciclomática

A complexidade foi calculada manualmente de duas formas.

## Fórmula por nós e arestas

```text
V(G) = E - N + 2P
```

Valores utilizados:

```text
E = 18
N = 13
P = 1
```

Cálculo:

```text
V(G) = 18 - 13 + 2(1)
V(G) = 7
```

## Fórmula pelos pontos de decisão

```text
V(G) = D + 1
```

Foram considerados 6 pontos de decisão:

1. horário inicial maior ou igual ao horário final;
2. existência de próxima reserva no laço;
3. comparação da data;
4. comparação do status;
5. primeira condição da expressão com `and`;
6. segunda condição da expressão com `and`.

Assim:

```text
V(G) = 6 + 1
V(G) = 7
```

Portanto:

```text
V(G) = 7
```

O resultado manual coincidiu com o valor fornecido pelo Radon.

---

# Caminhos básicos

Como `V(G) = 7`, foram definidos sete caminhos básicos linearmente independentes:

| Caminho | Cenário | Resultado esperado |
|---|---|---|
| P1 | Horário inválido (`início >= fim`) | `False` |
| P2 | Não existem reservas | `True` |
| P3 | Reserva existente é de outra data | `True` |
| P4 | Reserva existente não está aprovada | `True` |
| P5 | Nova reserva começa quando a anterior termina | `True` |
| P6 | Nova reserva termina quando a existente começa | `True` |
| P7 | Existe sobreposição de horários | `False` |

Também foi adicionado um oitavo caso de teste para exercitar explicitamente o laço com **mais de uma iteração**.

---

# Testes automatizados

Os testes foram implementados com `pytest`.

Foram criados:

- 7 testes associados aos 7 caminhos básicos;
- 1 teste adicional para múltiplas iterações do laço.

Resultado da execução:

```text
8 passed
```

---

# Cobertura obtida

Comando:

```powershell
python -m pytest --cov=src --cov-branch --cov-report=term-missing
```

Resultado:

```text
Name              Stmts   Miss Branch BrPart  Cover   Missing
-------------------------------------------------------------
src\__init__.py       0      0      0      0   100%
src\reserva.py       11      0     10      0   100%
-------------------------------------------------------------
TOTAL                11      0     10      0   100%
```

Interpretação:

- 11 instruções analisadas;
- 0 instruções não executadas;
- 10 ramos identificados;
- 0 ramos parcialmente cobertos;
- 100% de cobertura total.

---

# Evidências da execução

As imagens desta seção registram a execução dos testes automatizados e os resultados de cobertura obtidos para a função `pode_reservar`.

## Testes individuais

![Testes individuais](evidencias/tests_individuais.png)

Esta evidência apresenta a execução detalhada dos casos de teste com `pytest -v`, permitindo identificar cada cenário testado individualmente e confirmar sua aprovação.

## Execução final dos testes

![Execução final dos testes](evidencias/teste_final.png)

Esta evidência mostra a execução final da suíte de testes. Os 8 casos de teste foram executados com sucesso, sem falhas.

## Cobertura de linhas e ramos

![Cobertura de linhas e ramos](evidencias/cobertura_linhas_ramos.png)

Esta evidência apresenta o resultado do `pytest-cov` com cobertura de ramos habilitada. A unidade analisada atingiu 100% de cobertura, com 11 instruções executadas, 10 ramos identificados e nenhum ramo parcialmente coberto.

## Relatório de cobertura

![Relatório de cobertura](evidencias/coverage_report.png)

Esta evidência apresenta o relatório de cobertura gerado pela ferramenta, permitindo visualizar de forma mais detalhada quais partes da função foram exercitadas pelos testes.

---

# Resumo dos resultados

| Métrica | Resultado |
|---|---:|
| Complexidade manual | 7 |
| Complexidade pelo Radon | 7 |
| Caminhos básicos | 7 |
| Casos de teste | 8 |
| Testes aprovados | 8 |
| Testes com falha | 0 |
| Cobertura de instruções | 100% |
| Cobertura de ramos | 100% |

---

# Evidências recomendadas no terminal

## Testes

```powershell
python -m pytest -v
```

## Cobertura

```powershell
python -m pytest -v --tb=short --cov=src --cov-branch --cov-report=term-missing
```

## Complexidade

```powershell
python -m radon cc src\reserva.py -s
```

## Relatório HTML

```powershell
python -m pytest -v --cov=src --cov-branch --cov-report=html
start htmlcov\index.html
```

---

## Conclusão

A análise estrutural da função `pode_reservar` permitiu relacionar diretamente o fluxo do código aos testes automatizados. A complexidade ciclomática encontrada manualmente foi `V(G) = 7`, valor confirmado pelo Radon.

Os sete caminhos básicos foram associados a casos de teste, enquanto um oitavo teste foi utilizado para exercitar múltiplas iterações do laço. Todos os testes foram aprovados e a unidade analisada atingiu 100% de cobertura de instruções e de ramos.

As evidências armazenadas no diretório `evidencias/` documentam a execução dos testes e os resultados obtidos, facilitando a rastreabilidade entre a análise de caixa branca, os casos de teste e a cobertura alcançada.
