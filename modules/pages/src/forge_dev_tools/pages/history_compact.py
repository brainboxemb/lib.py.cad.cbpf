"""Reduce plain historical code markup without reconstructing the evidence."""

import re
from html.parser import HTMLParser

_PRE = re.compile(
    r'(<pre tabindex="0" class="chroma"><code class="language-([a-zA-Z0-9_+-]+)"'
    r') data-lang="\2">(.*?)</code></pre>',
    re.S,
)
_SPAN = re.compile(r'<span class="(?:line|cl|[a-zA-Z][a-zA-Z0-9]{0,3})">|</span>')
_EXCLUDED = {"hl", "ln", "lnt", "line-number", "line-numbers"}


class _Code(HTMLParser):
    """Accept only nested plain Chroma span markup; preserve decoded text."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.valid = True
        self.depth = 0
        self.parts: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag != "span" or len(attrs) != 1 or attrs[0][0] != "class":
            self.valid = False
            return
        value = attrs[0][1]
        if (
            value is None
            or value in _EXCLUDED
            or not re.fullmatch(r"line|cl|[a-zA-Z][a-zA-Z0-9]{0,3}", value)
        ):
            self.valid = False
            return
        self.depth += 1

    def handle_endtag(self, tag: str) -> None:
        if tag != "span" or self.depth <= 0:
            self.valid = False
            return
        self.depth -= 1

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.valid = False

    def handle_comment(self, data: str) -> None:
        self.valid = False

    def handle_decl(self, decl: str) -> None:
        self.valid = False

    def handle_pi(self, data: str) -> None:
        self.valid = False

    def unknown_decl(self, data: str) -> None:
        self.valid = False

    def handle_data(self, data: str) -> None:
        self.parts.append(data)


def compact_plain_code(html: str) -> tuple[str, int]:
    """Remove only proven plain token spans and retain exact code text."""
    count = 0

    def replace(match: re.Match[str]) -> str:
        nonlocal count
        inner = match[3]
        parser = _Code()
        parser.feed(inner)
        parser.close()
        if not parser.valid or parser.depth or '<span class="line">' not in inner:
            return match[0]
        plain = _SPAN.sub("", inner)
        if "<" in plain or plain == inner:
            return match[0]
        decoded = _Code()
        decoded.feed(plain)
        decoded.close()
        if (
            not decoded.valid
            or decoded.depth
            or "".join(parser.parts) != "".join(decoded.parts)
        ):
            raise ValueError("Plain code text differs from original token spans")
        # Hextra's highlighted-code copy path removes double line breaks.
        # The plain representation already contains the intended line breaks.
        candidate = match[1] + ">" + plain + "</code></pre>"
        if len(candidate.encode("utf-8")) >= len(match[0].encode("utf-8")):
            return match[0]
        count += 1
        return candidate

    return _PRE.sub(replace, html), count
