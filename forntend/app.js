/* ==========================================================================
   ENDZ INTERACTIVE LOGIC - JS CONTROLLER
   ========================================================================== */

document.addEventListener('DOMContentLoaded', () => {
  initHeader();
  initMobileMenu();
  initScrollSpyAndReveal();
  initCourseFilters();
  initTestimonials();
  initAccordion();
  initModals();
  initForms();
  initTerminalTyping();
});

/* --------------------------------------------------------------------------
   1. Sticky Header Transition
   -------------------------------------------------------------------------- */
function initHeader() {
  const header = document.getElementById('header');
  window.addEventListener('scroll', () => {
    if (window.scrollY > 50) {
      header.classList.add('scrolled');
    } else {
      header.classList.remove('scrolled');
    }
  });
}

/* --------------------------------------------------------------------------
   2. Mobile Hamburger Toggle Menu
   -------------------------------------------------------------------------- */
function initMobileMenu() {
  const menuToggle = document.getElementById('menu-toggle');
  const navMenu = document.getElementById('nav-menu');
  const navLinks = document.querySelectorAll('.nav-link');

  menuToggle.addEventListener('click', () => {
    menuToggle.classList.toggle('active');
    navMenu.classList.toggle('active');
  });

  // Close menu when clicking links
  navLinks.forEach(link => {
    link.addEventListener('click', () => {
      menuToggle.classList.remove('active');
      navMenu.classList.remove('active');
    });
  });

  // Close menu when clicking outside
  document.addEventListener('click', (e) => {
    if (!menuToggle.contains(e.target) && !navMenu.contains(e.target)) {
      menuToggle.classList.remove('active');
      navMenu.classList.remove('active');
    }
  });
}

/* --------------------------------------------------------------------------
   3. Scroll Spy & Scroll-Reveal Animation
   -------------------------------------------------------------------------- */
function initScrollSpyAndReveal() {
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav-link');
  const revealElements = document.querySelectorAll('.reveal');

  // Scroll Spy Observer
  const spyOptions = {
    root: null,
    rootMargin: '-20% 0px -60% 0px',
    threshold: 0
  };

  const spyObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        const id = entry.target.getAttribute('id');
        navLinks.forEach(link => {
          link.classList.remove('active');
          if (link.getAttribute('href') === `#${id}`) {
            link.classList.add('active');
          }
        });
      }
    });
  }, spyOptions);

  sections.forEach(section => spyObserver.observe(section));

  // Scroll Reveal Observer
  const revealOptions = {
    root: null,
    rootMargin: '0px 0px -100px 0px',
    threshold: 0.1
  };

  const revealObserver = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('active');
        revealObserver.unobserve(entry.target); // Trigger once
      }
    });
  }, revealOptions);

  revealElements.forEach(el => revealObserver.observe(el));
}

/* --------------------------------------------------------------------------
   4. Course Category Filtering
   -------------------------------------------------------------------------- */
function initCourseFilters() {
  const tabContainer = document.getElementById('course-tab-container');
  if (!tabContainer) return;

  const tabButtons = tabContainer.querySelectorAll('.tab-btn');
  const courseCards = document.querySelectorAll('.course-card');

  tabButtons.forEach(button => {
    button.addEventListener('click', () => {
      // Remove active state
      tabButtons.forEach(btn => btn.classList.remove('active'));
      button.classList.add('active');

      const filterValue = button.getAttribute('data-category');

      courseCards.forEach(card => {
        const categories = card.getAttribute('data-categories').split(' ');
        
        // Add fade transition
        card.style.opacity = '0';
        card.style.transform = 'scale(0.95)';
        
        setTimeout(() => {
          if (filterValue === 'all' || categories.includes(filterValue)) {
            card.classList.remove('hide');
            setTimeout(() => {
              card.style.opacity = '1';
              card.style.transform = 'scale(1)';
            }, 50);
          } else {
            card.classList.add('hide');
          }
        }, 200);
      });
    });
  });
}

