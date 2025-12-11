import asyncio
from playwright.async_api import async_playwright
import time

# Seus sites aqui
URLS = [
    "https://botapostamax.netlify.app/",
    "https://botapostaganha.netlify.app/"
]

INTERVALO = 7200  # 2 horas = 7200s

async def manter_aberto(playwright):
    # Abre o navegador headless
    browser = await playwright.chromium.launch(headless=True)

    # >>> AQUI DEFINIMOS O TIMEZONE DO BRASIL <<<
    context = await browser.new_context(
        timezone_id="America/Sao_Paulo"
    )

    pages = []

    # Abre cada site em uma aba separada
    for url in URLS:
        page = await context.new_page()
        await page.goto(url, wait_until="load")
        print(f"[ABERTO] {url}")
        pages.append(page)

    # Loop infinito: recarrega a cada 2 horas
    while True:
        await asyncio.sleep(INTERVALO)
        for page, url in zip(pages, URLS):
            try:
                await page.reload(wait_until="load")
                print(f"[RECARREGADO] {url} - {time.ctime()}")
            except Exception as e:
                print(f"[ERRO AO RECARREGAR] {url} -> {e}")

async def main():
    async with async_playwright() as playwright:
        await manter_aberto(playwright)

asyncio.run(main())
