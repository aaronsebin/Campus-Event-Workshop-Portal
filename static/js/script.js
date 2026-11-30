
document.addEventListener("DOMContentLoaded", function () {

    // Automatically dismiss notification messages
    const messages = document.querySelectorAll(".alert");

    messages.forEach(function (message) {
        setTimeout(function () {
            message.style.transition = "opacity 0.5s ease";
            message.style.opacity = "0";

            setTimeout(function () {
                message.remove();
            }, 500);

        }, 4000);
    });


    // WORKSHOP FORM VALIDATION
    const workshopForm = document.getElementById("workshopForm");

    if (workshopForm) {

        const dateField = workshopForm.querySelector(
            '[name="session_date"]'
        );

        const capacityField = workshopForm.querySelector(
            '[name="seat_capacity"]'
        );

        workshopForm.addEventListener("submit", function (event) {

            // Check required fields
            if (!workshopForm.checkValidity()) {
                event.preventDefault();
                workshopForm.reportValidity();
                return;
            }

            // Validate workshop date
            const selectedDate = new Date(dateField.value);

            if (!dateField.value || isNaN(selectedDate.getTime())
                || selectedDate <= new Date()) {

                event.preventDefault();

                dateField.setCustomValidity(
                    "Workshop date must be in the future."
                );

                dateField.reportValidity();
                return;
            }

            dateField.setCustomValidity("");

            // Validate seat capacity
            const capacity = Number(capacityField.value);

            if (!Number.isInteger(capacity) || capacity <= 0) {

                event.preventDefault();

                capacityField.setCustomValidity(
                    "Seat capacity must be a positive integer."
                );

                capacityField.reportValidity();
                return;
            }

            capacityField.setCustomValidity("");

        });

        dateField.addEventListener("input", function () {
            dateField.setCustomValidity("");
        });

        capacityField.addEventListener("input", function () {
            capacityField.setCustomValidity("");
        });
    }


    // SIGNUP FORM VALIDATION
    const signupForm = document.getElementById("signupForm");

    if (signupForm) {

        const emailField = signupForm.querySelector('[name="email"]');
        const password1 = signupForm.querySelector('[name="password1"]');
        const password2 = signupForm.querySelector('[name="password2"]');

        signupForm.addEventListener("submit", function (event) {

            if (!signupForm.checkValidity()) {
                event.preventDefault();
                signupForm.reportValidity();
                return;
            }

            // Validate email
            const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

            if (!emailPattern.test(emailField.value)) {
                event.preventDefault();

                emailField.setCustomValidity(
                    "Please enter a valid email address."
                );

                emailField.reportValidity();
                return;
            }

            emailField.setCustomValidity("");

            // Check password confirmation
            if (password1.value !== password2.value) {
                event.preventDefault();

                password2.setCustomValidity(
                    "Passwords do not match."
                );

                password2.reportValidity();
                return;
            }

            password2.setCustomValidity("");

        });

        emailField.addEventListener("input", function () {
            emailField.setCustomValidity("");
        });

        password2.addEventListener("input", function () {
            password2.setCustomValidity("");
        });
    }


    // LOGIN FORM VALIDATION
    const loginForm = document.getElementById("loginForm");

    if (loginForm) {

        loginForm.addEventListener("submit", function (event) {

            if (!loginForm.checkValidity()) {
                event.preventDefault();
                loginForm.reportValidity();
            }

        });
    }


    // PROFILE IMAGE VALIDATION
    const profileForm = document.getElementById("profileForm");

    if (profileForm) {

        const imageField = profileForm.querySelector(
            '[name="profile_picture"]'
        );

        const allowedExtensions = ["jpg", "jpeg", "png", "webp"];
        const maxSize = 2 * 1024 * 1024;

        profileForm.addEventListener("submit", function (event) {

            const file = imageField.files[0];

            // Allow submission when no new image is selected
            if (!file) {
                return;
            }

            const extension = file.name.split(".").pop().toLowerCase();

            if (!allowedExtensions.includes(extension)) {

                event.preventDefault();

                imageField.setCustomValidity(
                    "Only JPG, JPEG, PNG and WEBP images are allowed."
                );

                imageField.reportValidity();
                return;
            }

            if (file.size > maxSize) {

                event.preventDefault();

                imageField.setCustomValidity(
                    "Image size must not exceed 2 MB."
                );

                imageField.reportValidity();
                return;
            }

            imageField.setCustomValidity("");

        });

        imageField.addEventListener("change", function () {
            imageField.setCustomValidity("");
        });
    }

});