/* --------------------------------------------------------------------------
   5. Testimonials Slider
   -------------------------------------------------------------------------- */
function initTestimonials() {
  const track = document.getElementById('testimonials-track');
  if (!track) return;

  const slides = Array.from(track.children);
  const nextButton = document.getElementById('next-test');
  const prevButton = document.getElementById('prev-test');
  const dotsNav = document.getElementById('slider-dots');
  
  let currentIndex = 0;
  let autoSlideTimer;

  // Create dot navigation
  slides.forEach((_, idx) => {
    const dot = document.createElement('button');
    dot.classList.add('dot');
    if (idx === 0) dot.classList.add('active');
    dot.setAttribute('aria-label', `Go to slide ${idx + 1}`);
    dotsNav.appendChild(dot);
  });

  const dots = Array.from(dotsNav.children);

  const updateSlide = (index) => {
    track.style.transform = `translateX(-${index * 100}%)`;
    dots.forEach((dot, idx) => {
      dot.classList.remove('active');
      if (idx === index) dot.classList.add('active');
    });
    currentIndex = index;
  };

  // Next Slide
  const nextSlide = () => {
    let nextIndex = currentIndex + 1;
    if (nextIndex >= slides.length) nextIndex = 0;
    updateSlide(nextIndex);
  };

  // Previous Slide
  const prevSlide = () => {
    let prevIndex = currentIndex - 1;
    if (prevIndex < 0) prevIndex = slides.length - 1;
    updateSlide(prevIndex);
  };

  nextButton.addEventListener('click', () => {
    nextSlide();
    resetAutoSlide();
  });

  prevButton.addEventListener('click', () => {
    prevSlide();
    resetAutoSlide();
  });

  dots.forEach((dot, index) => {
    dot.addEventListener('click', () => {
      updateSlide(index);
      resetAutoSlide();
    });
  });

  // Auto Play
  const startAutoSlide = () => {
    autoSlideTimer = setInterval(nextSlide, 6000);
  };

  const resetAutoSlide = () => {
    clearInterval(autoSlideTimer);
    startAutoSlide();
  };

  startAutoSlide();

  // Pause on hover
  const sliderContainer = document.querySelector('.testimonials-slider-container');
  sliderContainer.addEventListener('mouseenter', () => clearInterval(autoSlideTimer));
  sliderContainer.addEventListener('mouseleave', startAutoSlide);
}

/* --------------------------------------------------------------------------
   6. FAQ Accordion Toggle
   -------------------------------------------------------------------------- */
function initAccordion() {
  const faqItems = document.querySelectorAll('.faq-item');

  faqItems.forEach(item => {
    const question = item.querySelector('.faq-question');
    const answer = item.querySelector('.faq-answer');

    question.addEventListener('click', () => {
      const isActive = item.classList.contains('active');

      // Close all other items
      faqItems.forEach(otherItem => {
        if (otherItem !== item) {
          otherItem.classList.remove('active');
          otherItem.querySelector('.faq-answer').style.maxHeight = null;
        }
      });

      // Toggle current item
      if (isActive) {
        item.classList.remove('active');
        answer.style.maxHeight = null;
      } else {
        item.classList.add('active');
        answer.style.maxHeight = answer.scrollHeight + 'px';
      }
    });
  });
}

/* --------------------------------------------------------------------------
   7. Modals Interface
   -------------------------------------------------------------------------- */
