document.getElementById("contactForm").addEventListener("submit", function(e) {
    e.preventDefault();

    const formData = new FormData(this);

    fetch("/contact", {
        method: "POST",
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("responseMsg").innerText = data.status;
        this.reset();
    })
    .catch(error => {
        document.getElementById("responseMsg").innerText = "Error sending message.";
    });
});
