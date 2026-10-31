"""Render published Journey shelves and edition links from publication-sources.json."""
from datetime import date
import html
import json
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parents[1]
e = lambda value: html.escape(str(value), quote=True)


def load_publication():
    data = json.loads((ROOT / 'publication-sources.json').read_text(encoding='utf-8'))
    books = data['books']
    for book in books:
        book['published'] = book.get('status', 'published' if book.get('kindle') or book.get('paperback') else 'forthcoming') == 'published'
        if book['published']:
            assert book.get('kindle') or book.get('paperback'), book['title']
    details = {}
    for book in books:
        soup = BeautifulSoup((ROOT / f'books/{book["slug"]}/index.html').read_text(encoding='utf-8'), 'html.parser')
        details[book['number']] = {key: soup.select_one(selector).get_text(' ', strip=True) for key, selector in [('question', '.big-question'), ('description', '.description'), ('tagline', '.cover-tagline')]}
    return books, details


def edition_links(book, compact=False):
    links = []
    for field, label, style in [('kindle', 'Kindle', 'btn-buy'), ('paperback', 'Paperback', 'btn-ghost')]:
        if book.get(field):
            links.append(f'<a class="btn {style}" href="{e(book[field])}" target="_blank" rel="noopener" aria-label="{e(book["title"])} — {label} on Amazon">{label}'+(' ↗' if compact else ' on Amazon ↗')+'</a>')
    return ''.join(links)


def published_card(book, detail, version, sizes, catalog=False):
    n, title, slug = book['number'], e(book['title']), book['slug']
    width, height = sizes[n]
    cover_class = '' if catalog else ' class="book-art"'
    cover = f'<img{cover_class} src="{version(book["cover"])}" alt="{title} — Journey Book {n}" width="{width}" height="{height}" loading="lazy" decoding="async">'
    if not catalog:
        return f'<a class="book-tile" href="/books/{slug}" aria-label="Book {n}: {title}">'+cover+f'<div class="book-meta"><strong>{title}</strong><span>Book {n} · Sam age {n+9}</span><span class="status is-published">Published</span></div></a>'
    return f'<div class="book-card"><a href="/books/{slug}" aria-label="Explore {title}">'+cover+f'</a><div class="book-card-body"><span class="badge">Book {n:02} · Sam age {n+9}</span><span class="status is-published">Published</span><h2><a href="/books/{slug}">{title}</a></h2><p class="question-line">{e(detail["question"])}</p><p>{e(detail["description"])}</p><div class="card-cta">'+edition_links(book, True)+f'<a class="text-link" href="/books/{slug}">Explore book →</a></div></div></div>'


def apply_publication(soup, page, books, details, version, sizes):
    published = [book for book in books if book['published']]
    for shelf in soup.select('.books-row,.books-grid'):
        catalog = 'books-grid' in shelf.get('class', [])
        shelf.clear()
        shelf.append(BeautifulSoup(''.join(published_card(book, details[book['number']], version, sizes, catalog) for book in published), 'html.parser'))
    for notice in soup.select('.development-notice p:not(.eyebrow)'):
        notice.string = 'Sam’s journey continues. Further adventures are in development; publication news will appear here.'
    note = soup.select_one('.catalog-note')
    if note:
        note.string = f'{len(published)} published Journey books. Find Kindle and paperback editions below. Read them in order, beginning with Mile Twenty-Four.'
    current = next((book for book in books if page.parent.name == book['slug']), None)
    if current and current['published']:
        info = soup.select_one('.book-info')
        label = info.select_one('.eyebrow')
        label.string = f'Book {current["number"]} · Available now · Sam age {current["number"]+9}'
        actions = info.select_one('.book-actions')
        for child in list(actions.find_all(recursive=False)):
            if child.name != 'a' or 'text-link' not in child.get('class', []):
                child.decompose()
        actions.insert(0, BeautifulSoup(edition_links(current), 'html.parser'))
    if page == ROOT / 'news/index.html':
        # Keep the dated first-three-books announcement as publication history.
        for old in soup.select('[data-publication-announcement]'):
            old.decompose()
        first = soup.select_one('.news-item')
        for book in sorted(published, key=lambda b: b.get('announced_on', ''), reverse=True):
            if not book.get('announced_on'):
                continue
            d = date.fromisoformat(book['announced_on'])
            label = f'{d:%B} {d.day}, {d.year}'
            n, slug, title = book['number'], book['slug'], e(book['title'])
            width, height = sizes[n]
            article = f'<article class="news-item publication-update" data-publication-announcement="book{n:02}"><p class="news-date"><time datetime="{d.isoformat()}">{label}</time> · Publication update</p><h2>{title} is published.</h2><p class="news-lede">Journey Book {n} is now available in Kindle and paperback. Follow Sam into Blackwood, where two old routes carry two different warnings.</p><div class="release-grid"><article class="release-card"><a href="/books/{slug}"><img src="{version(book["cover"])}" alt="{title} cover" width="{width}" height="{height}" loading="lazy" decoding="async"></a><div><p class="eyebrow">Book {n} · Sam age {n+9}</p><h3><a href="/books/{slug}">{title}</a></h3><p>{e(details[n]["tagline"])}</p><div class="release-links">'+edition_links(book, True)+f'</div><p><a class="text-link" href="/books/{slug}">Explore Book {n} →</a></p></div></article></div></article>'
            first.insert_before(BeautifulSoup(article, 'html.parser'))
        for item in soup.select('.news-item'):
            heading = item.select_one('h2')
            if heading and heading.get_text(strip=True) == 'More miles ahead.':
                p = item.select_one('p:not(.news-date)')
                if p:
                    p.clear()
                    p.append('More Journey books are in development. New titles and edition links will be added as they are published. ')
                    a = soup.new_tag('a', href='/books')
                    a.string = 'Browse the published books →'
                    p.append(a)
