# URM Simulator Web — Versão para Windows

## Como executar

### Método 1 — Abrir diretamente (mais fácil)

1. Faça duplo clique no ficheiro `index.html`
2. O browser abre automaticamente com o simulador

### Método 2 — Servidor local (recomendado se algo não carregar)

1. Abra a **PowerShell** ou **Command Prompt** na pasta `web/`
2. Execute:
   ```
   python -m http.server 8000
   ```
3. Abra o browser em: `http://localhost:8000`

Se não tiver Python instalado, use o **Método 1**.

## Como usar

### Separador Simulador
- **Editor**: escreva instruções URM (`Z(n)`, `S(n)`, `T(m,n)`, `J(m,n,q)`)
- **Botões**: Executar (automático), Passo (passo-a-passo), Parar, Reiniciar
- **Registos**: R1 a R8 — o resultado final fica em R1
- **Tabela**: mostra as instruções do programa carregado
- **Log**: histórico da execução
- **Exemplos**: selecione um exemplo e clique "Carregar Exemplo"

### Separador Calculadora
- Escolha a operação (`+`, `×`, `-`, `÷`, `^`, `!`)
- Adicione quantos valores quiser com o botão **+ Adicionar valor**
- Remova valores com o botão **×** ao lado de cada um
- Clique **Calcular** — o programa URM é gerado automaticamente
- Pode somar/multiplicar qualquer número de valores

## Requisitos

- Um browser moderno (Chrome, Edge, Firefox) — já vem instalado no Windows
- Nada mais é necessário

## Estrutura

```
web/
  index.html            — Simulador completo (único ficheiro)
  README_WINDOWS.md     — Este guia
```
