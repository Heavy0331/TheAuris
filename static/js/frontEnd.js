// perks
const firstPerk = document.getElementById('perk1');
const secondPerk = document.getElementById('perk2');
const thirdPerk = document.getElementById('perk3');
const fourthPerk = document.getElementById('perk4');
const perks = [firstPerk, secondPerk, thirdPerk, fourthPerk];

async function getAddonInfo(addon) {
    result = await fetch('/addon', {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            perk: perk
        })
    })
    .then((result) => result.json())

    return result
}

async function getCharacterInfo(perk) {
    result = await fetch('/character', {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            perk: perk
        })
    })
    .then((result) => result.json())
}

async function getPerkInfo(perk) {
    result = await fetch('/perk', {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({
            perk: perk
        })
    })
    .then((result) => result.json())

    return result
}

async function setParagraph() {
    const perk_info = await getPerkInfo('Dead Hard');
    const p = document.getElementById('perk-desc');
    
    p.innerText = perk_info.description;
}

setParagraph()