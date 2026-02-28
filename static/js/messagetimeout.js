// Function to handle auto-dismissing alerts
document.addEventListener('DOMContentLoaded', () => {
    const messageContainer = document.querySelector('.messages-container');

    if (messageContainer) {
        // Wait 4 seconds before starting the fade-out
        setTimeout(() => {
            const messages = messageContainer.querySelectorAll('p, div');
            
            messages.forEach((msg) => {
                // Apply smooth transition styles
                msg.style.transition = "opacity 0.6s ease, transform 0.6s ease, margin 0.6s ease";
                msg.style.opacity = "0";
                msg.style.transform = "translateY(-10px)";
                msg.style.marginBottom = "0";
                
                // Remove the element from DOM after the transition ends
                setTimeout(() => {
                    msg.remove();
                    // If container is now empty, remove it too to fix layout spacing
                    if (messageContainer.innerHTML.trim() === "") {
                        messageContainer.remove();
                    }
                }, 600);
            });
        }, 2000); // 2000ms = 2 seconds
    }
});