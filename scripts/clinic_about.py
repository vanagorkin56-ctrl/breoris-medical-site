"""Approved journal layout, with a compact and fully readable mobile card."""
from editorial_accents import attrs, marked


def copy_block(tag, css_class, uk, en, uk_terms=(), en_terms=(), shine=False):
    focus = attrs(uk, en, list(uk_terms), list(en_terms), shine)
    return f'<{tag} class="{css_class}" {focus}>{marked(uk, uk_terms)}</{tag}>'


def render():
    title = copy_block('h2', 'clinic-about-title', 'Медичний центр у Дніпрі',
                       'Medical centre in Dnipro', ['у Дніпрі'], ['in Dnipro'], True)
    lead = copy_block('p', 'clinic-about-lead',
                      'Breoris Medical — медицина, в центрі якої людина.',
                      'Breoris Medical — medicine with people at its heart.')
    intro = copy_block(
        'p', 'clinic-about-paragraph',
        'Breoris Medical об’єднує лікарів різних спеціальностей в одному просторі. Тут можна отримати консультацію, пройти діагностику, лікування та реабілітацію.',
        'Breoris Medical brings doctors from different specialties together in one place. You can receive a consultation, undergo diagnostic tests and get treatment and rehabilitation.')
    services = copy_block(
        'p', 'clinic-about-paragraph',
        'Наші напрями — неврологія, жіноче й чоловіче здоров’я, кардіологія, ендокринологія та гастроентерологія. У клініці також доступні УЗД, лабораторні дослідження та профілактичні програми.',
        'Our specialties include neurology, women’s and men’s health, cardiology, endocrinology and gastroenterology. The clinic also offers ultrasound, laboratory tests and preventive programmes.')
    return f'''<!-- home-about:start -->
<section class="home-clinic section clinic-about-with-video" id="pro-nas" aria-labelledby="clinic-about-title">
  <div class="clinic-intro-inner">
    <div class="clinic-intro-feature">
      <div class="clinic-intro-copy">
        <p class="direction-eyebrow">Про клініку</p>
        {title.replace('class="clinic-about-title"', 'class="clinic-about-title" id="clinic-about-title"')}
        {lead}
        <div class="clinic-intro-description">{intro}{services}</div>
        <a class="text-link clinic-intro-services" href="#poslugi">Переглянути послуги <span aria-hidden="true">↗</span></a>
      </div>
      <a id="clinic-video" class="clinic-film-cover" href="assets/campaigns/clinic-video.mp4">
        <img src="assets/campaigns/clinic-film-cover.jpg" alt="" width="506" height="900" loading="lazy" decoding="async">
        <span class="clinic-film-action">
          <span class="clinic-film-play" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="21" height="21" fill="currentColor" focusable="false"><path d="M8 5v14l11-7z"/></svg>
          </span>
          <span>Дивитися відео про клініку</span>
          <span class="clinic-film-length" aria-hidden="true">0:58</span>
        </span>
      </a>
    </div>
  </div>
  <dialog class="clinic-film-dialog" aria-labelledby="clinic-film-title">
    <div class="clinic-film-head">
      <h3 id="clinic-film-title">Відео про клініку</h3>
      <form method="dialog">
        <button type="submit" class="clinic-film-close" aria-label="Закрити відео" autofocus>
          <svg viewBox="0 0 24 24" width="23" height="23" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true" focusable="false"><path d="m6 6 12 12M18 6 6 18"/></svg>
        </button>
      </form>
    </div>
    <video controls playsinline preload="none" poster="assets/campaigns/clinic-video-poster.jpg" aria-labelledby="clinic-film-title"></video>
    <p class="clinic-film-error" role="status" hidden><a href="assets/campaigns/clinic-video.mp4">Відкрити відео окремо</a></p>
  </dialog>
</section>
<!-- home-about:end -->'''
