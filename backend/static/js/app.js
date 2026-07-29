document.addEventListener('DOMContentLoaded', () => {
    AOS.init({ duration: 600, once: true });

    // Mobile sidebar toggles
    const mobMenu = document.getElementById('mob-menu');
    const mobSidebar = document.getElementById('mob-sidebar');
    const mobOverlay = document.getElementById('mob-overlay');
    const mobClose = document.getElementById('mob-close');

    const toggleMobile = () => {
        mobSidebar?.classList.toggle('-translate-x-full');
        mobOverlay?.classList.toggle('hidden');
    };

    mobMenu?.addEventListener('click', toggleMobile);
    mobClose?.addEventListener('click', toggleMobile);
    mobOverlay?.addEventListener('click', toggleMobile);

    // Notification button
    document.getElementById('notif-btn')?.addEventListener('click', () => {
        alert('You have no new notifications.');
    });

    // Hamburger menu
    document.getElementById('hamburger-menu-btn')?.addEventListener('click', () => {
        alert('Quick menu coming soon!');
    });

    // Theme toggle (visual only)
    const lightMode = document.getElementById('lightMode');
    const darkMode = document.getElementById('darkMode');
    lightMode?.addEventListener('click', () => { lightMode.classList.add('active'); darkMode?.classList.remove('active'); });
    darkMode?.addEventListener('click', () => { darkMode.classList.add('active'); lightMode?.classList.remove('active'); });

    // Init router
    Router.init();
});
