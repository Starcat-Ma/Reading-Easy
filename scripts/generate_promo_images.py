from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "promo"
W, H = 1242, 1660


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        "C:/Windows/Fonts/msyhbd.ttc" if bold else "C:/Windows/Fonts/msyh.ttc",
        "C:/Windows/Fonts/simhei.ttf",
        "C:/Windows/Fonts/arial.ttf",
    ]
    for path in candidates:
        if Path(path).exists():
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


TITLE = font(58, True)
SUBTITLE = font(34, True)
BODY = font(28)
SMALL = font(23)
MONO = font(24)


def draw_wrapped(draw: ImageDraw.ImageDraw, text: str, xy: tuple[int, int], width: int, fill: str, fnt: ImageFont.ImageFont, spacing: int = 10) -> int:
    x, y = xy
    for paragraph in text.split("\n"):
        if not paragraph:
            y += int(getattr(fnt, "size", 28) * 0.8)
            continue
        lines: list[str] = []
        current = ""
        for char in paragraph:
            candidate = current + char
            bbox = draw.textbbox((0, 0), candidate, font=fnt)
            if bbox[2] - bbox[0] <= width or not current:
                current = candidate
            else:
                lines.append(current.rstrip())
                current = char.lstrip()
        if current:
            lines.append(current.rstrip())
        for line in lines:
            draw.text((x, y), line, font=fnt, fill=fill)
            y += int(getattr(fnt, "size", 28) + spacing)
    return y


def base(title: str, subtitle: str) -> tuple[Image.Image, ImageDraw.ImageDraw]:
    img = Image.new("RGB", (W, H), "#F7F4EE")
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, W, 220), fill="#2F6F73")
    draw.text((72, 58), title, font=TITLE, fill="#FFFFFF")
    draw.text((76, 140), subtitle, font=SUBTITLE, fill="#DDEFE8")
    draw.text((72, H - 86), "reading_easy | 辅助阅读 · 辅助整理 · 辅助思考", font=SMALL, fill="#5E6A6A")
    return img, draw


def card(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], heading: str, body: str, accent: str = "#D95F45") -> None:
    x1, y1, x2, y2 = box
    draw.rounded_rectangle(box, radius=26, fill="#FFFFFF", outline="#E2DED6", width=2)
    draw.rectangle((x1, y1, x1 + 12, y2), fill=accent)
    draw.text((x1 + 36, y1 + 28), heading, font=SUBTITLE, fill="#203334")
    draw_wrapped(draw, body, (x1 + 36, y1 + 86), x2 - x1 - 72, "#394B4C", BODY, 9)


def workflow() -> None:
    img, draw = base("reading_easy", "把文献阅读整理成一条科研工作流")
    steps = [
        ("Research Digest", "从论文条目生成中文速递"),
        ("Paper Deep Note", "判断精读 / 速读 / 暂缓"),
        ("Survey Writer", "拆核心问题、方法演化和 gap"),
        ("Weekly Update", "整理阅读周报和科研进展"),
        ("Zotero + Obsidian", "沉淀 citekey、PDF、笔记和 backlinks"),
    ]
    y = 300
    colors = ["#D95F45", "#E5A33D", "#2F6F73", "#5D6FA3", "#7A5C8E"]
    for i, (name, desc) in enumerate(steps):
        card(draw, (104, y, 1138, y + 170), f"{i+1}. {name}", desc, colors[i])
        if i < len(steps) - 1:
            draw.line((621, y + 170, 621, y + 220), fill="#8D9694", width=6)
            draw.polygon([(621, y + 232), (602, y + 202), (640, y + 202)], fill="#8D9694")
        y += 240
    img.save(OUT / "01-workflow.png")


def paper_note() -> None:
    img, draw = base("Paper Deep Note", "一篇论文先判断值不值得继续读")
    card(draw, (86, 280, 1156, 520), "Reading Decision", "Recommendation: 速读\nReason: 仅基于 abstract 判断，该文可能提供跨学科评测数据资源，但方法和标注质量需要全文确认。", "#D95F45")
    card(draw, (86, 575, 1156, 865), "Research Problem", "模型能否在 biology、climate science、economics 等不同学科中，根据证据验证科学声明？", "#2F6F73")
    card(draw, (86, 920, 1156, 1265), "Information Needed", "数据构建流程、标注一致性、baseline 设置、错误分析和领域专家参与程度。", "#5D6FA3")
    card(draw, (86, 1320, 1156, 1510), "原则", "不假装读过全文；不编造结果；只基于用户提供材料判断。", "#E5A33D")
    img.save(OUT / "02-paper-reading-decision.png")


def survey() -> None:
    img, draw = base("Survey Writer", "综述先拆问题结构，而不是堆摘要")
    headers = ["Branch Question", "Data", "Methods", "Limitations"]
    x0, y0 = 70, 320
    widths = [330, 260, 260, 250]
    draw.rounded_rectangle((60, 280, 1182, 1220), radius=24, fill="#FFFFFF", outline="#E2DED6", width=2)
    x = x0
    for h, w in zip(headers, widths):
        draw.text((x, y0), h, font=SMALL, fill="#2F6F73")
        x += w
    rows = [
        ["核心问题是什么？", "论文列表/主题", "问题 framing", "范围容易过宽"],
        ["方法如何演化？", "代表性论文", "方法分类", "时间线需验证"],
        ["当前瓶颈在哪？", "数据/评测", "对比表", "不能硬造 gap"],
        ["未来怎么切入？", "更多文献", "gap confidence", "需导师确认"],
    ]
    y = y0 + 70
    for row in rows:
        x = x0
        for text, w in zip(row, widths):
            draw_wrapped(draw, text, (x, y), w - 20, "#394B4C", BODY, 6)
            x += w
        draw.line((70, y + 115, 1140, y + 115), fill="#E8E2D8", width=2)
        y += 145
    card(draw, (86, 1280, 1156, 1480), "Research Gap", "把 gap 当作待验证假设：写清证据、可信度、验证方式和风险。", "#D95F45")
    img.save(OUT / "03-research-topic-mapper.png")


def obsidian() -> None:
    img, draw = base("Zotero + Obsidian", "让论文、PDF、笔记和周报连起来")
    code = """---
type: paper-note
title: Cross-Domain Scientific Claim Verification
citekey: anonymous2025claimverification
year: 2025
tags:
  - paper
  - literature
reading_status: skimmed
priority: medium
related_notes:
  - [[Topic - Scientific Evidence Evaluation]]
---"""
    draw.rounded_rectangle((86, 285, 1156, 985), radius=24, fill="#1F2A2B")
    draw_wrapped(draw, code, (130, 335), 980, "#E6F0ED", MONO, 8)
    card(draw, (86, 1060, 1156, 1350), "知识管理桥接", "Zotero 保留 citekey / DOI / PDF；Obsidian 保留 note、topic、weekly report 和 backlinks。", "#2F6F73")
    card(draw, (86, 1400, 1156, 1540), "适合", "研究生、博士生、跨学科研究者、Zotero + Obsidian 用户。", "#E5A33D")
    img.save(OUT / "04-obsidian-note.png")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    workflow()
    paper_note()
    survey()
    obsidian()
    print(f"generated screenshots in {OUT}")


if __name__ == "__main__":
    main()
