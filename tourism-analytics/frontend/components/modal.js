// components/modal.js

function createModal(id, title, contentHtml, footerHtml = '') {
    // Remove if already exists
    const existing = document.getElementById(id);
    if (existing) existing.remove();

    const modalHtml = `
    <div id="${id}" class="fixed inset-0 z-50 hidden items-center justify-center p-4">
        <div class="absolute inset-0 bg-slate-900/40 backdrop-blur-sm" onclick="closeModal('${id}')"></div>
        <div class="relative bg-white rounded-2xl w-full max-w-lg overflow-hidden shadow-2xl flex flex-col max-h-[90vh]">
            <div class="px-6 py-4 border-b border-slate-100 flex items-center justify-between shrink-0">
                <h3 class="text-base font-bold text-slate-900">${title}</h3>
                <button onclick="closeModal('${id}')" class="p-1.5 rounded-lg hover:bg-slate-100 text-slate-400 transition-colors">
                    <i data-lucide="x" class="w-4 h-4"></i>
                </button>
            </div>
            <div class="p-6 overflow-y-auto space-y-4">
                ${contentHtml}
            </div>
            ${footerHtml ? `
                <div class="px-6 py-4 bg-slate-50 border-t border-slate-100 flex justify-end gap-3 shrink-0">
                    ${footerHtml}
                </div>
            ` : ''}
        </div>
    </div>
    `;

    document.body.insertAdjacentHTML('beforeend', modalHtml);
    lucide.createIcons();
}

function showModal(id) {
    const el = document.getElementById(id);
    if (el) {
        el.classList.remove('hidden');
        el.classList.add('flex');
    }
}

function closeModal(id) {
    const el = document.getElementById(id);
    if (el) {
        el.classList.add('hidden');
        el.classList.remove('flex');
    }
}
