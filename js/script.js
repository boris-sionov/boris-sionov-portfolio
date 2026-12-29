/* ============================================================
   BORIS SIONOV PORTFOLIO — script.js
   ============================================================ */

// ── 1. STICKY HEADER ───────────────────────────────────────
const header = document.getElementById('header');

function handleScroll() {
  if (!header) return;

  if (window.scrollY > 20) {
    header.classList.add('scrolled');
  } else {
    header.classList.remove('scrolled');
  }
}
window.addEventListener('scroll', handleScroll, { passive: true });
handleScroll(); // run on load


// ── 2. LIGHT / DARK MODE TOGGLE ─────────────────────────────
const themeToggle = document.getElementById('theme-toggle');

function syncThemeToggleLabel() {
  if (!themeToggle) return;
  const isLight = document.body.classList.contains('light-mode');
  themeToggle.setAttribute('aria-label', isLight ? 'Switch to dark theme' : 'Switch to light theme');
}

// Apply saved preference (the portfolio defaults to dark)
if (localStorage.getItem('theme') === 'light') {
  document.body.classList.add('light-mode');
}
syncThemeToggleLabel();

if (themeToggle) {
  themeToggle.addEventListener('click', () => {
    document.body.classList.toggle('light-mode');
    const isLight = document.body.classList.contains('light-mode');
    localStorage.setItem('theme', isLight ? 'light' : 'dark');
    syncThemeToggleLabel();
  });
}


// ── 3. MOBILE HAMBURGER MENU ────────────────────────────────
const navToggle = document.getElementById('nav-toggle');
const navList   = document.getElementById('nav-list');

// Keep proof of work high on the page: Home → About → Portfolio.
const aboutSection = document.getElementById('about');
const portfolioSection = document.getElementById('portfolio');
if (aboutSection && portfolioSection) {
  aboutSection.after(portfolioSection);
  const portfolioNavItem = document.querySelector('.nav__link[href="#portfolio"]')?.parentElement;
  const aboutNavItem = document.querySelector('.nav__link[href="#about"]')?.parentElement;
  if (portfolioNavItem && aboutNavItem) aboutNavItem.after(portfolioNavItem);
  if (location.hash === '#portfolio') window.addEventListener('load', () => portfolioSection.scrollIntoView());
}

if (navToggle && navList) {
  navToggle.addEventListener('click', () => {
    const isOpen = navList.classList.toggle('open');
    navToggle.classList.toggle('open', isOpen);
    navToggle.setAttribute('aria-expanded', String(isOpen));
    document.body.style.overflow = isOpen ? 'hidden' : '';
  });

  // Close menu when a link is clicked
  navList.querySelectorAll('.nav__link').forEach(link => {
    link.addEventListener('click', (event) => {
      navList.classList.remove('open');
      navToggle.classList.remove('open');
      navToggle.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
      navToggle.focus({ preventScroll: true });
      const target = document.querySelector(link.getAttribute('href'));
      if (target) {
        event.preventDefault();
        requestAnimationFrame(() => window.scrollTo({
          top: target.getBoundingClientRect().top + window.scrollY - 76,
          behavior: window.matchMedia('(max-width: 760px)').matches ? 'auto' : 'smooth'
        }));
      }
    });
  });
}


// ── 3. ACTIVE NAV LINK ON SCROLL ────────────────────────────
const sections  = document.querySelectorAll('section[id]');
const navLinks  = document.querySelectorAll('.nav__link');

// One underline slides between the desktop nav links instead of switching on and off.
let navIndicator = null;
function moveNavIndicator() {
  if (!navIndicator) return;
  const active = navList.querySelector('.nav__link.active-link');
  if (!active || !navList.offsetParent) return;
  const list = navList.getBoundingClientRect();
  const link = active.getBoundingClientRect();
  if (!link.width) return;
  navIndicator.style.setProperty('--x', `${link.left - list.left}px`);
  navIndicator.style.setProperty('--w', `${link.width}px`);
  navIndicator.style.setProperty('--y', `${link.bottom - list.top - 2}px`);
  // Enable the slide only after the first placement so it does not fly in from 0.
  requestAnimationFrame(() => navIndicator.classList.add('is-ready'));
}
if (navList && navLinks.length) {
  navIndicator = document.createElement('span');
  navIndicator.className = 'nav__indicator';
  navIndicator.setAttribute('aria-hidden', 'true');
  navList.append(navIndicator);
  navList.classList.add('has-indicator');
  window.addEventListener('resize', moveNavIndicator);
  window.addEventListener('load', moveNavIndicator);
  document.fonts?.ready.then(moveNavIndicator);
  moveNavIndicator();
}

