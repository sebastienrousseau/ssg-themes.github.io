# SPDX-License-Identifier: MIT
"""Build the example search and FAQ indexes from the theme's content files."""
import json
import math
import re
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / 'content'
DEST = ROOT / 'assets' / '_root'
TOKEN = re.compile(r'[^\W_][\w-]+', re.UNICODE)


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.current = None
        self.question = []
        self.answer = []
        self.pairs = []

    def handle_starttag(self, tag, attrs):
        if tag == 'summary':
            self.question = []
            self.current = self.question
        elif tag == 'div' and ('class', 'faq-answer') in attrs:
            self.answer = []
            self.current = self.answer

    def handle_endtag(self, tag):
        if tag == 'summary':
            self.current = None
        elif tag == 'div' and self.current is self.answer:
            self.pairs.append({'q': ' '.join(''.join(self.question).split()),
                               'a': ' '.join(''.join(self.answer).split()),
                               'src': '/faq/'})
            self.current = None

    def handle_data(self, data):
        self.parts.append(data)
        if self.current is not None:
            self.current.append(data)


def tokens(value):
    return TOKEN.findall(value.lower())


def main():
    docs = []
    terms = []
    pairs = []
    for path in sorted(CONTENT.rglob('*.md')):
        if path.name == '404.md':
            continue
        source = path.read_text(encoding='utf-8')
        match = re.match(r'\A---\s*\n(.*?)\n---\s*\n(.*)', source, re.DOTALL)
        if not match:
            raise ValueError(f'Missing front matter: {path}')
        front, body = match.groups()
        fields = dict(re.findall(r'^(title|description):\s*"([^"\n]*)"\s*$', front, re.MULTILINE))
        if set(fields) != {'title', 'description'}:
            raise ValueError(f'Missing title or description: {path}')
        relative = path.relative_to(CONTENT).with_suffix('')
        parts = list(relative.parts)
        if parts[-1] == 'index':
            parts.pop()
        url = '/' + '/'.join(parts) + ('/' if parts else '')
        text = Text()
        text.feed(re.sub(r'https?://[^\s<>"\)]+', "", body))
        if path.name == 'faq.md':
            for pair in text.pairs:
                pair['src'] = url
                pairs.append(pair)
        words = Counter(tokens(' '.join(text.parts)))
        words.update({word: 3 * count for word, count in Counter(tokens(fields['title'])).items()})
        words.update(Counter(tokens(fields['description'])))
        docs.append({'u': url, 't': fields['title'], 'd': fields['description']})
        terms.append(words)
    document_frequency = Counter(word for counts in terms for word in counts)
    postings = defaultdict(list)
    for position, counts in enumerate(terms):
        for word, frequency in counts.items():
            weight = frequency * (math.log((len(docs) + 1) / (document_frequency[word] + 1)) + 1)
            postings[word].append([position, round(weight, 3)])
    (DEST / 'search.json').write_text(json.dumps({'meta': {'n': len(docs)}, 'docs': docs, 'postings': postings}, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    (DEST / 'qa.json').write_text(json.dumps({'pairs': pairs}, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'Indexed {len(docs)} pages and {len(pairs)} FAQ answers.')


if __name__ == '__main__':
    main()
