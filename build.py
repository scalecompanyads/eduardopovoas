# Gera index.html a partir de src.html: injeta o FAQ (+ JSON-LD) e os ícones usados.
# Uso: python build.py
import json, re, pathlib

DIR = pathlib.Path(__file__).parent

FAQ = [
    ("Tenho medo de perder meus direitos se sair do emprego.",
     "É um receio comum e faz sentido. A forma de saída influencia os valores e direitos a que você tem acesso. Por isso, antes de pedir demissão ou deixar o emprego, o ideal é entender sua situação com um advogado."),
    ("Ainda estou trabalhando. Posso procurar um advogado?",
     "Sim. Você pode buscar orientação jurídica mesmo estando empregado. Entender seus direitos enquanto ainda está na empresa ajuda a tomar decisões com mais segurança e, quando for o caso, a reunir documentos e provas."),
    ("Não tenho provas suficientes. O que posso fazer?",
     "Muitas vezes o trabalhador tem mais elementos do que imagina: mensagens, e-mails, holerites, extrato do FGTS, registros de ponto e testemunhas. Na avaliação, o advogado analisa o que você tem e orienta sobre o que pode ser reunido."),
    ("Quanto custa contratar um advogado trabalhista?",
     "Os honorários dependem do tipo de caso e da sua complexidade. As condições são explicadas de forma transparente no atendimento, depois da avaliação inicial e antes de qualquer contratação."),
    ("Quanto tempo demora um processo trabalhista?",
     "O prazo varia conforme o caso, a complexidade e o andamento na Justiça do Trabalho. Não existe um tempo fixo. Durante o atendimento, o advogado explica as etapas e o que esperar em cada fase."),
    ("Preciso sair da empresa para solicitar a rescisão indireta?",
     "Depende da situação. A rescisão indireta exige cuidados específicos, e a forma e o momento de agir fazem diferença. Por isso, converse com um advogado antes de tomar qualquer atitude."),
    ("Posso entrar com uma ação mesmo depois de ser demitido?",
     "Sim. É possível buscar seus direitos após a demissão, mas existe prazo: em regra, até 2 anos após o fim do contrato, podendo ser cobrados os direitos dos últimos 5 anos. Quanto antes você buscar orientação, melhor."),
    ("Quais documentos preciso apresentar?",
     "Ajudam bastante: carteira de trabalho, contrato, holerites, termo de rescisão (se houver), extrato do FGTS, registros de ponto e conversas com a empresa. Se não tiver algum deles, não deixe de procurar orientação: o advogado indica o que é necessário no seu caso."),
]

page = (DIR / "src.html").read_text(encoding="utf-8")

page = page.replace("<!--FAQ-->", "\n".join(
    f'''        <details class="faq-item rv"{' open' if i == 0 else ''}>
          <summary><span>{q}</span><span class="faq-plus"><svg aria-hidden="true"><use href="#ic-plus-bold"/></svg></span></summary>
          <div class="faq-a"><p>{a}</p></div>
        </details>''' for i, (q, a) in enumerate(FAQ)))

ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
page = page.replace("<!--FAQ_LD-->", f'    <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>')

used = sorted(set(re.findall(r"#ic-([a-z-]+)", page)))
symbols = []
for n in used:
    svg = (DIR / "icons" / f"{n}.svg").read_text(encoding="utf-8")
    inner = re.sub(r"^[\s\S]*?<svg[^>]*>", "", svg)
    inner = re.sub(r"</svg>\s*$", "", inner)
    symbols.append(f'    <symbol id="ic-{n}" viewBox="0 0 256 256"><g fill="currentColor">{inner}</g></symbol>')
page = page.replace("<!--ICONS-->", "\n".join(symbols))

(DIR / "index.html").write_text(page, encoding="utf-8")
print("index.html gerado ·", len(used), "ícones:", ", ".join(used))
