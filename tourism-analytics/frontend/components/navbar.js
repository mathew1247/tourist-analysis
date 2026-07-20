// components/navbar.js
function renderNavbar(pageTitle = 'Dashboard') {
    const navbarHtml = `
    <header class="h-16 bg-white border-b border-gray-100 flex items-center justify-between px-4 lg:px-8 sticky top-0 z-30">
        <div class="flex items-center gap-4">
            <button id="open-sidebar" class="p-2 text-gray-500 rounded-lg hover:bg-gray-100 lg:hidden">
                <i data-lucide="menu" class="w-5 h-5"></i>
            </button>
            <h1 class="text-xl font-semibold text-gray-800 hidden sm:block">${pageTitle}</h1>
        </div>
        
        <div class="flex items-center gap-4">
            <!-- Search -->
            <div class="hidden md:flex relative group">
                <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
                    <i data-lucide="search" class="w-4 h-4 text-gray-400 group-hover:text-primary transition-colors"></i>
                </div>
                <input type="text" class="block w-64 pl-10 pr-3 py-2 border border-gray-200 rounded-full text-sm placeholder-gray-400 focus:outline-none focus:border-primary focus:ring-1 focus:ring-primary transition-all bg-gray-50 hover:bg-white" placeholder="Search...">
            </div>

            <!-- Notifications -->
            <button class="relative p-2 text-gray-500 hover:text-primary hover:bg-blue-50 rounded-full transition-colors">
                <i data-lucide="bell" class="w-5 h-5"></i>
                <span class="absolute top-1 right-1 w-2 h-2 bg-red-500 rounded-full border-2 border-white"></span>
            </button>
            
            <!-- Profile Dropdown -->
            <div class="relative ml-2">
                <button class="flex items-center gap-2 p-1 border border-gray-200 rounded-full hover:shadow-md transition-all">
                    <img src="https://ui-avatars.com/api/?name=Admin+User&background=2563eb&color=fff" alt="User" class="w-8 h-8 rounded-full">
                </button>
            </div>
        </div>
    </header>
    `;

    document.getElementById('navbar-container').innerHTML = navbarHtml;

    setTimeout(() => {
        // Mock notification logic
        const notifBtn = document.querySelector('button i[data-lucide="bell"]')?.closest('button');
        if (notifBtn) {
            notifBtn.addEventListener('click', () => alert('You have no new notifications.'));
        }
        
        // Mock profile dropdown logic
        const profileBtn = document.querySelector('img[alt="User"]')?.closest('button');
        if (profileBtn) {
            profileBtn.addEventListener('click', () => alert('Profile menu coming soon!'));
        }
    }, 100);
}
