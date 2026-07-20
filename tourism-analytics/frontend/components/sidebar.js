// components/sidebar.js
function renderSidebar(activePage = 'dashboard', role = 'admin') {
    const isTourist = role === 'tourist';
    const linkBase = isTourist ? '' : '';

    const menuItems = isTourist ? `
            <p class="px-3 text-xs font-semibold text-gray-400 uppercase tracking-wider mb-2">Explore</p>

            <a href="home.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'home' ? 'active' : ''}">
                <i data-lucide="home" class="w-5 h-5 mr-3 ${activePage === 'home' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">Home</span>
            </a>

            <a href="search.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'search' ? 'active' : ''}">
                <i data-lucide="search" class="w-5 h-5 mr-3 ${activePage === 'search' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">Search</span>
            </a>

            <a href="favorites.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'favorites' ? 'active' : ''}">
                <i data-lucide="heart" class="w-5 h-5 mr-3 ${activePage === 'favorites' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">Favorites</span>
            </a>

            <a href="trips.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'trips' ? 'active' : ''}">
                <i data-lucide="map" class="w-5 h-5 mr-3 ${activePage === 'trips' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">My Trips</span>
            </a>

            <p class="px-3 text-xs font-semibold text-gray-400 uppercase tracking-wider mt-6 mb-2">Account</p>

            <a href="profile.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'profile' ? 'active' : ''}">
                <i data-lucide="user" class="w-5 h-5 mr-3 ${activePage === 'profile' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">Profile</span>
            </a>

            <a href="settings.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'settings' ? 'active' : ''}">
                <i data-lucide="settings" class="w-5 h-5 mr-3 ${activePage === 'settings' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">Settings</span>
            </a>
    ` : `
            <p class="px-3 text-xs font-semibold text-gray-400 uppercase tracking-wider mb-2">Main</p>

            <a href="dashboard.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'dashboard' ? 'active' : ''}">
                <i data-lucide="home" class="w-5 h-5 mr-3 ${activePage === 'dashboard' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">Dashboard</span>
            </a>

            <p class="px-3 text-xs font-semibold text-gray-400 uppercase tracking-wider mt-4 mb-2">Data</p>

            <a href="records.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'records' ? 'active' : ''}">
                <i data-lucide="database" class="w-5 h-5 mr-3 ${activePage === 'records' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">Records</span>
            </a>

            <a href="analytics.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'analytics' ? 'active' : ''}">
                <i data-lucide="bar-chart-2" class="w-5 h-5 mr-3 ${activePage === 'analytics' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">Analytics</span>
            </a>

            <a href="prediction.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'prediction' ? 'active' : ''}">
                <i data-lucide="trending-up" class="w-5 h-5 mr-3 ${activePage === 'prediction' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">Prediction</span>
            </a>

            <a href="reports.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'reports' ? 'active' : ''}">
                <i data-lucide="file-text" class="w-5 h-5 mr-3 ${activePage === 'reports' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">Reports</span>
            </a>

            <p class="px-3 text-xs font-semibold text-gray-400 uppercase tracking-wider mt-4 mb-2">Account</p>

            <a href="profile.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'profile' ? 'active' : ''}">
                <i data-lucide="user" class="w-5 h-5 mr-3 ${activePage === 'profile' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">Profile</span>
            </a>

            <a href="settings.html" class="sidebar-link flex items-center px-3 py-2.5 text-gray-700 rounded-lg hover:bg-gray-50 transition-colors ${activePage === 'settings' ? 'active' : ''}">
                <i data-lucide="settings" class="w-5 h-5 mr-3 ${activePage === 'settings' ? 'text-primary' : 'text-gray-400'}"></i>
                <span class="font-medium">Settings</span>
            </a>
    `;

    const sidebarHtml = `
    <!-- Mobile Sidebar overlay -->
    <div id="mobile-overlay" class="fixed inset-0 bg-gray-900 bg-opacity-50 z-40 hidden lg:hidden transition-opacity"></div>

    <!-- Sidebar -->
    <aside id="sidebar" class="fixed top-0 left-0 z-50 h-screen w-64 bg-white border-r border-gray-200 transform -translate-x-full lg:translate-x-0 transition-transform duration-300 ease-in-out flex flex-col">
        <!-- Logo -->
        <div class="h-16 flex items-center px-6 border-b border-gray-100">
            <div class="flex items-center gap-2 text-primary">
                <i data-lucide="compass" class="w-7 h-7"></i>
                <span class="text-xl font-bold text-gray-900">TourInsight</span>
            </div>
            <!-- Close button mobile -->
            <button id="close-sidebar" class="ml-auto lg:hidden text-gray-500 hover:text-gray-700">
                <i data-lucide="x" class="w-5 h-5"></i>
            </button>
        </div>

        <!-- Navigation Menu -->
        <div class="flex-1 overflow-y-auto py-4 px-3 space-y-1">
            ${menuItems}
        </div>

        <!-- User Footer in Sidebar -->
        <div class="border-t border-gray-100 p-4">
            <a href="../index.html" class="flex items-center w-full px-3 py-2 text-red-600 rounded-lg hover:bg-red-50 transition-colors">
                <i data-lucide="log-out" class="w-5 h-5 mr-3"></i>
                <span class="font-medium">Logout</span>
            </a>
        </div>
    </aside>
    `;

    document.getElementById('sidebar-container').innerHTML = sidebarHtml;

    // Mobile Sidebar Toggle Logic
    setTimeout(() => {
        const sidebar = document.getElementById('sidebar');
        const overlay = document.getElementById('mobile-overlay');
        const openBtn = document.getElementById('open-sidebar');
        const closeBtn = document.getElementById('close-sidebar');

        function toggleSidebar() {
            sidebar.classList.toggle('-translate-x-full');
            overlay.classList.toggle('hidden');
        }

        if(openBtn) openBtn.addEventListener('click', toggleSidebar);
        if(closeBtn) closeBtn.addEventListener('click', toggleSidebar);
        if(overlay) overlay.addEventListener('click', toggleSidebar);
    }, 100);
}
