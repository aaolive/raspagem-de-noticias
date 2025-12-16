## Projeto: Raspagem de notícias mais lidas

Este projeto mostra como pegar links de notícias mais lidas de um site usando **Python** e **BeautifulSoup**.

### 1. Instalar dependências

No diretório do projeto:

```bash
pip install -r requirements.txt
```

Se quiser, crie antes um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate  # Linux
```

### 2. Configurar o site e seletores

No arquivo `main.py`, ajuste:

- `url`: a página que contém o bloco de "mais lidas".
- `css_bloco_mais_lidas`: seletor CSS do bloco de "mais lidas".
- `css_links`: seletor CSS dos links dentro desse bloco (por padrão `"a"`).

Use o **Inspecionar elemento** do navegador para encontrar as classes/IDs corretos.

### 3. Executar o script

```bash
python main.py
```

O script vai imprimir uma lista numerada com o **título** e o **link** de cada notícia encontrada.

### 4. Observações importantes

- Sempre verifique os **termos de uso** do site que você está raspando.
- Não faça muitas requisições em pouco tempo para não sobrecarregar o servidor.






