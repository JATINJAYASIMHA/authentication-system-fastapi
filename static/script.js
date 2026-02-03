let token = "";

async function signup() {
    await fetch("http://127.0.0.1:8000/api/signup", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            email: su_email.value,
            password: su_password.value,
            role: "user"
        })
    });
    alert("Signup done");
}

async function login() {
    let res = await fetch("http://127.0.0.1:8000/api/login", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            email: li_email.value,
            password: li_password.value
        })
    });
    let data = await res.json();
    token = data.access_token;
    alert("Login successful");
}

async function getProfile() {
    let res = await fetch("http://127.0.0.1:8000/api/profile", {
        headers: {"Authorization": "Bearer " + token}
    });
    let data = await res.json();
    document.getElementById("profile").innerText = JSON.stringify(data, null, 2);
}

async function requestReset() {
    let res = await fetch(`http://127.0.0.1:8000/api/reset-request?email=${rp_email.value}`, {
        method: "POST"
    });
    let data = await res.json();
    alert("Reset token: " + data.reset_token);
}

async function resetPassword() {
    await fetch(`http://127.0.0.1:8000/api/reset-password?token=${rp_token.value}&new_password=${rp_newpass.value}`, {
        method: "POST"
    });
    alert("Password reset done");
}
