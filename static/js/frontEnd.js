const addons = document.getElementsByClassName('addon');
const perks = document.getElementsByClassName('perk');
const item = document.getElementsByClassName('item');
const offering = document.getElementsByClassName('offering');


async function getAddonInfo(addon) {
    try {
        const response= await fetch('/addon', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ addon: addon })
        });

        return await response.json();  // parse JSON
    } catch (error) {
        console.error('Error fetching addon info:', error);
    }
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


function testDataFunctionality() {
    getAddonInfo('Prayer Rope').then(data => {
        console.log(data)
    });
    getPerkInfo('Boon: Exponential').then(data => {
        console.log(data)
    });
    getCharacterInfo('David King').then(data => {
        console.log(data)
    });
}

/* whenever a user selects a perk, check if a perk has been set and if so, move out a panel containing
 * the perk info */
function onPerkSelect(perk) {
 perks.forEach(perk => {
     perk.addEventListener('click', )
 });
}

testDataFunctionality();