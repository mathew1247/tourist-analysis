// components/tables.js

function renderTable(headers, rows, options = {}) {
    let headerHtml = headers.map(h => `
        <th class="text-left px-6 py-3.5 text-xs font-semibold text-slate-400 uppercase tracking-wider">${h}</th>
    `).join('');
    
    if (options.actions) {
        headerHtml += `<th class="text-right px-6 py-3.5 text-xs font-semibold text-slate-400 uppercase tracking-wider">Actions</th>`;
    }

    return `
        <div class="bg-white rounded-2xl border border-slate-100 shadow-[0_4px_20px_rgba(0,0,0,0.02)] overflow-hidden">
            <div class="overflow-x-auto">
                <table class="w-full text-sm text-slate-700">
                    <thead class="bg-slate-50/50 border-b border-slate-100">
                        <tr>
                            ${headerHtml}
                        </tr>
                    </thead>
                    <tbody class="divide-y divide-slate-100">
                        ${rows.length === 0 ? `
                            <tr>
                                <td colspan="${headers.length + (options.actions ? 1 : 0)}" class="text-center py-12 text-slate-400 font-medium">
                                    No records found
                                </td>
                            </tr>
                        ` : rows.map(row => {
                            let cells = row.cells.map(cell => `
                                <td class="px-6 py-4 whitespace-nowrap">${cell}</td>
                            `).join('');
                            
                            if (options.actions) {
                                cells += `
                                    <td class="px-6 py-4 whitespace-nowrap text-right text-xs font-semibold">
                                        <div class="flex items-center justify-end gap-2">
                                            ${row.actions || ''}
                                        </div>
                                    </td>
                                `;
                            }
                            return `<tr class="hover:bg-slate-50/40 transition-colors">${cells}</tr>`;
                        }).join('')}
                    </tbody>
                </table>
            </div>
        </div>
    `;
}
