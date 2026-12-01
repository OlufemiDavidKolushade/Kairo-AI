const form = document.getElementById("chat-form");
        const input = document.getElementById("input");
        const messages = document.getElementById("messages");

        function addMessage(text, who) {
            const div = document.createElement("div");
            div.className = "msg " + who;
            div.textContent = text;
            messages.appendChild(div);
            messages.scrollTop = messages.scrollHeight;
        }

        form.addEventListener("submit", (e) => {
            e.preventDefault();
            const text = input.value.trim();
            if (!text) return;

            addMessage(text, "user");
            input.value = "";
            addMessage("(Kairo isn't connected yet.)", "kairo");
        });