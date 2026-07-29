const Loader = {
    async loadPage(pageName) {
        const content = document.getElementById('content');
        if (!content) return;

        content.innerHTML = `<div class="loading-spinner"><div class="spinner"></div></div>`;

        try {
            const res = await fetch(`pages/${pageName}.html`);
            if (!res.ok) throw new Error(`HTTP ${res.status}`);

            const html = await res.text();
            
            // Extract and execute script tags manually since innerHTML won't run them
            const parser = new DOMParser();
            const doc = parser.parseFromString(html, 'text/html');
            const scripts = doc.querySelectorAll('script');
            
            content.innerHTML = html;

            scripts.forEach(script => {
                const newScript = document.createElement('script');
                if (script.src) {
                    newScript.src = script.src;
                } else {
                    newScript.textContent = script.textContent;
                }
                document.body.appendChild(newScript);
                newScript.remove(); // cleanup script element from DOM
            });

            // Re-initialize Lucide icons
            if (typeof lucide !== 'undefined' && lucide.createIcons) {
                lucide.createIcons();
            }

            // Refresh AOS
            if (typeof AOS !== 'undefined' && AOS.refresh) {
                AOS.refresh();
            }

            // Trigger page-specific init if it exists
            const initFn = window[`init${pageName.charAt(0).toUpperCase() + pageName.slice(1)}`];
            if (typeof initFn === 'function') {
                initFn();
            }

        } catch (err) {
            content.innerHTML = `
                <div class="flex flex-col items-center justify-center py-20 text-center">
                    <i data-lucide="alert-triangle" class="w-12 h-12 text-red-400 mb-4"></i>
                    <h3 class="text-lg font-bold text-gray-800 mb-2">Failed to load page</h3>
                    <p class="text-sm text-gray-500">${err.message}</p>
                </div>
            `;
            if (typeof lucide !== 'undefined') lucide.createIcons();
        }
    }
};
