const API_URL = 'http://localhost:8000';

function openTab(evt, tabName) {
    var i, tabcontent, tablinks;
    tabcontent = document.getElementsByClassName("tabcontent");
    for (i = 0; i < tabcontent.length; i++) {
        tabcontent[i].style.display = "none";
    }
    tablinks = document.getElementsByClassName("tablink");
    for (i = 0; i < tablinks.length; i++) {
        tablinks[i].className = tablinks[i].className.replace(" active", "");
    }
    document.getElementById(tabName).style.display = "block";
    evt.currentTarget.className += " active";
}

// Open the first tab by default
document.getElementsByClassName("tablink")[0].click();

async function codeCompletion() {
    const context = document.getElementById('completion-input').value;
    const output = document.getElementById('completion-output');
    output.textContent = 'Loading...';

    const response = await fetch(`${API_URL}/v1/complete`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ context: context }),
    });

    const data = await response.json();
    output.textContent = JSON.stringify(data, null, 2);
}

async function generateDocs() {
    const code_block = document.getElementById('docs-input').value;
    const language = document.getElementById('docs-language').value;
    const output = document.getElementById('docs-output');
    output.textContent = 'Loading...';

    const response = await fetch(`${API_URL}/v1/generate_docs`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ code_block: code_block, language: language }),
    });

    const data = await response.json();
    output.textContent = JSON.stringify(data, null, 2);
}

async function detectBugs() {
    const code_block = document.getElementById('bugs-input').value;
    const language = document.getElementById('bugs-language').value;
    const output = document.getElementById('bugs-output');
    output.textContent = 'Loading...';

    const response = await fetch(`${API_URL}/v1/detect_bugs`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ code_block: code_block, language: language }),
    });

    const data = await response.json();
    output.textContent = JSON.stringify(data, null, 2);
}
