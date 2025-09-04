// Change this to your Render backend URL after deployment
const API_URL = "http://127.0.0.1:8000";

function renderProfile(profile) {
  return `
    <div class="card">
      <h3>${profile.name}</h3>
      <p><strong>Email:</strong> ${profile.email}</p>
      <p><strong>Education:</strong> ${profile.education}</p>
      <p><strong>Work:</strong> ${profile.work}</p>
      <p><a href="${profile.github}" target="_blank">GitHub</a> | 
         <a href="${profile.linkedin}" target="_blank">LinkedIn</a> | 
         <a href="${profile.portfolio}" target="_blank">Portfolio</a></p>
    </div>
  `;
}

function renderProjects(projects) {
  return projects.map(p => `
    <div class="card">
      <h3>${p.title}</h3>
      <p>${p.description}</p>
      <p><a href="${p.links}" target="_blank">${p.links}</a></p>
    </div>
  `).join("");
}

function renderSkills(skills) {
  return `
    <div class="card">
      <h3>Skills</h3>
      <div class="skills-list">
        ${skills.map(s => `<span class="skill">${s.name} (${s.usage_count})</span>`).join("")}
      </div>
    </div>
  `;
}

async function getProfile() {
  const res = await fetch(`${API_URL}/profile`);
  const data = await res.json();
  document.getElementById("output").innerHTML = renderProfile(data);
}

async function listProjects() {
  const res = await fetch(`${API_URL}/projects`);
  const data = await res.json();
  document.getElementById("output").innerHTML = renderProjects(data);
}

async function listSkills() {
  const res = await fetch(`${API_URL}/skills/top`);
  const data = await res.json();
  document.getElementById("output").innerHTML = renderSkills(data);
}

async function searchProjects() {
  const q = document.getElementById("search").value;
  const res = await fetch(`${API_URL}/search?q=${encodeURIComponent(q)}`);
  const data = await res.json();
  document.getElementById("output").innerHTML = renderProjects(data);
}
