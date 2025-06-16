async function getAddonInfo(addon) {
    try {
        const response= await fetch('/addon', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ addon: addon })
        });

        return await response.json();
    } catch (error) {
        console.error('Error fetching addon info:', error);
    }
}

async function getAllAddons() {
    try {
        const response = await fetch('/addon', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ addon: 'ALL' })
        })
    }

async function getPerkInfo(perk) {
    try {
        const response = await fetch('/perk', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ perk: perk })
        });

        return await response.json();
    } catch (error) {
        console.error('Error fetching perk:', error);
    }
}

// JSON
async function getCharacterInfo(character) {
    try {
        const response = await fetch('/character', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ character: character })
        });

        return await response.json();
    } catch (error) {
        console.error('Error fetching character:', error);
    }
}

// JSON
async function getItemInfo(item) {
    try {
        const response = await fetch('/item', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ item: item })
        });

        return await response.json();
    } catch (e) {
        console.error('Error fetching item:', e);
    }
}

function testDataFunctionality() {
    getAddonInfo('Prayer Rope').then(data => {
        console.log(data);
    });
    getPerkInfo('Boon: Exponential').then(data => {
        console.log(data);
    });
    getCharacterInfo('David King').then(data => {
        console.log(data);
    });
    getItemInfo('Anniversary Flashlight').then(data => {
        console.log(data);
    })
}

/* update the image whenever */
async function onLoadoutSelect(selected) {
    try {
        const associationElement = document.getElementById('loadout-association');
        associationElement.innerHTML = '';
        associationElement.classList.remove('hidden');

        const descriptionElement = document.getElementById('loadout-description');
        descriptionElement.innerHTML = '';
        descriptionElement.classList.remove('hidden');

        const loadoutImageElement = document.getElementById('loadout-img');
        loadoutImageElement.src = '/static/img/empty.png';
        loadoutImageElement.classList.remove('hidden');

        const nameElement = document.getElementById('loadout-name');
        nameElement.innerHTML = '';
        nameElement.classList.remove('hidden');

        // The first class is always the type
        const selectedType = selected.classList[0];
        

        switch (selectedType) {
            case 'perk': {
                let perkName = selected.getAttribute('data-perk-name');
                
                // if there's nothing, cancel for now
                // TODO: create a menu that lets the user select a perk
                if (!perkName) {
                    return;
                }

                let perkInfo = await getPerkInfo(perkName);
                let perkAlignment = perkInfo.alignment;
                let perkCharacter = perkInfo ? perkInfo.associated_char : '';
                let perkDescription = perkInfo ? perkInfo.description : '';
                let perkStatusEffects = perkInfo ? perkInfo.status_effects : '';
                let perkIcon = perkInfo ? perkInfo.icon : '';

                let perkString = `<h4>${perkCharacter} Perk</h4>`;
                let perkDescriptionString = `<p>${perkDescription}</p>`;

                associationElement.innerHTML = perkString;
                descriptionElement.innerHTML = perkDescriptionString;

                if (perkIcon) {
                    loadoutImageElement.src = perkIcon;
                } else {
                    loadoutImageElement.src = '/static/img/empty.png';
                    console.error('No icon found for ', perkName);
                }
                loadoutImageElement.alt = perkName;
                loadoutImageElement.classList.add('perk','very-rare');

                nameElement.innerHTML = perkName;

                selected.src = perkIcon;
                selected.alt = perkName;
                break;
            }
            case 'item': {
                let itemInfo = getItemInfo(selected.innerText);

                let itemName = itemInfo.name;
                let itemType = itemInfo.type;
                let itemDescription = itemInfo.description;
                let itemRarity = itemInfo.rarity;
                let itemIcon = itemInfo.icon;
                

                break;
            }
            case 'addon': {
                let addonInfo = getAddonInfo(selected.innerText);

                let addonName = addonInfo.name;
                let addonRarity = addonInfo.rarity;
                let addonItem = addonInfo.item;
                let addonDescription = addonInfo.description;
                let addonIcon = addonInfo.icon;

                let addonString = `<h4>${addonRarity} ${addonItem} Addon</h4>`;
                let addonDescriptionElement = `<p>${addonDescription}</p>`;
                let addonIconElement = `<img src="${addonIcon}" alt="${addonName}">`;
                
                descriptionElement.innerHTML = addonString + addonDescriptionElement + addonIconElement;
                
                selected.setAttribute('src', addonIcon);
                selected.setAttribute('alt', addonName);
                
                break;
            }
            default:
                throw Error('Unknown selection.');
        }
    } catch (e) {
        console.error('Error getting item:', e);
    }
}

function initializeLoadoutSection() {
    const addons = document.getElementsByClassName('addon');
    const perks = document.getElementsByClassName('perk');
    const items = document.getElementsByClassName('item');
    const offering = document.getElementsByClassName('offering');

    // Add event listeners to all items, addons, and perks
    for (let i = 0; i < items.length; i++) {
        items[i].addEventListener('click', (event) => onLoadoutSelect(event.currentTarget));
    }
    for (let i = 0; i < addons.length; i++) {
        addons[i].addEventListener('click', (event) => onLoadoutSelect(event.currentTarget));
    }
    for (let i = 0; i < perks.length; i++) {
        perks[i].addEventListener('click', (event) => onLoadoutSelect(event.currentTarget));
    }
    offering[0].addEventListener('click', (event) => onLoadoutSelect(event.currentTarget));
}

function populatePanel(loadout_type) {

}

testDataFunctionality();
initializeLoadoutSection();