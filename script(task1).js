function checkPassword() {
    let password = document.getElementById("password").value;
    let score = 0;
    let suggestion = "";
    if (password.length >= 8) {
        score++;
    } else {
        suggestion += "• Use at least 8 characters.<br>";
    }
    if (/[A-Z]/.test(password)) {
        score++;
    } else {
        suggestion += "• Add uppercase letter.<br>";
    }
    if (/[a-z]/.test(password)) {
        score++;
    } else {
        suggestion += "• Add lowercase letter.<br>";
    }
    if (/[0-9]/.test(password)) {
        score++;
    } else {
        suggestion += "• Add number.<br>";
    }
    if (/[!@#$%^&*(),.?":{}|<>]/.test(password)) {
        score++;
    } else {
        suggestion += "• Add special character.<br>";
    }
    let strength = "";
    if (score <= 2) {
        strength = "Weak 🔴";
    } else if (score <= 4) {
        strength = "Medium 🟡";
    } else {
        strength = "Strong 🟢";
    }
    document.getElementById("strength").innerHTML = "Password Strength: " + strength;
    document.getElementById("suggestion").innerHTML = suggestion;
}