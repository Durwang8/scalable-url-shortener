
const shortenBtn = document.getElementById("shorten-btn");
const urlInput = document.getElementById("long-url");

const resultContainer = document.getElementById("result-container");
const shortUrlElement = document.getElementById("short-url");
const copyBtn = document.getElementById("copy-btn");
const errorMessage = document.getElementById("error-message");
const expiryOption = document.getElementById("expiry-option");
const customExpiry = document.getElementById("custom-expiry");
// Shorten URL
expiryOption.addEventListener("change", () => {
    if (expiryOption.value === "custom") {
        customExpiry.classList.remove("hidden");
    } else {
        customExpiry.classList.add("hidden");
    }
});
shortenBtn.addEventListener("click", async () => {

    const longUrl = urlInput.value.trim();
    let expireAt = null;

    if (expiryOption.value === "1h") {
        expireAt = new Date(Date.now() + 60 * 60 * 1000).toISOString();

    } else if (expiryOption.value === "24h") {
        expireAt = new Date(Date.now() + 24 * 60 * 60 * 1000).toISOString();

    } else if (expiryOption.value === "7d") {
        expireAt = new Date(Date.now() + 7 * 24 * 60 * 60 * 1000).toISOString();

    } else if (expiryOption.value === "custom") {

        if (!customExpiry.value) {
            errorMessage.textContent = "Please select an expiration date and time.";
            return;
        }

    expireAt = new Date(customExpiry.value).toISOString();

    if (new Date(expireAt) <= new Date()) {
        errorMessage.textContent = "Expiration must be in the future.";
        return;
    }
}
    // Validate empty input
    if (!longUrl) {
        errorMessage.textContent = "Please enter a URL";
        resultContainer.classList.add("hidden");
        return;
    }

    // Reset previous messages
    errorMessage.textContent = "";
    resultContainer.classList.add("hidden");

    // Prevent multiple clicks
    shortenBtn.disabled = true;
    shortenBtn.textContent = "Shortening...";

    try {

        // Send request to FastAPI
        const response = await fetch("/url", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
                body: JSON.stringify({
                url: longUrl,
                expire_at: expireAt

            })
        });

        const data = await response.json();

        // Handle API errors
        if (!response.ok) {
            const message = Array.isArray(data.detail)
                ? data.detail.map(item => item.msg).join(", ")
                : data.detail || "Unable to shorten URL";

            throw new Error(message);
        }

        // Generate complete short URL
        const shortUrl =
            `${window.location.origin}/${data.short_code}`;

        // Display result
        shortUrlElement.href = shortUrl;
        shortUrlElement.textContent = shortUrl;

        resultContainer.classList.remove("hidden");

    } catch (error) {

        console.error("Error:", error);
        errorMessage.textContent = error.message;

    } finally {

        // Restore button
        shortenBtn.disabled = false;
        shortenBtn.textContent = "Shorten URL →";
    }
});


// Copy URL
copyBtn.addEventListener("click", async () => {

    const shortUrl = shortUrlElement.href;

    try {

        await navigator.clipboard.writeText(shortUrl);

        copyBtn.textContent = "Copied!";

        setTimeout(() => {
            copyBtn.textContent = "Copy";
        }, 2000);

    } catch (error) {

        console.error("Copy failed:", error);
        errorMessage.textContent = "Unable to copy URL";

    }
});
