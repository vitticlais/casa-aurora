"""Joga a Casa Aurora do início ao fim e registra erros, tempo e capturas.
Uso: python3 jornada_test.py <caminho do index.html> <pasta de saída> <mobile|desktop> <self|cust>
"""
import sys, time, re
from playwright.sync_api import sync_playwright

html, out, dev, wallet = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
errors = []
shots = 0

def snap(page, tag):
    global shots
    shots += 1
    page.screenshot(path=f"{out}/{dev}_{shots:02d}_{tag}.png")

def click(page, text, exact=False, timeout=15000):
    loc = page.locator("#actions button, #panel button").filter(has_text=re.compile(("^" + re.escape(text) + "$") if exact else re.escape(text)))
    loc.first.wait_for(state="visible", timeout=timeout)
    loc.first.click()

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(**(p.devices["iPhone 13"] if dev == "mobile" else {"viewport": {"width": 1280, "height": 800}}))
    page = ctx.new_page()
    page.on("pageerror", lambda e: errors.append("pageerror: " + str(e)))
    page.on("console", lambda m: m.type == "error" and errors.append("console: " + m.text))
    page.on("request", lambda r: (not r.url.startswith("file:")) and errors.append("rede externa: " + r.url))
    page.goto("file://" + html)
    t0 = time.time()
    snap(page, "intro")
    page.fill("#nm", "Teste<b>")
    click(page, "Começar")
    # autoavaliação inicial
    page.wait_for_selector("#sk")
    assert page.locator("#actions button.go").is_disabled(), "Continuar deveria começar desativado"
    for k in ["cota", "token", "carteira", "registro", "risco", "exterior"]:
        page.click(f'button.sc[data-k="{k}"][data-v="2"]')
    snap(page, "autoavaliacao")
    click(page, "Continuar")
    # diagnóstico
    for i in range(3):
        page.wait_for_selector(".kick:has-text('pergunta %d de 3')" % (i + 1))
        click(page, "Não sei")
    # valor
    page.wait_for_selector("#cnt")
    snap(page, "valor")
    click(page, "R$ 200", exact=True)
    assert "8 cotas" in page.inner_text("#cnt")
    click(page, "Pagar com Pix")
    # pix: segurar
    hb = page.locator("button.hold")
    hb.wait_for()
    box = hb.bounding_box()
    page.mouse.move(box["x"] + 20, box["y"] + 20)
    page.mouse.down(); page.wait_for_timeout(1500); page.mouse.up()
    page.wait_for_selector(".conv", timeout=5000)
    snap(page, "cambio")
    assert "€ 32,00" in page.inner_text(".conv")
    click(page, "Buscar minha cota")
    click(page, "Pegar todas")
    click(page, "Continuar")
    click(page, "Tokenizar")
    page.wait_for_selector(".tokcard")
    snap(page, "token")
    click(page, "Continuar")
    click(page, "registrar")
    click(page, "Não", exact=True)
    click(page, "Continuar")
    # carteira
    if wallet == "self":
        click(page, "Eu mesmo guardo")
        page.wait_for_selector(".words button.w.on")
        key = [x.inner_text() for x in page.locator(".words button.w").all()]
        page.wait_for_selector("text=toque as palavras", timeout=8000)
        for w in key:
            page.locator(".words button.w").filter(has_text=re.compile("^" + w + "$")).click()
    else:
        click(page, "Um custodiante guarda")
        for _ in range(3):
            page.locator("#actions button.go").click(); page.wait_for_timeout(200)
    snap(page, "carteira")
    click(page, "Continuar")
    # aluguel
    for m in range(3):
        click(page, f"mês {m+1}")
    snap(page, "aluguel")
    click(page, "Continuar")
    # anos
    click(page, "Não dá pra saber")
    for y in range(3):
        click(page, f"Girar o ano {y+1}")
        page.wait_for_timeout(1600)
    nts = page.inner_text("#nts")
    assert "foi o câmbio" in nts, "deveria haver sempre um ano de câmbio"
    snap(page, "anos")
    click(page, "Continuar")
    # venda
    click(page, "Vender agora")
    click(page, "Continuar")
    snap(page, "resumo")
    click(page, "Encarar o quiz")
    # quiz: acerta todas menos a de câmbio
    answers = {
        "Cota": "Uma fração dos resultados", "Proporção": "€ 100", "Tokenização": "O comprovante digital",
        "Registro": "Mostrar quem é dono", "Carteira": "Perder o acesso", "Custodiante": "Guarda o bem",
        "Câmbio": "Continuando", "Liquidez": "Risco de liquidez", "Risco": "Sim: queda",
    }
    for i in range(9):
        page.wait_for_selector(f".kick:has-text('Pergunta {i+1} de 9')")
        kt = page.locator(".kick").text_content()
        concept = kt.split("·")[1].strip()
        if concept == "Câmbio":
            click(page, "Continua valendo o mesmo")
        else:
            click(page, answers[concept])
        if i == 6: snap(page, "quiz_erro")
        click(page, "Continuar" if i == 8 else "Próxima")
    # autoavaliação final
    page.wait_for_selector("#sk")
    for k in ["cota", "token", "carteira", "registro", "risco", "exterior"]:
        page.click(f'button.sc[data-k="{k}"][data-v="4"]')
    click(page, "Continuar")
    page.wait_for_selector(".cmp")
    page.fill("#cm", "Gostei da parte do câmbio")
    snap(page, "resultado")
    ctx.grant_permissions(["clipboard-read", "clipboard-write"]) if dev == "desktop" else None
    click(page, "Enviar meu resultado")
    page.wait_for_timeout(500)
    rep = page.evaluate("report()")
    elapsed = time.time() - t0
    snap(page, "resultado_enviado")
    # jogar de novo volta ao início limpo
    click(page, "Jogar de novo")
    page.wait_for_selector("#nm")
    assert page.inner_text("#bal") == "R$ 1.000,00"
    # o nome com HTML não pode virar markup
    assert page.locator("#panel b:text('Teste')").count() == 0
    print("TEMPO_AUTOMATICO_S", round(elapsed))
    print("RELATORIO\n" + rep)
    print("BOTAO:", page.locator("#actions button").first.inner_text())
    print("ERROS:", errors or "nenhum")
    b.close()
