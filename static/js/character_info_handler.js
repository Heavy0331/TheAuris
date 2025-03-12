document.addEventListener("DOMContentLoaded", function () {
    const form = document.querySelector('form[action="/character"]');
    
    form.addEventListener("submit", function (event) {
        event.preventDefault();

        const characterInput = document.getElementById("character_name");
        const characterName = characterInput.value.trim();

        if (!characterName) {
            console.error("Character name is empty!");
            return;
        }

        fetch('/character', {
            method: "POST",
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ name: characterName })
        })
        .then(response => response.json())
        .then(data => {
            console.log("Character Info:", data.character_info);
            const ul = document.getElementById("perk_list");

            if (ul) {
                ul.innerHTML = "";
                let character_perks = data.character_info.perks || [];

                character_perks.forEach((perk) => {
                    const li = document.createElement("li");
                    li.className = 'perk';
                    const textNode = document.createTextNode(perk);
                    li.appendChild(textNode);
                    ul.appendChild(li);
                });
            } else {
                console.error("Element with ID 'perk_list' not found.");
            }
        })
        .catch(error => console.error("Error fetching character info:", error));
    });
});