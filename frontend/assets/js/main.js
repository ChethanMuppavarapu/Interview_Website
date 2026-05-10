/* AI Prep Hub — Main JavaScript
   Vanilla JS, no dependencies, minimal footprint
*/

'use strict';

// === MOBILE NAV ===
(function initNav() {
  const toggle = document.getElementById('navToggle');
  const menu = document.getElementById('navMenu');
  if (!toggle || !menu) return;

  toggle.addEventListener('click', () => {
    const isOpen = menu.classList.toggle('is-open');
    toggle.setAttribute('aria-expanded', isOpen);
  });

  // Close on outside click
  document.addEventListener('click', (e) => {
    if (!toggle.contains(e.target) && !menu.contains(e.target)) {
      menu.classList.remove('is-open');
      toggle.setAttribute('aria-expanded', 'false');
    }
  });

  // Mobile dropdowns
  const dropdowns = document.querySelectorAll('.nav-dropdown');
  dropdowns.forEach(dd => {
    const btn = dd.querySelector('.dropdown-toggle');
    if (btn) {
      btn.addEventListener('click', (e) => {
        if (window.innerWidth < 768) {
          e.preventDefault();
          dd.classList.toggle('is-open');
        }
      });
    }
  });
})();

// === FAQ ACCORDION ===
(function initFAQ() {
  const questions = document.querySelectorAll('.faq-question');
  questions.forEach(q => {
    q.addEventListener('click', () => {
      const answerId = q.getAttribute('aria-controls');
      const answer = document.getElementById(answerId);
      const isExpanded = q.getAttribute('aria-expanded') === 'true';

      // Close all
      questions.forEach(other => {
        const otherId = other.getAttribute('aria-controls');
        const otherAnswer = document.getElementById(otherId);
        other.setAttribute('aria-expanded', 'false');
        if (otherAnswer) otherAnswer.hidden = true;
      });

      // Open clicked if was closed
      if (!isExpanded) {
        q.setAttribute('aria-expanded', 'true');
        if (answer) answer.hidden = false;
      }
    });
  });
})();

// === STICKY NAV SHADOW ===
(function initNavScroll() {
  const nav = document.querySelector('.navbar');
  if (!nav) return;
  window.addEventListener('scroll', () => {
    nav.classList.toggle('scrolled', window.scrollY > 10);
  }, { passive: true });
})();

// === INTERVIEW QUESTIONS FILTER (interview-questions.html) ===
(function initQuestionsFilter() {
  const filterBtns = document.querySelectorAll('.filter-btn');
  const cards = document.querySelectorAll('.question-card');
  if (!filterBtns.length) return;

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      filterBtns.forEach(b => { b.classList.remove('active'); b.setAttribute('aria-pressed', 'false'); });
      btn.classList.add('active');
      btn.setAttribute('aria-pressed', 'true');

      const level = btn.dataset.level;
      cards.forEach(card => {
        if (level === 'all' || card.dataset.level === level) {
          card.style.display = '';
        } else {
          card.style.display = 'none';
        }
      });
    });
  });
})();

// === Q&A EXPAND/COLLAPSE ===
(function initQAToggle() {
  const questions = document.querySelectorAll('.qa-question');
  questions.forEach(q => {
    q.addEventListener('click', () => {
      const answerId = q.getAttribute('aria-controls');
      const answer = document.getElementById(answerId);
      const isExpanded = q.getAttribute('aria-expanded') === 'true';
      q.setAttribute('aria-expanded', String(!isExpanded));
      if (answer) answer.hidden = isExpanded;
    });
  });
})();

// === QUESTION SEARCH ===
(function initQuestionSearch() {
  const searchInput = document.getElementById('questionSearch');
  const cards = document.querySelectorAll('.question-card');
  if (!searchInput) return;

  searchInput.addEventListener('input', debounce(() => {
    const query = searchInput.value.toLowerCase().trim();
    let visible = 0;
    cards.forEach(card => {
      const text = card.textContent.toLowerCase();
      const matches = !query || text.includes(query);
      card.style.display = matches ? '' : 'none';
      if (matches) visible++;
    });
    const count = document.getElementById('resultCount');
    if (count) count.textContent = `${visible} question${visible !== 1 ? 's' : ''} found`;
  }, 250));
})();

