// Adds a "Copy" button to every code box, so visitors can copy the commands in one click.

for (const box of document.querySelectorAll('pre')) {
    // Make the button and put it inside the code box.
    const button = document.createElement('button');
    button.className = 'copy';
    button.textContent = 'Copy';
    box.appendChild(button);

    button.addEventListener('click', async () => {
        // Take the text of the code, without the button's own label.
        const text = box.querySelector('code').textContent;

        try {
            await navigator.clipboard.writeText(text);
            button.textContent = 'Copied!';
        } catch {
            // Some browsers block clipboard access; say so instead of failing silently.
            button.textContent = 'Press Ctrl+C';
            window.getSelection().selectAllChildren(box.querySelector('code'));
        }

        // Put the label back after two seconds.
        setTimeout(() => { button.textContent = 'Copy'; }, 2000);
    });
}
