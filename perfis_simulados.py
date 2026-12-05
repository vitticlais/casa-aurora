"""Simula um perfil jogando a Casa Aurora por caminhos diferentes.
Uso: python3 perfis_simulados.py <index.html> <pasta> <perfil>
"""
import sys, time, re, json
from playwright.sync_api import sync_playwright

html, out, who = sys.argv[1], sys.argv[2], sys.argv[3]
P = {
 # Iniciante: nunca investiu, celular pequeno, menor valor, custodiante, erra e deixa uma pergunta estourar o tempo
 "dona_marta": dict(dev="iPhone SE", name="Marta", self_a=1, self_b=3, diag="Não sei", amount="R$ 50", wallet="cust",
                    bet="Mais", sale="wait", after_fail="keep", wrong={"Proporção", "Custodiante", "Câmbio", "Registro"}, timeout={"Liquidez"}),
 # Investidor de renda fixa: computador, valor médio, guarda a chave e erra a chave
 "rafael": dict(dev="desktop", name="Rafael", self_a=3, self_b=4, diag="first_right", amount="R$ 200", wallet="self_wrong",
                bet="Não dá pra saber", sale="now", after_fail=None, wrong={"Carteira"}, timeout=set()),
 # Jovem que usa cripto: celular grande, valor alto, chave certa, acerta quase tudo rápido
 "bia": dict(dev="Pixel 7", name="", self_a=4, self_b=5, diag="mixed", amount="R$ 500", wallet="self", bet="Menos",
             sale="wait", after_fail="sell", wrong={"Câmbio"}, timeout=set()),
}[who]
RIGHT = {"Cota": "Uma fração dos resultados", "Proporção": "€ 100", "Tokenização": "O comprovante digital",
         "Registro": "Mostrar quem é dono", "Carteira": "Perder o acesso", "Custodiante": "Guarda o bem",
         "Câmbio": "Passa a valer menos", "Liquidez": "Risco de liquidez", "Risco": "Sim: queda"}
errors, n = [], 0
def snap(page, tag):
    global n; n += 1; page.screenshot(path=f"{out}/{who}_{n:02d}_{tag}.png")
def click(page, text, exact=False):
    loc = page.locator("#actions button, #panel button").filter(has_text=re.compile(("^" + re.escape(text) + "$") if exact else re.escape(text)))
    loc.first.wait_for(state="visible", timeout=30000); loc.first.click()

with sync_playwright() as p:
    b = p.chromium.launch()
    ctx = b.new_context(**({"viewport": {"width": 1366, "height": 768}} if P["dev"] == "desktop" else p.devices[P["dev"]]))
    page = ctx.new_page()
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.on("console", lambda m: m.type == "error" and errors.append(m.text))
    page.on("request", lambda r: (not r.url.startswith("file:")) and errors.append("externo: " + r.url))
    page.goto("file://" + html); t0 = time.time()
    if P["name"]: page.fill("#nm", P["name"])
    click(page, "Começar")
    page.wait_for_selector("#sk")
    for k in ["cota", "token", "carteira", "registro", "risco", "exterior"]:
        page.click(f'button.sc[data-k="{k}"][data-v="{P["self_a"]}"]')
    click(page, "Continuar")
    for i in range(3):
        page.wait_for_selector(".kick:has-text('pergunta %d de 3')" % (i + 1))
        opts = [x for x in page.locator("#actions button").all_inner_texts()]
        if P["diag"] == "Não sei" or (P["diag"] == "mixed" and i == 1): pick = "Não sei"
        else: pick = next(o for o in opts if o.startswith(("Ter direito", "Um comprovante", "Ainda pode")))
        click(page, pick, exact=True)
    page.wait_for_selector("#cnt"); click(page, P["amount"], exact=True)
    snap(page, "valor"); click(page, "Pagar com Pix")
    hb = page.locator("button.hold"); hb.wait_for(); bx = hb.bounding_box()
    page.mouse.move(bx["x"] + 20, bx["y"] + 20); page.mouse.down(); page.wait_for_timeout(400); page.mouse.up()  # solta cedo
    page.wait_for_timeout(300); assert page.locator(".conv").count() == 0, "pagou sem segurar até o fim"
    page.mouse.down(); page.wait_for_timeout(1500); page.mouse.up()
    page.wait_for_selector(".conv", timeout=5000); snap(page, "cambio")
    click(page, "Buscar minha cota")
    # arrasta o dedo sobre os quadradinhos piscando
    boxes = [t.bounding_box() for t in page.locator(".t.hint").all()]
    for bb in boxes: page.mouse.click(bb["x"] + bb["width"] / 2, bb["y"] + bb["height"] / 2)
    click(page, "Continuar"); click(page, "Tokenizar"); page.wait_for_selector(".tokcard"); click(page, "Continuar")
    click(page, "registrar"); click(page, "Sim" if who == "dona_marta" else "Não", exact=True); click(page, "Continuar")
    if P["wallet"] == "cust":
        click(page, "Um custodiante guarda")
        for _ in range(3): page.locator("#actions button.go").click(); page.wait_for_timeout(250)
    else:
        click(page, "Eu mesmo guardo"); key = page.locator(".words button.w").all_inner_texts()
        page.wait_for_selector("text=toque as palavras", timeout=8000)
        if P["wallet"] == "self_wrong":
            wrong = next(w for w in page.locator(".words button.w").all_inner_texts() if w != key[0])
            page.locator(".words button.w").filter(has_text=re.compile("^" + wrong + "$")).click()
        else:
            for w in key: page.locator(".words button.w").filter(has_text=re.compile("^" + w + "$")).click()
    snap(page, "carteira"); click(page, "Continuar")
    for m in range(3): click(page, f"mês {m+1}")
    click(page, "Continuar"); click(page, P["bet"], exact=True)
    for y in range(3): click(page, f"Girar o ano {y+1}"); page.wait_for_timeout(1600)
    snap(page, "anos"); click(page, "Continuar")
    if P["sale"] == "now": click(page, "Vender agora")
    else:
        click(page, "Esperar um comprador"); page.wait_for_timeout(3300)
        if page.locator("text=Ninguém apareceu").count():
            click(page, "Ficar com a cota" if P["after_fail"] == "keep" else "Vender com 20%")
    snap(page, "venda"); click(page, "Continuar"); snap(page, "resumo"); click(page, "Encarar o quiz")
    for i in range(9):
        page.wait_for_selector(f".kick:has-text('Pergunta {i+1} de 9')")
        c = page.locator(".kick").text_content().split("·")[1].strip()
        if c in P["timeout"]: page.wait_for_selector("text=Tempo esgotado", timeout=25000)
        elif c in P["wrong"]:
            opts = page.locator("#actions button.opt").all_inner_texts()
            click(page, next(o for o in opts if not o.startswith(RIGHT[c])), exact=True)
        else: click(page, RIGHT[c])
        click(page, "Continuar" if i == 8 else "Próxima")
    page.wait_for_selector("#sk")
    for k in ["cota", "token", "carteira", "registro", "risco", "exterior"]:
        page.click(f'button.sc[data-k="{k}"][data-v="{P["self_b"]}"]')
    click(page, "Continuar"); page.wait_for_selector(".cmp"); snap(page, "resultado")
    page.locator("#sheet").evaluate("e=>e.scrollTop=0"); snap(page, "resultado_topo")
    print(json.dumps({"perfil": who, "segundos_automaticos": round(time.time() - t0), "erros": errors,
                      "saldo": page.inner_text("#bal")}, ensure_ascii=False))
    print(page.evaluate("report()"))
    b.close()