if (sections.length && navLinks.length) {
  const sectionObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const id = entry.target.id;
        navLinks.forEach(link => {
          const active = link.getAttribute('href') === `#${id}`;
          link.classList.toggle('active-link', active);
          if (active) link.setAttribute('aria-current', 'true');
          else link.removeAttribute('aria-current');
        });
        moveNavIndicator();
      }
    });
  }, { rootMargin: '-40% 0px -55% 0px' });

  sections.forEach(s => sectionObserver.observe(s));
}

// Keep project-page section navigation oriented while the reader scrolls.
const caseNavLinks = [...document.querySelectorAll('.case-nav a[href^="#"]')];
if (caseNavLinks.length) {
  const caseSections = caseNavLinks
    .map(link => document.querySelector(link.getAttribute('href')))
    .filter(Boolean);

  const caseSectionObserver = new IntersectionObserver((entries) => {
    const current = entries.find(entry => entry.isIntersecting);
    if (!current) return;
    caseNavLinks.forEach(link => {
      const active = link.getAttribute('href') === `#${current.target.id}`;
      if (active) link.setAttribute('aria-current', 'location');
      else link.removeAttribute('aria-current');
    });
  }, { rootMargin: '-20% 0px -70% 0px' });

  caseSections.forEach(section => caseSectionObserver.observe(section));
}


// ── 4. SCROLL-TO-TOP BUTTON ──────────────────────────────────
const scrollTopBtn = document.getElementById('scroll-top');

if (scrollTopBtn) {
  window.addEventListener('scroll', () => {
    scrollTopBtn.classList.toggle('visible', window.scrollY > 400);
  }, { passive: true });

  scrollTopBtn.addEventListener('click', () => {
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });
}

// ── 5. PROJECT CAROUSEL ─────────────────────────────────────
const projectGrid = document.querySelector('.portfolio__grid');
const mobileAutomationProject = document.getElementById('project-mobile-automation');
const qaToolProject = document.getElementById('project-qa-tool');
const tvBenchProject = document.getElementById('project-tv-bench');
const qaDashboardProject = document.getElementById('project-qa-dashboard');
if (projectGrid && mobileAutomationProject && tvBenchProject && qaToolProject && qaDashboardProject) {
  projectGrid.prepend(mobileAutomationProject);
  mobileAutomationProject.after(tvBenchProject);
  tvBenchProject.after(qaToolProject);
  qaToolProject.after(qaDashboardProject);
}
const projectSlides = [...document.querySelectorAll('.project__case')];
const projectDots = document.getElementById('portfolio-dots');
const projectCarousel = document.querySelector('.portfolio__carousel');
const projectPause = document.getElementById('portfolio-pause');
const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
let currentProject = 0;
let projectTimer;
let projectPaused = false;

// Announce slide changes only when the user moves them, never while autoplay runs.
function syncProjectLive() {
  projectGrid?.setAttribute('aria-live', projectPaused || reduceMotion ? 'polite' : 'off');
}

function showProject(index) {
  currentProject = (index + projectSlides.length) % projectSlides.length;
  projectSlides.forEach((slide, i) => {
    const active = i === currentProject;
    slide.classList.toggle('is-active', active);
    slide.setAttribute('aria-hidden', String(!active));
  });
  projectDots?.querySelectorAll('button').forEach((dot, i) => {
    dot.classList.toggle('is-active', i === currentProject);
    dot.setAttribute('aria-current', i === currentProject ? 'true' : 'false');
  });
}

function startProjectTimer() {
  if (reduceMotion || projectPaused) return;
  clearInterval(projectTimer);
  projectTimer = setInterval(() => showProject(currentProject + 1), 7500);
}

if (projectPause) {
  if (reduceMotion) {
    projectPause.hidden = true;
  } else {
    projectPause.addEventListener('click', () => {
      projectPaused = !projectPaused;
      projectPause.setAttribute('aria-label', projectPaused ? 'Play project rotation' : 'Pause project rotation');
      projectPause.querySelector('i').className = projectPaused ? 'uil uil-play' : 'uil uil-pause';
      if (projectPaused) clearInterval(projectTimer);
      else startProjectTimer();
      syncProjectLive();
    });
  }
}

