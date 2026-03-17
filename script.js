async function sendMessage() {
    let inputField = document.getElementById('userInput');
    let message = inputField.value;
    let language = document.getElementById('language').value;

    if (!message) return;

    let chatbox = document.getElementById('chatbox');

    chatbox.innerHTML += `<div class='user'>You: ${message}</div>`;

    let response = await fetch('/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ message: message, language: language })
    });

    let data = await response.json();

    let botReply = `<div class='bot'>Corrected: ${data.corrected}</div>`;

    if (data.mistakes.length > 0) {
        botReply += `<div class='bot'>\nMistakes:</div>`;
        data.mistakes.forEach(m => {
            botReply += `<div class='bot'>❌ ${m.incorrect} → ${m.suggestions[0] || ''}<br>💡 ${m.message}</div>`;
        });
    }

    chatbox.innerHTML += botReply;

    inputField.value = '';
    chatbox.scrollTop = chatbox.scrollHeight;
}