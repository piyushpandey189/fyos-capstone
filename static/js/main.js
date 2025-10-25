

document.addEventListener('DOMContentLoaded', function() {
    
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

   
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };

    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in');
            }
        });
    }, observerOptions);

    document.querySelectorAll('.card').forEach(card => {
        observer.observe(card);
    });

    
    setTimeout(function() {
        const alerts = document.querySelectorAll('.alert');
        alerts.forEach(alert => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        });
    }, 5000);
});


function showLoading(element) {
    element.innerHTML = '<div class="loading"></div>';
}

function hideLoading(element, originalContent) {
    element.innerHTML = originalContent;
}

function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `alert alert-${type} alert-dismissible fade show position-fixed`;
    notification.style.cssText = 'top: 20px; right: 20px; z-index: 9999; min-width: 300px;';
   
    const linkified = message
        .replace(/\[(red|blue|green|black|white|gray|brown)\]/gi, (m, c) => `<a href="/recommendations?highlight=${c.toLowerCase()}" class="alert-link">${c}</a>`)
        .replace(/\[deals\]/gi, '<a href="https://www.myntra.com/deals" target="_blank" class="alert-link">best deals</a>');
    notification.innerHTML = `
        ${linkified}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(notification);
    
    
    setTimeout(() => {
        if (notification.parentNode) {
            notification.parentNode.removeChild(notification);
        }
    }, 5000);
}


function validateForm(formId) {
    const form = document.getElementById(formId);
    if (!form) return false;
    
    const requiredFields = form.querySelectorAll('[required]');
    let isValid = true;
    
    requiredFields.forEach(field => {
        if (!field.value.trim()) {
            field.classList.add('is-invalid');
            isValid = false;
        } else {
            field.classList.remove('is-invalid');
        }
    });
    
    return isValid;
}


function lazyLoadImages() {
    const images = document.querySelectorAll('img[data-src]');
    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.classList.remove('lazy');
                imageObserver.unobserve(img);
            }
        });
    });

    images.forEach(img => imageObserver.observe(img));
}


function searchOutfits(query) {
    const cards = document.querySelectorAll('.card');
    const searchTerm = query.toLowerCase();
    
    cards.forEach(card => {
        const title = card.querySelector('.card-title');
        const description = card.querySelector('.card-text');
        
        if (title && description) {
            const titleText = title.textContent.toLowerCase();
            const descText = description.textContent.toLowerCase();
            
            if (titleText.includes(searchTerm) || descText.includes(searchTerm)) {
                card.style.display = 'block';
                card.classList.add('fade-in');
            } else {
                card.style.display = 'none';
            }
        }
    });
}


function filterByPrice(priceRange) {
    const cards = document.querySelectorAll('.card');
    
    cards.forEach(card => {
        const badge = card.querySelector('.badge');
        if (badge) {
            const price = badge.textContent;
            let show = false;
            
           
            const extractInrRange = (inrRange) => {
                try {
                    const nums = inrRange.replaceAll(',', '').match(/₹(\d+)(?:-₹(\d+))?/);
                    if (!nums) return null;
                    const low = parseInt(nums[1], 10);
                    const high = nums[2] ? parseInt(nums[2], 10) : low;
                    return { low, high };
                } catch (_) { return null; }
            };
            const range = extractInrRange(price);
            if (!range) { show = true; } else {
               
                switch(priceRange) {
                    case 'under-50':
                        show = range.high <= 4500; 
                        break;
                    case '50-100':
                        show = range.low >= 4000 && range.high <= 9000;
                        break;
                    case '100-200':
                        show = range.low >= 8000 && range.high <= 18000;
                        break;
                    case '200+':
                        show = range.low >= 16000;
                        break;
                    default:
                        show = true;
                }
            }
            
            card.style.display = show ? 'block' : 'none';
            if (show) card.classList.add('fade-in');
        }
    });
}


function filterByStyle(style) {
    const cards = document.querySelectorAll('.card');
    
    cards.forEach(card => {
        const title = card.querySelector('.card-title');
        if (title) {
            const titleText = title.textContent.toLowerCase();
            let show = false;
            
            switch(style) {
                case 'casual':
                    show = titleText.includes('casual') || titleText.includes('weekend');
                    break;
                case 'formal':
                    show = titleText.includes('business') || titleText.includes('professional');
                    break;
                case 'party':
                    show = titleText.includes('night') || titleText.includes('party');
                    break;
                default:
                    show = true;
            }
            
            card.style.display = show ? 'block' : 'none';
            if (show) card.classList.add('fade-in');
        }
    });
}


function saveOutfit(outfitName) {
    let favorites = JSON.parse(localStorage.getItem('favoriteOutfits') || '[]');
    
    if (!favorites.includes(outfitName)) {
        favorites.push(outfitName);
        localStorage.setItem('favoriteOutfits', JSON.stringify(favorites));
        showNotification(`"${outfitName}" added to favorites!`, 'success');
    } else {
        showNotification(`"${outfitName}" is already in your favorites!`, 'info');
    }
}


function getFavoriteOutfits() {
    return JSON.parse(localStorage.getItem('favoriteOutfits') || '[]');
}


function removeFromFavorites(outfitName) {
    let favorites = JSON.parse(localStorage.getItem('favoriteOutfits') || '[]');
    favorites = favorites.filter(name => name !== outfitName);
    localStorage.setItem('favoriteOutfits', JSON.stringify(favorites));
    showNotification(`"${outfitName}" removed from favorites!`, 'info');
}


function shareOutfit(outfitName, outfitImage) {
    if (navigator.share) {
        navigator.share({
            title: `Check out this outfit: ${outfitName}`,
            text: `I found this great outfit on Find Your Own Style!`,
            url: window.location.href
        });
    } else {
       
        const shareText = `Check out this outfit: ${outfitName} - ${window.location.href}`;
        navigator.clipboard.writeText(shareText).then(() => {
            showNotification('Outfit link copied to clipboard!', 'success');
        });
    }
}


function toggleTheme() {
    const body = document.body;
    const currentTheme = body.getAttribute('data-theme');
    
    if (currentTheme === 'dark') {
        body.setAttribute('data-theme', 'light');
        localStorage.setItem('theme', 'light');
    } else {
        body.setAttribute('data-theme', 'dark');
        localStorage.setItem('theme', 'dark');
    }
}


function loadTheme() {
    const savedTheme = localStorage.getItem('theme') || 'light';
    document.body.setAttribute('data-theme', savedTheme);
}


document.addEventListener('DOMContentLoaded', loadTheme);


function generateAIOutfits(style, count = 3) {
    const styles = ['casual', 'formal', 'party', 'sporty'];
    const selectedStyle = style || styles[Math.floor(Math.random() * styles.length)];
    
    return fetch('/generate_outfit', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ style: selectedStyle })
    })
    .then(response => response.json())
    .then(data => {
        if (data.outfit) {
            return data.outfit;
        }
        throw new Error('Failed to generate outfit');
    });
}


function compareOutfits(outfit1, outfit2) {
    const comparison = {
        price: {
            outfit1: outfit1.price_range,
            outfit2: outfit2.price_range,
            winner: outfit1.price_range < outfit2.price_range ? 'outfit1' : 'outfit2'
        },
        style: {
            outfit1: outfit1.tags || [],
            outfit2: outfit2.tags || [],
            similarity: calculateSimilarity(outfit1.tags || [], outfit2.tags || [])
        },
        confidence: {
            outfit1: outfit1.ai_confidence || 0,
            outfit2: outfit2.ai_confidence || 0,
            winner: (outfit1.ai_confidence || 0) > (outfit2.ai_confidence || 0) ? 'outfit1' : 'outfit2'
        }
    };
    
    return comparison;
}


function calculateSimilarity(arr1, arr2) {
    const set1 = new Set(arr1);
    const set2 = new Set(arr2);
    const intersection = new Set([...set1].filter(x => set2.has(x)));
    const union = new Set([...set1, ...set2]);
    return intersection.size / union.size;
}


function getStyleAnalytics() {
    const favorites = getFavoriteOutfits();
    const analytics = {
        totalOutfits: favorites.length,
        mostCommonStyle: getMostCommonStyle(favorites),
        averagePrice: getAveragePrice(favorites),
        colorPreferences: getColorPreferences(favorites),
        occasionBreakdown: getOccasionBreakdown(favorites)
    };
    
    return analytics;
}

function getMostCommonStyle(favorites) {
    const styleCount = {};
    favorites.forEach(outfit => {
        const style = outfit.style || 'casual';
        styleCount[style] = (styleCount[style] || 0) + 1;
    });
    
    return Object.keys(styleCount).reduce((a, b) => 
        styleCount[a] > styleCount[b] ? a : b, 'casual');
}

function getAveragePrice(favorites) {
    if (favorites.length === 0) return 0;
    
    const prices = favorites.map(outfit => {
        const priceStr = outfit.price_range || '₹0';
        const price = parseFloat(priceStr.replace(/[₹,]/g, ''));
        return isNaN(price) ? 0 : price;
    });
    
    return prices.reduce((a, b) => a + b, 0) / prices.length;
}

function getColorPreferences(favorites) {
    const colorCount = {};
    favorites.forEach(outfit => {
        const colors = outfit.tags || [];
        colors.forEach(tag => {
            if (['red', 'blue', 'green', 'black', 'white', 'gray', 'brown'].includes(tag.toLowerCase())) {
                colorCount[tag] = (colorCount[tag] || 0) + 1;
            }
        });
    });
    
    return colorCount;
}

function getOccasionBreakdown(favorites) {
    const occasionCount = {};
    favorites.forEach(outfit => {
        const occasion = outfit.occasion || 'casual';
        occasionCount[occasion] = (occasionCount[occasion] || 0) + 1;
    });
    
    return occasionCount;
}


function aiSearch(query) {
    return fetch('/ai_search', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ query: query })
    })
    .then(response => response.json())
    .then(data => {
        if (data.results) {
            return data.results;
        }
        return [];
    })
    .catch(error => {
        console.error('AI search error:', error);
        return [];
    });
}


window.FindYourStyle = {
    showNotification,
    validateForm,
    searchOutfits,
    filterByPrice,
    filterByStyle,
    saveOutfit,
    getFavoriteOutfits,
    removeFromFavorites,
    shareOutfit,
    toggleTheme,
    generateAIOutfits,
    compareOutfits,
    getStyleAnalytics,
    aiSearch
};
