// Wait for the DOM to be fully loaded before running script
document.addEventListener("DOMContentLoaded", function() {

    // --- Hamburger Menu Logic ---
    const hamburgerMenu = document.getElementById('hamburger-menu');
    const navMenu = document.getElementById('nav-menu');

    // Check if both elements exist before adding event listener
    if (hamburgerMenu && navMenu) {
        hamburgerMenu.addEventListener('click', () => {
            // Toggle the 'active' class on the nav-menu
            navMenu.classList.toggle('active');
        });
    } else {
        console.warn("Hamburger menu or nav menu element not found.");
    }

    // Optional: Close menu when a link is clicked
    const navLinks = document.querySelectorAll('.nav-link');
    navLinks.forEach(link => {
        link.addEventListener('click', () => {
            if (navMenu.classList.contains('active')) {
                navMenu.classList.remove('active');
            }
        });
    });

    
    // --- Theme Toggle Logic ---
    const themeToggle = document.getElementById('theme-toggle');
    const body = document.body;

    // Function to apply the saved theme on load
    function applySavedTheme() {
        const savedTheme = localStorage.getItem('theme');
        if (savedTheme === 'dark') {
            body.classList.add('dark-mode');
        } else {
            // By default, it's light mode (no class)
            body.classList.remove('dark-mode');
        }
    }

    // Apply theme as soon as the DOM is loaded
    applySavedTheme();

    // Add click event for the toggle button
    if (themeToggle) {
        themeToggle.addEventListener('click', () => {
            // Toggle the .dark-mode class on the body
            body.classList.toggle('dark-mode');
            
            // Save the user's preference to localStorage
            if (body.classList.contains('dark-mode')) {
                localStorage.setItem('theme', 'dark');
            } else {
                localStorage.setItem('theme', 'light');
            }
        });
    } else {
        console.warn("Theme toggle button not found.");
    }

});