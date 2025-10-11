/**
 * Taihill Venture - Navigation and UI Scripts
 * Handles sticky navigation, scroll highlighting, and responsive menu
 */

document.addEventListener('DOMContentLoaded', () => {
    initStickyNavigation();
    initScrollHighlight();
    initMobileMenuCollapse();
});

/**
 * Initialize sticky navigation on scroll
 */
function initStickyNavigation() {
    const mainMenu = document.querySelector('.main-menu-container');
    const homeSection = document.querySelector('#home');
    
    if (!mainMenu || !homeSection) return;

    const handleScroll = () => {
        const shouldStick = window.scrollY > homeSection.offsetHeight;
        mainMenu.classList.toggle('sticky-top', shouldStick);
    };

    window.addEventListener('scroll', handleScroll, { passive: true });
}

/**
 * Highlight active navigation link based on scroll position
 */
function initScrollHighlight() {
    const sections = document.querySelectorAll('section');
    const navLinks = document.querySelectorAll('.navbar-nav .nav-link');
    
    if (!sections.length || !navLinks.length) return;

    const setActiveNav = () => {
        let currentIndex = sections.length;
        const scrollOffset = window.scrollY + 100;

        // Find the current section
        while (--currentIndex && scrollOffset < sections[currentIndex].offsetTop) {}

        // Update active state
        navLinks.forEach(link => link.classList.remove('active'));
        navLinks[currentIndex]?.classList.add('active');
    };

    // Initial check
    setActiveNav();
    
    // Listen to scroll events
    window.addEventListener('scroll', setActiveNav, { passive: true });
}

/**
 * Collapse mobile menu when a link is clicked
 */
function initMobileMenuCollapse() {
    const navLinks = document.querySelectorAll('.navbar-nav .nav-link');
    const navbarCollapse = document.querySelector('.navbar-collapse');
    
    if (!navbarCollapse) return;

    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            if (navbarCollapse.classList.contains('show')) {
                const bsCollapse = bootstrap.Collapse.getInstance(navbarCollapse);
                if (bsCollapse) {
                    bsCollapse.hide();
                } else {
                    new bootstrap.Collapse(navbarCollapse).hide();
                }
            }
        });
    });
}