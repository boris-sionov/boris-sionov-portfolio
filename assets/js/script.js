//===================================== DARK THEME =========================

document.addEventListener("DOMContentLoaded", function () {
    // Theme Logic
    const themeButton = document.getElementById("theme-button");
    const themeSound = document.getElementById("theme-sound");
    const darkTheme = "dark-theme";
    const iconTheme = "uil-sun";

    // Retrieve stored theme settings
    const selectedTheme = localStorage.getItem("selected-theme");
    const selectedIcon = localStorage.getItem("selected-icon");

    const getCurrentTheme = () => (document.body.classList.contains(darkTheme) ? "dark" : "light");
    const getCurrentIcon = () => (themeButton.classList.contains(iconTheme) ? "uil-moon" : "uil-sun");

    // Apply stored theme or set default to dark mode
    if (selectedTheme) {
        document.body.classList.toggle(darkTheme, selectedTheme === "dark");
        themeButton.classList.toggle(iconTheme, selectedIcon === "uil-moon");
    } else {
        document.body.classList.add(darkTheme);
        themeButton.classList.add(iconTheme);
        localStorage.setItem("selected-theme", "dark");
        localStorage.setItem("selected-icon", "uil-moon");
    }

    // Toggle theme on button click
    if (themeButton) {
        themeButton.addEventListener("click", () => {
            document.body.classList.toggle(darkTheme);
            themeButton.classList.toggle(iconTheme);

            // Play the toggle sound
            if (themeSound) {
                themeSound.currentTime = 0;
                themeSound.play().catch(err => console.error("Audio playback failed:", err));
            }

            localStorage.setItem("selected-theme", getCurrentTheme());
            localStorage.setItem("selected-icon", getCurrentIcon());
        });
    }

    //===================================== Open bottom menu =========================
    const navMenu = document.getElementById("nav-menu");
    const navToggle = document.getElementById("nav-toggle");
    const navClose = document.getElementById("nav-close");
    const navLinks = document.querySelectorAll(".nav__link");

    if (navToggle) {
        navToggle.addEventListener("click", () => {
            navMenu.classList.add("show-menu");
        });
    }

    if (navClose) {
        navClose.addEventListener("click", () => {
            navMenu.classList.remove("show-menu");
        });
    }

    navLinks.forEach(link => link.addEventListener("click", () => {
        navMenu.classList.remove("show-menu");
    }));

    document.addEventListener("click", (event) => {
        if (navMenu && navMenu.classList.contains("show-menu") && !navMenu.contains(event.target) && !navToggle.contains(event.target)) {
            navMenu.classList.remove("show-menu");
        }
    });

    //===================================== Typewriter Effect =========================
    const typewriterElement = document.getElementById("typewriter");
    if (typewriterElement) {
        new Typewriter("#typewriter", {
            strings: [
                "Boris Sionov",
                "Senior QA Engineer",
                "AI Automation Specialist",
                "CTV & OTT Expert",
                "E2E Testing Strategist",
                "System Integration Engineer"
            ],
            autoStart: true,
            loop: true,
            cursor: "|"
        });
    }

    //===================================== Portfolio Swiper =========================
    if (document.querySelector(".blog-slider")) {
        new Swiper(".blog-slider", {
            spaceBetween: 30,
            effect: 'fade',
            loop: true,
            mousewheel: {
                invert: false,
            },
            navigation: {
                nextEl: ".swiper-button-next",
                prevEl: ".swiper-button-prev",
            },
            pagination: {
                el: ".blog-slider__pagination",
                clickable: true,
            },
            keyboard: true,
        });
    }
});


//===================================== SCROLL UP =========================
function scrollUp() {
    const scrollup = document.getElementById('scroll-up');
    // When the scroll is higher than 560 viewport height, add the show-scroll class to the a tag with the scroll-top class
    if (scrollup) {
        if (window.scrollY >= 560) {
            scrollup.classList.add('show-scroll');
        } else {
            scrollup.classList.remove('show-scroll');
        }
    }
}
window.addEventListener('scroll', scrollUp);

//===================================== SCROLL SECTION ACTIVE HIGHLIGHT =========================

const sections = document.querySelectorAll('section[id]');

function scrollActive() {
    const scrollY = window.scrollY;

    sections.forEach(current => {
        const sectionHeight = current.offsetHeight;
        const sectionTop = current.offsetTop - 50;
        const sectionId = current.getAttribute('id');

        const navLink = document.querySelector('.nav__menu a[href*=' + sectionId + ']');
        if (navLink) {
            if (scrollY > sectionTop && scrollY <= sectionTop + sectionHeight) {
                navLink.classList.add('active-link');
            } else {
                navLink.classList.remove('active-link');
            }
        }
    });
}
window.addEventListener('scroll', scrollActive);



