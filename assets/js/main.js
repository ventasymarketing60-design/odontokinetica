/* Odontokinética — dirección visual editorial: carga cinematográfica, revelados,
   parallax sutil, cursor glow, navegación y envío real del formulario. */
(() => {
  'use strict';

  const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const header = document.querySelector('.site-header');
  const toggle = document.querySelector('.menu-toggle');
  const mobileMenu = document.querySelector('.mobile-menu');
  const curtain = document.querySelector('.page-curtain');
  const preloader = document.querySelector('.preloader');

  /* --- Animación inicial de carga --- */
  if (preloader) {
    const dismiss = () => {
      preloader.classList.add('is-done');
      document.body.classList.remove('is-loading');
    };
    if (reduceMotion) dismiss();
    else {
      window.addEventListener('load', () => setTimeout(dismiss, 420), { once: true });
      setTimeout(dismiss, 2200);
    }
  } else {
    document.body.classList.remove('is-loading');
  }

  /* --- Cabecera flotante al hacer scroll --- */
  const onScroll = () => {
    if (header) header.classList.toggle('is-scrolled', window.scrollY > 24);
  };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  /* --- Menú móvil --- */
  const setMenu = (open) => {
    if (!toggle || !mobileMenu) return;
    toggle.setAttribute('aria-expanded', String(open));
    toggle.setAttribute('aria-label', open ? 'Cerrar menú' : 'Abrir menú');
    mobileMenu.classList.toggle('is-open', open);
    mobileMenu.setAttribute('aria-hidden', String(!open));
    document.body.classList.toggle('is-locked', open);
    if (open) {
      const firstLink = mobileMenu.querySelector('a');
      if (firstLink) firstLink.focus({ preventScroll: true });
    } else {
      toggle.focus({ preventScroll: true });
    }
  };

  if (toggle && mobileMenu) {
    toggle.addEventListener('click', () => {
      setMenu(toggle.getAttribute('aria-expanded') !== 'true');
    });
    mobileMenu.addEventListener('click', (e) => {
      if (e.target.closest('a')) setMenu(false);
    });
    document.addEventListener('keydown', (e) => {
      if (e.key === 'Escape' && mobileMenu.classList.contains('is-open')) setMenu(false);
    });
    window.addEventListener('resize', () => {
      if (window.innerWidth > 960 && mobileMenu.classList.contains('is-open')) setMenu(false);
    });
  }

  /* --- Revelado progresivo al hacer scroll ---
     Se mide la posición del elemento (getBoundingClientRect ignora clip-path),
     de modo que las máscaras de imagen con clip-path inicial se revelan siempre. */
  const revealItems = [...document.querySelectorAll('[data-reveal]')];
  revealItems.forEach((el, index) => {
    if (!el.style.getPropertyValue('--delay')) {
      el.style.setProperty('--delay', `${Math.min((index % 4) * 85, 255)}ms`);
    }
  });

  if (reduceMotion) {
    revealItems.forEach((el) => el.classList.add('is-visible'));
  } else {
    let pending = revealItems;
    let revealTick = false;
    const checkReveals = () => {
      const vh = window.innerHeight;
      pending = pending.filter((el) => {
        const rect = el.getBoundingClientRect();
        if (rect.top > vh * 0.94 || rect.bottom < 0) return true;
        el.classList.add('is-visible');
        return false;
      });
      revealTick = false;
    };
    const onRevealScroll = () => {
      if (!revealTick && pending.length) {
        revealTick = true;
        requestAnimationFrame(checkReveals);
      }
    };
    window.addEventListener('scroll', onRevealScroll, { passive: true });
    window.addEventListener('resize', onRevealScroll, { passive: true });
    window.addEventListener('load', onRevealScroll, { once: true });
    checkReveals();
  }

  /* --- Parallax discreto de fondos fotográficos --- */
  const parallaxItems = document.querySelectorAll('[data-parallax]');
  if (!reduceMotion && parallaxItems.length) {
    let ticking = false;
    const update = () => {
      const vh = window.innerHeight;
      parallaxItems.forEach((el) => {
        const rect = el.getBoundingClientRect();
        if (rect.bottom < -120 || rect.top > vh + 120) return;
        const speed = parseFloat(el.dataset.parallax) || 0.08;
        const offset = (rect.top + rect.height / 2 - vh / 2) * speed;
        el.style.transform = `translate3d(0, ${offset.toFixed(1)}px, 0)`;
      });
      ticking = false;
    };
    window.addEventListener('scroll', () => {
      if (!ticking) { ticking = true; requestAnimationFrame(update); }
    }, { passive: true });
    update();
  }

  /* --- Hover dinámico: resplandor siguiendo el cursor --- */
  if (!reduceMotion && window.matchMedia('(hover: hover)').matches) {
    document.querySelectorAll('.soft-card, .glass-panel').forEach((card) => {
      card.addEventListener('pointermove', (e) => {
        const rect = card.getBoundingClientRect();
        card.style.setProperty('--mx', `${(e.clientX - rect.left).toFixed(0)}px`);
        card.style.setProperty('--my', `${(e.clientY - rect.top).toFixed(0)}px`);
      });
    });
  }

  /* --- Transición elegante entre páginas --- */
  if (curtain) {
    const leaving = sessionStorage.getItem('ok-transition') === 'leaving';
    sessionStorage.removeItem('ok-transition');
    if (leaving && !reduceMotion) {
      curtain.classList.add('is-active');
      requestAnimationFrame(() => requestAnimationFrame(() => {
        curtain.classList.remove('is-active');
      }));
    }

    document.addEventListener('click', (e) => {
      if (reduceMotion || e.defaultPrevented || e.button !== 0 ||
          e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
      const link = e.target.closest('a[href]');
      if (!link || link.target || link.hasAttribute('download')) return;
      const url = new URL(link.href, location.href);
      if (url.origin !== location.origin || !url.pathname.endsWith('.html')) return;
      if (url.pathname === location.pathname && url.hash) return;
      sessionStorage.setItem('ok-transition', 'leaving');
      e.preventDefault();
      curtain.classList.add('is-active');
      setTimeout(() => { location.href = url.href; }, 340);
    });
  }

  /* --- Formulario: validación real y entrega por correo / WhatsApp --- */
  const form = document.getElementById('contact-form');
  if (form) {
    const result = document.getElementById('form-result');
    const mailBtn = document.getElementById('form-mail-btn');
    const waBtn = document.getElementById('form-wa-btn');
    let payload = null;

    const setError = (field, message) => {
      const wrap = field.closest('.field');
      const err = wrap && wrap.querySelector('.field__error');
      wrap.classList.toggle('is-invalid', Boolean(message));
      field.setAttribute('aria-invalid', message ? 'true' : 'false');
      if (err) err.textContent = message || '';
    };

    const validators = {
      nombre: (v) => v.trim().length >= 2 ? '' : 'Escribe tu nombre completo.',
      telefono: (v) => /^[+\d\s().-]{8,20}$/.test(v.trim()) ? '' : 'Ingresa un teléfono válido (mínimo 8 dígitos).',
      correo: (v) => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()) ? '' : 'Ingresa un correo electrónico válido.',
      servicio: (v) => v ? '' : 'Selecciona el motivo de tu mensaje.',
      comentarios: (v) => v.trim().length >= 10 ? '' : 'Cuéntanos brevemente tu mensaje (mínimo 10 caracteres).',
    };

    Object.keys(validators).forEach((name) => {
      const field = form.elements[name];
      if (!field) return;
      field.addEventListener('input', () => setError(field, validators[name](field.value)));
      field.addEventListener('blur', () => setError(field, validators[name](field.value)));
    });

    form.addEventListener('submit', (e) => {
      e.preventDefault();
      let firstInvalid = null;
      Object.keys(validators).forEach((name) => {
        const field = form.elements[name];
        const msg = validators[name](field.value);
        setError(field, msg);
        if (msg && !firstInvalid) firstInvalid = field;
      });
      if (firstInvalid) {
        firstInvalid.focus();
        return;
      }

      const values = Object.fromEntries(
        Object.keys(validators).map((k) => [k, form.elements[k].value.trim()])
      );
      const body = [
        `Nombre: ${values.nombre}`,
        `Teléfono: ${values.telefono}`,
        `Correo: ${values.correo}`,
        `Motivo: ${values.servicio}`,
        '',
        'Comentarios:',
        values.comentarios,
      ].join('\n');

      const subject = `Odontokinética — ${values.servicio} — ${values.nombre}`;
      payload = {
        subject,
        body,
        mailto: `mailto:dra.yazvivian@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`,
        whatsapp: `https://wa.me/525561103410?text=${encodeURIComponent(
          `Hola, soy ${values.nombre}. Motivo: ${values.servicio}.\n${values.comentarios}`
        )}`,
      };

      if (waBtn) waBtn.href = payload.whatsapp;

      if (result) {
        result.classList.add('is-visible');
        result.setAttribute('tabindex', '-1');
        result.focus({ preventScroll: false });
      }
    });

    if (mailBtn) {
      mailBtn.addEventListener('click', () => {
        if (payload) window.location.href = payload.mailto;
      });
    }
    if (waBtn) {
      waBtn.addEventListener('click', () => {
        if (payload) window.open(payload.whatsapp, '_blank', 'noopener');
      });
    }
  }
})();
