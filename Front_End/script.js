// Contact Form
document.getElementById("contactForm").addEventListener("submit", function(e){
  e.preventDefault();
  alert("✨ Message sent successfully! We will contact you soon.");
});

// Auth Modal
const authBtn = document.getElementById("loginBtn");
const authModal = document.getElementById("authModal");
const closeBtn = document.querySelector(".close");
const loginTab = document.getElementById("loginTab");
const registerTab = document.getElementById("registerTab");
const loginForm = document.getElementById("loginForm");
const registerForm = document.getElementById("registerForm");

authBtn.onclick = ()=> authModal.style.display="block";
closeBtn.onclick = ()=> authModal.style.display="none";
window.onclick = (e)=> { if(e.target==authModal) authModal.style.display="none"; }

loginTab.onclick = ()=>{
  loginTab.classList.add("active-tab");
  registerTab.classList.remove("active-tab");
  loginForm.style.display="block";
  registerForm.style.display="none";
}

registerTab.onclick = ()=>{
  registerTab.classList.add("active-tab");
  loginTab.classList.remove("active-tab");
  loginForm.style.display="none";
  registerForm.style.display="block";
}

// LOGIN POST
loginForm.addEventListener("submit", async function(e){
  e.preventDefault();
  const email = this[0].value;
  const password = this[1].value;

  const res = await fetch("/login", {
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body: JSON.stringify({email,password})
  });
  const data = await res.json();
  alert(data.message);
  if(data.status==="success"){
    authModal.style.display="none";
    window.location.href="/dashboard";
  }
});

// REGISTER POST
registerForm.addEventListener("submit", async function(e){
  e.preventDefault();
  const name = this[0].value;
  const email = this[1].value;
  const password = this[2].value;

  const res = await fetch("/register", {
    method:"POST",
    headers:{"Content-Type":"application/json"},
    body: JSON.stringify({name,email,password})
  });
  const data = await res.json();
  alert(data.message);
  if(data.status==="success"){
    loginTab.click(); // switch to login
  }
});
