document.querySelectorAll("[data-copy-snippet]").forEach(button => {
    button.addEventListener("click", async () => {
        const code = button.parentElement.querySelector("pre code")?.textContent;
        if (!code) return;

        try {
            await navigator.clipboard.writeText(code);
            button.textContent = "Copied!";
            window.setTimeout(() => { button.textContent = "Copy HTML"; }, 1600);
        } catch {
            button.textContent = "Select and copy the code";
        }
    });
});