if (projectSlides.length && projectDots) {
  projectSlides.forEach((slide, i) => {
    const dot = document.createElement('button');
    dot.type = 'button';
    dot.setAttribute('aria-label', `Show project ${i + 1}`);
    dot.addEventListener('click', () => { showProject(i); startProjectTimer(); });
    projectDots.append(dot);
  });
  document.getElementById('portfolio-prev')?.addEventListener('click', () => { showProject(currentProject - 1); startProjectTimer(); });
  document.getElementById('portfolio-next')?.addEventListener('click', () => { showProject(currentProject + 1); startProjectTimer(); });
  projectCarousel?.addEventListener('mouseenter', () => clearInterval(projectTimer));
  projectCarousel?.addEventListener('mouseleave', startProjectTimer);
  projectCarousel?.addEventListener('focusin', () => clearInterval(projectTimer));
  projectCarousel?.addEventListener('focusout', startProjectTimer);
  showProject(0);
  syncProjectLive();
  startProjectTimer();
}

// ── 6. EXPANDABLE EXPERIENCE CARDS ─────────────────────────
document.querySelectorAll('.timeline__card').forEach(card => {
  card.tabIndex = 0;
  card.setAttribute('role', 'button');
  card.setAttribute('aria-expanded', 'false');

  const toggleCard = () => {
    const expanded = card.classList.toggle('is-expanded');
    card.setAttribute('aria-expanded', String(expanded));
  };

  card.addEventListener('click', toggleCard);
  card.addEventListener('keydown', event => {
    if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault();
      toggleCard();
    }
  });
});

// ── 7. HERO ROLE TYPEWRITER ────────────────────────────────
const heroRole = document.getElementById('hero-role');

if (heroRole && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const roles = [
    'Test Automation Engineer',
    'AI-Assisted QA Builder',
    'Cross-Platform QA Specialist'
  ];
  let roleIndex = 0;
  let characterIndex = roles[0].length;
  let deleting = false;
  let roleVisible = true;

  new IntersectionObserver(([entry]) => {
    roleVisible = entry.isIntersecting;
  }).observe(heroRole);

  const typeRole = () => {
    if (document.hidden || !roleVisible) {
      setTimeout(typeRole, 500);
      return;
    }

    const role = roles[roleIndex];
    heroRole.textContent = role.slice(0, characterIndex);

    if (!deleting && characterIndex === role.length) {
      deleting = true;
      setTimeout(typeRole, 1700);
      return;
    }

    if (deleting && characterIndex === 0) {
      deleting = false;
      roleIndex = (roleIndex + 1) % roles.length;
      setTimeout(typeRole, 320);
      return;
    }

    characterIndex += deleting ? -1 : 1;
    setTimeout(typeRole, deleting ? 42 : 76);
  };

  setTimeout(typeRole, 1700);
}

// ── 8. SECTION REVEAL ──────────────────────────────────────
// Headings and content blocks rise into place once as they scroll into view.
// Skipped for reduced motion; if anything fails, content simply stays visible.
if (document.getElementById('home') && 'IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const revealTargets = document.querySelectorAll(
    '.section__header, .about__method, .about__content, .skill__card, .timeline__item, .service__strip, .portfolio__carousel, .contact__intro, .contact__item'
  );

  const revealObserver = new IntersectionObserver(entries => {
    let order = 0;
    entries.forEach(entry => {
      if (!entry.isIntersecting) return;
      const el = entry.target;
      revealObserver.unobserve(el);
      const delay = Math.min(order++, 5) * 70;
      el.style.setProperty('--rd', `${delay}ms`);
      el.classList.add('is-in');
      // Hand the element back to its own hover/transition styles once it has arrived.
      setTimeout(() => {
        el.removeAttribute('data-reveal');
        el.classList.remove('is-in');
        el.style.removeProperty('--rd');
      }, 700 + delay);
    });
  }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });

  revealTargets.forEach(el => {
    el.setAttribute('data-reveal', '');
    revealObserver.observe(el);
  });
}

// ── 9. SHARED-ELEMENT PAGE TRANSITION ──────────────────────
// When a project link is followed, name the active slide's artwork so the browser
// can morph it into the case-study hero (see @view-transition in style.css).
window.addEventListener('pageswap', event => {
  if (!event.viewTransition || !event.activation?.entry) return;
  const destination = new URL(event.activation.entry.url).pathname;
  const slide = [...document.querySelectorAll('.project__case')].find(card => {
    const link = card.querySelector('.project__cta');
    return link && new URL(link.href).pathname === destination;
  });
  slide?.querySelector('.project__visual--art')?.style.setProperty('view-transition-name', 'project-art');
});
