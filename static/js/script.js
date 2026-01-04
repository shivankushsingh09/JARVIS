document.addEventListener('DOMContentLoaded', () => {
    const output = document.getElementById('output');
    const userInput = document.getElementById('user-input');
    const sendBtn = document.getElementById('send-btn');
    const micBtn = document.getElementById('mic-btn');
    const reactor = document.getElementById('reactor');
    const dateTimeDisplay = document.getElementById('date-time');

    // Update time
    setInterval(() => {
        const now = new Date();
        dateTimeDisplay.textContent = now.toLocaleString();
    }, 1000);

    function addMessage(text, isUser = false) {
        const p = document.createElement('p');
        p.className = isUser ? 'user-msg' : 'bot-msg';
        p.textContent = text;
        output.appendChild(p);
        output.scrollTop = output.scrollHeight;
    }

    async function sendCommand(command) {
        if (!command.trim()) return;

        addMessage(command, true);
        userInput.value = '';
        reactor.classList.add('thinking');

        try {
            const response = await fetch('/api/command', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ command })
            });
            const data = await response.json();

            reactor.classList.remove('thinking');
            // Speak response
            speak(data.response);
            addMessage(data.response);

            // Open URL if provided
            if (data.url) {
                setTimeout(() => {
                    window.open(data.url, '_blank');
                }, 1000); // 1 second delay for dramatic effect
            }
        } catch (error) {
            reactor.classList.remove('thinking');
            addMessage("Error connecting to systems, sir.");
        }
    }

    sendBtn.addEventListener('click', () => sendCommand(userInput.value));
    userInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendCommand(userInput.value);
    });

    // Voice Interaction
    const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (SpeechRecognition) {
        const recognition = new SpeechRecognition();
        recognition.continuous = false;
        recognition.lang = 'en-US';

        micBtn.addEventListener('click', () => {
            recognition.start();
            micBtn.style.color = '#ff4b2b'; // Change color when listening
        });

        recognition.onresult = (event) => {
            const transcript = event.results[0][0].transcript;
            sendCommand(transcript);
            micBtn.style.color = 'var(--primary-glow)';
        };

        recognition.onerror = () => {
            micBtn.style.color = 'var(--primary-glow)';
        };
    } else {
        micBtn.title = "Speech Recognition not supported in this browser";
        micBtn.style.opacity = '0.5';
    }

    function speak(text) {
        const utterance = new SpeechSynthesisUtterance(text);
        utterance.rate = 1.0;
        utterance.pitch = 0.9; // Slightly lower pitch for JARVIS feel
        window.speechSynthesis.speak(utterance);
    }
});