function initModals() {
  const modal = document.getElementById('global-modal');
  if (!modal) return;

  const closeButton = document.getElementById('modal-close');
  const modalTitle = document.getElementById('modal-title-text');
  const modalSubtitle = document.getElementById('modal-subtitle-text');
  const modalNotesLabel = document.getElementById('modal-notes-label');
  const modalNotes = document.getElementById('modal-notes');
  const modalTargetInput = document.getElementById('modal-target-value');
  const modalSubmitBtn = document.getElementById('modal-submit-btn');
  const modeGroup = document.getElementById('modal-mode-group');
  const modalSuccessScreen = document.getElementById('modal-success-screen');
  const successCloseBtn = document.getElementById('modal-success-close-btn');

  // Trigger elements configuration
  const configureModal = (type, targetName) => {
    modalSuccessScreen.classList.remove('active');
    modalTargetInput.value = targetName;
    modal.classList.add('active');
    document.body.style.overflow = 'hidden';

    if (type === 'enroll') {
      modalTitle.innerText = 'Course Enrollment';
      modalSubtitle.innerText = `Register your details to enroll in: ${targetName}`;
      modalNotesLabel.innerText = 'What are your learning objectives?';
      modalNotes.placeholder = 'e.g. Seeking job placement, learning for a personal project...';
      modalSubmitBtn.innerText = 'Submit Enrollment Enquiry';
      modeGroup.style.display = 'block';
    } else if (type === 'solution') {
      modalTitle.innerText = 'Request Software Solution';
      modalSubtitle.innerText = `Discuss custom digital systems and development paths for: ${targetName}`;
      modalNotesLabel.innerText = 'Outline your software features / goals';
      modalNotes.placeholder = 'Describe your business size, required views, timeline...';
      modalSubmitBtn.innerText = 'Request Free consultation';
      modeGroup.style.display = 'none';
    }
  };

  // Attach triggers
  document.body.addEventListener('click', (e) => {
    // Enroll buttons
    if (e.target.classList.contains('enroll-btn') || e.target.classList.contains('open-enroll-modal')) {
      const course = e.target.getAttribute('data-course') || 'Select Specialty';
      configureModal('enroll', course);
    }
    // View Course Details button -> behaves like standard enroll overview
    else if (e.target.classList.contains('view-course-detail')) {
      const course = e.target.getAttribute('data-course');
      configureModal('enroll', course);
    }
    // B2B Solution buttons
    else if (e.target.classList.contains('discuss-project-btn')) {
      configureModal('solution', 'Custom Software Solutions');
    }
    // Project View card click -> open solution details
    else if (e.target.classList.contains('view-project-btn')) {
      const project = e.target.getAttribute('data-project');
      configureModal('solution', `Case Study: ${project}`);
    }
  });

  const closeModal = () => {
    modal.classList.remove('active');
    document.body.style.overflow = '';
  };

  closeButton.addEventListener('click', closeModal);
  successCloseBtn.addEventListener('click', closeModal);

  modal.addEventListener('click', (e) => {
    if (e.target === modal) closeModal();
  });
}

/* --------------------------------------------------------------------------
   8. Form Validation & Submissions
   -------------------------------------------------------------------------- */
