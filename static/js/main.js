document.getElementById('verify-btn').onclick = async () => {
    const code = document.getElementById('otp-code').value;
    const msgBox = document.getElementById('response-msg');

    if (code.length < 6) {
        msgBox.innerText = "Please enter a 6-digit code.";
        msgBox.className = "message fail";
        msgBox.classList.remove('hidden');
        return;
    }

    try {
        const response = await fetch('/verify', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ code: code })
        });

        const data = await response.json();
        
        msgBox.innerText = data.message;
        msgBox.className = `message ${data.status}`;
        msgBox.classList.remove('hidden');

    } catch (err) {
        msgBox.innerText = "CONNECTION_ERROR: Unable to reach auth server.";
        msgBox.className = "message fail";
        msgBox.classList.remove('hidden');
    }
};

// Auto-focus on input and handle "Enter" key
document.getElementById('otp-code').onkeypress = (e) => {
    if (e.key === 'Enter') {
        document.getElementById('verify-btn').click();
    }
};