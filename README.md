# Workflow Engine

Projeto desenvolvido para a disciplina de Estruturas de Dados e Algoritmos.

## Objetivo

Implementar um motor de execução de tarefas dependentes utilizando estruturas de dados desenvolvidas manualmente.

## Estruturas Utilizadas

* Grafo por Lista de Adjacência
* Busca em Profundidade (DFS)
* Ordenação Topológica
* Max Heap

## Requisitos Funcionais

### RF01

Modelagem das dependências utilizando grafos direcionados.

### RF02

Determinação da ordem de execução através de ordenação topológica.

### RF03

Detecção de ciclos utilizando DFS.

### RF04

Gerenciamento de prioridades utilizando Max Heap.

## Execução

```bash
python src/main.py data/input_basico.json output.json
```

## Geração de Dados

```bash
python generate_data.py
```

## Complexidade

DFS: O(V + E)

Ordenação Topológica: O(V + E)

Heap: O(log N)

## Autor

Lucas Braga
