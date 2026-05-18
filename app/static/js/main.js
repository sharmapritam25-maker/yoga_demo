/* ZenFlow Yoga — Main JavaScript */

document.addEventListener('DOMContentLoaded', () => {

  // ── Navbar scroll effect ──────────────────
  const nav = document.getElementById('mainNav');
  if (nav) {
    window.addEventListener('scroll', () => {
      nav.classList.toggle('scrolled', window.scrollY > 50);
    });
  }

  // ── Auto-dismiss flash alerts ─────────────
  document.querySelectorAll('.alert').forEach(alert => {
    setTimeout(() => {
      const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
      bsAlert?.close();
    }, 5000);
  });

  // ── Smooth scroll for anchor links ────────
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', e => {
      const target = document.querySelector(anchor.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  });

  // ── Lazy-load images with fade-in ─────────
  if ('IntersectionObserver' in window) {
    const io = new IntersectionObserver((entries, observer) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.style.opacity = '1';
          entry.target.style.transform = 'translateY(0)';
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 });

    document.querySelectorAll('.class-card, .instructor-card, .pricing-card, .testimonial-card').forEach(el => {
      el.style.opacity = '0';
      el.style.transform = 'translateY(20px)';
      el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
      io.observe(el);
    });
  }

  // ── Live search in classes list ───────────
  const searchInput = document.querySelector('input[name="search"]');
  if (searchInput) {
    let debounce;
    searchInput.addEventListener('input', () => {
      clearTimeout(debounce);
      debounce = setTimeout(() => {
        if (searchInput.value.length > 2 || searchInput.value.length === 0) {
          searchInput.closest('form').submit();
        }
      }, 600);
    });
  }

  // ── Class card — price countdown ──────────
  function initCounters() {
    document.querySelectorAll('[data-count]').forEach(el => {
      const target = parseInt(el.dataset.count, 10);
      let current = 0;
      const step = Math.ceil(target / 40);
      const timer = setInterval(() => {
        current = Math.min(current + step, target);
        el.textContent = current.toLocaleString();
        if (current >= target) clearInterval(timer);
      }, 30);
    });
  }
  initCounters();

  // ── Tooltip init ──────────────────────────
  document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(el => {
    new bootstrap.Tooltip(el);
  });

  // ── Plan selection highlight on checkout ──
  document.querySelectorAll('.plan-select-card').forEach(card => {
    const radio = card.querySelector('input[type="radio"]');
    if (radio?.checked) card.classList.add('selected');
    card.addEventListener('click', () => {
      document.querySelectorAll('.plan-select-card').forEach(c => c.classList.remove('selected'));
      card.classList.add('selected');
    });
  });

  // ── Payment option highlight ──────────────
  document.querySelectorAll('.payment-method-option').forEach(option => {
    const radio = option.querySelector('input[type="radio"]');
    if (radio?.checked) option.classList.add('selected');
    option.addEventListener('click', () => {
      document.querySelectorAll('.payment-method-option').forEach(o => o.classList.remove('selected'));
      option.classList.add('selected');
    });
  });

});

// ── Navbar CSS for scrolled state ─────────
const style = document.createElement('style');
style.textContent = '#mainNav.scrolled { box-shadow: 0 2px 20px rgba(0,0,0,.1); }';
document.head.appendChild(style);
