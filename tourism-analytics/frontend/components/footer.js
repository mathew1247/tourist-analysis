// components/footer.js
function renderFooter() {
    const footerHtml = `
    <footer class="bg-white border-t border-gray-200 mt-auto">
        <div class="max-w-7xl mx-auto py-6 px-4 sm:px-6 lg:px-8">
            <div class="md:flex md:items-center md:justify-between">
                <div class="flex justify-center md:justify-start mb-4 md:mb-0 space-x-6 md:order-2">
                    <a href="#" class="text-gray-400 hover:text-gray-500">
                        <span class="sr-only">About</span>
                        <span class="text-sm">About</span>
                    </a>
                    <a href="#" class="text-gray-400 hover:text-gray-500">
                        <span class="sr-only">Support</span>
                        <span class="text-sm">Support</span>
                    </a>
                </div>
                <div class="mt-8 md:mt-0 md:order-1">
                    <p class="text-center text-sm text-gray-400">
                        &copy; 2026 Tourism Analytics. All rights reserved.
                    </p>
                </div>
            </div>
        </div>
    </footer>
    `;

    document.getElementById('footer-container').innerHTML = footerHtml;
}
