// components/cards.js

function renderDestinationCard(dest, isSaved = false) {
    const img = dest.hero_image || dest.image || 'https://images.unsplash.com/photo-1506461883276-594a12b11cf3?w=600&q=80';
    const name = dest.name || 'Unknown';
    const state = dest.state || 'India';
    const rating = dest.rating ? parseFloat(dest.rating).toFixed(1) : '4.5';
    const cat = dest.category || 'Popular';
    const desc = dest.short_desc || dest.description || '';
    const id = dest.id || 1;

    return `
        <div class="card-zoom rounded-2xl overflow-hidden bg-white shadow-[0_4px_20px_rgba(0,0,0,0.04)] border border-slate-100 hover:shadow-xl transition-all duration-300 flex flex-col h-full" data-aos="fade-up">
            <div class="relative h-52 overflow-hidden shrink-0">
                <img src="${img}" alt="${name}" class="w-full h-full object-cover transition-transform duration-500 hover:scale-105" loading="lazy" onerror="this.src='https://images.unsplash.com/photo-1506461883276-594a12b11cf3?w=600&q=80'" />
                <div class="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent flex flex-col justify-end p-4">
                    <span class="inline-flex items-center gap-1 text-xs text-yellow-300 font-semibold mb-1">
                        <i data-lucide="star" class="w-3.5 h-3.5 fill-yellow-300"></i> ${rating}
                    </span>
                    <h3 class="text-lg font-bold text-white leading-snug">${name}</h3>
                </div>
                <div class="absolute top-3 right-3 flex gap-2">
                    <span class="px-2.5 py-1 bg-white/90 backdrop-blur-sm text-[10px] font-semibold text-slate-800 rounded-full shadow-sm">${cat}</span>
                    <button onclick="toggleFavorite(${id}, event)" class="w-8 h-8 rounded-full bg-white/90 backdrop-blur-sm flex items-center justify-center text-rose-500 hover:text-rose-600 transition-colors shadow-sm focus:outline-none">
                        <i data-lucide="heart" class="w-4 h-4 ${isSaved ? 'fill-rose-500' : ''}"></i>
                    </button>
                </div>
            </div>
            <div class="p-5 flex flex-col flex-grow justify-between">
                <div class="mb-4">
                    <span class="text-[10px] uppercase font-bold tracking-wider text-slate-400 block mb-1">Location</span>
                    <span class="text-sm font-semibold text-slate-800 flex items-center gap-1"><i data-lucide="map-pin" class="w-3.5 h-3.5 text-slate-400"></i> ${state}</span>
                    <p class="text-xs text-slate-500 line-clamp-2 mt-2 leading-relaxed">${desc}</p>
                </div>
                <div class="flex items-center justify-between border-t border-slate-50 pt-3">
                    <a href="destination-details.html?id=${id}" class="text-xs font-bold text-primary hover:text-blue-700 transition-colors flex items-center gap-1">Explore Destination <i data-lucide="arrow-right" class="w-3.5 h-3.5"></i></a>
                </div>
            </div>
        </div>
    `;
}

function renderHotelCard(hotel) {
    const img = hotel.image || 'https://images.unsplash.com/photo-1566073771259-6a8506099945?w=600&q=80';
    const name = hotel.hotel_name || hotel.name || 'Premium Hotel';
    const rating = hotel.rating ? parseFloat(hotel.rating).toFixed(1) : '4.5';
    const price = hotel.price_range || hotel.price || '₹5,000 - ₹8,000';
    const addr = hotel.address || 'India';
    const website = hotel.website || '#';

    return `
        <div class="rounded-2xl overflow-hidden bg-white shadow-[0_4px_20px_rgba(0,0,0,0.04)] border border-slate-100 p-4 flex flex-col sm:flex-row gap-4 hover:shadow-md transition-shadow">
            <div class="relative w-full sm:w-40 h-32 rounded-xl overflow-hidden shrink-0">
                <img src="${img}" alt="${name}" class="w-full h-full object-cover" onerror="this.src='https://images.unsplash.com/photo-1566073771259-6a8506099945?w=600&q=80'" />
                <div class="absolute top-2 right-2">
                    <span class="px-2 py-0.5 bg-black/60 backdrop-blur-sm text-[10px] font-bold text-yellow-400 rounded-full flex items-center gap-0.5">
                        ★ ${rating}
                    </span>
                </div>
            </div>
            <div class="flex flex-col justify-between flex-1 py-1">
                <div>
                    <h3 class="text-base font-bold text-slate-800 line-clamp-1 mb-1">${name}</h3>
                    <p class="text-xs text-slate-400 flex items-center gap-1 mb-2"><i data-lucide="map-pin" class="w-3 h-3"></i> ${addr}</p>
                    <p class="text-sm font-semibold text-emerald-600">${price}</p>
                </div>
                <div class="flex items-center justify-between border-t border-slate-50 pt-2 mt-2">
                    <span class="text-xs text-slate-400">Official Partner</span>
                    <a href="${website}" target="_blank" class="px-3.5 py-1.5 bg-primary/10 text-primary text-xs font-semibold rounded-lg hover:bg-primary hover:text-white transition-all flex items-center gap-1">
                        Visit Website <i data-lucide="external-link" class="w-3 h-3"></i>
                    </a>
                </div>
            </div>
        </div>
    `;
}

function renderRestaurantCard(rest) {
    const img = rest.image || 'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=600&q=80';
    const name = rest.restaurant_name || rest.name || 'Premium Dining';
    const cuisine = rest.cuisine || 'Multi-cuisine';
    const rating = rest.rating ? parseFloat(rest.rating).toFixed(1) : '4.5';
    const loc = rest.location || 'India';

    return `
        <div class="rounded-2xl overflow-hidden bg-white shadow-[0_4px_20px_rgba(0,0,0,0.04)] border border-slate-100 p-4 flex flex-col sm:flex-row gap-4 hover:shadow-md transition-shadow">
            <div class="relative w-full sm:w-40 h-32 rounded-xl overflow-hidden shrink-0">
                <img src="${img}" alt="${name}" class="w-full h-full object-cover" onerror="this.src='https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?w=600&q=80'" />
                <div class="absolute top-2 right-2">
                    <span class="px-2 py-0.5 bg-black/60 backdrop-blur-sm text-[10px] font-bold text-yellow-400 rounded-full flex items-center gap-0.5">
                        ★ ${rating}
                    </span>
                </div>
            </div>
            <div class="flex flex-col justify-between flex-1 py-1">
                <div>
                    <h3 class="text-base font-bold text-slate-800 line-clamp-1 mb-1">${name}</h3>
                    <p class="text-xs text-slate-400 flex items-center gap-1 mb-2"><i data-lucide="map-pin" class="w-3 h-3"></i> ${loc}</p>
                    <span class="px-2 py-1 bg-orange-50 text-orange-600 rounded text-[10px] font-semibold">${cuisine}</span>
                </div>
                <div class="flex items-center justify-between border-t border-slate-50 pt-2 mt-2">
                    <span class="text-xs text-slate-400 font-medium">Fine Dining</span>
                    <a href="javascript:void(0)" onclick="viewRestaurantDetails('${name}', '${cuisine}', '${loc}', '${rating}')" class="text-xs font-bold text-primary hover:underline">
                        View Details
                    </a>
                </div>
            </div>
        </div>
    `;
}