// === MOCK INTERVIEW TIMER ===
(function initMockInterview() {
  const startBtn = document.getElementById('startInterview');
  const timerDisplay = document.getElementById('timer');
  const questionDisplay = document.getElementById('currentQuestion');
  if (!startBtn) return;

  let interval = null;
  let timeLeft = 120; // 2 minutes per question

  startBtn.addEventListener('click', () => {
    if (interval) { clearInterval(interval); }
    timeLeft = 120;
    updateTimer();
    interval = setInterval(() => {
      timeLeft--;
      updateTimer();
      if (timeLeft <= 0) {
        clearInterval(interval);
        if (timerDisplay) timerDisplay.textContent = "Time's up!";
      }
    }, 1000);
  });

  function updateTimer() {
    if (!timerDisplay) return;
    const m = Math.floor(timeLeft / 60).toString().padStart(2, '0');
    const s = (timeLeft % 60).toString().padStart(2, '0');
    timerDisplay.textContent = `${m}:${s}`;
  }
})();

// === LAZY LOAD IMAGES ===
(function initLazyLoad() {
  if (!('IntersectionObserver' in window)) return;
  const imgs = document.querySelectorAll('img[data-src]');
  const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const img = entry.target;
        img.src = img.dataset.src;
        img.removeAttribute('data-src');
        observer.unobserve(img);
      }
    });
  }, { rootMargin: '200px' });
  imgs.forEach(img => observer.observe(img));
})();

// === SEARCH PAGE ===
(function initSearchPage() {
  const form = document.getElementById('searchForm');
  const resultsContainer = document.getElementById('searchResults');
  if (!form || !resultsContainer) return;

  const params = new URLSearchParams(window.location.search);
  const query = params.get('q') || '';

  const searchInput = document.getElementById('searchInput');
  if (searchInput && query) searchInput.value = query;

  if (query) performSearch(query);

  form.addEventListener('submit', (e) => {
    e.preventDefault();
    const q = searchInput ? searchInput.value.trim() : '';
    if (q) {
      window.history.pushState({}, '', `?q=${encodeURIComponent(q)}`);
      performSearch(q);
    }
  });

  function performSearch(q) {
    // Static search index — replace with API call when backend ready
    const index = [
      { title: 'Top 50 ML Interview Questions', url: '/pages/blog/top-50-ml-interview-questions.html', category: 'Interview', snippet: 'Comprehensive guide to ML interview questions.' },
      { title: 'Python for Machine Learning', url: '/pages/python-for-ai.html', category: 'Tutorial', snippet: 'Complete Python guide for AI and ML.' },
      { title: 'AI Engineer Roadmap', url: '/pages/ai-roadmaps.html', category: 'Roadmap', snippet: 'Step-by-step roadmap to become an AI Engineer.' },
      { title: 'Prompt Engineering Guide', url: '/pages/prompt-engineering.html', category: 'Guide', snippet: 'Master prompt engineering techniques.' },
    ];

    const qLower = q.toLowerCase();
    const results = index.filter(item =>
      item.title.toLowerCase().includes(qLower) ||
      item.snippet.toLowerCase().includes(qLower)
    );

    if (results.length === 0) {
      resultsContainer.innerHTML = `<p class="no-results">No results found for "<strong>${escapeHtml(q)}</strong>". Try different keywords.</p>`;
      return;
    }

    resultsContainer.innerHTML = results.map(r => `
      <div class="search-result">
        <span class="result-category">${escapeHtml(r.category)}</span>
        <h3><a href="${r.url}">${escapeHtml(r.title)}</a></h3>
        <p>${escapeHtml(r.snippet)}</p>
      </div>
    `).join('');
  }
})();

// === UTILITIES ===
function debounce(fn, delay) {
  let timer;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn.apply(this, args), delay);
  };
}

function escapeHtml(str) {
  const div = document.createElement('div');
  div.textContent = str;
  return div.innerHTML;
}

// === READING TIME ===
(function calcReadingTime() {
  const article = document.querySelector('.article-body');
  const display = document.querySelector('.reading-time-count');
  if (!article || !display) return;
  const words = article.textContent.trim().split(/\s+/).length;
  const minutes = Math.max(1, Math.round(words / 200));
  display.textContent = `${minutes} min read`;
})();
