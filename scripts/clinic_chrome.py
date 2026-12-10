"""Shared opening hours and navigation assets for public clinic pages."""
import re
from pathlib import Path

VERSION = '20261210-hours'
CLOCK = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>'

def strip(lang='uk'):
 en=lang=='en'
 label='Opening hours' if en else 'Графік роботи'
 weekdays='Mon–Fri 08:00–18:00' if en else 'Пн–Пт 08:00–18:00'
 saturday='Sat 08:00–14:00' if en else 'Сб 08:00–14:00'
 return (
  f'<!-- clinic-strip:start --><aside class="clinic-strip" aria-label="{label}">'
  f'<div class="strip-hours">{CLOCK}<span class="strip-hours-text">'
  f'<span data-chrome-text="weekdays">{weekdays}</span> '
  '<span class="strip-hours-divider" aria-hidden="true">·</span> '
  f'<span data-chrome-text="saturday">{saturday}</span>'
  '</span></div></aside><!-- clinic-strip:end -->'
 )

def enhance(page,root='',lang='uk'):
 if '<header class="header"' not in page:return page
 page=re.sub(r'((?:administrator-booking|health24-booking|data|app)\.js)(?:\?[^\"]*)?',r'\1?v=20261124-client1',page)
 page=re.sub(r'(src="[^\"]*assets/logo.png)(?:\?[^\"]*)?"',r'\1?v=20261113-web"',page)
 page=re.sub(r'<!-- clinic-strip:start -->.*?<!-- clinic-strip:end -->', '', page, flags=re.S)
 page=page.replace('<header class="header"',strip(lang)+'<header class="header"',1)
 page=re.sub(r'<link[^>]+href="[^\"]*clinic-chrome.css[^\"]*"[^>]*>','',page)
 page=re.sub(r'<script[^>]+src="[^\"]*clinic-chrome.js[^\"]*"[^>]*></script>','',page)
 page=page.replace('</head>',f'<link rel="stylesheet" href="{root}clinic-chrome.css?v={VERSION}"></head>')
 page=page.replace('</body>',f'<script src="{root}clinic-chrome.js?v={VERSION}" defer></script></body>')
 return page

def hide_home_sections(page):
 for cls in ['trust','feature','additional','clinic-gallery']:
  page=re.sub(r'<section class="'+cls+r' section"(?! hidden)', '<section class="'+cls+' section" hidden',page)
 return page

if __name__=='__main__':
 dist=Path(__file__).resolve().parents[1]/'dist';count=0
 for file in dist.rglob('*.html'):
  page=file.read_text()
  if '<header class="header"' not in page:continue
  root='../'*len(file.relative_to(dist).parts[:-1]);lang='en' if re.search(r'<html[^>]+lang="en"',page) else 'uk'
  if file==dist/'index.html':page=hide_home_sections(page)
  file.write_text(enhance(page,root,lang));count+=1
 print(f'Updated shared opening hours on {count} pages')