function initForms() {
  // Main Contact Form
  const mainForm = document.getElementById('main-enquiry-form');
  const mainSuccess = document.getElementById('form-success-overlay');
  const resetBtn = document.getElementById('reset-form-btn');

  if (mainForm && mainSuccess) {
    mainForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      
      const payload = {
        name: document.getElementById('form-name').value,
        email: document.getElementById('form-email').value,
        phone: document.getElementById('form-phone').value,
        mode: document.getElementById('form-mode').value,
        notes: document.getElementById('form-message').value,
        target: document.getElementById('form-interest').value,
        profession: document.getElementById('form-profession').value
      };

      try {
        const resp = await fetch('/api/enquiries', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        const data = await resp.json();
        console.log('Main Enquiry response:', data);

        // SnapServe submission
        if (typeof SnapServe !== 'undefined') {
          SnapServe.submit({
            phone: payload.phone,
            name: payload.name,
            email: payload.email
          })
          .then(() => console.log("SnapServe lead sent!"))
          .catch(err => console.error("SnapServe error:", err.message));
        }

        mainSuccess.classList.add('active');
      } catch (err) {
        console.error('Main Enquiry submit error:', err);
        alert('Failed to submit enquiry. Please try again.');
      }
    });

    resetBtn.addEventListener('click', () => {
      mainForm.reset();
      mainSuccess.classList.remove('active');
    });
  }

  // Modal Form
  const modalForm = document.getElementById('modal-enquiry-form');
  const modalSuccess = document.getElementById('modal-success-screen');
  const modalTargetInput = document.getElementById('modal-target-value');
  const successTargetSpan = document.getElementById('modal-success-target');

  if (modalForm && modalSuccess) {
    // Modal Form submission to backend
    modalForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const payload = {
        name: document.getElementById('modal-name').value,
        email: document.getElementById('modal-email').value,
        phone: document.getElementById('modal-phone').value,
        mode: document.getElementById('modal-mode').value,
        notes: document.getElementById('modal-notes').value,
        target: modalTargetInput.value
      };
      try {
        const resp = await fetch('/api/enquiries', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        const data = await resp.json();
        console.log('Enquiry response:', data);

        // SnapServe submission
        if (typeof SnapServe !== 'undefined') {
          SnapServe.submit({
            phone: payload.phone,
            name: payload.name,
            email: payload.email
          })
          .then(() => console.log("SnapServe lead sent!"))
          .catch(err => console.error("SnapServe error:", err.message));
        }

        // Show success overlay
        successTargetSpan.innerText = payload.target || 'your chosen service';
        modalSuccess.classList.add('active');
      } catch (err) {
        console.error('Enquiry submit error:', err);
        alert('Failed to submit enquiry. Please try again.');
      }
    });
  }
  // Newsletter Form
  const newsForm = document.getElementById('newsletter-form');
  if (newsForm) {
    newsForm.addEventListener('submit', (e) => {
      e.preventDefault();
      const input = newsForm.querySelector('input');
      const email = input.value;
      
      // Feedback button transformation
      const btn = newsForm.querySelector('button');
      const origText = btn.innerText;
      btn.innerText = 'Joined!';
      btn.style.background = 'var(--accent-green)';
      btn.style.borderColor = 'var(--accent-green)';
      input.value = '';
      input.disabled = true;

      setTimeout(() => {
        btn.innerText = origText;
        btn.style.background = '';
        btn.style.borderColor = '';
        input.disabled = false;
      }, 4000);
    });
  }

  // Map interactive click
  const mapOverlay = document.querySelector('.map-overlay');
  if (mapOverlay) {
    mapOverlay.addEventListener('click', () => {
      mapOverlay.classList.add('active');
    });
  }
}

/* --------------------------------------------------------------------------
   9. Hero Live Coding Terminal Simulation
   -------------------------------------------------------------------------- */
function initTerminalTyping() {
  const terminalArea = document.getElementById('terminal-typing-area');
  if (!terminalArea) return;

  const lines = [
    'Initializing training environments...',
    'Loading AI repositories...',
    'Building workspace compilers...',
    '✓ Compiler linked: JavaScript/Python/Dart',
    '✓ Vector databases established',
    '✓ Solutions pipelines active',
    ' ',
    '🚀 SYSTEM NOMINAL: "Learn. Build. Innovate."'
  ];

  let currentLine = 0;
  let currentChar = 0;
  let typingSpeed = 30; // ms per char
  let lineDelay = 500; // ms delay after full line

  function typeChar() {
    if (currentLine >= lines.length) return; // Typing finished

    const text = lines[currentLine];

    if (currentChar < text.length) {
      terminalArea.innerHTML += text.charAt(currentChar);
      currentChar++;
      setTimeout(typeChar, typingSpeed);
    } else {
      terminalArea.innerHTML += '<br>';
      currentLine++;
      currentChar = 0;
      setTimeout(typeChar, lineDelay);
    }
  }

  // Start with delay
  setTimeout(typeChar, 1500);
}
