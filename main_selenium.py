import time
from typing import List, Dict

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def criar_driver(headless: bool = True) -> webdriver.Chrome:
    """
    Cria uma instância do Chrome WebDriver com algumas opções padrão.
    Certifique-se de ter o Chrome/Chromium e o ChromeDriver instalados.
    """
    chrome_options = Options()
    if headless:
        chrome_options.add_argument("--headless=new")

    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument(
        "user-agent=Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/129.0 Safari/537.36"
    )

    driver = webdriver.Chrome(options=chrome_options)
    return driver


def buscar_noticias_mais_lidas_selenium(
    url: str,
    seletor_bloco_css: str | None = None,
    seletor_links_css: str | None = None,
    xpath_bloco: str | None = None,
    xpath_links: str | None = None,
    timeout: int = 20,
) -> List[Dict[str, str]]:
    """
    Busca notícias mais lidas usando Selenium.

    Você pode usar seletor CSS OU XPath (ou misturar: bloco em CSS e links em XPath, por exemplo).

    :param url: URL da página com o bloco de mais lidas.
    :param seletor_bloco_css: seletor CSS do bloco principal.
    :param seletor_links_css: seletor CSS dos links, dentro do bloco.
    :param xpath_bloco: XPath do bloco principal (alternativa ao CSS).
    :param xpath_links: XPath dos links (pode ser relativo ao bloco, ou absoluto).
    :param timeout: tempo máximo (segundos) para esperar os elementos carregarem.
    :return: lista de dicionários com 'titulo' e 'link'.
    """
    driver = criar_driver(headless=True)

    try:
        driver.get(url)

        # Às vezes o site demora um pouco para carregar JS; pequena pausa ajuda.
        time.sleep(3)

        # 1) Encontrar o bloco principal (CSS ou XPath)
        bloco = None
        if seletor_bloco_css:
            bloco = WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located((By.CSS_SELECTOR, seletor_bloco_css))
            )
        elif xpath_bloco:
            bloco = WebDriverWait(driver, timeout).until(
                EC.presence_of_element_located((By.XPATH, xpath_bloco))
            )

        noticias: List[Dict[str, str]] = []

        # 2) Encontrar os links dentro do bloco, OU direto na página se não tiver bloco
        elementos_links = []
        if bloco is not None:
            # Links por CSS relativo ao bloco
            if seletor_links_css:
                elementos_links = bloco.find_elements(By.CSS_SELECTOR, seletor_links_css)
            # Links por XPath relativo ao bloco (usando .//)
            elif xpath_links:
                elementos_links = bloco.find_elements(By.XPATH, xpath_links)
            else:
                # fallback: todos os <a> dentro do bloco
                elementos_links = bloco.find_elements(By.TAG_NAME, "a")
        else:
            # Se não tiver bloco definido, procurar direto na página
            if seletor_links_css:
                elementos_links = driver.find_elements(By.CSS_SELECTOR, seletor_links_css)
            elif xpath_links:
                elementos_links = driver.find_elements(By.XPATH, xpath_links)

        for el in elementos_links:
            href = el.get_attribute("href")
            titulo = el.text.strip()

            if not href or not titulo:
                continue

            noticias.append({"titulo": titulo, "link": href})

        return noticias

    finally:
        driver.quit()


def main():
    # ================== CONFIGURAÇÃO ==================
    # Coloque aqui a página de notícias que você quer raspar
    url = "https://g1.globo.com/"  # EXEMPLO – troque para o site que você quiser

    # --- Opção 1: Usar CSS ---
    # Exemplo (fictício) de bloco de "mais lidas" usando CSS:
    seletor_bloco_css = None
    seletor_links_css = "a"

    # --- Opção 2: Usar XPath (se preferir) ---
    # Exemplo fictício:
    xpath_bloco = "/html/body/div[2]/main/div[4]/div[1]/div/div/div/div/div[4]/div/div/div/div/div/div[2]"  # '//section[@id="mais-lidas"]'
    xpath_links = './/a'  # './/a'
    # ================================================

    noticias = buscar_noticias_mais_lidas_selenium(
        url=url,
        seletor_bloco_css=seletor_bloco_css,
        seletor_links_css=seletor_links_css,
        xpath_bloco=xpath_bloco,
        xpath_links=xpath_links,
    )

    if not noticias:
        print("Nenhuma notícia encontrada. Ajuste os seletores (CSS/XPath).")
        return

    print("Notícias mais lidas (via Selenium):")
    for i, noticia in enumerate(noticias, start=1):
        print(f"{i}. {noticia['titulo']}")
        print(f"   {noticia['link']}")


if __name__ == "__main__":
    main()


