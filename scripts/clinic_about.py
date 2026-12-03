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
    paragraphs = [
        ('Ми створили сучасний медичний простір у самому серці Дніпра, де професіоналізм лікарів поєднується з турботою, комфортом та щирою увагою до кожного пацієнта.',
         'We have created a modern medical space in the heart of Dnipro, where medical expertise meets care, comfort and personal attention for every patient.'),
        ('Наш підхід — бачити не лише окремі симптоми, а людину в цілому. Ми об’єднуємо досвід лікарів різних спеціальностей, сучасну діагностику та комплексний підхід до вирішення проблем зі здоров’ям.',
         'Our approach is to see the whole person, beyond individual symptoms. We bring together doctors from different specialties, modern diagnostics and a comprehensive approach to health concerns.'),
        ('Наші ключові напрями: сучасна неврологія та реабілітація, жіноче й чоловіче здоров’я, кардіологія, ендокринологія, гастроентерологія, УЗД, лабораторна діагностика та профілактичні програми.',
         'Our key areas: modern neurology and rehabilitation, women’s and men’s health, cardiology, endocrinology, gastroenterology, ultrasound, laboratory diagnostics and preventive programmes.'),
        ('Ми приділяємо увагу кожній деталі — від першого знайомства до діагностики, лікування та відновлення.',
         'We pay attention to every detail — from your first visit through diagnosis, treatment and recovery.'),
        ('Breoris Medical — простір, де ваше здоров’я отримує увагу, на яку заслуговує.',
         'Breoris Medical — a space where your health receives the attention it deserves.')
    ]
    intro, *details = [copy_block('p', 'clinic-about-paragraph', uk, en) for uk, en in paragraphs]
    details_markup = ''.join(details)
    return f'''<!-- home-about:start -->
<section class="home-clinic section clinic-about-with-video" id="pro-nas" aria-labelledby="clinic-about-title">
  <div class="clinic-intro-inner">
    <div class="clinic-intro-feature">
      <div class="clinic-intro-copy">
        <p class="direction-eyebrow">Про клініку</p>
        {title.replace('class="clinic-about-title"', 'class="clinic-about-title" id="clinic-about-title"')}
        {lead}
        {intro}
      </div>
      <a id="clinic-video" class="clinic-film-cover" href="assets/campaigns/clinic-video.mp4">
        <img src="assets/campaigns/reception.jpg" alt="" width="960" height="1280" loading="lazy" decoding="async">
        <span class="clinic-film-action">
          <span class="clinic-film-play" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="21" height="21" fill="currentColor" focusable="false"><path d="M8 5v14l11-7z"/></svg>
          </span>
          <span>Дивитися відео про клініку</span>
          <span class="clinic-film-length" aria-hidden="true">0:58</span>
        </span>
      </a>
    </div>
    <div class="clinic-intro-details">{details_markup}</div>
    <a class="text-link clinic-intro-services" href="#poslugi">Переглянути послуги <span aria-hidden="true">↗</span></a>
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
