import requests
from bs4 import BeautifulSoup


def buscar_noticias_mais_lidas(url: str, css_bloco_mais_lidas: str, css_links: str = "a"):
    """
    Busca links de notícias mais lidas em uma página.

    :param url: URL da página de notícias.
    :param css_bloco_mais_lidas: Seletor CSS do bloco que contém a lista de "mais lidas".
    :param css_links: Seletor CSS dos links dentro do bloco (padrão: "a").
    :return: Lista de dicionários com 'titulo' e 'link'.
    """
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/129.0 Safari/537.36"
        )
    }

    resposta = requests.get(url, headers=headers, timeout=15)
    resposta.raise_for_status()

    soup = BeautifulSoup(resposta.text, "html.parser")

    bloco = soup.select_one(css_bloco_mais_lidas)
    if not bloco:
        print("Não encontrei o bloco de 'mais lidas'. Verifique o seletor CSS.")
        return []

    noticias = []
    for link_tag in bloco.select(css_links):
        href = link_tag.get("href")
        titulo = link_tag.get_text(strip=True)

        if not href or not titulo:
            continue

        # Muitos sites usam links relativos; se for o caso, você pode tratar aqui.
        # Exemplo simples: se o link não começar com http, prefixar com a URL base.
        if href.startswith("/"):
            # Extrai o domínio base da URL original
            from urllib.parse import urljoin

            href = urljoin(url, href)

        noticias.append({"titulo": titulo, "link": href})

    return noticias


def main():
    # ================== CONFIGURAÇÃO ==================
    # Coloque aqui o site que você quer raspar:
    url = "https://www.r7.com/"  # EXEMPLO – troque para o site que você quiser

    # Este seletor CSS precisa ser ajustado para o site alvo.
    # Exemplo fictício: o G1 tem um bloco com data-attribute "mais lidas".
    # Use as ferramentas do navegador (Inspecionar elemento) para encontrar
    # o seletor certo.
    css_bloco_mais_lidas = "#fusion-app > main:nth-child(4) > div:nth-child(1) > div:nth-child(1) > div:nth-child(19) > section:nth-child(1)"  # EXEMPLO – ajuste para o site real

    # Se quiser refinar o seletor dos links (por exemplo, `a.materia__link`)
    css_links = "a"
    # ================================================

    noticias = buscar_noticias_mais_lidas(url, css_bloco_mais_lidas, css_links)

    if not noticias:
        print("Nenhuma notícia encontrada. Revise os seletores.")
        return

    print("Notícias mais lidas:")
    for i, noticia in enumerate(noticias, start=1):
        print(f"{i}. {noticia['titulo']}")
        print(f"   {noticia['link']}")


if __name__ == "__main__":
    main()


