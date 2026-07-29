const Router = {
    currentPage: 'dashboard',
    pageTitles: {
        dashboard: 'Dashboard',
        records: 'Records',
        analytics: 'Analytics',
        prediction: 'Prediction',
        reports: 'Reports',
        profile: 'Profile',
        settings: 'Settings'
    },

    init() {
        this.handleNavigation();
        window.addEventListener('hashchange', () => this.handleNavigation());

        // Intercept clicks on sidebar/nav links
        document.querySelectorAll('[data-page]').forEach(link => {
            link.addEventListener('click', (e) => {
                const page = link.dataset.page;
                if (page) {
                    this.navigate(page);
                }
            });
        });

        // Also intercept direct <a> href="#..." clicks
        document.addEventListener('click', (e) => {
            const a = e.target.closest('a[href^="#"]');
            if (a && a.dataset.page) {
                e.preventDefault();
                this.navigate(a.dataset.page);
            }
        });
    },

    handleNavigation() {
        const hash = window.location.hash.replace('#', '') || 'dashboard';
        const page = this.pageTitles[hash] ? hash : 'dashboard';
        this.navigate(page, false);
    },

    async navigate(page, updateHash = true) {
        if (page === this.currentPage) return;

        this.currentPage = page;

        // Update hash
        if (updateHash) {
            window.location.hash = page;
        }

        // Update page title
        const titleEl = document.getElementById('pageTitle');
        if (titleEl) {
            titleEl.textContent = `/ ${this.pageTitles[page] || page}`;
        }

        // Update active nav links
        document.querySelectorAll('.nav-link, [data-page]').forEach(el => {
            el.classList.toggle('active', el.dataset.page === page);
        });

        document.title = `${this.pageTitles[page] || page} - Tourism Analytics`;

        // Close mobile sidebar
        const mobSidebar = document.getElementById('mob-sidebar');
        const mobOverlay = document.getElementById('mob-overlay');
        if (mobSidebar && mobOverlay) {
            mobSidebar.classList.add('-translate-x-full');
            mobOverlay.classList.add('hidden');
        }

        // Load page content
        await Loader.loadPage(page);
    }
};
